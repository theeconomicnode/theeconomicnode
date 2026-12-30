#!/usr/bin/env python3
"""
automerge.py: merges post-only pull requests once they meet PLAYBOOK section 2, step 4, so no agent has to wake up just
to merge them (founder, Dec 17, 2026: "do 1, 2, 4" in thread "Find agent productivity gains for TEN").

  python3 tools/distribute/automerge.py                run by distribution-automerge.yml (after each review run, hourly)
  python3 tools/distribute/automerge.py --dry-run      say what would merge; merges nothing
  python3 tools/distribute/automerge.py --pr 458       consider one pull request only

A pull request is merged only when ALL of these hold:
  1. It is open, not a draft, from a claude/ branch of this repository, and has no "hold" label.
  2. Every file it changes is a post: distribution/queue/, distribution/bank/, distribution/reviews/, distribution/held/ or
     distribution/media/ (clip data, outside signed packages since Dec 19, 2026). A study,
     release, page, tool or workflow change is never merged here (studies need the founder's "approve").
  3. No check run on its head commit failed or is still running.
  4. GitHub can merge it (no conflict).
  5. On the merge result: check.py passes (no critical outside-review finding open, no pending review batch, slots and
     releases valid) and bank.py check passes.
  6. Every changed post that is within the review window (postqueue.REVIEW_WINDOW_DAYS) has an outside review of its
     exact current text, written by the review job (review_stamp.py). Posts further out may merge unreviewed: the nightly just-in-time review covers them on main,
     and publish.py never sends a post without a review of its current text.
It merges with the head commit pinned (a push after the checks cancels the merge), as a squash, with BOT_GITHUB_TOKEN,
so the merge is by an approver (publish.py) and the push to main starts the usual workflows. Majors and minors never
hold a merge (founder, Dec 10, 2026); they stay visible in review.md on the post.
Exit code: 0 always unless the API itself fails, so a pull request that is not ready yet is not an error.
"""
import argparse, importlib.util, json, os, re, subprocess, sys, tempfile, urllib.error, urllib.request

POST_PATHS = ('distribution/queue/', 'distribution/bank/', 'distribution/reviews/', 'distribution/held/', 'distribution/media/')
BAD_CONCLUSIONS = {'failure', 'cancelled', 'timed_out', 'action_required', 'startup_failure', 'stale'}
HOLD_LABELS = {'hold', 'do-not-merge', 'wip'}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_stamp  # noqa: E402  main's copy, with main's list of older reviews

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def api(method, path, token, body=None):
    url = path if path.startswith('https://') else f'https://api.github.com/{path.lstrip("/")}'
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
                                          'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'ten-automerge'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read() or b'null')
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b'null')


def pages(path, token, key=None):
    out, n = [], 1
    while True:
        sep = '&' if '?' in path else '?'
        status, data = api('GET', f'{path}{sep}per_page=100&page={n}', token)
        if status != 200:
            raise RuntimeError(f'GET {path}: {status} {data}')
        items = data[key] if key else data
        out += items
        if len(items) < 100:
            return out
        n += 1


def post_only(files):
    """True when every changed file is a post file, and at least one is in the queue or bank."""
    names = [f['filename'] for f in files] + [f.get('previous_filename') for f in files if f.get('previous_filename')]
    return bool(names) and all(n.startswith(POST_PATHS) for n in names) and any(
        n.startswith(('distribution/queue/', 'distribution/bank/')) for n in names)


def eligible(pr, repo):
    """(ok, reason) for rule 1."""
    if pr.get('draft'):
        return False, 'draft'
    if pr['head']['repo'] is None or pr['head']['repo']['full_name'] != repo:
        return False, 'from another repository'
    if not pr['head']['ref'].startswith('claude/'):
        return False, 'not an agent branch'
    held = {l['name'].lower() for l in pr.get('labels', [])} & HOLD_LABELS
    if held:
        return False, f'label {sorted(held)[0]}'
    if pr['base']['ref'] != 'main':
        return False, 'not into main'
    return True, ''


def checks_state(runs):
    """(ok, reason) for rule 3, from the check runs on the head commit."""
    running = [r['name'] for r in runs if r['status'] != 'completed']
    if running:
        return False, f'checks still running: {", ".join(sorted(set(running)))}'
    failed = [r['name'] for r in runs if r.get('conclusion') in BAD_CONCLUSIONS]
    if failed:
        return False, f'checks failed: {", ".join(sorted(set(failed)))}'
    return True, ''


def unreviewed_in_window(worktree, changed):
    """Rule 6: ids of changed posts within the review window with no review of their current text."""
    spec = importlib.util.spec_from_file_location('pq_pr', os.path.join(worktree, 'tools', 'distribute', 'postqueue.py'))
    pq = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.join(worktree, 'tools', 'distribute'))
    try:
        spec.loader.exec_module(pq)
    finally:
        sys.path.pop(0)
    if not hasattr(pq, 'current_review'):
        return ['(branch predates just-in-time reviews; merge by hand)']
    dirs = {os.path.join(worktree, *c.split('/')[:3]) for c in changed if c.startswith('distribution/queue/')}
    posts, _ = pq.load_all(os.path.join(worktree, 'distribution', 'queue'))
    out = []
    for p in posts:
        if os.path.normpath(p.dir) in {os.path.normpath(d) for d in dirs} and pq.needs_review(p) \
                and pq.in_review_window(p):
            rec = pq.current_review(p)[1]
            if rec is None or (review_stamp.key() and not review_stamp.genuine(rec)):
                out.append(p.id)
    return out


def child_env():
    """The checks run without our tokens (security audit SEC-01, December 30, 2026)."""
    return {k: v for k, v in os.environ.items() if not re.search(r'TOKEN|SECRET|PASSWORD|_KEY$', k)}


def merge_problem(ref, head, git=None):
    """Why the fetched merge result is not exactly `head` merged into main with post files only, or ''. GitHub's merge ref
    can move between our questions about the pull request and the fetch, so what is checked is read from the commit itself."""
    git = git or (lambda *a: subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    parents = git('rev-list', '--parents', '-n', '1', ref).split()[1:]
    if len(parents) != 2 or parents[1] != head:
        return 'the branch changed while it was being checked; next run'
    if subprocess.run(['git', 'merge-base', '--is-ancestor', parents[0], 'origin/main'], cwd=ROOT).returncode:
        return 'its merge result is not built on main; next run'
    rows = [r.split(None, 5) for r in git('diff', '--raw', '--no-renames', '--no-abbrev', parents[0], ref).splitlines()]
    if any(not r[5].startswith(POST_PATHS) for r in rows):
        return 'not post-only'
    if any(r[1] in ('120000', '160000') for r in rows):
        return 'holds a file link'
    return ''


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=child_env())
    return r.returncode, (r.stdout + r.stderr)


def local_checks(number, files, head):
    """(ok, reason) for rules 5 and 6, on the merge result of the pull request."""
    work = tempfile.mkdtemp(prefix=f'pr{number}-')
    try:
        subprocess.run(['git', 'fetch', '-q', 'origin', f'+refs/pull/{number}/merge:refs/remotes/pr/{number}',
                        '+refs/heads/main:refs/remotes/origin/main'],
                       cwd=ROOT, check=True)
        why = merge_problem(f'refs/remotes/pr/{number}', head)
        if why:
            return False, why
        subprocess.run(['git', 'worktree', 'add', '-q', '--detach', work, f'refs/remotes/pr/{number}'], cwd=ROOT, check=True)
        code, out = run([sys.executable, 'tools/distribute/check.py'], work)
        if code:
            errs = [l.strip() for l in out.splitlines() if 'ERROR' in l][:3]
            return False, 'check.py failed: ' + ' | '.join(errs)
        code, out = run([sys.executable, 'tools/distribute/bank.py', 'check'], work)
        if code:
            return False, 'bank.py check failed: ' + out.strip().splitlines()[-1][:200]
        waiting = unreviewed_in_window(work, [f['filename'] for f in files])
        if waiting:
            return False, f'awaiting outside review: {", ".join(waiting[:4])}'
        return True, ''
    finally:
        subprocess.run(['git', 'worktree', 'remove', '--force', work], cwd=ROOT, capture_output=True)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--pr', type=int)
    a = ap.parse_args(argv)
    token = os.environ.get('BOT_GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    repo = os.environ.get('GITHUB_REPOSITORY', 'theeconomicnode/theeconomicnode')
    if not token:
        print('no token (BOT_GITHUB_TOKEN); nothing done')
        return 0
    prs = pages(f'repos/{repo}/pulls?state=open', token)
    merged = 0
    for pr in prs:
        n = pr['number']
        if a.pr and n != a.pr:
            continue
        ok, why = eligible(pr, repo)
        if ok:
            files = pages(f'repos/{repo}/pulls/{n}/files', token)
            ok, why = (True, '') if post_only(files) else (False, 'not post-only')
        if ok:
            runs = pages(f'repos/{repo}/commits/{pr["head"]["sha"]}/check-runs', token, key='check_runs')
            ok, why = checks_state(runs)
        if ok:
            status, full = api('GET', f'repos/{repo}/pulls/{n}', token)
            if full.get('mergeable') is False or full.get('mergeable_state') == 'dirty':
                ok, why = False, 'merge conflict'
            elif full.get('mergeable') is None:
                ok, why = False, 'GitHub is still computing mergeability; next run'
        if ok:
            ok, why = local_checks(n, files, pr['head']['sha'])
        if not ok:
            print(f'#{n} {pr["title"][:70]!r}: skip ({why})')
            continue
        if a.dry_run:
            print(f'#{n} {pr["title"][:70]!r}: WOULD MERGE')
            continue
        status, res = api('PUT', f'repos/{repo}/pulls/{n}/merge', token,
                          {'merge_method': 'squash', 'sha': pr['head']['sha'],
                           'commit_title': f'{pr["title"]} (#{n})'})
        if status == 200 and res.get('merged'):
            merged += 1
            print(f'#{n} {pr["title"][:70]!r}: MERGED ({res.get("sha", "")[:7]})')
        else:
            print(f'#{n} {pr["title"][:70]!r}: merge refused ({status}: {(res or {}).get("message")})')
    print(f'{merged} pull request(s) merged')
    return 0


if __name__ == '__main__':
    sys.exit(main())

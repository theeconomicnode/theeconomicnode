#!/usr/bin/env python3
"""
submit.py: opens pull requests that add our published studies to curated resource lists on GitHub.

  python3 tools/distribute/submit.py --check                 check every submission file (no network)
  python3 tools/distribute/submit.py --state <dir> [--dry-run] open the due, approved, unsent ones

Each submission is distribution/submissions/<id>.toml. It runs under the standing decision recorded in the decision
log (CHANNELS.md, "Resource-list submissions"): the founder does not review entries; the rules below are the review.

A submission is opened only if all of these hold:
  0. (The Dec 9 rule "no submissions until 8 studies" was lifted by the founder on Dec 10, 2026: free listings only.)
  1. DISTRIBUTION_ENABLED is "true" and SUBMISSIONS_ENABLED is "true".
  2. Its target repository and file are on the allowlist in distribution/targets.toml, with status "verified".
  3. Its source is a study marked published in studies.json, and the entry text passes the same wording, address and
     identifier checks as posts.
  4. It arrived on main through a pull request merged by an approver (the weekly batch merge; same gate as posts).
  5. No earlier submission to the same target for the same study exists, and at most MAX_PER_RUN open per run.
  6. The anchor text occurs exactly once in the target file, so the entry lands where the list wants it.

Pull requests are opened from the institution's bot account (BOT_GITHUB_TOKEN, a classic token with public_repo
scope), say plainly that they were opened by The Economic Node's submission tool, and are never pushed to again
except to answer a maintainer's request through a new submission file.
"""
import argparse, base64, datetime as dt, json, os, re, sys, time, tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q

SUBS = os.path.join(q.ROOT, 'distribution', 'submissions')
TARGETS = os.path.join(q.ROOT, 'distribution', 'targets.toml')
MAX_PER_RUN = 3
# Lines of a target's mandatory pull request template that our wording checks would otherwise flag. They are the
# list's words, which its rules require us to keep unchanged (awesomelistsio PULL_REQUEST_TEMPLATE).
TEMPLATE_PHRASES = ('completing this checklist does not guarantee acceptance',)
MIN_PUBLISHED_STUDIES = 1          # founder brief, Dec 10, 2026 lifted the 8-study gate; a published study is still needed
DISCLOSURE = ('\n\n---\nOpened by The Economic Node\'s submission tool on behalf of the project '
              '(https://theeconomicnode.com/about/). Happy to adjust the wording, category or placement.')


def load_targets():
    with open(TARGETS, 'rb') as f:
        return {t['repo']: t for t in tomllib.load(f).get('target', [])}


def load_subs():
    out, errs = [], []
    if not os.path.isdir(SUBS):
        return out, errs
    for fn in sorted(os.listdir(SUBS)):
        if not fn.endswith('.toml'):
            continue
        try:
            with open(os.path.join(SUBS, fn), 'rb') as f:
                d = tomllib.load(f)
            d['_file'] = os.path.join(SUBS, fn)
            d['_name'] = fn[:-5]
            out.append(d)
        except tomllib.TOMLDecodeError as e:
            errs.append(f'{fn}: not valid TOML: {e}')
    return out, errs


def check_sub(s, targets, published):
    E = []
    need = ('id', 'target', 'file', 'source', 'anchor', 'entry', 'title', 'body', 'scheduled')
    E += [f'missing {k}' for k in need if k not in s]
    if E:
        return E
    if s['id'] != s['_name']:
        E.append(f'id "{s["id"]}" must equal the file name')
    t = targets.get(s['target'])
    if not t:
        E.append(f'target {s["target"]} is not on the allowlist (distribution/targets.toml)')
    else:
        if t.get('status') != 'verified':
            E.append(f'target {s["target"]} is not verified yet (check its contributing rules, then set status)')
        if s['file'] not in t.get('files', []):
            E.append(f'file {s["file"]} is not an allowed file for {s["target"]}')
    m = re.match(re.escape(q.SITE) + r'/research/([^/]+)/$', s['source'])
    if s['source'] == q.SITE + '/':
        pass                            # the website itself (founder, Dec 15, 2026: list the site, not single studies)
    elif not m:
        E.append(f'source must be the site ({q.SITE}/) or a study page, {q.SITE}/research/<slug>/')
    elif m.group(1) not in published:
        E.append(f'study "{m.group(1)}" is not published; submissions only ever point to published work')
    if s['source'] not in s['entry']:
        E.append('the entry must link to the source page')
    if not isinstance(s['scheduled'], dt.datetime) or s['scheduled'].tzinfo is None:
        E.append('scheduled must be a date and time with a time zone')
    if len(s['entry']) > 600:
        E.append('entry is over 600 characters; list entries are one line')
    for text in (s['entry'], s['title'], s['body']):
        stripped = q.URL_RE.sub(' ', text)
        for phrase in TEMPLATE_PHRASES:     # a list's own pull request template, quoted as it requires
            stripped = stripped.replace(phrase, ' ')
        for pat, why in q.FORBIDDEN:
            if re.search(pat, stripped, re.I):
                E.append(f'wording: {why}')
        for rx in (q.ADDRESS_RE, q.XPUB_RE, q.IPV4_RE, q.HEX64_RE):
            if rx.search(stripped):
                E.append('looks like an address, key, IP or transaction id')
    return sorted(set(E))


def insert_entry(content, anchor, entry):
    """Inserts entry on the line after the line containing anchor. anchor must occur exactly once."""
    n = content.count(anchor)
    if n != 1:
        raise ValueError(f'anchor occurs {n} times in the target file; it must occur exactly once')
    i = content.index(anchor)
    eol = content.find('\n', i)
    eol = len(content) if eol < 0 else eol
    return content[:eol] + '\n' + entry + content[eol:]


def open_pr(s):
    import requests
    tok = os.environ.get('BOT_GITHUB_TOKEN', '').strip()
    if not tok:
        raise RuntimeError('BOT_GITHUB_TOKEN is not set')
    h = {'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json'}
    api = 'https://api.github.com'
    chk = lambda r: (r.raise_for_status(), r.json())[1]
    me = chk(requests.get(f'{api}/user', headers=h, timeout=30))['login']
    up = chk(requests.get(f'{api}/repos/{s["target"]}', headers=h, timeout=30))
    base = up['default_branch']
    fork = chk(requests.post(f'{api}/repos/{s["target"]}/forks', headers=h, json={'default_branch_only': True}, timeout=60))
    fork_name = fork['full_name']
    for _ in range(20):                                   # forks are created asynchronously
        if requests.get(f'{api}/repos/{fork_name}/branches/{base}', headers=h, timeout=30).ok:
            break
        time.sleep(3)
    requests.post(f'{api}/repos/{fork_name}/merge-upstream', headers=h, json={'branch': base}, timeout=30)  # best effort
    f = chk(requests.get(f'{api}/repos/{s["target"]}/contents/{s["file"]}', headers=h, params={'ref': base}, timeout=30))
    content = base64.b64decode(f['content']).decode('utf-8')
    if s['source'] in content:
        raise RuntimeError('the list already links to this page; nothing to do')
    new = insert_entry(content, s['anchor'], s['entry'])
    head_sha = chk(requests.get(f'{api}/repos/{fork_name}/git/ref/heads/{base}', headers=h, timeout=30))['object']['sha']
    branch = f'add-{s["id"]}'
    chk(requests.post(f'{api}/repos/{fork_name}/git/refs', headers=h, timeout=30,
                      json={'ref': f'refs/heads/{branch}', 'sha': head_sha}))
    chk(requests.put(f'{api}/repos/{fork_name}/contents/{s["file"]}', headers=h, timeout=30, json={
        'message': s['title'], 'content': base64.b64encode(new.encode()).decode(), 'sha': f['sha'], 'branch': branch}))
    pr = chk(requests.post(f'{api}/repos/{s["target"]}/pulls', headers=h, timeout=30, json={
        'title': s['title'], 'head': f'{me}:{branch}', 'base': base, 'body': s['body'].strip() + DISCLOSURE}))
    return pr['html_url']


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    targets, published = load_targets(), q.published_slugs()
    subs, errs = load_subs()
    bad = bool(errs)
    for e in errs:
        print(f'ERROR {e}')
    results = {}
    for s in subs:
        E = check_sub(s, targets, published)
        results[s['_name']] = E
        print(f'== submission {s["_name"]}: ' + ('ok' if not E else 'ERROR ' + '; '.join(E)))
        bad |= bool(E)
    if a.check or not a.state:
        return 1 if bad else 0

    import publish
    on = all(os.environ.get(v, '').strip().lower() == 'true' for v in ('DISTRIBUTION_ENABLED', 'SUBMISSIONS_ENABLED'))
    dry = a.dry_run or not on
    if not on:
        print('DISTRIBUTION_ENABLED and SUBMISSIONS_ENABLED are not both "true": dry run only.')
    if len(published) < MIN_PUBLISHED_STUDIES:
        print('No published study yet. Nothing opened.')
        return 1 if bad else 0
    now, opened, ok = dt.datetime.now(dt.timezone.utc), 0, True
    state_dir = os.path.join(a.state, 'submissions')
    done = {}
    if os.path.isdir(state_dir):
        for fn in os.listdir(state_dir):
            with open(os.path.join(state_dir, fn)) as f:
                done[fn[:-5]] = json.load(f)
    sent_pairs = {(r['target'], r['source']) for r in done.values() if r.get('status') == 'opened'}
    for s in subs:
        if results[s['_name']] or s['id'] in done or s['scheduled'] > now:
            continue
        if (s['target'], s['source']) in sent_pairs:
            print(f'[{s["id"]}] skipped: this study was already submitted to {s["target"]}')
            continue
        if opened >= MAX_PER_RUN:
            print(f'[{s["id"]}] waiting: at most {MAX_PER_RUN} submissions per run')
            continue
        if dry:
            print(f'[{s["id"]}] would open a pull request on {s["target"]}')
            continue
        approved, why = publish.approval(s['_file'])
        if not approved:
            print(f'[{s["id"]}] not opened: not approved ({why})')
            continue
        rec = {'target': s['target'], 'source': s['source'],
               'recorded_at': now.isoformat(timespec='seconds')}
        try:
            rec.update(status='opened', url=open_pr(s))
            print(f'[{s["id"]}] opened {rec["url"]}')
            opened += 1
            sent_pairs.add((s['target'], s['source']))
        except Exception as e:
            rec.update(status='failed', error=f'{type(e).__name__}: {e}')
            print(f'[{s["id"]}] FAILED: {rec["error"]}')
            ok = False
        os.makedirs(state_dir, exist_ok=True)
        with open(os.path.join(state_dir, f'{s["id"]}.json'), 'w') as f:
            json.dump(rec, f, indent=2)
            f.write('\n')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

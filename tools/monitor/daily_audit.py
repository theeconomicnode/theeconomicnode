"""Daily audit: is everything that was agreed actually running? (founder request, December 12, 2026)

Built after the Dec 12 audit found three silent gaps: a daily list that never reached the founder, a day with no
post, and a Kaggle upload failing for two days with nobody told. This script does the mechanical checks every day;
the "Daily audit" scheduled Claude task reads its report, fixes clear breaks and notifies the founder only when
something needs him or could not be fixed.

Checks:
  1. escalations   open issues labelled `escalation` (a workflow failing on main), with their age
  2. schedules     every scheduled workflow ran in its latest slot (older than 3 hours) and its latest run on main
                   did not fail
  3. posts         each of the next 7 days (today included) has a social post or a reserved release, and an X post
  4. releases      no release still "scheduled" after its date
  5. archives      each published study's page and data download have an Internet Archive copy since its current
                   version; a missing one re-requests the archive workflow (--dispatch)
  6. freshness     each published study has a study.json "freshness" block, so the weekly check covers it
  7. translations  no published page is held back with blocked translations
  9. dois          every published study has a Zenodo DOI once 2 days have passed since publication (release check 28;
                   founder decision Dec 15, 2026: a DOI on every release); a missing one means the deposit workflow
                   missed it: dispatch distribution-zenodo.yml with dry_run false
  8. mentions      the weekly mention check (mentions.py) found something notable in the last day: a news article,
                   a Hacker News story or a post with real reach. Not a fault; listed so the founder hears of it.

  python3 tools/monitor/daily_audit.py --out report.md --json report.json [--dispatch]

Needs GH_TOKEN (or GITHUB_TOKEN) for the GitHub API; without it checks 1 and 2 are reported as skipped. Always exits
0: the report, not the exit code, carries the result.
"""
import argparse, datetime as dt, glob, json, os, re, subprocess, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'distribute'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
REPO = os.environ.get('GITHUB_REPOSITORY', 'theeconomicnode/theeconomicnode')
GRACE = dt.timedelta(hours=3)          # the PC dispatcher starts a missed slot within 3 hours
LOOKBACK = dt.timedelta(days=8)
SOCIAL = {'bluesky', 'x', 'nostr', 'mastodon'}


# ---------- cron ----------
def _field(spec, lo, hi):
    out = set()
    for part in spec.split(','):
        rng, _, step = part.partition('/')
        step = int(step or 1)
        a, b = (lo, hi) if rng == '*' else map(int, rng.split('-')) if '-' in rng else (int(rng), int(rng))
        out.update(range(a, b + 1, step))
    return out


def cron_matches(cron, t):
    mi, ho, dom, mon, dow = cron.split()
    days = {0 if d == 7 else d for d in _field(dow, 0, 7)}
    dom_ok, dow_ok = t.day in _field(dom, 1, 31), (t.isoweekday() % 7) in days
    day_ok = (dom_ok or dow_ok) if (dom != '*' and dow != '*') else (dom_ok and dow_ok)
    return t.minute in _field(mi, 0, 59) and t.hour in _field(ho, 0, 23) and t.month in _field(mon, 1, 12) and day_ok


def due_slot(crons, now):
    """The latest slot at least GRACE old and at most LOOKBACK old, or None."""
    t = (now - GRACE).replace(second=0, microsecond=0)
    stop = now - LOOKBACK
    while t >= stop:
        if any(cron_matches(c, t) for c in crons):
            return t
        t -= dt.timedelta(minutes=1)
    return None


def workflow_crons(root=ROOT):
    out = {}
    for f in sorted(glob.glob(os.path.join(root, '.github', 'workflows', '*.yml'))):
        text = open(f, encoding='utf-8').read()
        crons = re.findall(r"^\s*-\s*cron:\s*['\"]([^'\"]+)['\"]", text, re.M)
        if crons:
            name = re.search(r'^name:\s*"?([^"\n]+)"?', text, re.M)
            out[os.path.basename(f)] = (name.group(1).strip() if name else os.path.basename(f), crons)
    return out


# ---------- GitHub ----------
def gh(path, token, method='GET', body=None):
    req = urllib.request.Request(f'https://api.github.com/repos/{REPO}/{path}', method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
                                          'User-Agent': 'ten-daily-audit'})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}


def check_mentions(token, now):
    out = []
    for i in gh('issues?state=open&labels=notable-mention&per_page=10', token):
        if now - dt.datetime.fromisoformat(i['created_at'].replace('Z', '+00:00')) <= dt.timedelta(hours=26):
            out.append(f'Not a fault, for the founder\'s information: {(i.get("body") or i["title"]).strip()} '
                       f'(issue {i["number"]})')
    return out


def check_escalations(token, now):
    out = []
    for i in gh('issues?state=open&labels=escalation&per_page=50', token):
        age = now - dt.datetime.fromisoformat(i['created_at'].replace('Z', '+00:00'))
        out.append(f'Open escalation for {age.days} day(s): "{i["title"]}" (issue {i["number"]}, {i["html_url"]})')
    return out


def check_schedules(token, now, crons=None):
    out = []
    for file, (name, cr) in (crons or workflow_crons()).items():
        runs = gh(f'actions/workflows/{file}/runs?per_page=30', token).get('workflow_runs', [])
        slot = due_slot(cr, now)
        created = dt.datetime.fromisoformat(gh(f'actions/workflows/{file}', token)['created_at'].replace('Z', '+00:00'))
        if slot is not None and slot > created:
            started = [dt.datetime.fromisoformat(r['created_at'].replace('Z', '+00:00')) for r in runs]
            if not any(s >= slot - dt.timedelta(minutes=5) for s in started):
                out.append(f'"{name}" did not run for its {slot:%a %b %d %H:%M} UTC slot (the PC dispatcher may be off)')
        main = [r for r in runs if r.get('head_branch') == 'main' and r.get('status') == 'completed'
                and r.get('conclusion') not in ('skipped', 'cancelled', 'action_required')]
        if main and main[0].get('conclusion') != 'success':
            out.append(f'"{name}": latest run on main ended "{main[0]["conclusion"]}" ({main[0]["html_url"]})')
    return out


# ---------- queue, releases ----------
def check_posts(now, days=7):
    import postqueue as q
    posts, _ = q.load_all()
    releases = q.load_releases()
    reserved = q.reserved_days(releases)
    out = []
    for k in range(days):
        d = now.date() + dt.timedelta(days=k)
        social = [p for p in posts if p.scheduled.date() == d and SOCIAL & set(p.platforms)]
        if not social and d not in reserved:
            out.append(f'{d:%a %b %d}: no social post and no release queued')
        elif social and not any('x' in p.platforms for p in social) and d not in reserved:
            out.append(f'{d:%a %b %d}: no X post (other platforms only)')
    for p in posts:   # just-in-time outside review (founder, Dec 17, 2026): a due post is never sent unreviewed
        if not q.needs_review(p) or not isinstance(p.scheduled, dt.datetime) or p.scheduled.date() > now.date() + dt.timedelta(days=days - 1):
            continue
        if p.scheduled.date() < now.date():
            continue
        f, rec = q.current_review(p)
        if rec is None and p.scheduled.date() <= now.date() + dt.timedelta(days=1):
            out.append(f'{p.id}: due {p.scheduled:%a %b %d} with no outside review of its current text (dispatch '
                       'distribution-review.yml, or wait for the nightly run)')
        elif rec is not None and q.check_review(p)[0]:
            out.append(f'{p.id}: due {p.scheduled:%a %b %d} but blocked by a critical outside-review finding '
                       f'({os.path.relpath(f, q.ROOT)}): fix the post in a pull request, or answer the finding there')
    for r in releases:
        d = r.get('date')
        d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
        if r.get('status', 'scheduled') == 'scheduled' and d < now.date():
            out.append(f'Release "{r.get("title", r.get("slug"))}" is still "scheduled" for {d} (past): publish it or '
                       'move it with release_slot.py')
    return out


# ---------- studies ----------
def published_studies(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    for s in reg['studies']:
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        if s.get('published') and os.path.isfile(p):
            yield s, json.load(open(p, encoding='utf-8'))


def wayback_state(url, since):
    """True: captured since `since`; False: not captured; None: the Internet Archive could not be reached."""
    try:
        q = urllib.parse.urlencode({'url': url, 'timestamp': since})
        req = urllib.request.Request('https://archive.org/wayback/available?' + q, headers={'User-Agent': 'ten-daily-audit'})
        with urllib.request.urlopen(req, timeout=30) as r:
            snap = (json.loads(r.read()).get('archived_snapshots') or {}).get('closest') or {}
        return bool(snap.get('available')) and snap.get('timestamp', '')[:8] >= since
    except Exception:
        return None


def check_archives(token, dispatch):
    import archive as A
    site = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))
    reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    key = [(u, since) for u, since in A.targets(site, reg)
           if u.endswith('/') and '/materials/' not in u or u.endswith('.zip')]
    missing, unknown = [], []
    for u, since in key:
        state = wayback_state(u, since)
        (missing if state is False else unknown if state is None else []).append(u)
    out = [f'No Internet Archive copy yet: {u}' for u in missing]
    out += [f'Could not reach the Internet Archive to check {u}' for u in unknown]
    if missing and dispatch and token:
        try:
            gh('actions/workflows/archive.yml/dispatches', token, 'POST', {'ref': 'main'})
            out.append('Re-requested the "Archive published studies" workflow')
        except Exception as e:
            out.append(f'Could not re-request the archive workflow ({type(e).__name__})')
    return out


def check_freshness():
    return [(f'"{s["title"]}" has no freshness block yet: {sj["freshness_pending"].get("reason")} (needs '
             f'{sj["freshness_pending"].get("needs")})') if isinstance(sj.get('freshness_pending'), dict) else
            f'"{s["title"]}" has no freshness block, so the weekly freshness check does not cover it'
            for s, sj in published_studies() if not sj.get('freshness')]


def check_dois(today=None):
    today = today or dt.date.today()
    out = []
    for s, sj in published_studies():
        try:
            age = (today - dt.date.fromisoformat(str(s.get('date')))).days
        except ValueError:
            age = 99
        if not (s.get('doi') and sj.get('doi')) and age > 2:
            out.append(f'"{s["title"]}" has been live {age} days with no DOI: dispatch distribution-zenodo.yml '
                       '(dry_run false) and merge its DOI pull request')
    return out


def check_translations():
    try:
        r = subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'tools', 'translate', 'translate.py'), 'todo'],
                           cwd=ROOT, capture_output=True, text=True, timeout=600)
    except Exception as e:
        return [f'Translation check could not run ({type(e).__name__})']
    held = re.findall(r'^Translation not published: (\S+) is (.+?)\s*$', r.stdout + r.stderr, re.M)
    failed = []
    if r.returncode:      # a check that broke is not a clean result
        last = ((r.stderr or r.stdout).strip().splitlines() or ['no output'])[-1]
        failed = [f'Translation check stopped with an error (exit {r.returncode}): {last[:200]}']
    return failed + [f'Translation not on the site: {page} ({why}); fine for a day while reviews run, a problem if it lasts'
            for page, why in held]


def check_delivery(state, now, days=8):
    """Posts Buffer accepted but did not deliver, as the weekly metrics run recorded them (buffer_stats.py). Never a resend:
    a post whose state is unknown may be live."""
    out = []
    root = os.path.join(state, 'posts')
    for pid in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        for fn in sorted(os.listdir(os.path.join(root, pid))) if os.path.isdir(os.path.join(root, pid)) else []:
            if not fn.endswith('.json'):
                continue
            with open(os.path.join(root, pid, fn), encoding='utf-8') as fh:
                d = json.load(fh).get('delivery') or {}
            if d.get('state') in ('failed', 'waiting') and d.get('since') and \
                    now - dt.datetime.fromisoformat(d['since']) <= dt.timedelta(days=days):
                why = f': {d["error"]}' if d.get('error') else ''
                out.append(f'{pid} on {fn[:-5]}: Buffer accepted it but reports "{d.get("status")}"{why}. Look at it in Buffer before '
                           'any new post: do not resend blindly')
    return out


def check_holds(state, now):
    """Posts a content rule is still holding after their slot has passed (publish.py save_holds). The publishing run stays
    green for these, so this list is where they are seen, every day until the post is fixed, moved or retired."""
    path = os.path.join(state, 'holds.json')
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as fh:
        holds = json.load(fh)
    return [f'{pid}: held since {h["since"][:10]}, its slot was {h["due"][:16].replace("T", " ")}: {h["reason"]}. Fix the post, '
            'give it a new slot, or move it to distribution/held/' for pid, h in sorted(holds.items())
            if dt.datetime.fromisoformat(h['due']) < now - dt.timedelta(hours=1)]


SECTIONS = [('escalations', 'Workflows failing on main'), ('schedules', 'Scheduled workflows'),
            ('posts', 'Posts and releases, next 7 days'), ('holds', 'Posts held past their slot'),
            ('delivery', 'Posts accepted but not delivered'), ('archives', 'Independent archive copies'),
            ('freshness', 'Weekly freshness coverage'), ('dois', 'DOIs on published studies'),
            ('translations', 'Translations'),
            ('mentions', 'Notable mentions (weekly mention check)')]


def run(now=None, dispatch=False, state=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    res = {}
    for key, fn in (('escalations', lambda: check_escalations(token, now) if token else None),
                    ('schedules', lambda: check_schedules(token, now) if token else None),
                    ('posts', lambda: check_posts(now)),
                    ('holds', lambda: check_holds(state, now) if state else None),
                    ('delivery', lambda: check_delivery(state, now) if state else None),
                    ('archives', lambda: check_archives(token, dispatch)),
                    ('freshness', check_freshness),
                    ('dois', check_dois),
                    ('translations', check_translations),
                    ('mentions', lambda: check_mentions(token, now) if token else None)):
        try:
            v = fn()
            res[key] = {'status': 'skipped (no log branch)' if key in ('holds', 'delivery') else 'skipped (no GitHub token)'} if v is None else {'status': 'problem' if v else 'ok', 'items': v}
        except Exception as e:
            res[key] = {'status': 'error', 'items': [f'check failed: {type(e).__name__}: {e}']}
    problems = sum(len(v.get('items', [])) for v in res.values() if v['status'] in ('problem', 'error'))
    return {'date': now.strftime('%Y-%m-%d'), 'time': now.strftime('%Y-%m-%dT%H:%MZ'), 'problems': problems, 'checks': res}


def markdown(rep):
    L = [f'# Daily audit, {rep["date"]}', '',
         f'**Result: {"all clear" if not rep["problems"] else str(rep["problems"]) + " problem(s)"}** (run {rep["time"]})', '']
    for key, title in SECTIONS:
        c = rep['checks'].get(key, {})
        L.append(f'## {title}: {c.get("status", "?")}')
        L += [f'- {i}' for i in c.get('items', [])] + ['']
    return '\n'.join(L)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out'); ap.add_argument('--state', help='checkout of the distribution-log branch'); ap.add_argument('--json'); ap.add_argument('--dispatch', action='store_true')
    a = ap.parse_args(argv)
    rep = run(dispatch=a.dispatch, state=a.state)
    md = markdown(rep)
    print(md)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        open(a.out, 'w', encoding='utf-8').write(md + '\n')
    if a.json:
        os.makedirs(os.path.dirname(os.path.abspath(a.json)), exist_ok=True)
        json.dump(rep, open(a.json, 'w', encoding='utf-8'), indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

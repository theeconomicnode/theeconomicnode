#!/usr/bin/env python3
"""
substack_mirror.py: a copy of each weekly digest on Substack (founder decisions, December 16, 2026: idea 10 of the
owned-channels list, and "Automate with a login cookie" on the Substack card).

  python3 tools/distribute/substack_mirror.py --state <dir>             post each digest not yet copied
  python3 tools/distribute/substack_mirror.py --state <dir> --dry-run   show what would be posted
  python3 tools/distribute/substack_mirror.py --state <dir> --backfill  post ONE earlier study (oldest first) not yet
                                                                         on Substack (daily Action substack.yml)
  python3 tools/distribute/substack_mirror.py --check                   sign in and confirm the cookie works

Backfill (founder, December 16, 2026: "post previous published starting today once a day until we are caught up"):
each published study goes up once as its own post, oldest first, one a day, in the digest's own item layout (digest.py
compose, so the same plain fields and nothing reworded). Record: substack.json "backfill". This is the normal schedule
from then on: each newly published study gets its own post (emailed to Substack subscribers when published after the
Substack started), at most one a day, so the weekly digest is no longer copied (POST_EACH_STUDY).

Substack has no official publishing API, so this uses the unofficial `python-substack` library (pinned in the digest
workflow) signed in with the publication's browser session cookie. It can stop working if Substack changes its site
or the cookie expires; the digest workflow then fails and the daily audit tells the founder (distribution/SETUP.md
section 22 says how to paste a fresh cookie). The email to Buttondown subscribers is never affected: this runs after it.

What is posted: the digest exactly as sent (<state>/digest/<date>.md, written by digest.py), with each SVG chart swapped
for its PNG chart card (Substack does not show SVG) or left out when there is none, and one closing line pointing to
the site. Nothing is reworded. Only digests sent on or after the day the mirror was switched on are posted (the first
run records that day), so no backlog floods a new publication. Record: <state>/digest/substack.json.
Switches and secrets: SUBSTACK_ENABLED (variable, "true"), SUBSTACK_PUBLICATION_URL (variable, e.g.
https://theeconomicnode.substack.com), SUBSTACK_COOKIE (secret: the browser's substack.sid cookie).
"""
import argparse, datetime as dt, glob, json, os, re, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://theeconomicnode.com'
CLOSING = ('\n\n---\n\n*This is a copy of the weekly digest from [The Economic Node](https://theeconomicnode.com/), '
           'independent research into Bitcoin as an economic system. Every study, with its data and method, is on the site.*\n')

BACKFILL_CLOSING = ('\n\n---\n\n*From [The Economic Node](https://theeconomicnode.com/), independent research into Bitcoin as an '
                    'economic system. The full study, with its data and method, is on the site.*\n')


def png_for(url):
    """The PNG chart card for a study chart SVG URL (research/<slug>/outputs/<stem>.svg -> cards/<stem>.png), or None."""
    m = re.match(re.escape(SITE) + r'/research/([^/]+)/(?:outputs|embed)/([^/]+)\.svg$', url)
    if not m:
        return None
    card = os.path.join(ROOT, 'studies', m.group(1), 'cards', m.group(2) + '.png')
    return f'{SITE}/research/{m.group(1)}/cards/{m.group(2)}.png' if os.path.isfile(card) else None


def prepare(text):
    """(title, markdown) for Substack from a sent digest record ("Subject: ...\\n\\nbody")."""
    head, _, body = text.partition('\n\n')
    title = head[len('Subject: '):].strip() if head.startswith('Subject: ') else 'The Economic Node this week'

    def swap(m):
        alt, url = m.group(1), m.group(2)
        if not url.lower().endswith('.svg'):
            return m.group(0)
        png = png_for(url)
        return f'![{alt}]({png})' if png else ''
    body = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', swap, body)
    body = re.sub(r'\n{3,}', '\n\n', body).strip()
    return title, body + CLOSING


def due(state, today):
    path = os.path.join(state, 'digest', 'substack.json')
    rec = json.load(open(path)) if os.path.isfile(path) else {}
    start = rec.get('_start') or today.isoformat()
    files = sorted(glob.glob(os.path.join(state, 'digest', '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md')))
    todo = [f for f in files if os.path.basename(f)[:10] >= start and os.path.basename(f)[:10] not in rec]
    return path, dict(rec, _start=start), todo


def digest_items(state, day):
    """Ids of the publications that went out in the digest sent on `day` (digest/sent.json)."""
    p = os.path.join(state, 'digest', 'sent.json')
    sent = json.load(open(p)) if os.path.isfile(p) else {}
    return [k for k, v in sent.items() if (v or {}).get('date') == day]


FORMAT = 'article'      # founder, Dec 16, 2026: the full article (layer 1) with its charts, not a teaser


def body_for(it):
    """The Substack post body for a study: its full article (substack_article.py), else the digest item as a fallback."""
    import digest
    slug = os.path.basename(it.get('file') or '') or it['url'].rstrip('/').rsplit('/', 1)[-1]
    try:
        import substack_article
        return substack_article.article_markdown(slug)
    except (OSError, ValueError) as e:
        print(f'No article for {slug} ({e}); posting the short version.')
    _, body = digest.compose([it], dt.date.fromisoformat(it['date']))
    body = body.split('\n---\n\nEverything we publish')[0]     # the email footer is about the newsletter
    body = body.replace("This week's new publication from The Economic Node. Each item links to the full page.\n\n", '')
    body = body.replace(f'---\n\n## [{it["title"]}]({it["url"]})\n\n', '')    # Substack shows the title itself
    body = re.sub(r'\*(?:New|Updated) study, ', '*Published ', body)
    _, md = prepare('Subject: x\n\n' + body)
    return md.replace(CLOSING, BACKFILL_CLOSING)


def as_list(resp):
    """python-substack 0.11.0 hands back Substack's raw JSON: get_published_posts gives {"posts": [...], ...}, not a list.
    Accept either shape (and a JSON string) and keep only the post objects."""
    if isinstance(resp, str):
        try:
            resp = json.loads(resp)
        except ValueError:
            return []
    if isinstance(resp, dict):
        resp = next((resp[k] for k in ('posts', 'drafts', 'items', 'results') if isinstance(resp.get(k), list)), [])
    return [x for x in (resp or []) if isinstance(x, dict)]


def refresh_old(rec, api, pubs, dry):
    """Once per post: replace an earlier short post with the full article (site only, no email). A failure is recorded
    and tried again on later runs, three times at most; it never stops the day's new post."""
    done = rec.get('backfill', {})
    for it in pubs:
        r = done.get(it['id'])
        if not r or r.get('format') == FORMAT or r.get('refresh_tries', 0) >= 3:
            continue
        md = body_for(it)
        if dry:
            print(f'Would replace the short post with the full article: {it["title"]}'); continue
        try:
            pid = r.get('id')
            if not pid:
                posts = as_list(retry(lambda: api.get_published_posts(offset=0, limit=25)))
                hit = next((x for x in posts if x.get('slug') == r.get('url') or x.get('title') == it['title']), None)
                pid = hit and hit.get('id')
            if not pid:
                raise ValueError('published post not found')
            retry(lambda: api.update_draft_from_markdown(pid, md, subtitle=it.get('question') or '',
                                                         allow_image_replacement=True, force=True))
            retry(lambda: api.publish_draft(pid, send=False))
            r.update({'format': FORMAT, 'id': pid})
            r.pop('refresh_error', None)
            print(f'Replaced the short post with the full article: {it["title"]}')
        except Exception as e:      # noqa: BLE001
            if challenged(e):
                raise
            r['refresh_tries'] = r.get('refresh_tries', 0) + 1
            r['refresh_error'] = str(e)[:200]
            print(f'Could not replace the short post for {it["title"]}: {str(e)[:120]}')


def backfill_one(state, rec, api, dry, today, pubs=None):
    """Post the oldest published study not yet on Substack. Returns its id, or None when caught up."""
    import digest
    done = rec.setdefault('backfill', {})
    pubs = pubs if pubs is not None else digest.publications()
    refresh_old(rec, api, pubs, dry)
    if any(v.get('posted') == today.isoformat() for v in done.values()):
        print('An earlier study already went to Substack today: one a day.')
        return None
    for it in pubs:
        if it['kind'] != 'study' or it['id'] in done:
            continue
        md = body_for(it)
        if dry:
            print(f'Would post to Substack: {it["title"]}\n\n{md}\n')
            return it['id']
        # Studies published before the Substack started (rec "_start") go to the site only: Buttondown readers already
        # had them. A study published since then is also emailed to Substack subscribers.
        res = publish(api, it['title'], md, it.get('question') or "Understanding money through Bitcoin, one finding at a time.",
                      send=it['date'] >= rec.get('_start', '9999'))
        post = (res or {}).get('publish') or {}
        done[it['id']] = {'posted': today.isoformat(), 'format': FORMAT, 'id': ((res or {}).get('draft') or {}).get('id'),
                          'url': post.get('canonical_url') or post.get('slug') or str(((res or {}).get('draft') or {}).get('id'))}
        print(f'Posted {it["title"]} to Substack: {done[it["id"]]["url"]}')
        return it['id']
    print('Substack is caught up: every published study is there.')
    return None


BLOCKED_DAYS = 7
POST_EACH_STUDY = True
WAITS = (30, 90, 180, 300)     # seconds between tries when Cloudflare's bot check answers instead of Substack


def challenged(err):
    """True when the request was stopped by Cloudflare's "Just a moment..." check, so it never reached Substack and
    trying again cannot post anything twice."""
    return 'Just a moment' in str(err) or 'challenge-platform' in str(err)


def retry(fn, waits=WAITS, sleep=None):
    import time
    sleep = sleep or time.sleep
    for i, w in enumerate((0,) + tuple(waits)):
        if w:
            print(f'Cloudflare check on Substack; trying again in {w} s ({i}/{len(waits)}).')
            sleep(w)
        try:
            return fn()
        except Exception as e:      # noqa: BLE001 (the library raises its own and requests' errors)
            if not challenged(e) or i == len(waits):
                raise


def publish(api, title, md, subtitle, send):
    """Create the post as a draft and publish it, the way the Substack editor does (prepublish, then publish). A draft
    with the same title left by an earlier run that failed at publishing is reused, so a retry never makes a second
    draft (Dec 16, 2026: the first PC run made a draft, then publishing was refused)."""
    # The editor lists drafts 25 at a time from offset 0; limit=50 was refused ("400 Invalid value", Dec 16, 2026).
    # The lookup only prevents a duplicate draft, so a refused lookup never stops the post.
    drafts = []
    for kw in ({'offset': 0, 'limit': 25}, {'offset': 0}, {}):
        try:
            drafts = as_list(retry(lambda: api.get_drafts(**kw)))
            break
        except Exception as e:      # noqa: BLE001
            if challenged(e):
                raise
            print(f'Draft list refused with {kw or "no arguments"} ({str(e)[:80]}); trying another way.')
    old = next((d for d in drafts if (d.get('draft_title') or d.get('title')) == title), None)
    if old:
        draft_id = old['id']
        print(f'Reusing the draft left by an earlier run: {title}')
    else:
        res = retry(lambda: api.create_draft_from_markdown(title=title, markdown=md, subtitle=subtitle, publish=False))
        draft_id = (res.get('draft') or {}).get('id')
    try:
        retry(lambda: api.prepublish_draft(draft_id))      # the editor's pre-publish check; publishing works without it
    except Exception as e:      # noqa: BLE001
        if challenged(e):
            raise
        print(f'Pre-publish check refused ({str(e)[:80]}); publishing anyway.')
    return {'draft': {'id': draft_id}, 'publish': retry(lambda: api.publish_draft(draft_id, send=send))}


UNAVAILABLE_WAITS = (20, 60, 180)    # seconds between tries when Substack answers "publication is unavailable"


def unavailable(err):
    """python-substack raises this when the signed-in profile it fetched lists no publication matching ours."""
    return 'publication is unavailable' in str(err)


def diagnose(cookie):
    """Tell "signed out" from "answered, but with no publication list" after the tries are used up (Dec 19, 2026: one run
    failed this way after two good days, so the cause must be readable from the log, not guessed)."""
    try:
        import requests
        r = requests.get('https://substack.com/api/v1/user/profile/self', headers={'Cookie': cookie}, timeout=30)
    except Exception as e:      # noqa: BLE001
        return f'could not reach Substack ({str(e)[:80]})'
    if r.status_code in (401, 403):
        return f'SIGNED OUT: Substack answered {r.status_code}; the substack.sid cookie needs replacing'
    try:
        prof = r.json()
    except ValueError:
        return f'Substack answered {r.status_code} with a page, not data (likely its bot check)'
    if not isinstance(prof, dict) or not prof.get('id'):
        return 'SIGNED OUT: the profile has no user in it; the substack.sid cookie needs replacing'
    n = len(prof.get('publicationUsers') or [])
    return f'signed in (user {prof["id"]}) but the profile lists {n} publications; Substack-side, trying again tomorrow'


def connect(cookie, pub):
    import substack
    if '=' not in cookie:
        cookie = f'substack.sid={cookie}'
    for i, w in enumerate((0,) + UNAVAILABLE_WAITS):
        if w:
            print(f'Substack lists no matching publication; trying again in {w} s ({i}/{len(UNAVAILABLE_WAITS)}).')
            time.sleep(w)
        try:
            return retry(lambda: substack.Api(cookies_string=cookie, publication_url=pub))
        except Exception as e:      # noqa: BLE001
            if not unavailable(e) or i == len(UNAVAILABLE_WAITS):
                if unavailable(e):
                    print(f'::error::Substack sign-in: {diagnose(cookie)}.')
                raise


def main(argv=None, api=None, today=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--backfill', action='store_true')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--refresh-only', action='store_true',
                    help='only replace earlier short posts with the full article (no new post, no email)')
    a = ap.parse_args(argv)
    today = today or dt.datetime.now(dt.timezone.utc).date()
    on = os.environ.get('SUBSTACK_ENABLED', '').strip().lower() == 'true'
    cookie, pub = os.environ.get('SUBSTACK_COOKIE', '').strip(), os.environ.get('SUBSTACK_PUBLICATION_URL', '').strip()
    if not on:
        print('SUBSTACK_ENABLED is not "true": the Substack copy is off.')
        return 0
    if not (cookie and pub):
        print('::error::SUBSTACK_COOKIE or SUBSTACK_PUBLICATION_URL is missing (distribution/SETUP.md section 22).')
        return 1
    if a.check:
        api = api or connect(cookie, pub)
        uid = retry(api.get_user_id)
        print(f'Substack sign-in works (user id {uid}); publication {pub}.')
        return 0 if uid else 1
    if not a.state:
        ap.error('--state is required')
    path, rec, todo = due(a.state, today)
    if a.refresh_only:
        import digest
        if api is None and not a.dry_run:
            api = connect(cookie, pub)
        refresh_old(rec, api, digest.publications(), a.dry_run)
        if not a.dry_run:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            json.dump(rec, open(path, 'w'), indent=2)
        left = [k for k, v in rec.get('backfill', {}).items() if v.get('format') != FORMAT]
        return 1 if left else 0
    if a.backfill:
        try:
            if api is None and not a.dry_run:
                api = connect(cookie, pub)
            backfill_one(a.state, rec, api, a.dry_run, today)
            rec.pop('_blocked_since', None)
        except Exception as e:      # noqa: BLE001
            if not challenged(e):
                raise
            # Substack's Cloudflare bot check turned GitHub's server away all morning: wait for tomorrow's run rather
            # than alarm the daily audit, and only fail (so the audit reports it) after BLOCKED_DAYS days in a row.
            since = rec.setdefault('_blocked_since', today.isoformat())
            days = (today - dt.date.fromisoformat(since)).days + 1
            os.makedirs(os.path.dirname(path), exist_ok=True)
            json.dump(rec, open(path, 'w'), indent=2)
            if days >= BLOCKED_DAYS:
                print(f'::error::Substack has turned the post away with its bot check for {days} days in a row.')
                return 1
            print(f'::warning::Substack turned the post away with its bot check (day {days}); trying again tomorrow.')
            return 0
        if not a.dry_run:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            json.dump(rec, open(path, 'w'), indent=2)
        return 0
    if not todo:
        print('No digest to copy to Substack.')
        if not a.dry_run:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            json.dump(rec, open(path, 'w'), indent=2)
        return 0
    if api is None and not a.dry_run:
        api = connect(cookie, pub)
    for f in todo:
        day = os.path.basename(f)[:10]
        # Founder, Dec 16, 2026: every published study gets its own Substack post, one a day (--backfill), so the weekly
        # digest is not copied too: it would repeat those posts.
        if POST_EACH_STUDY:
            print(f'The {day} digest is not copied: each study gets its own Substack post.')
            if not a.dry_run:
                rec[day] = {'posted': today.isoformat(), 'skipped': 'each study has its own post'}
                json.dump(rec, open(path, 'w'), indent=2)
            continue
        title, md = prepare(open(f, encoding='utf-8').read())
        if a.dry_run:
            print(f'Would post to Substack: {title}\n\n{md}\n')
            continue
        res = publish(api, title, md, "Understanding money through Bitcoin, one finding at a time.", send=True)
        post = (res or {}).get('publish') or {}
        url = post.get('canonical_url') or post.get('slug') or str((res.get('draft') or {}).get('id'))
        rec[os.path.basename(f)[:10]] = {'posted': today.isoformat(), 'url': url}
        os.makedirs(os.path.dirname(path), exist_ok=True)
        json.dump(rec, open(path, 'w'), indent=2)
        print(f'Copied the {os.path.basename(f)[:10]} digest to Substack: {url}')
    return 0


if __name__ == '__main__':
    sys.exit(main())

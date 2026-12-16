#!/usr/bin/env python3
"""
substack_mirror.py: a copy of each weekly digest on Substack (founder decisions, December 16, 2026: idea 10 of the
owned-channels list, and "Automate with a login cookie" on the Substack card).

  python3 tools/distribute/substack_mirror.py --state <dir>             post each digest not yet copied
  python3 tools/distribute/substack_mirror.py --state <dir> --dry-run   show what would be posted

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
import argparse, datetime as dt, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://theeconomicnode.com'
CLOSING = ('\n\n---\n\n*This is a copy of the weekly digest from [The Economic Node](https://theeconomicnode.com/), '
           'independent research into Bitcoin as an economic system. Every study, with its data and method, is on the site.*\n')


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


def main(argv=None, api=None, today=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--state', required=True)
    ap.add_argument('--dry-run', action='store_true')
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
    path, rec, todo = due(a.state, today)
    if not todo:
        print('No digest to copy to Substack.')
        if not a.dry_run:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            json.dump(rec, open(path, 'w'), indent=2)
        return 0
    if api is None and not a.dry_run:
        import substack
        if '=' not in cookie:
            cookie = f'substack.sid={cookie}'
        api = substack.Api(cookies_string=cookie, publication_url=pub)
    for f in todo:
        title, md = prepare(open(f, encoding='utf-8').read())
        if a.dry_run:
            print(f'Would post to Substack: {title}\n\n{md}\n')
            continue
        res = api.create_draft_from_markdown(title=title, markdown=md,
                                             subtitle="Understanding Bitcoin's economy, one finding at a time.",
                                             publish=True, send=True)
        post = (res or {}).get('publish') or {}
        url = post.get('canonical_url') or post.get('slug') or str((res.get('draft') or {}).get('id'))
        rec[os.path.basename(f)[:10]] = {'posted': today.isoformat(), 'url': url}
        os.makedirs(os.path.dirname(path), exist_ok=True)
        json.dump(rec, open(path, 'w'), indent=2)
        print(f'Copied the {os.path.basename(f)[:10]} digest to Substack: {url}')
    return 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""
bing.py: Bing Webmaster Tools data for the monthly impact report. Standard library only; read-only.

  python3 tools/monitor/bing.py --state STATE_DIR      print both sections (needs BING_WEBMASTER_API_KEY)

Founder decision, December 10, 2026 (the Search Console key was dropped, so Bing is the search data source). Two
sections, both intelligence only: no outreach, no link requests, no change to any claim.

  Who links to us (backlink discovery)
    - every page of ours that other sites link to, and the linking pages with their anchor text (GetLinkCounts,
      GetUrlLinks);
    - new since the last report (the previous list is kept in <state>/monitor/bing-links.json);
    - which studies attract references;
    - broken references: links that point at an address on our site that does not exist (not a page in the sitemap);
    - likely spam, marked, not counted: link farms (one domain linking many times) and spam words in the anchor.
  Many views, few clicks (search-result opportunities)
    - searches where we were shown at least MIN_IMPRESSIONS times in the last 90 days, near the top (average position
      20 or better), but clicked by fewer than MAX_CTR of searchers (GetQueryStats). For each, the searchers' words, so
      an agent can propose a clearer title or description in a pull request. A suggestion never changes a finding,
      a claim or a title's meaning, and never becomes a new page written to chase a search (PLAYBOOK.md section 13).

Setup (once, distribution/SETUP.md section 18): Bing Webmaster Tools, Settings, API access, generate an API key;
secret BING_WEBMASTER_API_KEY in the distribution environment. Without it the sections say so and nothing fails.
"""
import argparse, collections, datetime as dt, json, os, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://theeconomicnode.com/'
API = 'https://ssl.bing.com/webmaster/api.svc/json/'
UA = 'TheEconomicNode-bing/1.0 (+https://theeconomicnode.com)'
MIN_IMPRESSIONS = 50
MAX_CTR = 0.02
MAX_POSITION = 20
FARM_LINKS = 20      # one domain linking more often than this looks like a link farm
SPAM = re.compile(r'\b(casino|betting|porn|viagra|loan|giveaway|airdrop|free crypto|escort|essay writing)\b', re.I)
MAX_PAGES = 20


def http_get(method, key, **params):
    q = urllib.parse.urlencode({**params, 'apikey': key})
    req = urllib.request.Request(f'{API}{method}?{q}', headers={'User-Agent': UA, 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r).get('d')


def bing_date(v):
    """Bing's JSON dates look like /Date(1399100400000)/ or /Date(1399100400000-0700)/."""
    m = re.search(r'Date\((-?\d+)', str(v or ''))
    return dt.datetime.fromtimestamp(int(m.group(1)) / 1000, dt.timezone.utc).date() if m else None


def sitemap_urls(dist):
    p = os.path.join(dist, 'sitemap.xml')
    if not os.path.isfile(p):
        return None
    return {e.text.strip() for e in ET.parse(p).getroot().iter() if e.tag.endswith('loc') and e.text}


def norm(u):
    u = u.split('#')[0].split('?')[0]
    return u if u.endswith('/') or '.' in u.rsplit('/', 1)[-1] else u + '/'


def links(key, get=http_get):
    """{our url: [(linking url, anchor text)]}."""
    out = {}
    for page in range(MAX_PAGES):
        d = get('GetLinkCounts', key, siteUrl=SITE, page=page) or {}
        for row in d.get('Links') or []:
            out.setdefault(row.get('Url'), [])
        if page + 1 >= int(d.get('TotalPages') or 1):
            break
    for url in list(out):
        for page in range(MAX_PAGES):
            d = get('GetUrlLinks', key, siteUrl=SITE, link=url, page=page) or {}
            out[url] += [(x.get('Url'), (x.get('AnchorText') or '').strip()) for x in d.get('Details') or []]
            if page + 1 >= int(d.get('TotalPages') or 1):
                break
    return out


def classify(found):
    """Splits (ours, theirs, anchor) rows into genuine and likely spam."""
    per_domain = collections.Counter(urllib.parse.urlparse(t).netloc for rows in found.values() for t, _ in rows)
    genuine, spam = [], []
    for ours, rows in found.items():
        for theirs, anchor in rows:
            dom = urllib.parse.urlparse(theirs).netloc
            bad = per_domain[dom] > FARM_LINKS or SPAM.search(anchor or '') or SPAM.search(theirs or '')
            (spam if bad else genuine).append((ours, theirs, anchor))
    return genuine, spam


def links_section(key, state, dist, get=http_get):
    L = ['## Who links to us (Bing)', '']
    try:
        found = links(key, get)
    except Exception as e:
        return L + [f'Could not read Bing link data: {type(e).__name__}: {e}', '']
    genuine, spam = classify(found)
    path = os.path.join(state, 'monitor', 'bing-links.json')
    before = set(map(tuple, json.load(open(path)))) if os.path.isfile(path) else None
    now = sorted({(o, t) for o, t, _ in genuine})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(now, open(path, 'w'), indent=1)
    known = sitemap_urls(dist)
    broken = sorted({o for o, _, _ in genuine if known is not None and o.startswith(SITE.rstrip('/'))
                     and norm(o) not in known and o.rstrip('/') + '/' != SITE and not re.search(r'\.\w{2,5}$', o)})
    per_page = collections.Counter(o for o, _, _ in genuine)
    studies = [(o, n) for o, n in per_page.most_common() if '/research/' in o and o.rstrip('/') != SITE + 'research']
    L += [f'{len(genuine)} links from other sites to {len(per_page)} of our pages; {len(spam)} more look like spam and are not counted.', '']
    L += ['**Studies that attract references**', ''] + ([f'- {o}: {n} linking pages' for o, n in studies] or ['- None yet.']) + ['']
    new = [(o, t, a) for o, t, a in genuine if before is not None and (o, t) not in before]
    L += ['**New since the last report**', '']
    if before is None:
        L += ['- First report: everything above is the baseline.']
    else:
        L += [f'- {t} links to {o}' + (f' ("{a}")' if a else '') for o, t, a in new] or ['- None.']
    L += ['', '**Broken references** (links to an address on our site that is not a page; a redirect could recover them)', '']
    L += [f'- {o}: ' + ', '.join(t for oo, t, _ in genuine if oo == o)[:300] for o in broken] or ['- None.']
    L += ['', '**All linking pages**', '']
    L += [f'- {t} → {o}' + (f' ("{a}")' if a else '') for o, t, a in sorted(genuine)] or ['- None.']
    L += ['', f'Likely spam ({len(spam)}): ' + (', '.join(sorted({urllib.parse.urlparse(t).netloc for _, t, _ in spam})) or 'none') + '.', '']
    return L


def queries_section(key, get=http_get, today=None):
    L = ['## Many views, few clicks (Bing search)', '']
    try:
        rows = get('GetQueryStats', key, siteUrl=SITE) or []
    except Exception as e:
        return L + [f'Could not read Bing query data: {type(e).__name__}: {e}', '']
    since = (today or dt.date.today()) - dt.timedelta(days=90)
    agg = collections.defaultdict(lambda: [0, 0, 0.0])
    for r in rows:
        d = bing_date(r.get('Date'))
        if d and d < since:
            continue
        a = agg[(r.get('Query') or '').strip()]
        imp = int(r.get('Impressions') or 0)
        a[0] += imp; a[1] += int(r.get('Clicks') or 0); a[2] += imp * float(r.get('AvgImpressionPosition') or 0)
    hits = []
    for q, (imp, clicks, wpos) in agg.items():
        pos = wpos / imp if imp else 99
        if q and imp >= MIN_IMPRESSIONS and pos <= MAX_POSITION and clicks / imp < MAX_CTR:
            hits.append((imp, q, clicks, pos))
    L += [f'Searches in the last 90 days with at least {MIN_IMPRESSIONS} impressions, average position {MAX_POSITION} or '
          f'better, and fewer than {MAX_CTR:.0%} clicks. Suggest a clearer title or description in a pull request only '
          'when the page genuinely answers the search; never change a claim or write a page to chase it.', '']
    L += [f'- "{q}": {imp} impressions, {c} clicks, average position {p:.1f}' for imp, q, c, p in sorted(hits, reverse=True)] or ['- None.']
    return L + ['']


def run(state, dist, env=os.environ, get=http_get):
    key = env.get('BING_WEBMASTER_API_KEY', '')
    if not key:
        return ('## Bing: who links to us, and searches with few clicks\n\nNot set up: add the secret '
                'BING_WEBMASTER_API_KEY (distribution/SETUP.md section 18).\n')
    return '\n'.join(links_section(key, state, dist, get) + queries_section(key, get)) + '\n'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    ap.add_argument('--dist', default=os.path.join(ROOT, 'dist'))
    a = ap.parse_args(argv)
    print(run(a.state, a.dist))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

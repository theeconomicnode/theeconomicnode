#!/usr/bin/env python3
"""
search.py: Google Search Console data for the monthly impact report, turned into internal-linking recommendations.

  python3 tools/monitor/search.py --since 2027-01-01 --until 2027-01-31 [--dist dist]   print the section

Called by impact.py, which puts the section in monitor/impact/<YYYY-MM>.md. It reads the search queries and pages that
brought our site impressions and clicks in Google last month, and the internal links of the built site (dist/, from
build.py), and recommends only changes that help readers find research that already exists:
  - Link to it: a page that people find in search but that few of our own pages link to, and the pages that rank for
    the same searches and could link to it, with the searchers' words as a guide for the link text.
  - Wrong page found: a search where one of our pages gets impressions but another page's title answers it better, so
    the first should link to the second.
  - Near page one: a page at positions 8 to 20 for a search with real demand; a clearer summary or more internal links
    may help. Never a change to a finding, a claim or a title's meaning.
  - Questions no page answers: searches with impressions that match no published page. A reading list for the studies
    workstream's idea generation, under the challenge note like any idea; never a reason to write a generic article.
Search demand never selects research or changes a finding (operating rules, section 8; PLAYBOOK.md section 13).

Setup (once, distribution/SETUP.md section 14): a Google service account with read access to the Search Console
property; its JSON key in the secret GSC_SERVICE_ACCOUNT_JSON. Optional variable GSC_PROPERTY (e.g.
sc-domain:theeconomicnode.com); otherwise the first property the account can read that matches our domain is used.
Needs the `cryptography` package to sign the service account's token request.
"""
import argparse, base64, collections, html, json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = json.load(open(os.path.join(ROOT, 'site.json')))
SCOPE = 'https://www.googleapis.com/auth/webmasters.readonly'
API = 'https://www.googleapis.com/webmasters/v3'
MIN_IMPRESSIONS = 20         # a page or search below this is noise for a month
FEW_INLINKS = 3              # pages with fewer in-content links from our own pages than this
STOP = set('a an and are as at be by can do does for from has have how i in is it its of on or the to was what when where '
           'which who why will with you your vs'.split())


def b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b'=').decode()


def token(key_json, post=None):
    """An OAuth access token for the service account (JWT bearer grant, RS256)."""
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding
    k = json.loads(key_json)
    now = int(time.time())
    head = b64(json.dumps({'alg': 'RS256', 'typ': 'JWT'}).encode())
    claim = b64(json.dumps({'iss': k['client_email'], 'scope': SCOPE, 'aud': k.get('token_uri', 'https://oauth2.googleapis.com/token'),
                            'iat': now, 'exp': now + 3600}).encode())
    key = serialization.load_pem_private_key(k['private_key'].encode(), password=None)
    sig = b64(key.sign(f'{head}.{claim}'.encode(), padding.PKCS1v15(), hashes.SHA256()))
    body = urllib.parse.urlencode({'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer', 'assertion': f'{head}.{claim}.{sig}'})
    post = post or _post
    return post(k.get('token_uri', 'https://oauth2.googleapis.com/token'), body.encode(), 'application/x-www-form-urlencoded')['access_token']


def _post(url, data, ctype, tok=None):
    h = {'Content-Type': ctype}
    if tok:
        h['Authorization'] = f'Bearer {tok}'
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h, method='POST'), timeout=60) as r:
        return json.load(r)


def _get(url, tok):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'Authorization': f'Bearer {tok}'}), timeout=60) as r:
        return json.load(r)


def fetch_rows(since, until, env=os.environ, get=_get, post=_post):
    """[(query, page, clicks, impressions, position)] for the window, from the Search Analytics API."""
    tok = token(env['GSC_SERVICE_ACCOUNT_JSON'], post=lambda u, d, c: post(u, d, c))
    prop = env.get('GSC_PROPERTY', '').strip()
    if not prop:
        sites = [s['siteUrl'] for s in get(f'{API}/sites', tok).get('siteEntry', [])]
        want = [f'sc-domain:{S["domain"]}', S['base_url'] + '/']
        prop = next((w for w in want if w in sites), None)
        if not prop:
            raise RuntimeError(f'the service account can read no Search Console property for {S["domain"]} (it sees: {sites or "none"})')
    rows, start = [], 0
    while True:
        body = json.dumps({'startDate': since, 'endDate': until, 'dimensions': ['query', 'page'], 'rowLimit': 25000,
                           'startRow': start, 'dataState': 'final'}).encode()
        res = post(f'{API}/sites/{urllib.parse.quote(prop, safe="")}/searchAnalytics/query', body, 'application/json', tok)
        got = res.get('rows', [])
        rows += [(r['keys'][0], r['keys'][1].split('#')[0], r.get('clicks', 0), r.get('impressions', 0), r.get('position', 0)) for r in got]
        if len(got) < 25000:
            return prop, rows
        start += len(got)


def site_pages(dist):
    """{url: {'title', 'inlinks': set of urls linking to it from inside <main>}} for the built site (navigation and
    footer links appear on every page and are left out)."""
    pages, links = {}, collections.defaultdict(set)
    base = S['base_url']
    for d, _, fs in os.walk(dist):
        for f in fs:
            if not f.endswith('.html') or f == '404.html':
                continue
            rel = os.path.relpath(os.path.join(d, f), dist).replace(os.sep, '/')
            url = base + '/' + (rel[:-len('index.html')] if rel.endswith('index.html') else rel)
            doc = open(os.path.join(d, f), encoding='utf-8', errors='ignore').read()
            if 'content="noindex"' in doc.split('</head>')[0]:
                continue
            t = re.search(r'<title>(.*?)</title>', doc, re.S)
            title = html.unescape(t.group(1)).split(' | ')[0].strip() if t else rel
            desc = re.search(r'<meta name="description" content="([^"]*)"', doc)
            pages[url] = {'title': title, 'description': html.unescape(desc.group(1)) if desc else ''}
            main = doc.split('<main', 1)[-1].split('</main>')[0]
            for href in re.findall(r'href="([^"#?]+)', main):
                if href.startswith('/'):
                    href = base + href
                if href.startswith(base) and href != url:
                    links[href if href.endswith(('/', '.xml', '.txt', '.json')) else href].add(url)
    for u in pages:
        pages[u]['inlinks'] = links.get(u, set())
    return pages


def words(text):
    return {w for w in re.findall(r'[a-z0-9]+', text.lower()) if w not in STOP and len(w) > 1}


def overlap(query, page):
    q = words(query)
    return len(q & words(page['title'] + ' ' + page['description'])) / len(q) if q else 0


def recommend(rows, pages):
    """The four lists described in the module docstring."""
    by_page = collections.defaultdict(lambda: {'impr': 0, 'clicks': 0, 'queries': collections.Counter()})
    by_query = collections.defaultdict(lambda: collections.Counter())
    for qy, page, clicks, impr, pos in rows:
        by_page[page]['impr'] += impr
        by_page[page]['clicks'] += clicks
        by_page[page]['queries'][qy] += impr
        by_query[qy][page] += impr
    link_to, wrong, near, gaps = [], [], [], []
    for page, d in sorted(by_page.items(), key=lambda x: -x[1]['impr']):
        if page not in pages or d['impr'] < MIN_IMPRESSIONS:
            continue
        inl = pages[page]['inlinks']
        if len(inl) < FEW_INLINKS:
            top = [qy for qy, _ in d['queries'].most_common(3)]
            tw = set().union(*(words(x) for x in top))
            related_q = [qy for qy in by_query if tw and len(words(qy) & tw) >= max(1, len(words(qy)) / 2)]
            sources = sorted({p for qy in related_q for p in by_query[qy] if p != page and p in pages and p not in inl})
            link_to.append((page, d['impr'], len(inl), top, sources[:5]))
    for qy, pg in by_query.items():
        impr = sum(pg.values())
        if impr < MIN_IMPRESSIONS:
            continue
        ranked = max(pg, key=pg.get)
        best = max(pages, key=lambda u: overlap(qy, pages[u])) if pages else None
        if best and ranked in pages and best != ranked and overlap(qy, pages[best]) >= 0.6 and \
                overlap(qy, pages[best]) > overlap(qy, pages[ranked]) + 0.25 and ranked not in pages[best]['inlinks'] | {best}:
            wrong.append((qy, impr, ranked, best))
        if all(overlap(qy, p) < 0.34 for p in pages.values()):
            gaps.append((qy, impr))
    for qy, page, clicks, impr, pos in rows:
        if page in pages and impr >= MIN_IMPRESSIONS and 8 <= pos <= 20:
            near.append((page, qy, impr, round(pos, 1)))
    near.sort(key=lambda x: -x[2])
    gaps.sort(key=lambda x: -x[1])
    return link_to, wrong, near[:15], gaps[:15]


def section(rows, pages, prop):
    link_to, wrong, near, gaps = recommend(rows, pages)
    impr = sum(r[3] for r in rows)
    clicks = sum(r[2] for r in rows)
    title = lambda u: pages.get(u, {}).get('title', u)
    L = ['## Search: pages that should link better (Google Search Console)', '',
         f'Property {prop}. {impr:,} impressions and {clicks:,} clicks for {len({r[0] for r in rows}):,} searches. Recommendations change '
         'links, summaries and wording of how a page is found, never what it finds (PLAYBOOK.md section 13). The site-and-publishing '
         'work makes them in an ordinary pull request.', '', '### Link to it: found in search, few links from our own pages', '']
    L += [f'- {title(p)} ({p}): {i:,} impressions, {n} in-text link(s) from our pages. Searches: {", ".join(repr(x) for x in q)}.'
          + (f' Could link to it: {", ".join(title(s) for s in src)}.' if src else ' No other page ranks for these searches yet.')
          for p, i, n, q, src in link_to] or ['None.']
    L += ['', '### Wrong page found: another page answers the search better', '']
    L += [f'- {q!r} ({i:,} impressions) finds {title(r)}; {title(b)} answers it more directly. Link from the first to the second.'
          for q, i, r, b in wrong] or ['None.']
    L += ['', '### Near page one (positions 8 to 20)', '']
    L += [f'- {title(p)}: {q!r}, {i:,} impressions, position {pos}' for p, q, i, pos in near] or ['None.']
    L += ['', '### Questions no page answers (reading list for idea generation, not article topics)', '']
    L += [f'- {q!r}: {i:,} impressions' for q, i in gaps] or ['None.']
    return '\n'.join(L) + '\n'


def run(since, until, dist, env=os.environ, fetch=None):
    """The report section, or a one-line note saying why there is none. Never raises."""
    if not env.get('GSC_SERVICE_ACCOUNT_JSON', '').strip():
        return ('## Search: pages that should link better\n\nNot set up: the secret GSC_SERVICE_ACCOUNT_JSON is missing '
                '(distribution/SETUP.md section 14).\n')
    try:
        prop, rows = (fetch or fetch_rows)(since, until, env)
    except Exception as e:
        return f'## Search: pages that should link better\n\nCould not read Search Console: {type(e).__name__}: {e}\n'
    if not os.path.isdir(dist):
        return '## Search: pages that should link better\n\nThe built site (dist/) is missing; run python3 build.py first.\n'
    return section(rows, site_pages(dist), prop)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--since', required=True)
    ap.add_argument('--until', required=True)
    ap.add_argument('--dist', default=os.path.join(ROOT, 'dist'))
    a = ap.parse_args(argv)
    print(run(a.since, a.until, a.dist))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

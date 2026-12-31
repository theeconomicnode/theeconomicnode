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
  - Reread the title and description: a page whose click rate is under half of what its average position usually earns,
    with the words searchers used that its search title and description lack. A prompt to reread, never a rewrite; any
    new wording follows SEARCH-METADATA.md and goes through the usual pull request.
  - Questions no page answers: searches with impressions that match no published page. A reading list for the studies
    workstream's idea generation, under the challenge note like any idea; never a reason to write a generic article.
Search demand never selects research or changes a finding (operating rules, section 8; PLAYBOOK.md section 13).
search_demand.py adds the query-to-study map and the searches no study answers, with the weak-results check (see its docstring).

It also gives the plain numbers (top searches with clicks, impressions, click rate and position) and an indexing
section: the sitemap's status in Google and, for every page in our sitemap, whether Google has indexed it and why not
(URL Inspection API).

  python3 tools/monitor/search.py --check      prove the connection works (used by search-check.yml); exit 1 if not

Setup (once, distribution/SETUP.md section 14): a Google service account with Restricted (read) access to the Search
Console property. Credentials, first found wins:
  GSC_ACCESS_TOKEN          a short-lived token minted in the workflow by google-github-actions/auth through Workload
                            Identity Federation (no stored key; the pool and account names are in tools/monitor/gsc.json)
  GSC_SERVICE_ACCOUNT_JSON  the account's JSON key as a secret (the older route; needs the `cryptography` package)
Optional variable GSC_PROPERTY (e.g. sc-domain:theeconomicnode.com); otherwise the first property the account can read
that matches our domain is used.
"""
import argparse, base64, collections, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = json.load(open(os.path.join(ROOT, 'site.json')))
SCOPE = 'https://www.googleapis.com/auth/webmasters.readonly'
API = 'https://www.googleapis.com/webmasters/v3'
INSPECT = 'https://searchconsole.googleapis.com/v1/urlInspection/index:inspect'
MAX_INSPECT = 1000           # URL Inspection allows 2,000 a day per property; leave room for a manual check the same day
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


def configured(env=os.environ):
    return bool(env.get('GSC_ACCESS_TOKEN', '').strip() or env.get('GSC_SERVICE_ACCOUNT_JSON', '').strip())


def access(env=os.environ, post=_post):
    """An access token: the one the workflow minted (Workload Identity Federation), else one signed with the JSON key."""
    if env.get('GSC_ACCESS_TOKEN', '').strip():
        return env['GSC_ACCESS_TOKEN'].strip()
    return token(env['GSC_SERVICE_ACCOUNT_JSON'], post=lambda u, d, c: post(u, d, c))


def find_property(tok, env=os.environ, get=_get):
    prop = env.get('GSC_PROPERTY', '').strip()
    if not prop:
        sites = [s['siteUrl'] for s in get(f'{API}/sites', tok).get('siteEntry', [])]
        want = [f'sc-domain:{S["domain"]}', S['base_url'] + '/']
        prop = next((w for w in want if w in sites), None)
        if not prop:
            raise RuntimeError(f'the service account can read no Search Console property for {S["domain"]} (it sees: {sites or "none"}); '
                               'add its email as a user in Search Console (SETUP section 14, step 9)')
    return prop


def fetch_rows(since, until, env=os.environ, get=_get, post=_post, tok=None):
    """(property, [(query, page, clicks, impressions, position)]) for the window, from the Search Analytics API."""
    tok = tok or access(env, post)
    prop = find_property(tok, env, get)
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


def sitemap_status(prop, tok, get=_get):
    """[(path, last downloaded, errors, warnings, pending)] for the sitemaps Google knows for the property."""
    res = get(f'{API}/sites/{urllib.parse.quote(prop, safe="")}/sitemaps', tok)
    return [(m.get('path', ''), (m.get('lastDownloaded') or 'never')[:10], int(m.get('errors', 0) or 0), int(m.get('warnings', 0) or 0),
             bool(m.get('isPending'))) for m in res.get('sitemap', [])]


def inspect(urls, prop, tok, post=_post, pause=0.12):
    """{url: (verdict, coverage state, last crawl date)} from the URL Inspection API; stops quietly at the quota."""
    out = {}
    for u in urls[:MAX_INSPECT]:
        body = json.dumps({'inspectionUrl': u, 'siteUrl': prop}).encode()
        try:
            r = post(INSPECT, body, 'application/json', tok).get('inspectionResult', {}).get('indexStatusResult', {})
        except urllib.error.HTTPError as e:
            if e.code == 429:
                break
            out[u] = ('ERROR', f'HTTP {e.code}', '')
            continue
        out[u] = (r.get('verdict', 'UNKNOWN'), r.get('coverageState', ''), (r.get('lastCrawlTime') or '')[:10])
        time.sleep(pause)
    return out


def sitemap_urls(dist):
    try:
        return re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(dist, 'sitemap.xml'), encoding='utf-8').read())
    except OSError:
        return []


def indexing_section(maps, inspected, total, limit=20):
    """Markdown: sitemap status, then every page Google has not indexed, grouped by Google's reason."""
    L = ['### Indexing: pages Google has not indexed', '']
    if maps:
        L += [f'- Sitemap {p}: last read by Google {d}, {e} error(s), {w} warning(s){", waiting to be read" if pend else ""}'
              for p, d, e, w, pend in maps]
    else:
        L += ['- Google lists no sitemap for this property: submit sitemap.xml in Search Console (RUNBOOK, Search engines).']
    ok = [u for u, v in inspected.items() if v[0] == 'PASS']
    L += ['', f'Checked {len(inspected)} of {total} sitemap pages: {len(ok)} indexed.'
          + (f' The other {total - len(inspected)} are checked next month (daily quota).' if total > len(inspected) else ''), '']
    by_state = collections.defaultdict(list)
    for u, (verdict, state, crawl) in inspected.items():
        if verdict != 'PASS':
            by_state[state or verdict].append((u, crawl))
    for state, us in sorted(by_state.items(), key=lambda x: -len(x[1])):
        L += [f'- {state}: {len(us)} page(s)'] + [f'  - {u}' + (f' (last crawled {c})' if c else '') for u, c in sorted(us)[:limit]]
        if len(us) > limit:
            L.append(f'  - and {len(us) - limit} more')
    if not by_state:
        L.append('None: every checked page is indexed.')
    L += ['', '"Discovered" or "Crawled - currently not indexed" on a page a few days old is normal; the same state two months '
          'running is worth a look (internal links, page summary).']
    return '\n'.join(L) + '\n'


def top_searches(rows, n=10):
    by_q = collections.defaultdict(lambda: [0, 0, 0.0])
    for qy, page, clicks, impr, pos in rows:
        d = by_q[qy]
        d[0] += clicks; d[1] += impr; d[2] += pos * impr
    top = sorted(by_q.items(), key=lambda x: (-x[1][0], -x[1][1]))[:n]
    L = ['### Top searches', '', '| Search | Clicks | Impressions | Click rate | Average position |', '|---|---:|---:|---:|---:|']
    L += [f'| {q} | {c:,} | {i:,} | {(c / i if i else 0):.1%} | {(p / i if i else 0):.1f} |' for q, (c, i, p) in top]
    return '\n'.join(L if top else ['### Top searches', '', 'No searches with impressions yet.']) + '\n'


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


# Rough click rate a result usually gets at an average position (public click-through studies; a guide for ordering the list,
# never a target): the report only lists pages clicked well below half of it.
TYPICAL_CTR = ((1.5, .28), (2.5, .15), (3.5, .10), (4.5, .07), (5.5, .05), (7.5, .035), (10.5, .02), (20.5, .008))
SNIPPET_SHARE = .5


BRAND = {'economic', 'node'}


def stem(w):
    """A light stem so 'fee' and 'fees' or 'round' and 'rounded' count as the same word."""
    return re.sub(r'(ing|ed|es|s)$', '', w) if len(w) > 4 else w


def typical_ctr(pos):
    return next((c for p, c in TYPICAL_CTR if pos < p), None)


def snippet_candidates(rows, pages):
    """Pages found in search but clicked far less than their position usually earns, with the words searchers used that
    the page's search title and description do not contain: (page, impressions, clicks, click rate, typical rate,
    position, [missing words], [top searches]). A prompt to reread the title and description, never a rewrite."""
    by_page = collections.defaultdict(lambda: {'impr': 0, 'clicks': 0, 'pos': 0.0, 'q': collections.Counter()})
    for qy, page, clicks, impr, pos in rows:
        d = by_page[page]
        d['impr'] += impr; d['clicks'] += clicks; d['pos'] += pos * impr; d['q'][qy] += impr
    out = []
    for page, d in by_page.items():
        if page not in pages or d['impr'] < MIN_IMPRESSIONS:
            continue
        pos = d['pos'] / d['impr']
        typ = typical_ctr(pos)
        ctr = d['clicks'] / d['impr']
        if typ is None or ctr >= typ * SNIPPET_SHARE:
            continue
        have = {stem(w) for w in words(pages[page]['title'] + ' ' + pages[page]['description'])} | BRAND
        top = [qy for qy, _ in d['q'].most_common(5)]
        missing = sorted({w for qy in top for w in words(qy) if stem(w) not in have})
        out.append((page, d['impr'], d['clicks'], ctr, typ, round(pos, 1), missing[:6], top[:3]))
    out.sort(key=lambda x: -x[1])
    return out[:15]


def section(rows, pages, prop):
    link_to, wrong, near, gaps = recommend(rows, pages)
    snippets = snippet_candidates(rows, pages)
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
    L += ['', '### Reread the title and description: clicked less than the position usually earns', '',
          'A prompt, not a rewrite. Any new wording follows SEARCH-METADATA.md: searcher intent and the real subject, never more '
          'conclusive than the finding, and a study\'s search title needs its package re-signed.', '']
    L += [f'- {title(p)} ({p}): {i:,} impressions, {c:,} clicks ({r:.1%}; about {t:.0%} is usual at position {pos}). Searchers also used: '
          + (', '.join(repr(w) for w in m) if m else 'nothing the page lacks') + f'. Top searches: {", ".join(repr(x) for x in q)}.'
          for p, i, c, r, t, pos, m, q in snippets] or ['None.']
    L += ['', '### Questions no page answers (reading list for idea generation, not article topics)', '']
    L += [f'- {q!r}: {i:,} impressions' for q, i in gaps] or ['None.']
    return '\n'.join(L) + '\n'


def run(since, until, dist, env=os.environ, fetch=None, index=None, state=None):
    """The report section, or a one-line note saying why there is none. Never raises."""
    if not configured(env):
        return ('## Search: pages that should link better\n\nNot set up: no Search Console access (tools/monitor/gsc.json is '
                'empty and GSC_SERVICE_ACCOUNT_JSON is missing; distribution/SETUP.md section 14).\n')
    try:
        tok = None if fetch else access(env)
        prop, rows = fetch(since, until, env) if fetch else fetch_rows(since, until, env, tok=tok)
    except Exception as e:
        return f'## Search: pages that should link better\n\nCould not read Search Console: {type(e).__name__}: {e}\n'
    if not os.path.isdir(dist):
        return '## Search: pages that should link better\n\nThe built site (dist/) is missing; run python3 build.py first.\n'
    text = section(rows, site_pages(dist), prop) + '\n' + top_searches(rows) + '\n'
    try:
        import search_demand
        text += search_demand.run_section(rows, state=state, month=since[:7]) + '\n'
    except Exception as e:
        text += f'## Search demand\n\nCould not build the search-demand map: {type(e).__name__}: {e}\n\n'
    urls = sitemap_urls(dist)
    try:
        maps, inspected = index(prop, urls) if index else (sitemap_status(prop, tok), inspect(urls, prop, tok))
        text += indexing_section(maps, inspected, len(urls))
    except Exception as e:
        text += f'### Indexing: pages Google has not indexed\n\nCould not read indexing status: {type(e).__name__}: {e}\n'
    return text


def check(env=os.environ, get=_get, post=_post):
    """Prove the connection: token, property, last week's numbers, one URL inspection. (ok, lines)."""
    L = []
    if not configured(env):
        return False, ['Not set up: no GSC_ACCESS_TOKEN or GSC_SERVICE_ACCOUNT_JSON (tools/monitor/gsc.json empty?).']
    try:
        tok = access(env, post)
        L.append('Token: ok')
        prop = find_property(tok, env, get)
        L.append(f'Property: {prop}')
        import datetime as dt
        end = dt.date.today() - dt.timedelta(days=3)
        _, rows = fetch_rows((end - dt.timedelta(days=27)).isoformat(), end.isoformat(), env, get, post, tok=tok)
        L.append(f'Last 28 days: {len(rows)} search/page rows, {sum(r[3] for r in rows):,} impressions, {sum(r[2] for r in rows):,} clicks')
        maps = sitemap_status(prop, tok, get)
        L.append(f'Sitemaps Google knows: {len(maps)}')
        home = S['base_url'] + '/'
        v = inspect([home], prop, tok, post).get(home, ('?', '?', ''))
        L.append(f'URL inspection of {home}: {v[0]} ({v[1]})')
        return v[0] != 'ERROR', L
    except Exception as e:
        L.append(f'FAILED: {type(e).__name__}: {e}')
        if isinstance(e, urllib.error.HTTPError) and e.code == 403:
            L.append('A 403 usually means the service account is not yet a user of the property (SETUP 14, step 9).')
        return False, L


def inspect_urls(urls, env=os.environ):
    """Chosen URLs (sitemap or not) through the URL Inspection API, with the page Google picked as canonical: for tracing a
    Search Console indexing reason on pages the sitemap does not list. Read-only."""
    if not configured(env):
        print('Not set up: no Search Console access.'); return 1
    base = S['base_url']
    urls = [u for u in urls if u.startswith(base + '/')]  # only our own addresses
    tok = access(env)
    prop = find_property(tok, env)
    L = ['### URL inspection of chosen pages', '']
    for u in urls[:MAX_INSPECT]:
        body = json.dumps({'inspectionUrl': u, 'siteUrl': prop}).encode()
        try:
            r = _post(INSPECT, body, 'application/json', tok).get('inspectionResult', {}).get('indexStatusResult', {})
            L.append(f"- {u}: {r.get('verdict', 'UNKNOWN')} | {r.get('coverageState', '')} | Google canonical: {r.get('googleCanonical', '-')} | "
                     f"declared canonical: {r.get('userCanonical', '-')} | last crawl {(r.get('lastCrawlTime') or '-')[:10]}")
        except urllib.error.HTTPError as e:
            L.append(f'- {u}: HTTP {e.code}')
            if e.code == 429:
                break
        time.sleep(0.12)
    text = '\n'.join(L) + '\n'
    print(text)
    if env.get('GITHUB_STEP_SUMMARY'):
        open(env['GITHUB_STEP_SUMMARY'], 'a').write(text)
    return 0


def inspect_now(env=os.environ):
    """Every URL of the LIVE sitemap through the URL Inspection API: the indexing section of the monthly report, on demand."""
    if not configured(env):
        print('Not set up: no Search Console access.'); return 1
    tok = access(env)
    prop = find_property(tok, env)
    with urllib.request.urlopen(urllib.request.Request(S['base_url'] + '/sitemap.xml', headers={'User-Agent': 'TheEconomicNode-search/1.0'}), timeout=60) as r:
        urls = re.findall(r'<loc>([^<]+)</loc>', r.read().decode('utf-8', 'replace'))
    text = indexing_section(sitemap_status(prop, tok), inspect(urls, prop, tok), len(urls), limit=len(urls))  # every page, on demand
    print(text)
    if env.get('GITHUB_STEP_SUMMARY'):
        open(env['GITHUB_STEP_SUMMARY'], 'a').write(text)
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--since')
    ap.add_argument('--until')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--inspect', action='store_true', help='inspect every URL in the live sitemap now and print the pages '
                    'Google has not indexed, by reason (read-only; for a Search Console indexing report between monthly runs)')
    ap.add_argument('--urls', help='inspect these addresses (separated by spaces) instead of the sitemap, and show the canonical Google chose')
    ap.add_argument('--dist', default=os.path.join(ROOT, 'dist'))
    a = ap.parse_args(argv)
    if a.check:
        ok, lines = check()
        print('\n'.join(lines))
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write('## Search Console check\n\n' + '\n'.join(f'- {x}' for x in lines) + '\n')
        return 0 if ok else 1
    if a.urls:
        return inspect_urls(a.urls.split())
    if a.inspect:
        return inspect_now()
    if not (a.since and a.until):
        ap.error('--since and --until are needed unless --check')
    print(run(a.since, a.until, a.dist))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

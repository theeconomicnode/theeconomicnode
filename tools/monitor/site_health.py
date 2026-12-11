#!/usr/bin/env python3
"""
site_health.py: weekly search and AI discoverability check of the live site. Read-only; standard library only.

  python3 tools/monitor/site_health.py --out REPORT.md [--base https://theeconomicnode.com]

Checks, from the sitemap outwards:
  - every sitemap page answers 200, and its canonical URL is itself
  - title, description, Open Graph image (which must load) and JSON-LD (which must parse) are present
  - every internal link on those pages resolves
  - robots.txt names the sitemap; feed.xml parses; llms.txt is present
  - each published study's DOI resolves at doi.org, and its machine-readable record (study.json) loads with the
    required fields
Writes a Markdown report and exits 1 if anything failed, so GitHub emails the repository owner (the escalation).
Not covered here: whether Google has indexed each page. The monthly report checks that through Search Console
(tools/monitor/search.py) once SETUP section 14 is done.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'TheEconomicNode-site-health/1.0 (+https://theeconomicnode.com)'
REQUIRED_STUDY_FIELDS = ('slug', 'title', 'version', 'date', 'question', 'short_answer', 'finding_type', 'limitations')


def fetch(url, method='GET'):
    """(status, final_url, body text). Network errors come back as status 0."""
    req = urllib.request.Request(url, method=method, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode('utf-8', 'replace') if method == 'GET' else ''
            return r.status, r.geturl(), body
    except urllib.error.HTTPError as e:
        return e.code, url, ''
    except Exception as e:
        return 0, url, f'{type(e).__name__}: {e}'


def run(base, get=fetch):
    base = base.rstrip('/')
    fails, notes, checked = [], [], set()

    def ok(url):
        if url in checked:
            return True
        checked.add(url)
        st, _, _ = get(url)
        if st != 200:
            fails.append(f'{url}: HTTP {st}')
            return False
        return True

    st, _, robots = get(base + '/robots.txt')
    if st != 200 or 'Sitemap:' not in robots:
        fails.append('robots.txt missing or does not name the sitemap')
    st, _, sm = get(base + '/sitemap.xml')
    pages = re.findall(r'<loc>([^<]+)</loc>', sm) if st == 200 else []
    if not pages:
        fails.append(f'sitemap.xml: HTTP {st} or empty')
    for url in pages:
        st, _, page = get(url)
        checked.add(url)
        if st != 200:
            fails.append(f'{url}: HTTP {st}')
            continue
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', page)
        if not canon or canon.group(1) != url:
            fails.append(f'{url}: canonical is {canon.group(1) if canon else "missing"}')
        for need, rx in (('title', r'<title>[^<]+</title>'), ('description', r'<meta name="description" content="[^"]+"')):
            if not re.search(rx, page):
                fails.append(f'{url}: no {need}')
        og = re.search(r'<meta property="og:image" content="([^"]+)"', page)
        if not og:
            fails.append(f'{url}: no og:image')
        else:
            ok(og.group(1))
        for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S) or [None]:
            try:
                json.loads(ld)
            except Exception:
                fails.append(f'{url}: JSON-LD missing or does not parse')
        for href in re.findall(r'href="(/[^"#]*)"', page):
            ok(urllib.parse.urljoin(base, href))
    st, _, feed = get(base + '/feed.xml')
    try:
        ET.fromstring(feed)
    except Exception:
        fails.append(f'feed.xml: HTTP {st} or not valid XML')
    st, _, llms = get(base + '/llms.txt')
    if st != 200 or not llms.startswith('#'):
        fails.append('llms.txt missing')

    reg = json.load(open(os.path.join(ROOT, 'studies.json')))
    pub = [s for s in reg['studies'] if s.get('published')]
    for s in pub:
        st, _, raw = get(f'{base}/research/{s["slug"]}/study.json')
        try:
            rec = json.loads(raw)
            missing = [k for k in REQUIRED_STUDY_FIELDS if not rec.get(k)]
            if missing:
                fails.append(f'{s["slug"]}/study.json lacks {", ".join(missing)}')
        except Exception:
            fails.append(f'{s["slug"]}/study.json: HTTP {st} or not JSON')
            rec = {}
        for doi in filter(None, {rec.get('doi'), rec.get('concept_doi'), s.get('doi')}):
            st, final, _ = get(f'https://doi.org/{doi}', 'HEAD')
            if st != 200:
                fails.append(f'DOI {doi}: HTTP {st}')
        if not (rec.get('doi') or s.get('doi')):
            notes.append(f'{s["slug"]}: no DOI recorded yet')
    if not pub:
        notes.append('No published studies yet: study records and DOIs not checked.')
    return pages, checked, fails, notes


def report(base, pages, checked, fails, notes, today):
    L = [f'# Site health, {today}', '', f'Base: {base}. Sitemap pages: {len(pages)}. URLs checked: {len(checked)}.', '',
         '**Result: ' + ('all checks passed' if not fails else f'{len(fails)} problem(s)') + '**', '']
    if fails:
        L += ['## Problems', ''] + [f'- {f}' for f in fails] + ['']
    if notes:
        L += ['## Notes', ''] + [f'- {n}' for n in notes] + ['']
    L += ['Not covered: whether Google has indexed each page (monthly report, Search Console section). Bing and others are '
          'pinged through IndexNow on every deploy.']
    return '\n'.join(L) + '\n'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='https://theeconomicnode.com')
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    pages, checked, fails, notes = run(a.base)
    text = report(a.base, pages, checked, fails, notes, dt.date.today().isoformat())
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, 'w').write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(text)
    print(text)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

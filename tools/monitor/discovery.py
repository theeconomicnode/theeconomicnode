#!/usr/bin/env python3
"""
discovery.py: monthly list of new external research on Bitcoin economics, for idea generation. Read-only.

  python3 tools/monitor/discovery.py --state STATE_DIR [--days 45]

Writes <state>/monitor/discovery/<YYYY-MM>.md: recent papers from arXiv (economics and quantitative finance categories)
and OpenAlex (works in economics) that mention Bitcoin. The studies workstream reads it when generating ideas and when
checking a challenge note's literature (operating rules, section 3). It is a reading list, not an agenda: an idea taken
from it still passes the challenge note, and no finding is ever shaped to join a trend.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = 'TheEconomicNode-discovery/1.0 (+https://theeconomicnode.com)'
ATOM = '{http://www.w3.org/2005/Atom}'
ECONOMICS = 'C162324750'      # OpenAlex concept: Economics


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=30) as r:
        return r.read().decode('utf-8', 'replace')


def arxiv(since, fetch=get):
    q = 'all:bitcoin AND (cat:econ.GN OR cat:econ.EM OR cat:econ.TH OR cat:q-fin.GN OR cat:q-fin.TR OR cat:q-fin.ST OR cat:q-fin.PR)'
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(
        {'search_query': q, 'sortBy': 'submittedDate', 'sortOrder': 'descending', 'max_results': 100})
    out = []
    for e in ET.fromstring(fetch(url)).iter(ATOM + 'entry'):
        date = e.findtext(ATOM + 'published', '')[:10]
        if date >= since:
            out.append((date, ' '.join(e.findtext(ATOM + 'title', '').split()), e.findtext(ATOM + 'id', ''), 'arXiv'))
    return out


def openalex(since, fetch=get):
    url = ('https://api.openalex.org/works?search=bitcoin&per-page=100&sort=publication_date:desc&filter='
           + urllib.parse.quote(f'from_publication_date:{since},concepts.id:{ECONOMICS}'))
    res = json.loads(fetch(url))
    return [(w.get('publication_date', ''), w.get('display_name') or '', w.get('doi') or w.get('id'),
             ((w.get('primary_location') or {}).get('source') or {}).get('display_name') or 'OpenAlex')
            for w in res.get('results', [])]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    ap.add_argument('--days', type=int, default=45)
    a = ap.parse_args(argv)
    since = (dt.date.today() - dt.timedelta(days=a.days)).isoformat()
    rows, errs = [], []
    for name, fn in (('arXiv', arxiv), ('OpenAlex', openalex)):
        try:
            rows += fn(since)
        except Exception as e:
            errs.append(f'{name}: {type(e).__name__}: {e}')
    seen, uniq = set(), []
    for r in sorted(rows, reverse=True):
        key = re.sub(r'\W+', '', r[1].lower())
        if key and key not in seen:
            seen.add(key)
            uniq.append(r)
    month = dt.date.today().strftime('%Y-%m')
    L = [f'# External research on Bitcoin economics, {month}', '', f'New since {since}: {len(uniq)} works. Reading list for '
         'idea generation and literature checks. Not an agenda: ideas still pass the challenge note.', '']
    L += [f'- {d} · {t} · {src} · {u}' for d, t, u, src in uniq] or ['None found.']
    if errs:
        L += ['', '## Could not check', ''] + [f'- {e}' for e in errs]
    text = '\n'.join(L) + '\n'
    out = os.path.join(a.state, 'monitor', 'discovery', f'{month}.md')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(text[:20000])
    print(text[:3000])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

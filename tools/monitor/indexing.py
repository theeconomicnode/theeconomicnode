#!/usr/bin/env python3
"""
indexing.py: weekly check that each published study is correctly described in the research infrastructure that makes
it findable and citable. Read-only; standard library only. Reports only what is missing or wrong.

  python3 tools/monitor/indexing.py --out REPORT.md

For each published study (studies.json) with its study.json:
  Google Scholar   the live page carries the Highwire tags Scholar reads: citation_title, citation_author,
                   citation_publication_date, and citation_doi once a DOI exists (build.py adds them)
  OpenAlex         the DOI is indexed, with our title (a new DOI can take weeks: missing is reported only after
                   OPENALEX_GRACE_DAYS)
  DOI metadata     DataCite for Zenodo DOIs (10.5281/...), Crossref otherwise: title, creator "The Economic Node",
                   publication year, and a link back to the study page
  Zenodo           the record has files, a licence, our version, and its related identifiers (study page, GitHub code)
                   resolve
  GitHub release   every github.com link the deposit names resolves
  Semantic Scholar the DOI is indexed (same grace period as OpenAlex)
  OpenAIRE         the DOI is in the OpenAIRE Graph (which feeds European research portals and library discovery), same
                   grace period
  BASE             the DOI appears in a BASE search (BASE feeds many university library search systems). BASE has no
                   open API, so this reads its public search page; a miss is a note, never a problem
  DOI present      a study published more than DOI_GRACE_DAYS ago without a DOI is a problem: the
                   Zenodo deposit (tools/distribute/zenodo_deposit.py) has not run or its write-back is not merged
Things that can't be checked yet (no DOI) are notes, not problems. Problems fail the run, so GitHub emails the
repository owner; the report is also kept at monitor/indexing/<date>.md on the distribution-log branch.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = json.load(open(os.path.join(ROOT, 'site.json')))
UA = 'TheEconomicNode-indexing/1.0 (+https://theeconomicnode.com)'
OPENALEX_GRACE_DAYS = 45
DOI_GRACE_DAYS = 7
SCHOLAR_TAGS = ('citation_title', 'citation_author', 'citation_publication_date')


def fetch(url, method='GET'):
    req = urllib.request.Request(url, method=method, headers={'User-Agent': UA, 'Accept': 'application/json, text/html'})
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            return r.status, r.read().decode('utf-8', 'replace') if method == 'GET' else ''
    except urllib.error.HTTPError as e:
        return e.code, ''
    except Exception as e:
        return 0, f'{type(e).__name__}: {e}'


def studies():
    reg = json.load(open(os.path.join(ROOT, 'studies.json')))
    out = []
    for s in reg['studies']:
        if not s.get('published'):
            continue
        p = os.path.join(ROOT, 'studies', s['slug'], 'study.json')
        sj = json.load(open(p)) if os.path.isfile(p) else {}
        out.append({**s, **{k: v for k, v in sj.items() if v not in (None, '')}})
    return out


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()


def check_study(s, today, get=fetch):
    P, N = [], []
    url = f'{S["base_url"]}/research/{s["slug"]}/'
    doi = s.get('doi')
    st, page = get(url)
    if st != 200:
        P.append(f'page {url}: HTTP {st}')
    else:
        for t in SCHOLAR_TAGS + (('citation_doi',) if doi else ()):
            if f'name="{t}"' not in page:
                P.append(f'Google Scholar: {url} lacks <meta name="{t}">')
    age = (today - dt.date.fromisoformat(s['date'])).days if s.get('date') else 0
    if not doi:
        if age > DOI_GRACE_DAYS and (s.get('kind') or 'study') == 'study':
            P.append(f'{s["slug"]}: no DOI {age} days after publication (more than {DOI_GRACE_DAYS}); check the Zenodo '
                     'deposit workflow and merge its DOI pull request (RUNBOOK.md, "Publish a study", step 8)')
        else:
            N.append(f'{s["slug"]}: no DOI yet; OpenAlex, Semantic Scholar, DOI metadata and Zenodo not checked')
        return P, N
    oa_ok = s2_ok = False
    st, body = get(f'https://api.openalex.org/works/doi:{doi}')
    if st == 404:
        (P if age > OPENALEX_GRACE_DAYS else N).append(f'OpenAlex: {doi} not indexed ({age} days after publication)')
    elif st == 200:
        oa_ok = True
        w = json.loads(body)
        if norm(s['title']) not in norm(w.get('display_name')):
            # OpenAlex folds every version of a Zenodo record into one work under the concept DOI and keeps the title
            # of the first version it saw ("... (v1.1)"); a retitle never reaches it and we cannot edit it. A note,
            # not a problem: DataCite and Zenodo (checked below) are what we control.
            N.append(f'OpenAlex: {doi} shows the earlier title "{w.get("display_name")}", not "{s["title"]}" '
                     '(OpenAlex keeps the first version\'s title; not ours to edit)')
    else:
        N.append(f'OpenAlex: HTTP {st} for {doi}; not checked this week')
    st, _ = get(f'https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}?fields=title')
    if st == 404:
        (P if age > OPENALEX_GRACE_DAYS else N).append(f'Semantic Scholar: {doi} not indexed ({age} days after publication)')
    elif st != 200:
        N.append(f'Semantic Scholar: HTTP {st} for {doi}; not checked this week')
    else:
        s2_ok = True
    st, body = get('https://api.openaire.eu/graph/v3/research-products?pid=' + urllib.parse.quote(doi, safe=''))
    if st == 200:
        try:
            j = json.loads(body)
            n = (j.get('header') or {}).get('numFound')
            n = len(j.get('results') or []) if n is None else int(n)
        except (ValueError, TypeError, AttributeError):
            n = None
        if n == 0:
            (P if age > OPENALEX_GRACE_DAYS else N).append(f'OpenAIRE: {doi} not in the graph ({age} days after publication)')
        elif n is None:
            N.append('OpenAIRE: unreadable answer; not checked this week')
    else:
        N.append(f'OpenAIRE: HTTP {st} for {doi}; not checked this week')
    st, body = get('https://www.base-search.net/Search/Results?lookfor=' + urllib.parse.quote(f'"{doi}"'))
    if st == 200 and age > OPENALEX_GRACE_DAYS and f'doi.org/{doi}'.lower() not in body.lower():
        N.append(f'BASE: {doi} not found in a public search ({age} days after publication); BASE harvests Zenodo, so check again next week')
    elif st != 200:
        N.append(f'BASE: HTTP {st}; not checked this week')
    zen = re.match(r'10\.5281/zenodo\.(\d+)$', doi)
    if zen:
        st, body = get(f'https://api.datacite.org/dois/{doi}')
        if st != 200:
            P.append(f'DataCite: {doi} HTTP {st}')
        else:
            a = json.loads(body)['data']['attributes']
            titles = ' '.join(t.get('title', '') for t in a.get('titles', []))
            if norm(s['title']) not in norm(titles):
                P.append(f'DataCite: title "{titles}" does not contain "{s["title"]}"')
            if not any('The Economic Node' in (c.get('name') or '') for c in a.get('creators', [])):
                P.append('DataCite: creator is not "The Economic Node"')
            if s.get('date') and str(a.get('publicationYear')) != s['date'][:4]:
                P.append(f'DataCite: publication year {a.get("publicationYear")} != {s["date"][:4]}')
            rel = [r.get('relatedIdentifier', '') for r in a.get('relatedIdentifiers', [])]
            if not any(r.rstrip('/') == url.rstrip('/') for r in rel):
                P.append('DataCite: no related identifier for the study page (isVariantFormOf); regenerate zenodo.json')
        st, body = get(f'https://zenodo.org/api/records/{zen.group(1)}')
        if st != 200:
            P.append(f'Zenodo record {zen.group(1)}: HTTP {st}')
        else:
            r = json.loads(body)
            md = r.get('metadata', {})
            if not r.get('files'):
                P.append(f'Zenodo record {zen.group(1)}: no files')
            if not md.get('license'):
                P.append(f'Zenodo record {zen.group(1)}: no licence')
            if s.get('version') and str(md.get('version', '')).lstrip('v') != str(s['version']).lstrip('v'):
                P.append(f'Zenodo record {zen.group(1)}: version {md.get("version")} != {s["version"]}')
            for ri in md.get('related_identifiers', []):
                ident = ri.get('identifier', '')
                if ident.startswith('https://github.com/') or ident.startswith(S['base_url']):
                    st2, _ = get(ident, 'HEAD')
                    if st2 not in (200, 301, 302):
                        P.append(f'Zenodo related link {ident} ({ri.get("relation")}): HTTP {st2}')
    else:
        st, body = get(f'https://api.crossref.org/works/{doi}')
        if st != 200:
            P.append(f'Crossref: {doi} HTTP {st}')
        else:
            m = json.loads(body).get('message', {})
            if norm(s['title']) not in norm(' '.join(m.get('title', []))):
                P.append(f'Crossref: title {m.get("title")} does not match')
            if m.get('URL') and url not in json.dumps(m):
                N.append(f'Crossref: {doi} metadata does not link the study page')
    # Research tools such as Elicit, Consensus and Scite draw on OpenAlex and Semantic Scholar, so those two checks are
    # the proxy for whether they can see this study. A statement of what is indexed, never a claim about any tool.
    N.append(f'{s["slug"]}: visible to research tools built on OpenAlex: {"yes" if oa_ok else "not yet"}; '
             f'on Semantic Scholar: {"yes" if s2_ok else "not yet"}')
    return P, N


def main(argv, get=fetch, today=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    today = today or dt.date.today()
    P, N = [], []
    pub = studies()
    for s in pub:
        p, n = check_study(s, today, get)
        P += [f'{s["slug"]}: {x}' for x in p]
        N += n
    if not pub:
        N.append('No published studies yet: nothing to check.')
    L = [f'# Indexing check, {today}', '', '**' + ('Nothing missing or wrong' if not P else f'{len(P)} problem(s)') + '**', '']
    L += [f'- {x}' for x in P] + ([''] if P else []) + ['Notes:', ''] + [f'- {x}' for x in N]
    text = '\n'.join(L) + '\n'
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, 'w').write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(text)
    print(text)
    return 1 if P else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

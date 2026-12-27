#!/usr/bin/env python3
"""
impact.py: monthly citation, reuse and attribution report. Standard library only.

  python3 tools/monitor/impact.py --state STATE_DIR [--since 2027-01-01]

Looks for what actually happened to the published work, and writes <state>/monitor/impact/<YYYY-MM>.md:
  - citations of each study DOI (OpenAlex), and Zenodo views and downloads
  - scholarly works that mention theeconomicnode.com without citing a study DOI (recorded as attribution issues)
  - GitHub code that references our site (credited reuse) or contains one of our published dataset files without
    referencing us (uncredited reuse)
  - challenges opened on our repository
  - every occurrence classified (CLASSES): direct citation, uncited mention, independent corroboration, contradiction
    or competing explanation, possible misrepresentation, reuse of a chart, dataset or method. Citation, mention and
    reuse classes are mechanical; corroboration, contradiction and misrepresentation are provisional keyword matches on
    the citing work's abstract, marked as such, to be read before anything is concluded. No outreach follows from any.
  - Search Console: pages that should link better (search.py), when GSC_SERVICE_ACCOUNT_JSON is set
  - citation trend: each study's citation count in OpenAlex and Semantic Scholar, month by month (kept in
    <state>/monitor/citations.json), so growth or a stall is visible at a glance
  - Bing (bing.py), when BING_WEBMASTER_API_KEY is set: who links to us, and searches with many views but few clicks
  - readers by channel, under the five six-month priorities, and the footprint reported at 8 studies (readers.py):
    GoatCounter visitors by channel (GOATCOUNTER_API_TOKEN; without it, the public counter's totals) and Buttondown
    subscribers (BUTTONDOWN_API_KEY)
  - web and social mentions (mentions_month): the month's sum of the weekly mention check (mentions.py), counts only;
    where each mention is stays in the private research repository
  - moat indicators (moat): timestamped protocols, versioned evidence, years of consistent series, cross-study
    relations, retests, citations and reuse, documented corrections. Indicators, not targets.
Uncredited reuse on GitHub gets one standard, polite attribution request per repository, opened as an issue from the
institution's bot account, only when ATTRIBUTION_REQUESTS_ENABLED=true and BOT_GITHUB_TOKEN is set (at most 3 a run).
Everything else is recorded, not chased. Exceptional cases are escalated by opening an issue on our own repository
labelled "escalation": a repository with 100 or more stars that still has no credit 60 days after our request.
State (requests sent, escalations) is kept in <state>/monitor/attribution.json on the distribution-log branch.
"""
import argparse, datetime as dt, glob, json, os, re, sys, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'TheEconomicNode-impact/1.0 (+https://theeconomicnode.com)'
OWN = 'theeconomicnode'
MAX_REQUESTS = 3
ESCALATE_STARS, ESCALATE_DAYS = 100, 60
REQUEST_TITLE = 'Attribution for data from The Economic Node'
REQUEST_BODY = """Hello, and thank you for using our data.

This repository appears to include `{file}`, a dataset published by The Economic Node with the study "{title}" ({url}).

Our datasets are released under CC0 1.0, so no attribution is legally required. If it fits your project, a link to the study or its DOI ({doi}) helps others find the methods, limitations and later corrections behind the numbers.

If we have matched this file by mistake, please close this issue. We won't follow up.

The Economic Node (automated message from our attribution tool)"""


def http(url, token=None, method='GET', body=None):
    h = {'User-Agent': UA, 'Accept': 'application/json'}
    if token:
        h['Authorization'] = f'Bearer {token}'
    data = json.dumps(body).encode() if body is not None else None
    if data:
        h['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def published():
    reg = json.load(open(os.path.join(ROOT, 'studies.json')))
    out = []
    for s in reg['studies']:
        if not s.get('published'):
            continue
        p = os.path.join(ROOT, 'studies', s['slug'], 'study.json')
        rec = json.load(open(p)) if os.path.isfile(p) else {}
        data = [os.path.basename(f) for f in glob.glob(os.path.join(ROOT, 'studies', s['slug'], 'data', '*.csv'))]
        out.append({'slug': s['slug'], 'title': s['title'], 'doi': rec.get('doi') or s.get('doi'),
                    'finding_type': rec.get('finding_type') or s.get('finding_type'),
                    'url': f'https://theeconomicnode.com/research/{s["slug"]}/', 'data': data})
    return out


CLASSES = ['direct citation', 'uncited mention', 'independent corroboration', 'contradiction or competing explanation',
           'possible misrepresentation', 'reuse of a chart, dataset or method']
CONTRA = re.compile(r'\b(contrary to|contradict\w*|in contrast to|challeng\w*|disput\w*|fails? to replicate|does not hold|'
                    r'competing explanation|alternative explanation|refut\w*|inconsistent with)\b', re.I)
CORROB = re.compile(r'\b(consistent with|confirm\w*|corroborat\w*|in line with|replicat\w*|similar(?:ly)? to|supports?)\b', re.I)
STRONG = re.compile(r'\b(prove[sd]?|proven|demonstrates?|establish(?:es|ed)|conclusively|definitive(?:ly)?)\b', re.I)


def abstract(work):
    """OpenAlex keeps abstracts as an inverted index; rebuild the text."""
    inv = work.get('abstract_inverted_index') or {}
    pos = sorted((i, w) for w, idx in inv.items() for i in idx)
    return ' '.join(w for _, w in pos)


def classify(base, text, study=None):
    """(class, provisional?) for one citing or mentioning work. base is 'direct citation' or 'uncited mention'; the
    abstract can move it to corroboration, contradiction or possible misrepresentation (provisional: keyword match)."""
    if text:
        if study and study.get('finding_type') in ('null', 'inconclusive') and STRONG.search(text):
            return 'possible misrepresentation', True
        if CONTRA.search(text):
            return 'contradiction or competing explanation', True
        if CORROB.search(text):
            return 'independent corroboration', True
    return base, False


def run(studies, since, state, get=http, env=os.environ):
    R = {'citations': [], 'stats': [], 'mentions': [], 'credited': [], 'uncredited': [], 'challenges': [],
         'requests': [], 'escalations': [], 'errors': [], 'classified': []}
    gh = env.get('BOT_GITHUB_TOKEN') or env.get('GITHUB_TOKEN')
    dois = {s['doi'].lower() for s in studies if s.get('doi')}

    for s in studies:
        if not s.get('doi'):
            continue
        try:
            w = get(f'https://api.openalex.org/works/doi:{s["doi"]}')
            cites = get(f'https://api.openalex.org/works?filter=cites:{w["id"].rsplit("/", 1)[-1]}&per-page=50')
            for c in cites.get('results', []):
                R['citations'].append((s['slug'], c.get('display_name'), c.get('publication_year'), c.get('doi') or c.get('id')))
                cls, prov = classify('direct citation', abstract(c), s)
                R['classified'].append((cls, prov, s['slug'], c.get('display_name'), c.get('doi') or c.get('id')))
        except Exception as e:
            R['errors'].append(f'OpenAlex citations for {s["slug"]}: {type(e).__name__}: {e}')
        m = re.match(r'10\.5281/zenodo\.(\d+)$', s['doi'])
        if m:
            try:
                st = get(f'https://zenodo.org/api/records/{m.group(1)}').get('stats', {})
                R['stats'].append((s['slug'], st.get('unique_views', st.get('views')), st.get('unique_downloads', st.get('downloads'))))
            except Exception as e:
                R['errors'].append(f'Zenodo stats for {s["slug"]}: {type(e).__name__}: {e}')
    try:
        q = urllib.parse.quote('"theeconomicnode.com"')
        res = get(f'https://api.openalex.org/works?search={q}&filter=from_publication_date:{since}&per-page=50')
        for w in res.get('results', []):
            refs = {(r or '').lower() for r in w.get('referenced_works', [])}
            cited = (w.get('doi') or '').lower() in dois or any(d in ' '.join(refs) for d in dois)
            if not cited:
                R['mentions'].append((w.get('display_name'), w.get('publication_year'), w.get('doi') or w.get('id')))
                cls, prov = classify('uncited mention', abstract(w))
                R['classified'].append((cls, prov, '', w.get('display_name'), w.get('doi') or w.get('id')))
    except Exception as e:
        R['errors'].append(f'OpenAlex mentions: {type(e).__name__}: {e}')

    referencing = set()
    if gh:
        try:
            res = get(f'https://api.github.com/search/code?q={urllib.parse.quote("theeconomicnode.com -org:" + OWN)}&per_page=50', gh)
            for it in res.get('items', []):
                referencing.add(it['repository']['full_name'])
            R['credited'] = sorted(referencing)
        except Exception as e:
            R['errors'].append(f'GitHub code search (references): {type(e).__name__}: {e}')
        for s in studies:
            for f in s['data']:
                try:
                    res = get(f'https://api.github.com/search/code?q={urllib.parse.quote(f"filename:{f} -org:{OWN}")}&per_page=50', gh)
                    for it in res.get('items', []):
                        repo = it['repository']
                        if repo['full_name'] not in referencing:
                            R['uncredited'].append({'repo': repo['full_name'], 'file': f, 'slug': s['slug'],
                                                    'title': s['title'], 'url': s['url'], 'doi': s.get('doi') or 'none yet'})
                except Exception as e:
                    R['errors'].append(f'GitHub code search ({f}): {type(e).__name__}: {e}')
        try:
            repo = env.get('GITHUB_REPOSITORY', f'{OWN}/{OWN}')
            for i in get(f'https://api.github.com/repos/{repo}/issues?labels=challenge&state=all&since={since}T00:00:00Z&per_page=100', gh):
                R['challenges'].append((i['number'], i['title'], i['state'], i['html_url']))
        except Exception as e:
            R['errors'].append(f'challenges: {type(e).__name__}: {e}')
    else:
        R['errors'].append('No GitHub token: code search and challenges not checked')

    # Attribution requests (switched off unless ATTRIBUTION_REQUESTS_ENABLED=true) and escalations.
    path = os.path.join(state, 'monitor', 'attribution.json')
    st = {'requests': {}, 'escalated': []}
    if os.path.isfile(path):
        with open(path) as f:
            st = json.load(f)
    bot = env.get('BOT_GITHUB_TOKEN')
    on = env.get('ATTRIBUTION_REQUESTS_ENABLED', '').strip().lower() == 'true' and bot
    today = dt.date.today()
    sent = 0
    for u in R['uncredited']:
        prev = st['requests'].get(u['repo'])
        if not prev and on and sent < MAX_REQUESTS:
            try:
                issue = get(f'https://api.github.com/repos/{u["repo"]}/issues', bot, 'POST',
                            {'title': REQUEST_TITLE, 'body': REQUEST_BODY.format(**u)})
                st['requests'][u['repo']] = {'date': today.isoformat(), 'issue': issue.get('html_url'), 'file': u['file']}
                R['requests'].append((u['repo'], issue.get('html_url')))
                sent += 1
            except Exception as e:
                R['errors'].append(f'attribution request to {u["repo"]}: {type(e).__name__}: {e}')
        elif prev and u['repo'] not in st['escalated'] and \
                (today - dt.date.fromisoformat(prev['date'])).days >= ESCALATE_DAYS:
            try:
                stars = get(f'https://api.github.com/repos/{u["repo"]}', gh).get('stargazers_count', 0)
            except Exception:
                stars = 0
            if stars >= ESCALATE_STARS:
                R['escalations'].append((u['repo'], stars, prev.get('issue')))
                if env.get('GITHUB_TOKEN'):
                    try:
                        get(f'https://api.github.com/repos/{env.get("GITHUB_REPOSITORY", OWN + "/" + OWN)}/issues', env['GITHUB_TOKEN'],
                            'POST', {'title': f'Escalation: uncredited reuse in {u["repo"]}', 'labels': ['escalation'],
                                     'body': f'{u["repo"]} ({stars} stars) includes `{u["file"]}` from "{u["title"]}" without '
                                             f'credit {ESCALATE_DAYS}+ days after our request ({prev.get("issue")}). Opened by '
                                             'tools/monitor/impact.py. Nothing further is sent automatically.'})
                        st['escalated'].append(u['repo'])
                    except Exception as e:
                        R['errors'].append(f'escalation issue: {type(e).__name__}: {e}')
    for repo_ in R['credited']:
        R['classified'].append(('reuse of a chart, dataset or method', False, '', f'{repo_} (credited)', f'https://github.com/{repo_}'))
    for u in R['uncredited']:
        R['classified'].append(('reuse of a chart, dataset or method', False, u['slug'], f'{u["repo"]}: {u["file"]} (no credit)',
                                f'https://github.com/{u["repo"]}'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        json.dump(st, f, indent=2)
    return R


def mentions_month(state, since, until):
    """Counts from the weekly mention check (mentions.py) for runs dated in [since, until]. Report lines."""
    rows = []
    for p in sorted(glob.glob(os.path.join(state, 'monitor', 'mentions', '*.json'))):
        day = os.path.basename(p)[:-5]
        if since <= day <= until:
            with open(p, encoding='utf-8') as f:
                rows.append(json.load(f))
    L = ['## Web and social mentions (weekly check, counts only)', '']
    if not rows:
        return L + ['No weekly mention check ran in this window.', '']
    per = {}
    for r in rows:
        for src, c in r.get('sources', {}).items():
            agg = per.setdefault(src, {'new': 0, 'unlinked': 0, 'linked': 0, 'unknown': 0, 'failed runs': 0})
            if 'error' in c or 'skipped' in c:
                agg['failed runs'] += 1
            for k in ('new', 'unlinked', 'linked', 'unknown'):
                agg[k] += c.get(k, 0)
    L.append(f'{len(rows)} weekly run(s); {sum(r.get("new", 0) for r in rows)} new mention(s), '
             f'{sum(r.get("unlinked", 0) for r in rows)} without a link to us, {sum(r.get("notable", 0) for r in rows)} notable. '
             'Recorded, not chased: no one is asked for a link. Where each one is stays in the private research repository.')
    L.append('')
    L += [f'- {src}: ' + ', '.join(f'{k} {v}' for k, v in agg.items()) for src, agg in sorted(per.items())]
    return L + ['']


def citation_trend(studies, state, month, get=http):
    """Each study's citation count this month in OpenAlex and Semantic Scholar, with the change since the last month
    recorded. Returns the report section as lines. Studies without a DOI are listed as such."""
    path = os.path.join(state, 'monitor', 'citations.json')
    hist = json.load(open(path)) if os.path.isfile(path) else {}
    now, errors = {}, []
    for s in studies:
        if not s.get('doi'):
            continue
        row = {}
        try:
            row['openalex'] = get(f'https://api.openalex.org/works/doi:{s["doi"]}').get('cited_by_count')
        except Exception as e:
            errors.append(f'OpenAlex count for {s["slug"]}: {type(e).__name__}')
        try:
            row['semantic_scholar'] = get(f'https://api.semanticscholar.org/graph/v1/paper/DOI:{s["doi"]}?fields=citationCount').get('citationCount')
        except Exception as e:
            errors.append(f'Semantic Scholar count for {s["slug"]}: {type(e).__name__}')
        now[s['slug']] = row
    prev_month = max((m for m in hist if m < month), default=None)
    prev = hist.get(prev_month, {})
    if now:
        hist[month] = now
        os.makedirs(os.path.dirname(path), exist_ok=True)
        json.dump(hist, open(path, 'w'), indent=1, sort_keys=True)

    def cell(slug, k):
        v, p = now[slug].get(k), prev.get(slug, {}).get(k)
        if v is None:
            return 'n/a'
        return f'{v}' + (f' ({v - p:+d})' if isinstance(p, int) else '')
    L = ['## Citation trend', '', f'Citations per study now, with the change since {prev_month or "the first report"}.', '']
    if now:
        L += ['| Study | OpenAlex | Semantic Scholar |', '|---|---|---|']
        L += [f'| {slug} | {cell(slug, "openalex")} | {cell(slug, "semantic_scholar")} |' for slug in sorted(now)]
    no_doi = [s['slug'] for s in studies if not s.get('doi')]
    if no_doi:
        L += ['', 'No DOI yet, so not citable in the indexes: ' + ', '.join(no_doi) + '.']
    if not now and not no_doi:
        L += ['No published studies yet.']
    L += [''] + [f'- Could not check: {e}' for e in errors]
    return L + ['']


RETEST = re.compile(r'retest|replicat|reproduc|qualif|contradict|challeng|extends|tests_same', re.I)


def moat(root, reg, R):
    """The "moat" section (founder decision, December 10, 2026): indicators of an accumulating, verifiable record, read
    from what the repository and this report already hold. Indicators, not targets: nothing here sets a goal or changes
    what we research. The moat itself (founder, December 12, 2026) is the accumulated programme, not the single
    article: accumulation (a cross-era historical record with consistent methods and transparent limitations),
    accessibility, breadth, continuity and connection; distribution/PLAYBOOK.md section 13."""
    import csv
    pub = [s for s in reg.get('studies', []) if s.get('published')]
    protos = versioned = relations = retests = changelog_fixes = 0
    spans = []
    for s in pub:
        d = os.path.join(root, 'studies', s['slug'])
        sj = json.load(open(os.path.join(d, 'study.json'))) if os.path.isfile(os.path.join(d, 'study.json')) else {}
        proto = (sj.get('protocol') or {}).get('file')
        if proto and os.path.isfile(os.path.join(d, proto + '.ots')):
            protos += 1
        if sj.get('version') and (sj.get('provenance') or {}).get('data_sha256'):
            versioned += 1
        rel = sj.get('related') or []
        relations += len(rel) + (1 if sj.get('supersedes') else 0)
        retests += sum(1 for r in rel if isinstance(r, dict) and RETEST.search(str(r.get('relation', ''))))
        changelog_fixes += sum(1 for c in sj.get('changelog') or [] if c.get('type') == 'correction')
        days = []
        for f in sorted(glob.glob(os.path.join(d, 'data', '*.csv'))):
            with open(f, newline='', encoding='utf-8') as fh:
                import itertools
                rows = csv.reader(itertools.dropwhile(lambda line: line.startswith('#'), fh))   # '#' note lines above the header
                head = next(rows, [])
                if not head or head[0].lower() not in ('day', 'date', 'month', 'year'):
                    continue
                vals = [r[0] for r in rows if r]
                days += [v for v in (vals[:1] + vals[-1:]) if re.match(r'\d{4}', v)]
        if days:
            spans.append((int(max(days)[:4]) - int(min(days)[:4]), s['title']))
    spans.sort(reverse=True)
    reuse = sum(1 for r in R.get('classified', []) if r[0] == 'reuse of a chart, dataset or method')
    cites = len(R.get('citations', []))  # one row per citing work
    # The founder's three guiding questions (December 11, 2026), each with a simple proxy from study.json data
    sjs = {}
    for s in pub:
        f = os.path.join(root, 'studies', s['slug'], 'study.json')
        sjs[s['slug']] = json.load(open(f)) if os.path.isfile(f) else {}
    ref = lambda r, s: str(r) in (str(s.get('id')), s.get('slug'))
    posed = taken = conn = conn_taken = multi = 0
    for s in pub:
        sj = sjs[s['slug']]
        qs = [q.get('id') for q in sj.get('open_questions') or []]
        cs = [c.get('id') for c in sj.get('connections') or []]
        posed += len(qs) + len(cs); conn += len(cs)
        later = [a for x in pub if x['slug'] != s['slug'] for a in sjs[x['slug']].get('addresses') or [] if isinstance(a, dict) and ref(a.get('study'), s)]
        done = {a.get('question') for a in later}
        taken += sum(1 for q in qs + cs if q in done); conn_taken += sum(1 for c in cs if c in done)
        if len({str(r.get('study')) for r in sj.get('related') or [] if isinstance(r, dict) and r.get('relation') in ('synthesises', 'tests', 'qualifies', 'replicates', 'contradicts')}) >= 2:
            multi += 1
    findings = sum(len(sjs[s['slug']].get('findings') or []) for s in pub)
    themes = {(sjs[s['slug']].get('themes') or {}).get('question') for s in pub} - {None}
    G = ['## Guiding questions', '',
         'The three questions the founder judges progress by (December 11, 2026), each with a simple proxy. Indicators, not targets.', '',
         '1. Are new studies generating genuinely worthwhile research questions?',
         f'   - Next questions and connections posed by published studies: {posed}; taken up by a later published study: {taken}',
         '2. Are connections between studies producing findings that neither study could establish alone?',
         f'   - Untested connections posed: {conn}; tested by a later study: {conn_taken}; studies that test, qualify, replicate, contradict or synthesise two or more earlier studies: {multi}',
         '3. Is the accumulated research making The Economic Node better at answering important economic questions?',
         f'   - Public findings with ids and status: {findings}; reader questions (research themes) with at least one published study: {len(themes)}', '']
    L = G + loops(root, pub, sjs, R) + ['## Moat indicators', '',
         'Signs that the record compounds: preserved, verifiable and connected work. Indicators, not targets: nothing here '
         'sets a goal or changes what we research or conclude.', '',
         f'- Published studies: {len(pub)}',
         f'- With a timestamped protocol (OpenTimestamps proof): {protos} of {len(pub)}',
         f'- With versioned evidence (version plus data hash): {versioned} of {len(pub)}',
         f'- Longest consistent data series: ' + (f'{spans[0][0]} years ({spans[0][1]})' if spans else 'none yet'),
         f'- Series covering 5 years or more: {sum(1 for y, _ in spans if y >= 5)}',
         f'- Declared cross-study relations: {relations}',
         f'- Retests, replications or qualifications between studies: {retests}',
         f'- Citations of study DOIs this window: {cites}',
         f'- Credited reuse found (GitHub references plus classified reuse): {len(R.get("credited", [])) + reuse}',
         f'- Corrections documented: {len(reg.get("corrections") or []) + changelog_fixes}', '']
    return L


def outside_use(root, R):
    """The external reuse and replication register (founder decision, December 11, 2026): verified outside work from
    external.json, and this month's candidates from the searches above that are not in it yet. Candidates are leads to
    read, not uses: an agent reads each one before adding it to external.json, files what it suggests into the idea
    intake, and sends challenges and contradictory findings to the literature watch. Downloads and views stay aggregate."""
    f = os.path.join(root, 'external.json')
    ext = json.load(open(f)) if os.path.isfile(f) else {'entries': []}
    known = {str((x.get('work') or {}).get('url', '')).lower().rstrip('/') for x in ext.get('entries') or []}
    norm = lambda u: str(u or '').lower().replace('https://doi.org/', '').rstrip('/')
    known |= {norm(u) for u in known}
    cands = [(c[0], c[1], c[3]) for c in R.get('citations', [])] + [('', r[3], r[4]) for r in R.get('classified', []) if r[0] != 'direct citation']
    cands += [('', r, f'https://github.com/{r}') for r in R.get('credited', [])]
    seen, new = set(), []
    for slug, title, url in cands:
        if norm(url) in known or norm(url) in seen: continue
        seen.add(norm(url)); new.append(f'- {title} {url}' + (f' ({slug})' if slug else ''))
    by = {}
    for x in ext.get('entries') or []:
        by.setdefault(x.get('evidence'), 0); by[x.get('evidence')] += 1
    dl = sum(int(r[2] or 0) for r in R.get('stats', []) if str(r[2] or '').isdigit())
    L = ['## Outside use of our research', '',
         'From the external reuse and replication register (external.json): outside work we have read that uses, reproduces, extends or '
         'challenges a study. Downloads are not use, so they are counted separately.', '',
         f'- Register entries: {len(ext.get("entries") or [])} (independent analyses {by.get("independent_analysis", 0)}, reuse as published {by.get("reuse", 0)}, references only {by.get("reference", 0)})',
         f'- Replications, extensions, challenges or contradictions: {sum(1 for x in ext.get("entries") or [] if x.get("kind") in ("replication", "failed_replication", "extension", "challenge", "contradiction"))}',
         f'- Dataset downloads on Zenodo (traffic, not use): {dl}', '',
         '### Candidates to read before adding to the register', ''] + (new or ['None this month.']) + ['']
    return L


def loops(root, pub, sjs, R):
    """The three compounding loops (founder, December 11, 2026), each with a cheap proxy. Indicators, not targets."""
    meas = {}
    for s in pub:
        for m in sjs[s['slug']].get('measures') or []:
            meas.setdefault(m, set()).add(s['slug'])
    deps = sum(1 for s in pub for d in sjs[s['slug']].get('depends_on') or [] if isinstance(d, dict))
    f = os.path.join(root, 'external.json')
    ext = (json.load(open(f)) if os.path.isfile(f) else {}).get('entries') or []
    origins = {}
    for s in pub:
        for q in (sjs[s['slug']].get('open_questions') or []) + (sjs[s['slug']].get('connections') or []):
            t = (q.get('origin') or {}).get('type') or 'not recorded'
            origins[t] = origins.get(t, 0) + 1
    return ['## Three loops', '',
            '1. Internal (research to findings to connections to new questions): see the guiding questions above.',
            '   - Where questions came from: ' + (', '.join(f'{k} {v}' for k, v in sorted(origins.items())) or 'none yet'),
            '2. External (publication to outside use to new evidence):',
            f'   - Independent analyses, replications, extensions or challenges in the register: {sum(1 for x in ext if x.get("evidence") == "independent_analysis" or x.get("kind") in ("replication", "failed_replication", "extension", "challenge", "contradiction"))}',
            f'   - Questions from outside use or readers that entered the idea intake: see the research repository\'s idea intake (origin reader_question or external_replication)',
            '3. Infrastructure (more studies, better measures and data, cheaper stronger studies):',
            f'   - Shared measures used by two or more published studies: {sum(1 for v in meas.values() if len(v) >= 2)} of {len(meas)}',
            f'   - Declared dependencies on another study\'s dataset, measure or finding: {deps}', '']


def report(R, studies, since, month, requests_on):
    L = [f'# Impact report, {month}', '', f'Published studies: {len(studies)}. Window: {since} to today. '
         'Counts what happened; nothing here changes what we research or conclude (PLAYBOOK.md section 13).', '']
    if not studies:
        L += ['No published studies yet, so there is nothing to cite or reuse.', '']
    sec = [('Citations of study DOIs (OpenAlex)', R['citations'], lambda r: f'{r[0]}: {r[1]} ({r[2]}) {r[3]}'),
           ('Zenodo views and downloads', R['stats'], lambda r: f'{r[0]}: {r[1]} views, {r[2]} downloads'),
           ('Mentions of theeconomicnode.com without a DOI citation (recorded, not chased)', R['mentions'],
            lambda r: f'{r[0]} ({r[1]}) {r[2]}'),
           ('GitHub repositories referencing us', R['credited'], lambda r: r),
           ('Uncredited reuse of our dataset files on GitHub', R['uncredited'], lambda r: f'{r["repo"]}: {r["file"]} ({r["slug"]})'),
           ('Attribution requests sent this run', R['requests'], lambda r: f'{r[0]}: {r[1]}'),
           ('Escalations', R['escalations'], lambda r: f'{r[0]} ({r[1]} stars), request {r[2]}'),
           ('Challenges opened', R['challenges'], lambda r: f'#{r[0]} {r[1]} ({r[2]}) {r[3]}'),
           ('Could not check', R['errors'], lambda r: r)]
    L += ['## Every occurrence, classified', '', 'Classes marked "provisional" come from keywords in the citing work\'s abstract: '
          'read the work before concluding anything. Nothing here triggers outreach.', '']
    for cls in CLASSES:
        rows = [r for r in R['classified'] if r[0] == cls]
        L += [f'**{cls.capitalize()}** ({len(rows)})', '']
        L += [f'- {r[3]}{" [" + r[2] + "]" if r[2] else ""} {r[4]}{" (provisional)" if r[1] else ""}' for r in rows] or ['- None.']
        L += ['']
    for head, rows, fmt in sec:
        L += [f'## {head}', ''] + ([f'- {fmt(r)}' for r in rows] or ['None.']) + ['']
    L.append(f'Attribution requests are {"on" if requests_on else "off"} (ATTRIBUTION_REQUESTS_ENABLED).')
    return '\n'.join(L) + '\n'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    ap.add_argument('--dist', default=os.path.join(ROOT, 'dist'), help='the built site, for search.py internal links')
    ap.add_argument('--since', default=(dt.date.today().replace(day=1) - dt.timedelta(days=1)).replace(day=1).isoformat())
    a = ap.parse_args(argv)
    studies = published()
    R = run(studies, a.since, a.state)
    month = dt.date.fromisoformat(a.since).strftime('%Y-%m')
    text = report(R, studies, a.since, month, os.environ.get('ATTRIBUTION_REQUESTS_ENABLED', '').lower() == 'true')
    import readers
    until = (dt.date.fromisoformat(a.since).replace(day=28) + dt.timedelta(days=4)).replace(day=1) - dt.timedelta(days=1)
    rtext = readers.run(a.since, min(until, dt.date.today()).isoformat(), R,
                        json_out=os.path.join(a.state, 'monitor', 'audience', f'{month}.json'))
    text += '\n' + rtext
    text += '\n' + '\n'.join(mentions_month(a.state, a.since, min(until, dt.date.today()).isoformat()))
    text += '\n' + '\n'.join(moat(ROOT, json.load(open(os.path.join(ROOT, 'studies.json'))), R))
    text += '\n' + '\n'.join(outside_use(ROOT, R))
    text += '\n' + '\n'.join(citation_trend(studies, a.state, month))
    import search
    text += '\n' + search.run(a.since, min(until, dt.date.today() - dt.timedelta(days=3)).isoformat(), a.dist, state=a.state)
    import bing
    text += '\n' + bing.run(a.state, a.dist)
    out = os.path.join(a.state, 'monitor', 'impact', f'{month}.md')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(text)
    print(text)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

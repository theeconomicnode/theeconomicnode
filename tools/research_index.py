#!/usr/bin/env python3
"""
research_index.py: the Bitcoin economics research index (founder decision, December 16, 2026).

A public list of outside papers and reports on Bitcoin's economics, built by build.py at /research-index/ with a JSON
copy at /research-index.json. Rules (also in research-index.json `_note`):

- Strict credit: every entry has authors, title, year and a link to the original.
- Every entry is read in full and assessed (founder, Dec 16, 2026: "make sure to read all in full if you add them to
  index so none say Listed, not assessed"): a note (what it found, method, data, how solid the evidence is) plus a
  reading record, either a published study's prior_work entry whose `how` says it was read in full, or the entry's own
  `read` {how, date}. An entry without both fails the build. A work whose full text we could not read is NOT listed
  at all (founder, Dec 31, 2026: "no reason to list something we did not read; we cannot claim to know its
  relevance"); a study that cites one records it in an `exclude` row so the build passes, and the private research
  repository keeps the note of what was tried.
- No truth scores or verdicts on claims: notes describe the evidence and its limits (check_text refuses verdict words).
- Kept current as a by-product: every published study's prior_work and literature_search.not_included must match an
  entry (by url, extra urls or alias) or an `exclude` row, or the build fails. Sources found in
  the private prior-research checks (research-index-checks.json, written by the research repository's export) are a
  reading queue: they are not shown until someone reads them in full and adds an entry with a note.

  python3 tools/research_index.py check     # what build.py --check runs
  python3 tools/research_index.py stats
"""
import html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
INDEX = os.path.join(ROOT, 'research-index.json')
CHECKS = os.path.join(ROOT, 'research-index-checks.json')
REQUIRED = ('id', 'authors', 'title', 'year', 'url')
NOTE_FIELDS = ('finding', 'method', 'data', 'evidence')
DATASET_FIELDS = ('id', 'name', 'publisher', 'url', 'measures', 'licence', 'limits')
# Verdict and scoring language the index never uses about other people's work.
VERDICT = re.compile(r'\b(debunk\w*|proves?|proven|disproves?|true claim|false claim|truth score|credibility score|'
                     r'rating of \d|score of \d|verdict|wrong|correct(ly)? (shows|finds)|reliable source|unreliable)\b', re.I)
# Organisations credited as authors (reports by companies and institutions are credited to the organisation).
ORGS = {'Glassnode', 'Unchained', 'Coin Metrics', 'BitMEX Research', 'Galaxy Research', 'mempool research',
        'Bank for International Settlements', 'International Monetary Fund, Finance & Development',
        'Board of Governors of the Federal Reserve System'}
# How a study responds to a work it read (study.json prior_work[].relation; founder, Dec 16, 2026): shown on the index
# beside the study's own comparison. Describes how our result relates to theirs; never a verdict on their claim.
RELATIONS = {'agrees': 'Our result is consistent with it', 'replicates': 'We repeat its measurement on new data',
             'extends': 'We extend it', 'qualifies': 'Our result qualifies it', 'contradicts': 'Our result differs from it',
             'method': 'We use its method', 'context': 'Background for our study'}
FULL = re.compile(r'^\s*(full text|main text)', re.I)


def norm_url(u):
    u = (u or '').strip().lower().rstrip('/')
    return re.sub(r'^https?://(www\.)?', '', u)


def load(root=ROOT):
    d = json.load(open(os.path.join(root, 'research-index.json'), encoding='utf-8'))
    checks = os.path.join(root, 'research-index-checks.json')
    d['_checks'] = json.load(open(checks, encoding='utf-8')).get('sources', []) if os.path.isfile(checks) else []
    return d


def published(root=ROOT):
    """[(slug, title, study.json)] for every published study."""
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    out = []
    for s in reg['studies']:
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        if s.get('published') and os.path.isfile(p):
            out.append((s['slug'], s.get('title') or s['slug'], json.load(open(p, encoding='utf-8'))))
    return out


def _keys(entry):
    urls = {norm_url(entry.get('url'))} | {norm_url(u) for u in entry.get('urls') or []}
    return {u for u in urls if u}, {a.strip() for a in entry.get('aliases') or []}


def match(entries, citation, url=None):
    """The entry a study's citation refers to, by url first, then by alias; None if none."""
    nu = norm_url(url)
    for e in entries:
        urls, aliases = _keys(e)
        if nu and nu in urls: return e
    for e in entries:
        if citation and citation.strip() in _keys(e)[1]: return e
    return None


def not_included(root=ROOT):
    """Works we could not read in full (credit and reason only, no assessment)."""
    return []  # retired Dec 31, 2026: works not read are never listed


def queue(root=ROOT):
    """Rows from the private prior-research checks not yet in the index: works waiting to be read in full."""
    d = load(root); known = [dict(e) for e in d['sources']]
    return [c for c in d['_checks'] if not match(known, None, c.get('url'))]


def merged(root=ROOT):
    """(entries, datasets, topics, problems): the curated entries (every one read in full), each with `reads`
    [{slug, title, how}] (published studies that read it in full) and `cited_by` [{slug, title}]."""
    d = load(root)
    entries = [dict(e) for e in d['sources']]
    unread = []
    problems = []
    excl = {x['alias'].strip() for x in d.get('exclude') or []}
    for e in entries: e['reads'], e['cited_by'] = [], []
    for slug, title, sj in published(root):
        for p in sj.get('prior_work') or []:
            e = match(entries, p.get('citation'), p.get('url'))
            if not e:
                if not match(unread, p.get('citation'), p.get('url')) and (p.get('citation') or '').strip() not in excl:
                    problems.append(f'{slug}: prior_work "{p.get("citation")}" has no research-index.json entry (add one with authors, '
                                    f'title, year and url, or an alias)')
                continue
            if not any(c['slug'] == slug for c in e['cited_by']):
                e['cited_by'].append({'slug': slug, 'title': title, 'relation': p.get('relation'), 'comparison': p.get('comparison')})
            if p.get('status') == 'read' and FULL.match(p.get('how') or ''):
                e['reads'].append({'slug': slug, 'title': title, 'how': p['how'],
                                   **{k: p[k] for k in ('finding', 'data', 'period') if p.get(k)}})
        for x in (sj.get('literature_search') or {}).get('not_included') or []:
            if not match(entries + unread, x.get('citation')) and (x.get('citation') or '').strip() not in excl:
                problems.append(f'{slug}: literature_search.not_included "{x.get("citation")}" has no research-index.json entry, '
                                f'not_included row or exclude row')
    return entries, d.get('datasets') or [], d.get('topics') or {}, problems


def assessed(e):
    return bool(e.get('note')) and bool(e.get('reads') or (e.get('read') or {}).get('how'))


def read_only(e):
    """Read in full by a published study but with no written note yet: the page shows the study's own reading record
    (finding, data, period) and says the evidence assessment is not written yet."""
    return not assessed(e) and bool(e.get('reads'))


def check_text(text):
    m = VERDICT.search(text or '')
    return m.group(0) if m else None


def errors(root=ROOT):
    entries, datasets, topics, problems = merged(root)
    out = list(problems)
    seen_ids, seen_urls = set(), {}
    for e in entries:
        tag = e.get('id') or e.get('title') or '?'
        for f in REQUIRED:
            if not e.get(f): out.append(f'{tag}: missing {f} (strict credit: authors, title, year and a link)')
        if not isinstance(e.get('authors'), list) or not all(isinstance(a, str) and a.strip() for a in e.get('authors') or []):
            out.append(f'{tag}: authors must be a list of names')
        if not str(e.get('url') or '').startswith('https://'): out.append(f'{tag}: url must be https')
        if e.get('id') in seen_ids: out.append(f'{tag}: duplicate id')
        seen_ids.add(e.get('id'))
        nu = norm_url(e.get('url'))
        if nu in seen_urls: out.append(f'{tag}: same url as {seen_urls[nu]}')
        seen_urls[nu] = tag
        for t in e.get('topics') or []:
            if t not in topics: out.append(f'{tag}: unknown topic {t}')
        if not e.get('topics'): out.append(f'{tag}: no topic')
        if not assessed(e):
            out.append(f'{tag}: not read in full and assessed. Every entry needs a note and a reading record (founder, Dec 16, 2026: '
                       f'none "Listed, not assessed"); read it in full and add them, or leave it out of the index (works not read are never listed)')
        if e.get('note'):
            if not (e['reads'] or (e.get('read') or {}).get('how')):
                out.append(f'{tag}: has a note but no record of a full reading (a published study\'s prior_work read in full, '
                           f'or "read": {{"how", "date"}}); notes are only for sources read in full')
            for f in NOTE_FIELDS:
                if not e['note'].get(f): out.append(f'{tag}: note.{f} missing')
                w = check_text(e['note'].get(f))
                if w: out.append(f'{tag}: note.{f} uses verdict wording "{w}": describe the evidence, never judge the claim')
    if load(root).get('not_included'):
        out.append('not_included: retired (founder, Dec 31, 2026); works we did not read in full are never listed. '
                   'Move the row to `exclude` (alias only) and note it in the private research repository.')
    for e in entries:
        for sl in e.get('related_studies') or []:
            if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', str(sl)): out.append(f'{e.get("id")}: related_studies entry {sl!r} is not a study slug')
    for c in (c for e in entries for c in e.get('cited_by') or []):
        if c.get('relation') and c['relation'] not in RELATIONS:
            out.append(f'{c["slug"]}: prior_work relation {c["relation"]!r} must be one of {", ".join(RELATIONS)}')
    for x in datasets:
        for f in DATASET_FIELDS:
            if not x.get(f): out.append(f'dataset {x.get("id", "?")}: missing {f}')
        w = check_text(x.get('limits'))
        if w: out.append(f'dataset {x.get("id")}: verdict wording "{w}"')
    return out


def _sort(entries):
    return sorted(entries, key=lambda e: (-int(e.get('year') or 0), e['authors'][0].split()[-1].lower(), e['title'].lower()))


def credit(e):
    a = e['authors']
    names = a[0] if len(a) == 1 else (' and '.join(a) if len(a) == 2 else ', '.join(a[:-1]) + ' and ' + a[-1])
    return f'{names} ({e["year"]})'


def record(e, base):
    """The public JSON record of one entry."""
    r = {'id': e['id'], 'authors': e['authors'], 'title': e['title'], 'year': e['year'], 'venue': e.get('venue', ''),
         'kind': e.get('kind', ''), 'url': e['url'], 'topics': e.get('topics') or [],
         'status': 'read_in_full'}
    if e.get('note'): r['note'] = {f: e['note'][f] for f in NOTE_FIELDS}
    r['how_read'] = ([{'study': f'{base}/research/{x["slug"]}/', 'how': x['how']} for x in e['reads']]
                     or [{'how': (e.get('read') or {}).get('how', ''), 'date': (e.get('read') or {}).get('date', '')}])
    if e.get('cited_by'):
        r['used_in'] = [{'title': c['title'], 'url': f'{base}/research/{c["slug"]}/'} for c in e['cited_by']]
        resp = [{'study': f'{base}/research/{c["slug"]}/', 'relation': c.get('relation') or '', 'comparison': c.get('comparison') or ''}
                for c in e['cited_by'] if c.get('relation') or c.get('comparison')]
        if resp: r['our_responses'] = resp
    return r


def json_index(S, root=ROOT):
    entries, datasets, topics, _ = merged(root)
    b = S['base_url']
    return {
        'name': 'Bitcoin economics research index',
        'publisher': S['name'], 'url': f'{b}/research-index/', 'licence': 'CC BY 4.0 (our notes); each work belongs to its authors',
        'rules': ['Authors, title, year and a link to the original for every entry.',
                  'A work is included only when its full text is freely available without an account and we have read all of it; '
                  'every work listed has a note. Works we did not read in full are not listed.',
                  'Notes describe the evidence, its quality and its limits. No truth scores or verdicts on claims.'],
        'topics': topics,
        'coverage': coverage(entries, topics, root),
        'sources': [record(e, b) for e in _sort(entries)],
        'datasets': [{k: x[k] for k in ('id', 'name', 'publisher', 'url', 'measures', 'coverage', 'licence', 'limits') if k in x}
                     for x in datasets],
    }


def ld(S, root=ROOT):
    """schema.org ItemList of the works, for search engines and AI tools."""
    entries = _sort(merged(root)[0]); b = S['base_url']
    items = []
    for i, e in enumerate(entries):
        w = {'@type': 'ScholarlyArticle' if e.get('kind') in ('journal article', 'working paper', 'preprint', 'conference paper', 'thesis')
             else 'Report', 'name': e['title'], 'url': e['url'], 'datePublished': str(e['year']),
             'author': [{'@type': 'Organization' if a in ORGS else 'Person', 'name': a} for a in e['authors']]}
        items.append({'@type': 'ListItem', 'position': i + 1, 'item': w})
    return [{'@type': 'ItemList', '@id': f'{b}/research-index/#works', 'name': 'Bitcoin economics research index', 'itemListElement': items}]


# Type filter groups on the page (founder, Dec 16, 2026: organised like Our World in Data, filterable and searchable).
TYPES = {'journal': 'Journal or conference paper', 'working': 'Working paper or preprint', 'report': 'Report or article'}
TYPE_OF = {'journal article': 'journal', 'conference paper': 'journal', 'working paper': 'working', 'preprint': 'working',
           'thesis': 'working'}


def our_studies(e, root=ROOT):
    """[(slug, title)] of our published studies most relevant to a work: those that cite it, else the first published
    study in its curated `related_studies` (slugs). Unpublished studies are never shown."""
    pub = {slug: title for slug, title, _ in published(root)}
    out = [(c['slug'], c['title']) for c in e.get('cited_by') or [] if c['slug'] in pub]
    if not out:
        out = [(sl, pub[sl]) for sl in e.get('related_studies') or [] if sl in pub][:1]
    return out


def coverage(entries, topics, root=ROOT):
    """Scope map (founder, Dec 16, 2026: show thin or empty areas as visible gaps, not filled with weak papers): per area,
    works read in full, how many have our study, a plain coverage level and the named gaps from research-index.json
    `scope`. Levels count works in the index, not research that exists."""
    scope = load(root).get('scope') or {}
    out = []
    for k, v in topics.items():
        xs = [e for e in entries if k in (e.get('topics') or [])]
        n = len(xs)
        out.append({'topic': k, 'name': v, 'works': n, 'with_our_study': sum(bool(our_studies(e, root)) for e in xs),
                    'level': 'none yet' if n == 0 else 'thin' if n < 8 else 'some' if n < 15 else 'broad',
                    'covers': (scope.get(k) or {}).get('covers', ''), 'gaps': (scope.get(k) or {}).get('gaps') or []})
    return out


LEVELS = {'none yet': 'Nothing read yet', 'thin': 'Thin', 'some': 'Some', 'broad': 'Broad'}


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def last_added(entries, root=ROOT):
    """U.S. long date of the newest reading record behind the index: an entry's own `read` date, or the publication date
    of a study that read it in full. It is the date the index last grew, shown on the page so readers can see it is kept."""
    dates = [(e.get('read') or {}).get('date') for e in entries]
    pub = {slug: sj.get('date') for slug, _, sj in published(root)}
    dates += [pub.get(r['slug']) for e in entries for r in e.get('reads') or []]
    dates = [d for d in dates if d and re.fullmatch(r'\d{4}-\d\d-\d\d', str(d))]
    if not dates: return ''
    y, m, d = max(dates).split('-')
    return f'{MONTHS[int(m) - 1]} {int(d)}, {y}'


def body(S, root=ROOT):
    e_ = html.escape
    entries, datasets, topics, _ = merged(root)
    cov = coverage(entries, topics, root)
    def how_read(x):
        return '; '.join(f'For <a href="/research/{r["slug"]}/">{e_(r["title"])}</a>: {e_(r["how"])}' for r in x['reads']) \
            or e_((x.get('read') or {}).get('how', ''))
    def item(x):
        ours = our_studies(x, root)
        typ = TYPE_OF.get(x.get('kind'), 'report')
        n = x.get('note') or {}
        text = ' '.join([credit(x), x['title'], x.get('venue', ''), n.get('finding', '')] + [t for _, t in ours]).lower()
        h = (f'<li class="ri-item" id="{e_(x["id"])}" data-topics="{e_(" ".join(x.get("topics") or []))}" data-type="{typ}" '
             f'data-ours="{int(bool(ours))}" data-text="{e_(text)}">'
             f'<p class="ri-cite">{e_(credit(x))}. <a href="{e_(x["url"])}"><cite>{e_(x["title"])}</cite></a>'
             + (f'. {e_(x["venue"])}' if x.get('venue') else '') + '.</p>'
             + (f'<p class="ri-find">{e_(n["finding"])}</p>' if n.get('finding') else '') + '<p class="ri-meta">'
             + ('<span class="ri-ours">Our study: ' + ', '.join(f'<a href="/research/{sl}/">{e_(t)}</a>' for sl, t in ours) + '</span>'
                if ours else '<span class="ri-ours ri-none">Not yet studied by TEN</span>') + '</p>')
        more = (f'<dl class="ri-note"><dt>Method</dt><dd>{e_(n.get("method", ""))}</dd><dt>Data</dt><dd>{e_(n.get("data", ""))}</dd>'
                f'<dt>How solid the evidence is</dt><dd>{e_(n.get("evidence", ""))}</dd><dt>How we read it</dt><dd>{how_read(x)}</dd></dl>')
        resp = [c for c in x.get('cited_by') or [] if c.get('relation') or c.get('comparison')]
        if resp:
            more += ('<div class="ri-resp"><p class="ri-resp-h">How our studies respond</p><ul>' + ''.join(
                f'<li><a href="/research/{c["slug"]}/">{e_(c["title"])}</a>'
                + (f' <span class="ri-rel">{e_(RELATIONS.get(c["relation"], c["relation"]))}</span>' if c.get('relation') else '')
                + (f': {e_(c["comparison"])}' if c.get('comparison') else '') + '</li>' for c in resp) + '</ul></div>')
        return h + f'<details class="ri-more"><summary>Method, data and evidence</summary>{more}</details></li>'
    secs = ''
    for c in cov:
        k = c['topic']
        xs = [x for x in _sort(entries) if (x.get('topics') or ['methods'])[0] == k]
        also = [x for x in _sort(entries) if k in (x.get('topics') or [])[1:]]
        gaps = ('<p class="ri-gaps"><strong>Not covered yet:</strong> ' + '; '.join(e_(g) for g in c['gaps']) + '.</p>') if c['gaps'] else ''
        secs += (f'<section class="ri-sec" id="{k}"><details class="ri-area"><summary><h2>{e_(c["name"])} <small class="ri-n">{len(xs)}</small></h2></summary>'
                 + (f'<p class="ri-covers">{e_(c["covers"])}</p>' if c['covers'] else '') + gaps
                 + (f'<ol class="ri-list">' + ''.join(item(x) for x in xs) + '</ol>' if xs else
                    '<p class="ri-empty">No work in this area has been read in full yet.</p>')
                 + ('<p class="ri-also">Also relevant here: ' + ', '.join(f'<a href="#{e_(x["id"])}">{e_(credit(x))}</a>' for x in also) + '.</p>'
                    if also else '') + '</details></section>')
    rows = ''.join(f'<tr><th scope="row"><a href="#{c["topic"]}">{e_(c["name"])}</a></th><td>{c["works"]}</td>'
                   f'<td><span class="ri-lv ri-lv-{c["level"].replace(" ", "-")}">{LEVELS[c["level"]]}</span></td></tr>' for c in cov)
    scope = ('<section class="ri-scope" id="coverage"><h2>What the index covers</h2>'
             '<p>Works we have read in full, by area; a work can count in more than one area. A thin area means we have read little there so far, not that little research exists. '
             'Each section names the questions we have not covered yet.</p>'
             '<table><thead><tr><th scope="col">Area</th><th scope="col">Works</th><th scope="col">Coverage</th></tr></thead>'
             f'<tbody>{rows}</tbody></table></section>')
    ds = ''.join(f'<li class="ri-item ri-ds" id="data-{e_(x["id"])}"><p class="ri-cite"><a href="{e_(x["url"])}">{e_(x["name"])}</a>, {e_(x["publisher"])}.</p>'
                 f'<p class="ri-meta">{e_(x["measures"])}</p><details class="ri-more"><summary>License and limits</summary><dl class="ri-note">'
                 + (f'<dt>Coverage</dt><dd>{e_(x["coverage"])}</dd>' if x.get('coverage') else '')
                 + f'<dt>License</dt><dd>{e_(x["licence"])}</dd><dt>Limits</dt><dd>{e_(x["limits"])}</dd></dl></details></li>' for x in datasets)
    topt = ''.join(f'<option value="{k}">{e_(v)}</option>' for k, v in topics.items())
    yopt = ''.join(f'<option value="{k}">{e_(v)}</option>' for k, v in TYPES.items())
    filt = ('<form class="ri-filter" role="search" hidden onsubmit="return false">'
            '<label class="ri-q"><span>Search</span><input type="search" id="ri-q" placeholder="Author, title or subject" autocomplete="off"></label>'
            f'<label><span>Area</span><select id="ri-topic"><option value="">All areas</option>{topt}</select></label>'
            f'<label><span>Type</span><select id="ri-type"><option value="">All types</option>{yopt}</select></label>'
            '<p class="ri-count" id="ri-count" aria-live="polite"></p>'
            '<p class="ri-tog"><button type="button" id="ri-open">Open all areas</button> <button type="button" id="ri-shut">Close all areas</button></p></form>')
    la = last_added(entries, root)
    return (RI_CSS + '<h1>Bitcoin economics research index</h1>'
            '<p class="lede">Papers and reports on Bitcoin as an economic system, credited to their authors and linked to the original. '
            'We have read every one in full.</p>'
            f'<p>{len(entries)} works, grouped by area' + (f'; last added {la}' if la else '') + '. Each shows what it found and our most relevant study, if we have one; open '
            '"Method, data and evidence" for how it was done, how solid the evidence is and how our result relates to it. We describe '
            'the evidence and its limits; we never score anyone\'s claims as true or false. The index grows as each of our studies checks '
            'the earlier research on its question. It is not a complete review of the literature: we include a work only when its full text is '
            'freely available without an account and we have read all of it, so paywalled work is left out and never listed. Missing something? '
            '<a href="/contact/">Tell us</a>.</p>'
            + scope + filt + secs +
            '<section class="ri-sec" id="data-sources"><details class="ri-area"><summary><h2>Data sources <small class="ri-n">' + str(len(datasets)) + '</small></h2></summary>'
            '<p>Outside datasets we use or have assessed for Bitcoin economics: '
            'what each measures, its license and its limits. This is not a catalog of metrics.</p>'
            f'<ol class="ri-list">{ds}</ol></details></section>' +
            '<p class="ri-note-free">We list only work we could read in full for free, as a web page or an open copy. Nothing here sits behind a paywall or an account. '
            f'Know of research we missed? Email <a href="mailto:{e_(S.get("contact_email", ""))}">{e_(S.get("contact_email", ""))}</a>. We look for new work every month.</p>'
            '<p class="ri-links">For programs and AI tools: <a href="/research-index.json">research-index.json</a> (CC BY 4.0 for our notes). '
            'See also our <a href="/research/">own studies</a> and the <a href="https://github.com/theeconomicnode/awesome-bitcoin-economics">Awesome '
            'Bitcoin Economics</a> reading list.</p>' + RI_JS)


RI_CSS = ('<style>.ri-sec{margin:28px 0;padding-top:8px;border-top:1px solid var(--rule,#ddd)}.ri-list{list-style:none;padding:0;margin:0}'
          '.ri-n{font-size:.55em;font-weight:400;color:var(--ink2,#5f5f5f);vertical-align:middle}'
          '.ri-item{margin:0;padding:12px 0;border-bottom:1px solid var(--rule,#eee)}.ri-cite{margin:0 0 4px}.ri-find{margin:0 0 4px;font-size:.95em}'
          '.ri-meta{margin:0;font-size:.9em;display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}'
          '.ri-none{color:var(--ink2,#5f5f5f)}.ri-more{margin-top:4px;font-size:.95em}.ri-more>summary{cursor:pointer;font-size:.9em}'
          '.ri-note{margin:4px 0 0 2px}.ri-note dt{font-weight:600;margin-top:4px}.ri-note dd{margin:0 0 2px 0}'
          '.ri-covers,.ri-gaps,.ri-also,.ri-empty{font-size:.92em;margin:4px 0 8px;color:var(--ink2,#5f5f5f)}'
          '.ri-resp{font-size:.95em;margin:8px 0 2px;padding:6px 10px;border-left:3px solid var(--rule,#ccc)}.ri-resp ul{margin:2px 0;padding-left:18px}'
          '.ri-resp-h{font-weight:600;margin:0}.ri-rel{font-style:italic}'
          '.ri-scope{margin:20px 0}.ri-scope table{border-collapse:collapse;width:100%;font-size:.92em}'
          '.ri-scope th,.ri-scope td{text-align:left;padding:5px 8px;border-bottom:1px solid var(--rule,#e5e5e5)}.ri-scope td{white-space:nowrap}'
          '.ri-scope thead th{font-weight:600;font-size:.9em;color:var(--ink2,#5f5f5f)}.ri-scope tbody th{font-weight:400}'
          '.ri-lv{display:inline-block;font-size:.85em;padding:1px 8px;border-radius:9px;background:#eee;color:#444}'
          '.ri-lv-broad{background:#e6f2ea;color:#1d5a32}.ri-lv-some{background:#eef3e1;color:#44551c}.ri-lv-thin{background:#fbefd9;color:#6b4a0c}'
          '.ri-lv-none-yet{background:#f6e0de;color:#7a2a22}@media (prefers-color-scheme:dark){.ri-lv{background:#333;color:#ddd}'
          '.ri-lv-broad{background:#1d3a28;color:#cfe8d6}.ri-lv-some{background:#2f3a1c;color:#e0e8c8}.ri-lv-thin{background:#43361c;color:#f0dfba}'
          '.ri-lv-none-yet{background:#4a2420;color:#f3cfca}}.ri-ni{font-size:.92em;padding-left:18px}.ri-ni li{margin:4px 0}'
          '.ri-filter{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:flex-end;margin:18px 0 4px;padding:12px;border:1px solid var(--rule,#ddd);border-radius:8px}'
          '.ri-filter label{display:flex;flex-direction:column;font-size:.85em;gap:3px}.ri-filter .ri-q{flex:1 1 100%}'
          '.ri-filter input[type=search],.ri-filter select{font:inherit;font-size:1rem;padding:6px 8px;border:1px solid var(--rule,#bbb);border-radius:6px;background:transparent;color:inherit}'
          '.ri-filter select option{color:#111}.ri-filter .ri-cb{flex-direction:row;align-items:center;gap:6px;font-size:.95em}'
          '.ri-area>summary{cursor:pointer;list-style:none;padding:6px 0;display:flex;align-items:center;gap:8px}.ri-area>summary::-webkit-details-marker{display:none}'
          '.ri-area>summary::before{content:"\\25B8";font-size:1.1em;color:var(--ink2,#5f5f5f)}.ri-area[open]>summary::before{content:"\\25BE"}'
          '.ri-area>summary h2{margin:0;font-size:1.25rem}.ri-tog{flex:1 1 100%;margin:0}.ri-tog button{font:inherit;font-size:.85em;padding:6px 10px;min-height:36px;'
          'border:1px solid var(--rule,#bbb);border-radius:6px;background:transparent;color:inherit;cursor:pointer}'
          '.ri-count{flex:1 1 100%;margin:0;font-size:.85em;color:var(--ink2,#5f5f5f)}.ri-links{font-size:.9em;margin-top:28px}.ri-note-free{margin-top:28px;padding:12px 14px;border-left:3px solid var(--rule,#bbb);font-size:.95em}</style>')
# Search and filters, all on the page (no server). ?topic=<id> and ?q=<text> preset them; without JavaScript everything shows.
# A work shows under an area if that is any of its topics; the "Also relevant here" lines hide while a filter is on.
RI_JS = ('<script>(function(){var f=document.querySelector(".ri-filter");if(!f)return;f.hidden=false;'
         'var q=document.getElementById("ri-q"),tp=document.getElementById("ri-topic"),ty=document.getElementById("ri-type"),'
         'ct=document.getElementById("ri-count"),'
         'items=[].slice.call(document.querySelectorAll(".ri-item[data-text]")),u=new URLSearchParams(location.search);'
         'if(u.get("topic"))tp.value=u.get("topic");if(u.get("q"))q.value=u.get("q");'
         'var was=false;function run(){var w=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),n=0,on_=!!(w.length||tp.value||ty.value);'
         'items.forEach(function(i){var on=(!tp.value||(" "+i.dataset.topics+" ").indexOf(" "+tp.value+" ")>=0)&&(!ty.value||i.dataset.type===ty.value)'
         '&&w.every(function(x){return i.dataset.text.indexOf(x)>=0});'
         'i.hidden=!on;if(on)n++;});'
         'document.querySelectorAll(".ri-sec").forEach(function(s){if(s.id==="data-sources")return;'
         'var k=s.querySelectorAll(".ri-item[data-text]:not([hidden])").length;s.hidden=on_&&!k;var dt=s.querySelector("details.ri-area");if(dt&&(on_||was))dt.open=on_&&k>0;'
         's.querySelectorAll(".ri-also,.ri-gaps,.ri-covers,.ri-empty").forEach(function(p){p.hidden=on_;});var c=s.querySelector(".ri-n");if(c)c.textContent=k;});'
         'var sc=document.getElementById("coverage");if(sc)sc.hidden=on_;was=on_;'
         'ct.textContent=on_?n+" of "+items.length+" works"+(n?"":". Try fewer words or another area."):items.length+" works";}'
         '[q,tp,ty].forEach(function(el){el.addEventListener("input",run);el.addEventListener("change",run);});run();'
         'function all(o){document.querySelectorAll("details.ri-area").forEach(function(d){if(!d.closest("[hidden]"))d.open=o;});}'
         'document.getElementById("ri-open").addEventListener("click",function(){all(true);});'
         'document.getElementById("ri-shut").addEventListener("click",function(){all(false);});})();'
         '(function(){function go(){var h=location.hash.slice(1),t=h&&document.getElementById(h);if(!t)return;'
         'for(var n=t.parentElement;n;n=n.parentElement){if(n.tagName==="DETAILS")n.open=true;}t.scrollIntoView();}'
         'window.addEventListener("hashchange",go);go();})();</script>')


def llms_section(S, root=ROOT):
    """Plain-text section appended to llms-full.txt."""
    entries, datasets, topics, _ = merged(root)
    b = S['base_url']
    out = ['', '# Bitcoin economics research index', '',
           f'Outside research on Bitcoin\'s economics, credited to its authors ({b}/research-index/, JSON: {b}/research-index.json). '
           'Every work listed was read in full by The Economic Node. Notes describe evidence and its limits; they are not verdicts on claims.', '',
           '## Coverage by area', '']
    for c in coverage(entries, topics, root):
        out.append(f'- {c["name"]}: {c["works"]} works ({LEVELS[c["level"]].lower()})' + (f'; not covered yet: {"; ".join(c["gaps"])}' if c['gaps'] else ''))
    out.append('')
    for e in _sort(entries):
        n = e.get('note') or {}
        out.append(f'## {credit(e)}. {e["title"]}. {e.get("venue", "")}'.rstrip('. ') + '.')
        out.append(f'Link: {e["url"]}')
        out += ['Status: read in full by The Economic Node.', f'What it found: {n.get("finding", "")}', f'Method: {n.get("method", "")}',
                f'Data: {n.get("data", "")}', f'How solid the evidence is: {n.get("evidence", "")}']
        for c in e.get('cited_by') or []:
            if c.get('relation') or c.get('comparison'):
                out.append(f'Our study "{c["title"]}" ({b}/research/{c["slug"]}/): ' + RELATIONS.get(c.get('relation') or '', 'How it compares')
                           + (f'. {c["comparison"]}' if c.get('comparison') else ''))
        out.append('')
    out += ['## Data sources', '']
    for x in datasets:
        out += [f'- {x["name"]} ({x["publisher"]}), {x["url"]}: measures {x["measures"]} License: {x["licence"]} Limits: {x["limits"]}']
    return '\n'.join(out) + '\n'


def main(argv):
    cmd = argv[0] if argv else 'check'
    if cmd == 'check':
        errs = errors()
        for x in errs: print('research index:', x)
        if not errs: print('research index: ok')
        return 1 if errs else 0
    if cmd == 'stats':
        es = merged()[0]; print(f'{len(es)} works, {sum(assessed(e) for e in es)} read in full, '
                                f'{len(queue())} waiting in the reading queue'); return 0
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

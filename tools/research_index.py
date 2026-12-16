#!/usr/bin/env python3
"""
research_index.py: the Bitcoin economics research index (founder decision, December 16, 2026).

A public list of outside papers and reports on Bitcoin's economics, built by build.py at /research-index/ with a JSON
copy at /research-index.json. Rules (also in research-index.json `_note`):

- Strict credit: every entry has authors, title, year and a link to the original.
- A note (what it found, method, data, how solid the evidence is) only for a source we have read in full: its reading
  record is a published study's prior_work entry whose `how` says it was read in full, or the entry's own `read`
  {how, date}. Every other entry is "listed, not assessed" and says nothing about its findings.
- No truth scores or verdicts on claims: notes describe the evidence and its limits (check_text refuses verdict words).
- Kept current as a by-product: every published study's prior_work and literature_search.not_included must match an
  entry (by url, extra urls or alias) or an `exclude` row, or the build fails; sources from the private prior-research
  checks arrive as listed-only rows in research-index-checks.json (written by the research repository's export).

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
        'Bank for International Settlements', 'International Monetary Fund, Finance & Development'}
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


def merged(root=ROOT):
    """(entries, datasets, topics, problems): the curated entries plus listed-only rows from the private checks,
    each with `reads` [{slug, title, how}] (published studies that read it in full) and `cited_by` [{slug, title}]."""
    d = load(root)
    entries = [dict(e) for e in d['sources']]
    problems = []
    for c in d['_checks']:   # listed only: a note never comes from an unpublished check
        if match(entries, None, c.get('url')): continue
        c = {k: c[k] for k in ('id', 'authors', 'title', 'year', 'venue', 'kind', 'url', 'topics') if k in c}
        c['from_check'] = True; entries.append(c)
    excl = {x['alias'].strip() for x in d.get('exclude') or []}
    for e in entries: e['reads'], e['cited_by'] = [], []
    for slug, title, sj in published(root):
        for p in sj.get('prior_work') or []:
            e = match(entries, p.get('citation'), p.get('url'))
            if not e:
                if (p.get('citation') or '').strip() not in excl:
                    problems.append(f'{slug}: prior_work "{p.get("citation")}" has no research-index.json entry (add one with authors, '
                                    f'title, year and url, or an alias)')
                continue
            if not any(c['slug'] == slug for c in e['cited_by']):
                e['cited_by'].append({'slug': slug, 'title': title, 'relation': p.get('relation'), 'comparison': p.get('comparison')})
            if p.get('status') == 'read' and FULL.match(p.get('how') or ''):
                e['reads'].append({'slug': slug, 'title': title, 'how': p['how'],
                                   **{k: p[k] for k in ('finding', 'data', 'period') if p.get(k)}})
        for x in (sj.get('literature_search') or {}).get('not_included') or []:
            if not match(entries, x.get('citation')) and (x.get('citation') or '').strip() not in excl:
                problems.append(f'{slug}: literature_search.not_included "{x.get("citation")}" has no research-index.json entry or exclude row')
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
        if e.get('note'):
            if not (e['reads'] or (e.get('read') or {}).get('how')):
                out.append(f'{tag}: has a note but no record of a full reading (a published study\'s prior_work read in full, '
                           f'or "read": {{"how", "date"}}); notes are only for sources read in full')
            for f in NOTE_FIELDS:
                if not e['note'].get(f): out.append(f'{tag}: note.{f} missing')
                w = check_text(e['note'].get(f))
                if w: out.append(f'{tag}: note.{f} uses verdict wording "{w}": describe the evidence, never judge the claim')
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
         'status': 'read_in_full' if assessed(e) else 'listed_not_assessed'}
    if assessed(e):
        r['note'] = {f: e['note'][f] for f in NOTE_FIELDS}
        r['how_read'] = ([{'study': f'{base}/research/{x["slug"]}/', 'how': x['how']} for x in e['reads']]
                         or [{'how': e['read']['how'], 'date': e['read'].get('date', '')}])
    elif read_only(e):
        r['status'] = 'read_in_full'
        x = next((x for x in e['reads'] if x.get('finding')), e['reads'][0])
        r['note'] = {'finding': x.get('finding', ''), 'data': ' · '.join(v for v in (x.get('data'), x.get('period')) if v),
                     'evidence': 'Not yet written.'}
        r['how_read'] = [{'study': f'{base}/research/{y["slug"]}/', 'how': y['how']} for y in e['reads']]
    elif e.get('listed_reason'):
        r['why_not_assessed'] = e['listed_reason']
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
                  'A note only for work we have read in full; other entries are listed without any assessment.',
                  'Notes describe the evidence, its quality and its limits. No truth scores or verdicts on claims.'],
        'topics': topics,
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


def body(S, root=ROOT):
    e_ = html.escape
    entries, datasets, topics, _ = merged(root)
    read = [x for x in entries if assessed(x) or read_only(x)]
    def item(x):
        h = (f'<li class="ri-item" id="{e_(x["id"])}" data-topics="{e_(" ".join(x.get("topics") or []))}">'
             f'<p class="ri-cite">{e_(credit(x))}. <a href="{e_(x["url"])}"><cite>{e_(x["title"])}</cite></a>'
             + (f'. {e_(x["venue"])}' if x.get('venue') else '') + '.</p>')
        tl = ' · '.join(e_(topics[t]) for t in x.get('topics') or [] if t in topics)
        if assessed(x):
            n = x['note']
            how = '; '.join(f'For <a href="/research/{r["slug"]}/">{e_(r["title"])}</a>: {e_(r["how"])}' for r in x['reads']) \
                or e_(x['read']['how'])
            h += ('<p class="ri-badge ri-read">Read in full</p><dl class="ri-note">'
                  f'<dt>What it found</dt><dd>{e_(n["finding"])}</dd>'
                  f'<dt>Method</dt><dd>{e_(n["method"])}</dd>'
                  f'<dt>Data</dt><dd>{e_(n["data"])}</dd>'
                  f'<dt>How solid the evidence is</dt><dd>{e_(n["evidence"])}</dd>'
                  f'<dt>How we read it</dt><dd>{how}</dd></dl>')
        elif read_only(x):
            y = next((y for y in x['reads'] if y.get('finding')), x['reads'][0])
            how = '; '.join(f'For <a href="/research/{r["slug"]}/">{e_(r["title"])}</a>: {e_(r["how"])}' for r in x['reads'])
            dp = ' · '.join(v for v in (y.get('data'), y.get('period')) if v)
            h += ('<p class="ri-badge ri-read">Read in full</p><dl class="ri-note">'
                  + (f'<dt>What it found</dt><dd>{e_(y["finding"])}</dd>' if y.get('finding') else '')
                  + (f'<dt>Data</dt><dd>{e_(dp)}</dd>' if dp else '')
                  + '<dt>How solid the evidence is</dt><dd>Our assessment is not written yet.</dd>'
                  f'<dt>How we read it</dt><dd>{how}</dd></dl>')
        else:
            why = e_(x['listed_reason']) if x.get('listed_reason') else \
                'We have not read this in full, so we say nothing about its findings or its evidence.'
            h += f'<p class="ri-badge ri-listed">Listed, not assessed</p><p class="ri-why">{why}</p>'
            if x.get('cited_by'):
                h += ('<p class="ri-used">Credited in our studies: ' + ', '.join(f'<a href="/research/{c["slug"]}/">{e_(c["title"])}</a>'
                      for c in x['cited_by']) + '.</p>')
        resp = [c for c in x.get('cited_by') or [] if c.get('relation') or c.get('comparison')]
        if resp:
            h += ('<div class="ri-resp"><p class="ri-resp-h">How our studies respond</p><ul>' + ''.join(
                f'<li><a href="/research/{c["slug"]}/">{e_(c["title"])}</a>'
                + (f' <span class="ri-rel">{e_(RELATIONS.get(c["relation"], c["relation"]))}</span>' if c.get('relation') else '')
                + (f': {e_(c["comparison"])}' if c.get('comparison') else '') + '</li>' for c in resp) + '</ul></div>')
        if tl: h += f'<p class="ri-topics">{tl}</p>'
        return h + '</li>'
    chips = ''.join(f'<a class="chip" href="?topic={k}" data-topic="{k}">{e_(v)}</a>' for k, v in topics.items())
    secs = ''
    for k, v in topics.items():
        xs = sorted((x for x in _sort(entries) if (x.get('topics') or ['methods'])[0] == k), key=lambda x: not (assessed(x) or read_only(x)))  # read in full first
        if xs: secs += f'<section class="ri-sec" id="{k}"><h2>{e_(v)}</h2><ol class="ri-list">' + ''.join(item(x) for x in xs) + '</ol></section>'
    ds = ''.join(f'<li class="ri-item" id="data-{e_(x["id"])}"><p class="ri-cite"><a href="{e_(x["url"])}">{e_(x["name"])}</a>, {e_(x["publisher"])}.</p>'
                 f'<dl class="ri-note"><dt>What it measures</dt><dd>{e_(x["measures"])}</dd>'
                 + (f'<dt>Coverage</dt><dd>{e_(x["coverage"])}</dd>' if x.get('coverage') else '')
                 + f'<dt>Licence</dt><dd>{e_(x["licence"])}</dd><dt>Limits</dt><dd>{e_(x["limits"])}</dd></dl></li>' for x in datasets)
    return (RI_CSS + '<h1>Bitcoin economics research index</h1>'
            '<p class="lede">Serious papers and reports on Bitcoin as an economic system, with full credit to their authors and a '
            'link to every original. Where we have read a work in full, a plain note says what it found, how, from what data, '
            'and how solid the evidence is.</p>'
            f'<p>{len(entries)} works, {len(read)} of them read in full. Works we have not read in full are listed without any assessment: '
            'we never judge research from its abstract. The notes describe evidence and its limits; they do not score '
            'anyone\'s claims as true or false. Under each work our studies cite, we say how our result relates to it. The list grows as each of our studies checks the earlier research on its question; it is not '
            'a complete review of the literature. Missing something? <a href="/contact/">Tell us</a>.</p>'
            '<p class="ri-links">For programs and AI tools: <a href="/research-index.json">research-index.json</a> (CC BY 4.0 for our notes). '
            'See also our <a href="/research/">own studies</a>.</p>'
            # Awesome Bitcoin Economics link removed Dec 16, 2026: the repository is private (404 for readers). Put it back
            # ('and the <a href="https://github.com/theeconomicnode/awesome-bitcoin-economics">Awesome Bitcoin Economics</a>
            # reading list') once it is public.
            f'<nav class="chips" aria-label="Topics">{chips}<a class="chip" href="#data-sources">Data sources</a></nav>'
            + secs +
            '<section class="ri-sec" id="data-sources"><h2>Data sources</h2><p>Outside datasets we use or have assessed for Bitcoin economics: '
            'what each measures, its licence and its limits. This is not a catalogue of metrics.</p>'
            f'<ol class="ri-list">{ds}</ol></section>' + RI_JS)


RI_CSS = ('<style>.ri-sec{margin:28px 0;padding-top:8px;border-top:1px solid var(--rule,#ddd)}.ri-list{list-style:none;padding:0}'
          '.ri-item{margin:18px 0}.ri-cite{margin:0 0 4px}.ri-badge{display:inline-block;font-size:.8em;padding:1px 8px;border-radius:9px;margin:2px 0 6px}'
          '.ri-read{background:#e6f2ea;color:#1d5a32}.ri-listed{background:#eee;color:#555}@media (prefers-color-scheme:dark){.ri-read{background:#1d3a28;color:#cfe8d6}'
          '.ri-listed{background:#333;color:#ccc}}.ri-note{margin:0 0 0 2px;font-size:.95em}.ri-note dt{font-weight:600;margin-top:4px}'
          '.ri-note dd{margin:0 0 2px 0}.ri-why,.ri-used,.ri-topics{font-size:.9em;margin:2px 0;color:var(--ink2,#5f5f5f)}'
          '.ri-resp{font-size:.93em;margin:6px 0 2px;padding:6px 10px;border-left:3px solid var(--rule,#ccc)}.ri-resp ul{margin:2px 0;padding-left:18px}'
          '.ri-resp-h{font-weight:600;margin:0}.ri-rel{font-style:italic}'
          '.chips{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}.chip{border:1px solid var(--rule,#ccc);border-radius:14px;padding:2px 10px;'
          'text-decoration:none;font-size:.9em}.chip.on{font-weight:600}</style>')
# ?topic=<id> shows only that topic's entries (as /charts/ does); without JavaScript everything stays visible.
RI_JS = ('<script>(function(){var t=new URLSearchParams(location.search).get("topic");if(!t)return;'
         'document.querySelectorAll(".ri-sec").forEach(function(s){if(s.id!=="data-sources"){var n=0;s.querySelectorAll(".ri-item").forEach(function(i){'
         'var on=(" "+i.dataset.topics+" ").indexOf(" "+t+" ")>=0;i.hidden=!on;if(on)n++;});s.hidden=!n;}});'
         'var c=document.querySelector(\'.chip[data-topic="\'+t+\'"]\');if(c)c.classList.add("on");'
         'document.querySelectorAll(".ri-item[data-topics]").forEach(function(i){if(!i.hidden){var s=i.closest(".ri-sec");s.hidden=false;}});'
         '})();</script>')


def llms_section(S, root=ROOT):
    """Plain-text section appended to llms-full.txt."""
    entries, datasets, topics, _ = merged(root)
    b = S['base_url']
    out = ['', '# Bitcoin economics research index', '',
           f'Outside research on Bitcoin\'s economics, credited to its authors ({b}/research-index/, JSON: {b}/research-index.json). '
           'Notes only for works The Economic Node has read in full; other works are listed without assessment. Notes describe '
           'evidence and its limits; they are not verdicts on claims.', '']
    for e in _sort(entries):
        out.append(f'## {credit(e)}. {e["title"]}. {e.get("venue", "")}'.rstrip('. ') + '.')
        out.append(f'Link: {e["url"]}')
        if read_only(e):
            y = next((y for y in e['reads'] if y.get('finding')), e['reads'][0])
            out += ['Status: read in full by The Economic Node; evidence assessment not written yet.'] + \
                   ([f'What it found: {y["finding"]}'] if y.get('finding') else [])
        elif assessed(e):
            n = e['note']
            out += [f'Status: read in full by The Economic Node.', f'What it found: {n["finding"]}', f'Method: {n["method"]}',
                    f'Data: {n["data"]}', f'How solid the evidence is: {n["evidence"]}']
        else:
            out.append('Status: listed, not assessed (not read in full; no judgement made).')
        for c in e.get('cited_by') or []:
            if c.get('relation') or c.get('comparison'):
                out.append(f'Our study "{c["title"]}" ({b}/research/{c["slug"]}/): ' + RELATIONS.get(c.get('relation') or '', 'How it compares')
                           + (f'. {c["comparison"]}' if c.get('comparison') else ''))
        out.append('')
    out += ['## Data sources', '']
    for x in datasets:
        out += [f'- {x["name"]} ({x["publisher"]}), {x["url"]}: measures {x["measures"]} Licence: {x["licence"]} Limits: {x["limits"]}']
    return '\n'.join(out) + '\n'


def main(argv):
    cmd = argv[0] if argv else 'check'
    if cmd == 'check':
        errs = errors()
        for x in errs: print('research index:', x)
        if not errs: print('research index: ok')
        return 1 if errs else 0
    if cmd == 'stats':
        es = merged()[0]; print(f'{len(es)} works, {sum(assessed(e) for e in es)} read in full'); return 0
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""
search_demand.py: the search-demand part of the monthly Search Console report (founder, December 19, 2026).

  1. Query-to-study map. Every real search that showed one of our pages is matched to the published study whose
     question, search title, search description, keywords and AI-check questions share its words, so the report shows
     what people ask, which study answers it, and how that study does for it (impressions, clicks, position).
  2. Searches no study answers. Searches with real demand that no published study matches. For each, the report says
     whether a check of the results people see today has been recorded, and whether those results are weak: fewer than
     two of the top five carry original data or analysis (a data set, a measurement, a statistical result), which means
     the question is open to evidence, not only to opinion.

The weak-result check needs a look at live search results, which the monthly job cannot fetch (no search-results API is
configured). A session with web search reads the top five results for each listed search and records them in
monitor/search-demand/serp-checks.json on the distribution-log branch:
  {"<search>": {"checked": "2027-01-05", "results": [{"title": "...", "url": "...", "snippet": "..."}, ...]}}
`assess()` then classes each result by plain rules (below) and the report marks the search weak or covered. A search
without a record is listed as "not yet checked".

Boundaries (operating rules section 8, PLAYBOOK.md section 13): search demand never selects research, never changes a
finding, claim or title's meaning, and never justifies a generic article. The output is a reading list for the studies
workstream's idea intake, filed there like any idea and ranked by Research ROI with the two publication tests. It also
decides nothing until the data is real: a month with fewer than MIN_TOTAL_IMPRESSIONS impressions is marked "too early",
and the first useful data needs about 30 days of Search Console history.

  python3 tools/monitor/search_demand.py --rows rows.json [--serp serp-checks.json]   print the section from saved rows
"""
import argparse, collections, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MIN_QUERY_IMPRESSIONS = 5       # lower than the page recommendations: this is a map, not a to-do list
MIN_GAP_IMPRESSIONS = 10        # a search with no study needs this many impressions to be listed
MIN_TOTAL_IMPRESSIONS = 200     # below this the whole month is too thin to read anything into
MAP_SCORE = 0.6                 # share of the search's specific words a study's profile must contain
PARTIAL_SCORE = 0.34
MIN_SPECIFIC = 2                # specific (non-generic) words that must match for a confident map
WEAK_BELOW = 2                  # fewer than this many empirical results in the top five = weak results
STOP = set('a an and are as at be by can do does for from has have how i in is it its of on or the to was what when where '
           'which who why will with you your vs not no there their than that this these those more most much many into '
           'about over under'.split())


def stem(w):
    """One light stemmer for searches and study profiles: plural, -ing, -ed and a trailing silent e, so 'rise', 'rises' and
    'rising' (and 'time', 'times') meet at the same stem."""
    if len(w) > 4:
        w = re.sub(r'(ing|ed|es|s)$', '', w)
    return w[:-1] if len(w) > 3 and w.endswith('e') else w


_GENERIC_WORDS = ('bitcoin', 'btc', 'crypto', 'cryptocurrency', 'cryptocurrencies', 'blockchain', 'economic', 'economics', 'node',
                  'price', 'prices', 'data', 'study', 'studies', 'research')


def words(text):
    return {stem(w) for w in re.findall(r'[a-z0-9]+', text.lower()) if w not in STOP and len(w) > 1}


GENERIC = {stem(w) for w in _GENERIC_WORDS}


def is_brand(query):
    """A search for the site itself ('economic node', 'theeconomicnode'), not a question."""
    q = re.sub(r'[^a-z]', '', query.lower())
    return 'theeconomicnode' in q or 'economicnode' in q


def profile_text(rec, ai_questions=()):
    """Everything a searcher's words could match about a study: question, search title and description, keywords."""
    parts = [rec.get('title', ''), rec.get('search_title', ''), rec.get('search_description', ''), rec.get('reader_question', ''),
             rec.get('question', ''), ' '.join(str(k) for k in rec.get('keywords', []) if isinstance(k, str))] + list(ai_questions)
    return ' '.join(str(p) for p in parts if p)


def load_profiles(root=ROOT):
    """{slug: {'title', 'url', 'words'}} for every published study, with the AI-check questions that name it."""
    with open(os.path.join(root, 'studies.json')) as f:
        reg = json.load(f)
    qpath = os.path.join(root, 'tools', 'monitor', 'ai_questions.json')
    aiq = collections.defaultdict(list)
    if os.path.isfile(qpath):
        with open(qpath) as f:
            qs = json.load(f).get('questions', [])
        for q in qs:
            if q.get('study') and not q.get('retired'):
                aiq[q['study']].append(q['text'])
    out = {}
    for s in reg['studies']:
        if not s.get('published'):
            continue
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        rec = {}
        if os.path.isfile(p):
            with open(p) as f:
                rec = json.load(f)
        rec.setdefault('title', s.get('title', ''))
        out[s['slug']] = {'title': s.get('title', rec.get('title', s['slug'])), 'words': words(profile_text(rec, aiq[s['slug']])),
                          'url': f'https://theeconomicnode.com/research/{s["slug"]}/'}
    return out


def match(query, profiles):
    """(slug, score, specific words matched) of the best study for a search, or (None, 0, 0)."""
    q = words(query)
    if not q:
        return None, 0.0, 0
    best = (None, 0.0, 0)
    for slug, p in profiles.items():
        hit = q & p['words']
        specific = {w for w in hit if w not in GENERIC}
        score = len(hit) / len(q)
        if (len(specific), score) > (best[2], best[1]):
            best = (slug, score, len(specific))
    return best


def classify(rows, profiles):
    """{search: {...}} with impressions, clicks, average position, our pages shown, best study and how well it matches
    ('mapped', 'partial' or 'none')."""
    agg = collections.defaultdict(lambda: {'impr': 0, 'clicks': 0, 'pos': 0.0, 'pages': collections.Counter()})
    for qy, page, clicks, impr, pos in rows:
        a = agg[qy]
        a['impr'] += impr; a['clicks'] += clicks; a['pos'] += pos * impr; a['pages'][page] += impr
    out = {}
    for qy, a in agg.items():
        if a['impr'] < MIN_QUERY_IMPRESSIONS or is_brand(qy):
            continue
        slug, score, specific = match(qy, profiles)
        kind = 'mapped' if slug and score >= MAP_SCORE and specific >= MIN_SPECIFIC else \
               'partial' if slug and score >= PARTIAL_SCORE and specific >= 1 else 'none'
        out[qy] = {'impr': a['impr'], 'clicks': a['clicks'], 'pos': round(a['pos'] / a['impr'], 1), 'study': slug if kind != 'none' else None,
                   'score': round(score, 2), 'kind': kind, 'top_page': a['pages'].most_common(1)[0][0]}
    return out


# Plain rules for "carries original data or analysis". A guide for a human to confirm, never a verdict on the source.
EMPIRICAL = re.compile(r'\b(dataset|data set|we (find|found|measure|measured|estimate|analy[sz]e)|regression|statistical(ly)?|'
                       r'sample of|n ?= ?\d|per ?cent of (transactions|outputs|blocks|addresses)|on-chain data|empirical|'
                       r'working paper|peer-reviewed|replication|confidence interval|p ?< ?0\.)', re.I)
# Hosts that mostly publish papers or open data: a hint for a human to confirm, matched on the whole domain.
EMPIRICAL_HOSTS = ('arxiv.org', 'ssrn.com', 'nber.org', 'bis.org', 'imf.org', 'federalreserve.gov', 'ecb.europa.eu',
                   'sciencedirect.com', 'repec.org', 'dune.com', 'coinmetrics.io', 'mempool.space', 'bitview.space')
NOT_EMPIRICAL_HOSTS = ('coinbase.com', 'binance.com', 'kraken.com', 'investopedia.com', 'forbes.com', 'quora.com', 'reddit.com',
                       'medium.com', 'youtube.com', 'cnbc.com', 'bitcoin.org')


def empirical(result):
    host = re.sub(r'^https?://(www\.)?', '', result.get('url', '')).split('/')[0].lower()
    on = lambda hosts: any(host == h or host.endswith('.' + h) for h in hosts)
    if on(NOT_EMPIRICAL_HOSTS):
        return False
    return on(EMPIRICAL_HOSTS) or bool(EMPIRICAL.search(result.get('title', '') + ' ' + result.get('snippet', '')))


def assess(results):
    """('weak' | 'covered', empirical count, total) for the top five results recorded for a search."""
    top = results[:5]
    n = sum(1 for r in top if empirical(r))
    if len(top) < 5:
        return 'incomplete', n, len(top)         # fewer than five results read: never call it weak
    return ('weak' if n < WEAK_BELOW else 'covered'), n, len(top)


def build(rows, profiles, serp=None):
    """{'total', 'mapped': {slug: [...]}, 'partial': [...], 'none': [...]} for the report and the saved month."""
    cls = classify(rows, profiles)
    serp = serp or {}
    res = {'total_impressions': sum(r[3] for r in rows), 'searches': len(cls), 'mapped': collections.defaultdict(list), 'partial': [], 'none': []}
    for qy, c in sorted(cls.items(), key=lambda x: -x[1]['impr']):
        item = dict(c, search=qy)
        if c['kind'] == 'mapped':
            res['mapped'][c['study']].append(item)
        elif c['kind'] == 'partial':
            res['partial'].append(item)
        elif c['impr'] >= MIN_GAP_IMPRESSIONS:
            rec = serp.get(qy)
            if rec and rec.get('results'):
                v, n, t = assess(rec['results'])
                item.update(serp=v, serp_empirical=n, serp_total=t, serp_checked=rec.get('checked', ''))
            else:
                item['serp'] = 'unchecked'
            res['none'].append(item)
    res['mapped'] = dict(res['mapped'])
    return res


def section(rows, profiles, serp=None):
    R = build(rows, profiles, serp)
    title = lambda s: profiles[s]['title']
    L = ['## Search demand: what people ask, and which study answers it', '',
         'Real searches that showed our pages in Google, matched to the published study whose question, search title and description '
         'share their words. A reading list for the studies workstream, never a reason to choose research, change a finding or write a '
         'generic article (operating rules section 8; PLAYBOOK.md section 13). Matching is by shared words, so read each line.', '']
    if R['total_impressions'] < MIN_TOTAL_IMPRESSIONS:
        L += [f'Too early to read: {R["total_impressions"]:,} impressions this month (under {MIN_TOTAL_IMPRESSIONS}). The first useful '
              'search data needs about 30 days of Search Console history; nothing below is a conclusion.', '']
    L += ['### Searches mapped to studies', '']
    if R['mapped']:
        for slug in sorted(R['mapped'], key=lambda s: -sum(i['impr'] for i in R['mapped'][s])):
            items = R['mapped'][slug]
            L.append(f'- {title(slug)}: {sum(i["impr"] for i in items):,} impressions, {sum(i["clicks"] for i in items):,} clicks from {len(items)} search(es)')
            L += [f'  - {i["search"]!r}: {i["impr"]:,} impressions, {i["clicks"]:,} clicks, position {i["pos"]}' for i in items[:5]]
        L.append(f'- Studies with no mapped search this month: ' + (', '.join(title(s) for s in profiles if s not in R['mapped']) or 'none') + '.')
    else:
        L.append('None yet.')
    L += ['', '### Partly matched searches (one study shares some of the words)', '']
    L += [f'- {i["search"]!r}: {i["impr"]:,} impressions, closest study {title(i["study"])} (words matched {i["score"]:.0%})' for i in R['partial'][:15]] or ['None.']
    L += ['', f'### Searches no published study answers ({MIN_GAP_IMPRESSIONS}+ impressions): weak results check', '',
          f'For each, a session with web search records the top five results in monitor/search-demand/serp-checks.json. "Weak" means fewer than {WEAK_BELOW} '
          'of the five show original data or analysis, so the question is open to evidence, not only to opinion; a human confirms the '
          'rule\'s call before the search is filed as an idea (idea intake, research repository), where the usual tests apply: an '
          'economic question must remain with the Bitcoin metric removed, and the data must exist to answer it.', '']
    for i in R['none'][:20]:
        s = i['serp']
        mark = 'not yet checked' if s == 'unchecked' else f'incomplete check, {i["serp_total"]} of 5 results read (checked {i["serp_checked"]})' if s == 'incomplete' else f'{s} results ({i["serp_empirical"]} of {i["serp_total"]} show data or analysis, checked {i["serp_checked"]})'
        L.append(f'- {i["search"]!r}: {i["impr"]:,} impressions, position {i["pos"]}; {mark}')
    if not R['none']:
        L.append('None.')
    return '\n'.join(L) + '\n', R


def run_section(rows, root=ROOT, state=None, month=None):
    """The report section; when `state` is given also saves the month's map to monitor/search-demand/<month>.json and reads
    the recorded result checks from monitor/search-demand/serp-checks.json there."""
    serp = {}
    if state:
        p = os.path.join(state, 'monitor', 'search-demand', 'serp-checks.json')
        if os.path.isfile(p):
            try:
                with open(p) as f:
                    serp = json.load(f)
            except ValueError:
                serp = {}                       # a hand edit broke the file: treat as no checks, never lose the month's map
    text, R = section(rows, load_profiles(root), serp)
    if state and month:
        d = os.path.join(state, 'monitor', 'search-demand')
        os.makedirs(d, exist_ok=True)
        tmp = os.path.join(d, f'{month}.json.tmp')
        with open(tmp, 'w') as f:
            json.dump(R, f, indent=1, sort_keys=True)
        os.replace(tmp, os.path.join(d, f'{month}.json'))
    return text


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--rows', required=True, help='JSON list of [search, page, clicks, impressions, position]')
    ap.add_argument('--serp')
    a = ap.parse_args(argv)
    serp, rows = {}, []
    if a.serp:
        with open(a.serp) as f:
            serp = json.load(f)
    with open(a.rows) as f:
        rows = [tuple(r) for r in json.load(f)]
    print(section(rows, load_profiles(), serp)[0])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

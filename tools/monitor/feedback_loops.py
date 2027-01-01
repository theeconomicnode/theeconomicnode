#!/usr/bin/env python3
"""
feedback_loops.py: five weekly feedback loops that read numbers we already collect and write RECOMMENDATIONS. Standard
library only. No dashboard, no new cost, no new review stage, nothing is changed by a run.

  python3 tools/monitor/feedback_loops.py --state STATE_DIR [--dist dist] [--loop search|voice|language|sim|demand]

Loops (founder, December 29, 2026):
  search    Loop 1. Google Search Console, last 28 days against the 28 before: which searches and pages earn impressions
            and clicks, who moved, plus search.py's title, description and internal-link recommendations.
  voice     Loop 5. What performed among our posts and videos (labels, hours, weekdays, YouTube watch time, from the
            metrics snapshot tools/distribute/metrics.py saves), turned into PROPOSED changes to the writing and voice
            rules (NEWCOMER-WRITING.md, VOICE.md, tools/distribute/brief-posts.md). It reads the social-analytics
            snapshot the same way: any record with counts joins in; nothing is collected twice.
  language  Visitors per page language (pages under /es/, /de/ and so on) and per country, this period and the one before.
  sim       Do the simulated newcomer reads match real results? Compares the gate's recorded level for each text
            (content/comprehension.json) with real interactions (posts) and real visitors (study pages). Read-only,
            applied to future texts only: it never reopens a text that already went through its rounds (founder, Dec 26).
  demand    Which published studies and question pages draw readers (GoatCounter visitors, Search Console impressions),
            as a reading list for choosing what to study next. Search never decides what we study (operating rules 8).

Rules every report repeats: recommendations only; any wording change goes through the usual pull request and review chain;
a group of fewer than 8 posts or a page under 20 impressions is NOISE and is labelled so; a founder's wording vote becomes
a rule the same day (NEWCOMER-WRITING.md).

Not built (roadmap, process/loops.md in the private repository): newsletter, site conversion, citation and backlink loops,
and the mentions loop (around day 90).

Sources, read only: Search Console (keyless, tools/monitor/gsc.json, as search.py), GoatCounter (GOATCOUNTER_API_TOKEN),
the metrics snapshot on the distribution-log branch. A source that is not connected is reported as "not connected".
"""
import argparse, collections, datetime as dt, glob, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.append(os.path.join(os.path.dirname(HERE), 'distribute'))
import improve  # noqa: E402  (group_labels)

MIN_GROUP = 8          # posts in a group before a difference counts (same bar as metrics.py)
MIN_IMPR = 20          # impressions before a page or search counts (same bar as search.py)
MIN_VISITORS = 10      # visitors before a page's number counts
LIFT = 1.5             # a group is "ahead" at 1.5x the platform median, "behind" at 1/1.5
LANG_RE = re.compile(r'^/(es|pt|zh|ja|ko|tr|vi|hi|id|de)(?:-[a-z]+)?(?:/|$)', re.I)
FOOT = ('Recommendations only: nothing here changed a page, study, post or rule. Any change follows the usual pull request '
        'and review chain, and the founder decides.')


def num(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def _med(v):
    return statistics.median(v) if v else 0


def noise(n, bar):
    return '' if n >= bar else ' (small numbers: noise)'


# ---- loop 1: search ------------------------------------------------------------------------------------------------

def by_page(rows):
    d = collections.defaultdict(lambda: [0, 0])
    for _q, page, clicks, impr, _pos in rows:
        d[page][0] += clicks
        d[page][1] += impr
    return d


def by_query(rows):
    d = collections.defaultdict(lambda: [0, 0])
    for q, _page, clicks, impr, _pos in rows:
        d[q][0] += clicks
        d[q][1] += impr
    return d


def search_weekly(cur, prev, label=''):
    """Markdown lines comparing two windows of Search Console rows [(query, page, clicks, impressions, position)]."""
    cc, ci = sum(r[2] for r in cur), sum(r[3] for r in cur)
    pc, pi = sum(r[2] for r in prev), sum(r[3] for r in prev)
    L = ['## Search loop: last 28 days against the 28 before', '',
         f'Impressions {ci:,} (before {pi:,}); clicks {cc:,} (before {pc:,}).' + noise(cc, 100).replace('(small numbers: noise)', '(under 100 clicks: every change below is noise-level)'), '']
    P, Q = by_page(cur), by_page(prev)
    moves = []
    for p in set(P) | set(Q):
        i1, i0 = P.get(p, [0, 0])[1], Q.get(p, [0, 0])[1]
        if max(i1, i0) >= MIN_IMPR:
            moves.append((i1 - i0, p, i1, i0, P.get(p, [0, 0])[0]))
    moves.sort(key=lambda m: -abs(m[0]))
    L += ['### Pages that moved most (impressions)', '']
    L += [f'- {p}: {i1:,} now, {i0:,} before ({d:+,}); {c:,} clicks' for d, p, i1, i0, c in moves[:10]] or ['None reach 20 impressions yet: noise.']
    sc, sp = by_query(cur), by_query(prev)
    new = sorted(((v[1], q) for q, v in sc.items() if q not in sp and v[1] >= MIN_IMPR), reverse=True)[:10]
    L += ['', '### New searches (none in the 28 days before)', '']
    L += [f'- {q!r}: {i:,} impressions' for i, q in new] or ['None reach 20 impressions yet: noise.']
    lost = sorted(((v[1], q) for q, v in sp.items() if sc.get(q, [0, 0])[1] == 0 and v[1] >= MIN_IMPR), reverse=True)[:10]
    L += ['', '### Searches that stopped showing us', '']
    L += [f'- {q!r}: {i:,} impressions before, none now' for i, q in lost] or ['None.']
    return L


def run_search(state, dist, env=os.environ, fetch=None, today=None):
    import search
    today = today or dt.date.today()
    end = today - dt.timedelta(days=3)          # Search Console data lags about 3 days
    a, b = end - dt.timedelta(days=27), end
    pa, pb = a - dt.timedelta(days=28), a - dt.timedelta(days=1)
    if not search.configured(env):
        return None, ['## Search loop', '', 'Not connected: no Search Console access (tools/monitor/gsc.json).']
    try:
        if fetch:
            _, cur = fetch(a.isoformat(), b.isoformat())
            _, prev = fetch(pa.isoformat(), pb.isoformat())
        else:
            tok = search.access(env)
            _, cur = search.fetch_rows(a.isoformat(), b.isoformat(), env, tok=tok)
            _, prev = search.fetch_rows(pa.isoformat(), pb.isoformat(), env, tok=tok)
    except Exception as e:
        return None, ['## Search loop', '', f'Could not read Search Console: {type(e).__name__}: {e}']
    L = search_weekly(cur, prev)
    if os.path.isdir(dist):
        try:
            L += ['', search.section(cur, search.site_pages(dist), 'weekly').replace('## ', '### ', 1)]
        except Exception as e:
            L += ['', f'Title and link recommendations failed: {type(e).__name__}: {e}']
    return cur, L


# ---- loop 5: voice -------------------------------------------------------------------------------------------------

def inter(c):
    return sum(num(c.get(k)) for k in ('likes', 'reposts', 'replies', 'quotes'))


def load_snapshot(state):
    """Records of the newest metrics snapshot (metrics/<date>.json), or []. 'counts' here are the numbers at one week old
    (metrics.prepare), so old and new posts compare fairly; a post without them has none."""
    files = sorted(glob.glob(os.path.join(state, 'metrics', '20*.json')))
    return [{**r, 'counts': r.get('week1')} for r in json.load(open(files[-1]))] if files else []


def voice_loop(recs):
    got = [r for r in recs if r.get('counts')]
    L = ['## Voice loop: what performed, as proposed rule changes', '']
    if not got:
        return L + ['No sent posts with counts yet, so nothing to learn from.']
    base = {pl: _med([inter(r['counts']) for r in got if r['platform'] == pl]) for pl in {r['platform'] for r in got}}
    groups = collections.defaultdict(list)
    for r in got:
        when = r.get('scheduled', '')
        extra = []
        if len(when) >= 13:
            d = dt.datetime.fromisoformat(when)
            extra = [('hour_utc', f'{d:%H}:00'), ('weekday', f'{d:%a}')]
        for k, v in [kv for kv in improve.group_labels(r.get('labels', {})) if kv[0] != 'hook'] + extra:   # 'hook' = old, unreliable label
            groups[(r['platform'], k, v)].append(inter(r['counts']))
    ahead, behind, small = [], [], 0
    for (pl, k, v), vals in sorted(groups.items()):
        if len(vals) < MIN_GROUP or not base[pl]:
            small += 1
            continue
        m = _med(vals)
        if m >= LIFT * base[pl]:
            ahead.append((pl, k, v, len(vals), m, base[pl]))
        elif m * LIFT <= base[pl]:
            behind.append((pl, k, v, len(vals), m, base[pl]))
    L += [f'{len(got)} posts with counts; {small} label groups have fewer than {MIN_GROUP} posts (or no platform baseline) and are '
          'noise, so they are not used.', '']
    L += ['### Proposed rule changes (the founder decides; once he approves one it is written into the guide in the same pass)', '']
    if not ahead and not behind:
        L.append('No group is far enough from its platform median with enough posts. No rule change proposed.')
    for pl, k, v, n, m, b in ahead:
        L.append(f'- **Lean into** `{k}={v}` on {pl}: median {m:g} interactions over {n} posts against a platform median of {b:g}. '
                 'Proposed: say so in `tools/reader_sim/NEWCOMER-WRITING.md` (post wording) or `distribution/VOICE.md` (voice), and '
                 'give the posts reviewer brief (`tools/distribute/brief-posts.md`) the same line. Changing VOICE.md or WRITING-STANDARD.md '
                 'needs a reviewer-eval run first (AGENTS.md).')
    for pl, k, v, n, m, b in behind:
        L.append(f'- **Use less** `{k}={v}` on {pl}: median {m:g} over {n} posts against {b:g}. Same files as above.')
    tube = [r for r in recs if r.get('yt')]
    L += ['', '### Video watch time (YouTube Analytics)', '']
    if not tube:
        L.append('No YouTube numbers in the snapshot.')
    else:
        rows = [(r['post'], r['yt'].get('views'), r['yt'].get('avg_seconds')) for r in tube if r['yt'].get('avg_seconds') is not None]
        L += [f'- {p}: {v} views, {int(a)} s average watched' for p, v, a in sorted(rows, key=lambda x: -(x[2] or 0))[:10]]
        L.append(f'{len(rows)} videos with watch time' + noise(len(rows), MIN_GROUP) + '. Longer average watch time points to the opening that '
                 'held readers; compare the top and bottom openings by hand before proposing a rule.')
    return L + ['', FOOT]


# ---- language loop -------------------------------------------------------------------------------------------------

def lang_of(path):
    m = LANG_RE.match(path or '')
    return m.group(1).lower() if m else 'en'


def language_loop(cur, prev, translated=None):
    """cur, prev: GoatCounter answers {'pages': [(path, n)], 'countries': [(name, n)] or None, 'total': n}."""
    def tally(gc):
        t = collections.Counter()
        for p, n in gc['pages']:
            t[lang_of(p)] += n
        return t
    a, b = tally(cur), tally(prev)
    L = ['## Language loop: visitors by page language', '',
         'GoatCounter lists the 100 busiest pages, so these are page-views by language of the page, counted from those pages.', '',
         '| Language | Last 28 days | 28 days before |', '|---|---:|---:|']
    for lg in sorted(set(a) | set(b), key=lambda x: -a.get(x, 0)):
        L.append(f'| {lg} | {a.get(lg, 0):,}{noise(a.get(lg, 0), MIN_VISITORS)} | {b.get(lg, 0):,} |')
    tot = sum(a.values())
    if tot:
        L.append('')
        L.append(f'Non-English share: {100 * (tot - a.get("en", 0)) / tot:.1f}% of {tot:,}.')
    L += ['', '### Countries', '']
    if cur.get('countries') is None:
        L.append('Countries not available this run.')
    else:
        L += [f'- {n}: {c:,}' for n, c in cur['countries'][:10]]
    L += ['', '### Recommendation prompts', '',
          '- A language with real visitors (10 or more) and a translated page that fails or holds under review: raise it in the translation '
          'thread first (translations/README.md).',
          '- A country with many visitors and no page in its language: a candidate for the next language, to be decided by the founder.',
          '- Counts under 10 are noise; do not add or drop a language on them.', '', FOOT]
    return L


# ---- sim check -----------------------------------------------------------------------------------------------------

def spearman(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    rx, ry = ranks(xs), ranks(ys)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    sx = sum((a - mx) ** 2 for a in rx) ** .5
    sy = sum((b - my) ** 2 for b in ry) ** .5
    return None if not sx or not sy else sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / (sx * sy)


def sim_check(comp, recs, page_visitors):
    """comp: content/comprehension.json; recs: metrics records; page_visitors: {path: visitors}."""
    L = ['## Simulated-reader check: do the simulated reads match real results?', '',
         'Read-only. It tells us whether the gate\'s read predicts real behavior; it never reopens a text that already passed its rounds '
         '(founder, Dec 26). With fewer than 8 texts the answer is "not enough to say".', '']
    entries = list(comp.values())
    posts = [e for e in entries if e.get('kind') == 'post']
    xs, ys, by_level = [], [], collections.defaultdict(list)
    for r in recs:
        if not r.get('counts'):
            continue
        hit = [e for e in posts if r['post'] and r['post'] in e.get('id', '')]
        if not hit:
            continue
        e = hit[0]
        v = inter(r['counts'])
        by_level[e.get('level') or 'none'].append(v)
        if e.get('readers_ok') is not None:
            xs.append(e['readers_ok'])
            ys.append(v)
    L += ['### Posts: gate level against real interactions', '']
    if not by_level:
        L.append('No posts could be matched to a gate record yet.')
    else:
        L += ['| Gate level | Posts | Median interactions |', '|---|---:|---:|']
        L += [f'| {k} | {len(v)}{noise(len(v), MIN_GROUP)} | {_med(v):g} |' for k, v in sorted(by_level.items())]
    rho = spearman(xs, ys) if len(xs) >= MIN_GROUP else None
    L.append('')
    L.append(f'Readers who said it back (of 6) against interactions: n={len(xs)}, ' +
             (f'rank correlation {rho:+.2f}.' if rho is not None else 'not enough to say.'))
    px, py, rows = [], [], []
    for e in entries:
        if e.get('kind') == 'study_finding' and e.get('readers_ok') is not None:
            slug = e['id'].split(':')[0]
            n = page_visitors.get(f'/research/{slug}/')
            if n is not None:
                px.append(e['readers_ok'])
                py.append(n)
                rows.append((slug, e['readers_ok'], n))
    L += ['', '### Study findings: readers who said it back against real visitors to the page', '']
    L += [f'- {s}: {ok} of 6, {n:,} visitors' for s, ok, n in sorted(rows, key=lambda r: -r[2])[:10]] or ['No study page matched (GoatCounter not connected or no records).']
    rho = spearman(px, py) if len(px) >= MIN_GROUP else None
    L.append('')
    L.append(f'n={len(px)}, ' + (f'rank correlation {rho:+.2f}.' if rho is not None else 'not enough to say.') +
             ' Visitors also depend on release date, channel and search, so a weak match does not mean the read is wrong.')
    L += ['', '### How to use it', '',
          '- A strong, repeated match (|rank correlation| over 0.4 with 20 or more texts) supports the gate\'s bar; a near-zero one is a '
          'reason to ask the founder whether the simulated reads still earn their cost.',
          '- Texts that scored low and still did well are examples for NEWCOMER-WRITING.md, proposed to the founder, not applied.', '', FOOT]
    return L


# ---- demand loop ---------------------------------------------------------------------------------------------------

def demand_loop(studies, page_visitors, gsc_rows):
    imp = collections.Counter()
    clk = collections.Counter()
    for _q, page, c, i, _p in gsc_rows or []:
        path = re.sub(r'^https?://[^/]+', '', page)
        imp[path] += i
        clk[path] += c
    L = ['## Study-demand loop: which studies and questions draw readers', '',
         'A reading list for choosing what to study next. Search demand never selects research or changes a finding '
         '(operating rules 8); a question goes through the idea intake and the usual challenge note like any other.', '']
    rows = []
    for s in studies:
        p = f'/research/{s["slug"]}/'
        rows.append((page_visitors.get(p, 0), imp.get(p, 0), clk.get(p, 0), s['slug'], s.get('territory') or ''))
    rows.sort(reverse=True)
    L += ['### Published studies', '', '| Study | Visitors | Search impressions | Search clicks |', '|---|---:|---:|---:|']
    L += [f'| {slug}{noise(v, MIN_VISITORS)} | {v:,} | {i:,} | {c:,} |' for v, i, c, slug, _t in rows[:15]]
    terr = collections.defaultdict(lambda: [0, 0, 0])
    for v, i, c, _s, t in rows:
        terr[t or 'other'][0] += 1
        terr[t or 'other'][1] += v
        terr[t or 'other'][2] += i
    L += ['', '### By territory', '', '| Territory | Studies | Visitors | Impressions |', '|---|---:|---:|---:|']
    L += [f'| {t} | {n} | {v:,} | {i:,} |' for t, (n, v, i) in sorted(terr.items(), key=lambda x: -x[1][1])]
    q = sorted(((page_visitors.get(p, 0), p) for p in page_visitors if p.startswith('/questions/') and p != '/questions/'), reverse=True)[:10]
    L += ['', '### Question pages', '']
    L += [f'- {p}: {v:,} visitors' for v, p in q] or ['None in the top 100 pages yet.']
    L += ['', '### Recommendation prompts', '',
          '- A territory with high visitors and few studies: offer the studies workstream a look at its open questions (idea intake), '
          'under the usual ROI method.',
          '- A study with impressions but few visitors: the title and description loop (search loop) covers it, not a new study.',
          '- Searches no study answers are listed by the search report as a reading list only.', '', FOOT]
    return L


# ---- running -------------------------------------------------------------------------------------------------------

def gc_windows(env, today):
    import readers
    token = env.get('GOATCOUNTER_API_TOKEN', '').strip()
    if not token:
        return None, None
    code = json.load(open(os.path.join(ROOT, 'site.json'))).get('goatcounter') or 'theeconomicnode'
    a = readers.goatcounter(code, token, (today - dt.timedelta(days=28)).isoformat(), today.isoformat())
    b = readers.goatcounter(code, token, (today - dt.timedelta(days=56)).isoformat(), (today - dt.timedelta(days=28)).isoformat())
    return a, b


def run(state, dist, loops, env=os.environ, today=None):
    today = today or dt.date.today()
    out = {}
    rows = None
    if 'search' in loops or 'demand' in loops:
        rows, L = run_search(state, dist, env, today=today)
        if 'search' in loops:
            out['search'] = L
    gc, gc_prev = (None, None)
    if loops & {'language', 'sim', 'demand'}:
        try:
            gc, gc_prev = gc_windows(env, today)
        except Exception as e:
            out['_gc_error'] = [f'GoatCounter failed: {type(e).__name__}: {e}']
    nc = ['', 'Not connected: GOATCOUNTER_API_TOKEN is not set for this workflow.']
    visitors = dict(gc['pages']) if gc else {}
    recs = load_snapshot(state) if loops & {'voice', 'sim'} else []
    if 'voice' in loops:
        out['voice'] = voice_loop(recs)
    if 'language' in loops:
        out['language'] = language_loop(gc, gc_prev) if gc else ['## Language loop'] + nc
    if 'sim' in loops:
        comp = json.load(open(os.path.join(ROOT, 'content', 'comprehension.json')))
        out['sim'] = sim_check(comp, recs, visitors)
    if 'demand' in loops:
        studies = [s for s in json.load(open(os.path.join(ROOT, 'studies.json')))['studies'] if s.get('published') and s.get('slug')]
        out['demand'] = demand_loop(studies, visitors, rows) if gc or rows else ['## Study-demand loop'] + nc
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    ap.add_argument('--dist', default=os.path.join(ROOT, 'dist'))
    ap.add_argument('--loop', default='all')
    a = ap.parse_args(argv)
    loops = {'search', 'voice', 'language', 'sim', 'demand'} if a.loop == 'all' else set(a.loop.split(','))
    res = run(a.state, a.dist, loops)
    day = dt.date.today().isoformat()
    text = f'# Feedback loops, {day}\n\n' + '\n\n'.join('\n'.join(v) for k, v in res.items()) + '\n'
    out = os.path.join(a.state, 'monitor', 'loops', f'{day}.md')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(text)
    print(text)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

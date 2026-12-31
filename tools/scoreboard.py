#!/usr/bin/env python3
"""
scoreboard.py: builds and checks the public track-record page (content/track-record.html) from scoreboard.json.

  python3 tools/scoreboard.py            write content/track-record.html
  python3 tools/scoreboard.py --check    check scoreboard.json against studies.json and protocol-ledger/, and
                                         that content/track-record.html is the current build (no write)

Rules (founder brief, December 27, 2026):
- An entry is a test whose expectation and scoring rule sit in a frozen protocol, written before its result was known.
  Checks, sensitivities, descriptive tables and measurement choices are not entries.
- Misses and unsettled results appear exactly as hits do. There is no single hit rate on the page: only counts.
- Dates come from protocol-ledger/freezes.csv (frozen time, Bitcoin block, whether the stamp preceded the run).
- Entries are append-only. An outcome is added, never substituted; a later change is a dated note beside the entry.
- Forward expectations ("forward" list) must name a frozen file whose SHA-256 is in protocol-ledger/ledger.csv, with a
  block time earlier than the date its data first exist. None is registered yet.
- The page names no internal study code, protocol name or hash.
"""
import csv, html, json, os, re, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'scoreboard.json')
OUT = os.path.join(ROOT, 'content', 'track-record.html')
RESULTS = {'held': 'Held up', 'missed': 'Did not hold', 'unsettled': 'Not settled'}
INTERNAL = re.compile(r'\b(P0?\d{2,3}[a-z]?|PF\d+|F\d{2,3}|#\d+|E[1-4]|H[1-4]b?|T[1-6]|A[12])\b')


def load():
    return json.load(open(DATA)), json.load(open(os.path.join(ROOT, 'studies.json')))


def freezes():
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'protocol-ledger', 'freezes.csv'))))
    return {r['sha256'][:8]: r for r in rows}


def ledger():
    return {r['sha256']: r for r in csv.DictReader(open(os.path.join(ROOT, 'protocol-ledger', 'ledger.csv')))}


def us_date(s):
    return datetime.strptime(s[:10], '%Y-%m-%d').strftime('%b %-d, %Y')


def resolve(e, d, fz):
    """Merge study-level defaults with entry overrides; return a flat row."""
    s = dict(d['studies'][e['study']])
    s.update({k: e[k] for k in ('freeze', 'data', 'freeze_note', 'frozen_utc') if k in e})
    if s.get('backing_manual'):
        frozen = s['frozen_utc']
        when = s.get('when_manual', 'before')
        backing = s['backing_manual']
    elif s.get('freeze'):
        r = fz[s['freeze']]
        frozen = r['frozen_utc'][:10]
        block = int(r['bitcoin_block'])
        when = r['stamp_vs_run']
        bt = us_date(r['block_time_utc'])
        if when == 'before':
            backing = s.get('stamped_what', 'Stamped') + ' on Bitcoin (block {:,}, {}) before the run.'.format(block, bt)
        elif when == 'unknown':
            backing = 'Our own record. The Bitcoin stamp (block {:,}, {}) came before the test was scored but after data collection had begun, so we do not count it as stamped before the run.'.format(block, bt)
        else:
            backing = 'Our own record. The Bitcoin stamp (block {:,}, {}) came after the run.'.format(block, bt)
    else:
        frozen = s['frozen_utc']
        when = 'before'
        backing = 'Stamped on Bitcoin before the run (proof in the study files).'
    return dict(frozen=frozen, backing=backing, when=when, data=s['data'], note=s.get('freeze_note', ''))


def rows(d, reg):
    fz = freezes()
    titles = {x['slug']: x['title'] for x in reg['studies']}
    out = []
    for e in d['entries']:
        r = resolve(e, d, fz)
        r.update(e)
        r['title'] = titles[e['study']]
        out.append(r)
    out.sort(key=lambda r: r['frozen'])  # stable: keeps file order inside a date
    return out


def esc(t):
    return html.escape(t, quote=False)


DATA_TAGS = {
    'fresh': 'Data we had not examined when the file was frozen.',
    'holdout': 'Chosen after exploring part of the data; scored on a separate part.',
    'mixed': 'Chosen after exploring a 1% sample; scored on the full history, including that sample.',
    'explored': 'Data we had already explored.',
    'followup': 'Written after we saw the first result of this study, on data we had already explored.',
    'fresh_followup': 'Data we had not examined when the file was frozen. The comparison was set after the first result of this study.',
}


PART_LABELS = {
    'followup': 'second test, after the first result',
    'fresh_followup': 'third test, on new data',
}


def part_label(r, first):
    """Short label that tells apart two frozen files of the same study."""
    return PART_LABELS.get(r['data'], 'first test' if first else 'another test')


def kind(r):
    """Exclusive test kinds for the split of the counts (no percentages)."""
    if r['when'] == 'unknown':
        return 'unknown'
    if r['when'] != 'before':
        return 'late'
    return {'fresh': 'fresh', 'holdout': 'holdout', 'mixed': 'mixed'}.get(r['data'], 'explored')


def build():
    d, reg = load()
    rs = rows(d, reg)
    n = collections_count(rs)
    total = len(rs)
    nstudies = len({r['study'] for r in rs})
    notes, seen = [], set()
    for r in rs:
        k = (r['study'], r['note'])
        if r['note'] and k not in seen:
            seen.add(k)
            notes.append(r)
    p = []
    p.append('<!--{"title":"Our track record","description":"The expectations we froze before testing, what happened, and whether the data had been explored first. Misses are listed like hits.","path":"/track-record/","nav":"methods","seo_title":"Our Bitcoin research track record | The Economic Node"}-->')
    p.append('<h1>Our track record</h1>')
    p.append('<p class="lede">We write down what we expect and how we will score it before the scoring test. Where we had already looked at some of the data, this page says so. Misses are listed like hits.</p>')
    p.append('<p class="tr-sum"><b>So far: {} expectations from {} studies. {} held up, {} did not hold, {} are not settled.</b></p>'.format(
        total, nstudies, n['held'], n['missed'], n['unsettled']))
    p.append('<p><b>Not every line is a test on data we had not examined.</b> Some expectations were written after we had already explored the same data, and some Bitcoin stamps came after the run. The heading above each group says which. The split below shows the counts by kind of test.</p>')
    KINDS = [('fresh', 'Stamped before the run, on data we had not examined'),
             ('holdout', 'Stamped before the run, chosen after exploring part of the data and scored on a separate part'),
             ('explored', 'Stamped before the run, but on data we had already explored (a second scan of the same data)'),
             ('mixed', 'Protocol stamped before the run, chosen after exploring a 1% sample and scored on the full history, that sample included'),
             ('late', 'Frozen in our own record, with the Bitcoin stamp after the run'),
             ('unknown', 'Frozen in our own record, with a Bitcoin stamp made before the scoring but after data collection had begun')]
    p.append('<ul>')
    for k, label in KINDS:
        c = collections_count([r for r in rs if kind(r) == k])
        p.append('<li>{}: {} {} ({} held up, {} did not hold, {} not settled)</li>'.format(esc(label), sum(c.values()), 'expectation' if sum(c.values()) == 1 else 'expectations', c['held'], c['missed'], c['unsettled']))
    p.append('</ul>')
    p.append('<p>These counts are not a score of how good our judgement is. Some expectations were easy to meet and some were hard, and a few are close calls. Read the lines, not the totals.</p>')
    p.append('<h2>How to read this</h2><ul>')
    p.append('<li><b>What counts.</b> A frozen file is a copy we set aside, with a fingerprint, before the test is run. We list the scored expectations: each hypothesis a frozen file gave its own scoring rule and that one of our published studies reports as a verdict. That includes ones that repeat earlier work (the first test in the currencies study) and ones that probe a side question (removing the very largest coins). We do not turn measurement choices, checks or sensitivity runs into predictions after the fact; the list at the end shows what we left out, study by study.</li>')
    p.append('<li><b>Hits and misses look the same.</b> Every line has the same layout.</li>')
    p.append('<li><b>Three things to look for under each heading.</b> (1) <em>Data we had not examined:</em> our team had not examined the observations used for the test when the file was frozen. (2) <em>Data we had already explored:</em> we had looked at these data first, so the expectation was written after exploratory work and is a weaker test. Some tests were chosen after exploring one part of the history and scored on a separate part; the heading says so. (3) <em>Stamp after the run:</em> a Bitcoin stamp (a fingerprint of the file, recorded in the public Bitcoin record; the file itself is not stored there) lets anyone verify that this exact file matches a commitment included in the cited block. It does not show when we first looked at the data or when we ran the test. We call a stamp "before" or "after" the run by comparing the time of the block that holds it with the time of the first scoring run we recorded; the stamp itself does not prove when that run started. Where the stamp came after the run, the date rests on our own record, and the heading says so. Where we did not record when the run started, we call the order not established.</li>')
    p.append('<li><b>Rule fixed before the scoring run.</b> Each rule was written into the frozen file before the run that scored it. For some, we had already seen an earlier result: those headings say so.</li>')
    p.append('<li><b>Likely range.</b> Every measured number is an estimate. Its likely range is the band of values the data leave plausible for that estimate. It is not the spread of individual cases. A narrow range means a firmer estimate.</li>')
    p.append('<li><b>Not settled</b> means our rule was not met either way. We do not round it up or down.</li>')
    p.append('<li><b>Terms.</b> "Round in bitcoin" means an exact multiple of a stated unit, such as 0.00001 bitcoin. "Round in dollars" means within 1% of $1, $2, $2.50 or $5 times a power of ten, net of what chance would give. A "sat" is one hundred-millionth of a bitcoin. A fee rate in sat/vB is sats paid per virtual byte of transaction size. The "difficulty reset" is the rule that retunes mining difficulty about every two weeks.</li></ul>')
    p.append('<h2>Studies on this page</h2><ul>')
    seen_i = set()
    for r in rs:
        if r['study'] in seen_i:
            continue
        seen_i.add(r['study'])
        c = [x for x in rs if x['study'] == r['study']]
        p.append('<li><a href="#{}">{}</a> ({} {})</li>'.format(r['study'], esc(r['title']), len(c), 'expectation' if len(c) == 1 else 'expectations'))
    p.append('</ul>')
    p.append('<h2>The record</h2>')
    p.append('<p>Oldest first by the date each file was frozen. Under each heading, every line gives what we expected, the rule fixed before the scoring run, and what happened.</p>')
    groups = []
    for r in rs:
        k = (r['study'], r['frozen'], r['backing'], r['data'])
        if not groups or groups[-1][0] != k:
            groups.append((k, []))
        groups[-1][1].append(r)
    used = set()
    ns = {x['study']: x for x in d.get('not_scored', [])}
    last_group = {}
    for i, (k, g) in enumerate(groups):
        last_group[k[0]] = i
    for i, (k, g) in enumerate(groups):
        r0 = g[0]
        aid = r0['study'] if r0['study'] not in used else r0['study'] + '-' + r0['frozen']
        while aid in used:
            aid += '-b'
        used.add(aid)
        multi = sum(1 for kk, _ in groups if kk[0] == r0['study']) > 1
        first = all(kk[0] != r0['study'] for kk, _ in groups[:i])
        tail = ' <small>({}, {})</small>'.format(esc(part_label(r0, first)), esc(us_date(r0['frozen']))) if multi else ''
        p.append('<h3 id="{}"><a href="/research/{}/">{}</a>{}</h3>'.format(aid, r0['study'], esc(r0['title']), tail))
        p.append('<p><small>Frozen {}. {} {}</small></p>'.format(esc(us_date(r0['frozen'])), esc(r0['backing']), esc(DATA_TAGS[r0['data']])))
        p.append('<ul class="tr-list">')
        for r in g:
            p.append('<li><p><b>{}.</b> <em>Expected:</em> {}</p><p><em>Rule fixed before the scoring run:</em> {}</p><p><em>What happened:</em> {}</p></li>'.format(
                esc(r.get('label') or RESULTS[r['result']]), esc(r['expected']), esc(r['rule']), esc(r['happened'])))
        p.append('</ul>')
        if r0['study'] in ns and last_group[r0['study']] == i:
            p.append('<p><small>{}</small></p>'.format(esc(ns[r0['study']]['text'])))
    p.append('<h2>Notes on the dates</h2><dl class="topics">')
    by_study, order = {}, []
    for r in notes:
        if r['study'] not in by_study:
            by_study[r['study']] = []
            order.append(r['study'])
        by_study[r['study']].append(r)
    for sl in order:
        g = by_study[sl]
        p.append('<dt><a href="/research/{}/">{}</a></dt>'.format(sl, esc(g[0]['title'])))
        for j, r in enumerate(g):
            lead = '<b>{}.</b> '.format(esc(part_label(r, j == 0).capitalize())) if len(g) > 1 else ''
            p.append('<dd>{}{}</dd>'.format(lead, esc(r['note'])))
    p.append('</dl>')
    p.append('<h2>What we leave out</h2><ul>')
    for k in d['excluded_kinds']:
        p.append('<li>' + esc(k) + '</li>')
    p.append('</ul>')
    p.append('<p>Study by study, from each study\'s own account of its frozen tests:</p><dl class="topics">')
    titles = {x['slug']: x['title'] for x in reg['studies']}
    for c in d['crosswalk']:
        p.append('<dt><a href="/research/{}/">{}</a></dt><dd>{}</dd>'.format(c['study'], esc(titles[c['study']]), esc(c['text'])))
    p.append('</dl>')
    if d.get('unmapped_freezes'):
        p.append('<p>' + esc(d['unmapped_freezes']) + '</p>')
    p.append('<h2>Exploratory work</h2>')
    if d.get('exploratory'):
        p.append('<p>These studies look for patterns and set no expectation first. They are listed here so nobody mistakes them for predictions.</p><ul>')
        for x in d['exploratory']:
            p.append('<li><a href="/research/{}/">{}</a></li>'.format(x['study'], esc(x['title'])))
        p.append('</ul>')
    else:
        p.append('<p>Every study starts with a look at a small sample of the data to see what is there. That is exploration, not prediction. Some expectations on this page were written after exploratory work; those entries say so. No exploratory result is counted as a prediction. Where an entry says the data were not examined, that means the observations used to score it, not the whole study. No published study so far is exploration only.</p>')
    p.append('<h2>Registered in advance, awaiting results</h2>')
    if d.get('forward'):
        p.append('<div class="tbl"><table class="tr-table"><thead><tr><th scope="col">Registered</th><th scope="col">What we expect</th><th scope="col">The rule we set first</th><th scope="col">Data first exist</th><th scope="col">Status</th></tr></thead><tbody>')
        for f in d['forward']:
            p.append('<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>'.format(esc(us_date(f['registered'])), esc(f['expected']), esc(f['rule']), esc(us_date(f['data_from'])), esc(f.get('status', 'Waiting for data'))))
        p.append('</tbody></table></div>')
    else:
        p.append('<p>None currently. When we register one, we will freeze its wording and scoring rule and stamp the file on Bitcoin, then list it here as waiting for results. This happens before the data it concerns are examined. The frozen wording and scoring rule are kept unchanged, and the result is added when the test is run.</p>')
    p.append('<h2>If something changes later</h2>')
    p.append('<p>A correction to a study is listed on our <a href="/corrections/">corrections page</a>. If a correction or a later study changes how a result here should be read, we add a dated note beside the line and leave the line as it was. To check a date yourself, see <a href="/verify/">how to check a file came from us</a>. To challenge a result, use <a href="/challenge/">challenge our research</a>.</p>')
    return '\n'.join(p) + '\n'


def collections_count(rs):
    n = {'held': 0, 'missed': 0, 'unsettled': 0}
    for r in rs:
        n[r['result']] += 1
    return n


def check():
    d, reg = load()
    errs = []
    slugs = {s['slug'] for s in reg['studies'] if s.get('published')}
    fz, led = freezes(), ledger()
    for slug in d['studies']:
        if slug not in slugs:
            errs.append('study not published: ' + slug)
    for i, e in enumerate(d['entries']):
        if e['study'] not in d['studies']:
            errs.append('entry %d: study has no freeze record' % i)
        if e['result'] not in RESULTS:
            errs.append('entry %d: bad result' % i)
        for k in ('expected', 'rule', 'happened'):
            if not e.get(k) or INTERNAL.search(e[k]):
                errs.append('entry %d: %s missing or has an internal label' % (i, k))
    for slug, s in d['studies'].items():
        if s.get('freeze') and s['freeze'] not in fz:
            errs.append('freeze not in freezes.csv: ' + s['freeze'])
        if s['data'] not in DATA_TAGS:
            errs.append('bad data tag: ' + slug)
    for e in d['entries']:
        if e.get('data') and e['data'] not in DATA_TAGS:
            errs.append('bad data tag in entry')
        f = e.get('freeze')
        if f and f not in fz:
            errs.append('freeze not in freezes.csv: ' + f)
    for f in d.get('forward', []):
        full = [k for k in led if k == f.get('sha256')]
        if not full:
            errs.append('forward entry: frozen file is not in the ledger')
        elif led[full[0]]['block_time_utc'][:10] >= f['data_from']:
            errs.append('forward entry: stamp is not earlier than the data')
    if not errs:
        try:
            if open(OUT).read() != build():
                errs.append('content/track-record.html is out of date: run python3 tools/scoreboard.py')
        except FileNotFoundError:
            errs.append('content/track-record.html missing')
    return errs


if __name__ == '__main__':
    if '--check' in sys.argv:
        e = check()
        print('\n'.join(e) if e else 'scoreboard: ok')
        sys.exit(1 if e else 0)
    open(OUT, 'w').write(build())
    print('wrote', OUT)

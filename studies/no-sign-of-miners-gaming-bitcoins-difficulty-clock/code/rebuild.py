#!/usr/bin/env python3
"""Rebuild every published table and chart of the study "Bitcoin miners show no sign of gaming the difficulty clock".

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/resultsf19.json, the output of the frozen analysis code/studyf19.py exactly as the confirmation run wrote
   it (even difficulty periods), and data/exploration-odd.json, the same code's output on the exploration half (odd
   periods), disclosed before the run.
2. Writes the tables: tests.csv (the two tests set in advance, both halves), eras.csv (descriptive era means),
   phase.csv (the average 14-day profile) and periods.csv (every confirmation period's values).
3. Draws thresholds.svg (key chart: each estimate as a share of the smallest meaningful effect), phase.svg (the
   two-week profile) and eras.svg (the timestamp measure by era against the 600-second bar). The page versions are
   drawn by the page generator from the same functions.
Standard library only; no network, no randomness, fixed number formatting.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node.'

CLASSES = (('simple1', 'One coin in, one or two out'), ('simple', 'Two coins in, one or two out'),
           ('multi_in', 'Three or more in, two out'), ('consolidation', 'Three or more in, one out'),
           ('batch', 'Ten or more out'), ('other', 'Other shapes'))
TEST_LABEL = {'H1': 'Quiet days vs fee-spike days, all transactions (spread-scaled test)',
              'H2_calm': 'Older vs newer address type, quiet days, one-coin sends',
              'H2_rising': 'Older vs newer address type, rising-fee days, one-coin sends',
              'H2_diff': 'Quiet-day minus rising-day address-type ratio',
              'H3': 'Share of quiet-day excess in round-sat or whole-rate fees',
              'H4': 'Share of quiet-day excess in the 20 frozen repeated fee pairs'}
OUTCOME = {'H1': 'H1', 'H2_calm': 'H2', 'H2_rising': 'H2', 'H2_diff': 'H2', 'H3': 'H3', 'H4': 'H4'}


def load(path=DATA):
    return json.load(open(path, encoding='utf-8'))


def head(s, W, H, title, desc, th, bare, ids):
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
             + ('' if bare else f' aria-labelledby="{ids[0]} {ids[1]}"') + '>'
             + ('' if bare else f'<title id="{ids[0]}">{title}</title><desc id="{ids[1]}">{desc}</desc>'))
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')


def titles(s, title, sub, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {FONT} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(60)}" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{sub}</text>')


def foot(s, H, note, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{note}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'



def load():
    return (json.load(open(os.path.join(DATA, 'resultsf19.json'), encoding='utf-8')),
            json.load(open(os.path.join(DATA, 'exploration-odd.json'), encoding='utf-8')))


pct = lambda v: 100 * (math.exp(v) - 1)   # log ratio -> percent slower
m = lambda s: s.replace('-', '\u2212')   # minus sign in chart text


def gauge_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Estimates as a share of the smallest meaningful effect: rows [(label, share, lo, hi, text, highlight)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(10); RH = z(66); H = T + len(rows) * RH + z(44) + (0 if bare else z(26))
    L, R = 16, z(24); vmin, vmax = -70, 110
    x = lambda v: L + (W - L - R) * (min(max(v, vmin), vmax) - vmin) / (vmax - vmin)
    s = []; head(s, W, H, title, desc, th, bare, ('tg', 'dg')); titles(s, title, sub, th, z, bare)
    bottom = T + len(rows) * RH
    for g in (-50, 0, 50, 100):
        s.append(f'<line x1="{x(g):.1f}" x2="{x(g):.1f}" y1="{T}" y2="{bottom}" stroke="{th["grid"]}" stroke-opacity="{0.9 if g in (0, 100) else 0.3}" stroke-width="1"'
                 + (' stroke-dasharray="4 3"' if g == 100 else '') + '/>')
        s.append(f'<text x="{x(g):.1f}" y="{bottom + z(20)}" text-anchor="middle" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{g}%</text>')
    s.append(f'<text x="{x(100) - 6:.1f}" y="{bottom + z(38)}" text-anchor="end" {FONT} font-size="{z(13)}" fill="{th["muted"]}">100% = smallest meaningful effect</text>')
    for i, (lab, p, lo, hi, txt, hiv) in enumerate(rows):
        ty = T + i * RH + z(18); cy = ty + z(24)
        s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(15)}" fill="{th["ink"]}"><tspan font-weight="650">{lab}:</tspan> {txt}</text>')
        col = th['c0' if hiv else 'c1']; op = '' if hiv else ' opacity="0.7"'
        s.append(f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{cy}" y2="{cy}" stroke="{col}" stroke-width="{max(2, z(3))}" stroke-linecap="round"{op}/>')
        s.append(f'<circle cx="{x(p):.1f}" cy="{cy}" r="{z(7)}" fill="{col}" stroke="{th["bg"] or "none"}" stroke-width="2"{op}/>')
    return foot(s, H, note or 'Periods 16–485 (Dec 30, 2009 to Dec 12, 2026). Lines: 95% intervals. ' + SRC, th, z, bare)


def phase_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Average distance from the period's trend for each one-day window: rows [(day, percent)]; dashed line at +5%."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(20); PH = z(210); H = T + PH + z(44) + (0 if bare else z(26))
    L, R = z(46), z(20); vmin, vmax = -6, 6; n = len(rows)
    xs = lambda i: L + (W - L - R) * (i + 0.5) / n
    ys = lambda v: T + PH * (vmax - v) / (vmax - vmin)
    s = []; head(s, W, H, title, desc, th, bare, ('tp', 'dp')); titles(s, title, sub, th, z, bare)
    for g in (-5, 0, 5):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{ys(g):.1f}" y2="{ys(g):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.9 if g == 5 else 0.5 if g == 0 else 0.3}" stroke-width="1"'
                 + (' stroke-dasharray="4 3"' if g == 5 else '') + '/>')
        s.append(f'<text x="{L - 8}" y="{ys(g) + z(5):.1f}" text-anchor="end" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{g:+d}%</text>'.replace('+0%', '0%'))
    s.append(f'<text x="{W - R}" y="{ys(5) - z(8):.1f}" text-anchor="end" {FONT} font-size="{z(13)}" fill="{th["muted"]}">5% = the test&#8217;s bar, shown for scale</text>')
    pts = [(xs(i), ys(v)) for i, (_, v) in enumerate(rows)]
    s.append('<polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" fill="none" stroke="{th["c0"]}" stroke-width="{max(2, z(2.5))}"/>')
    for (a, b), (d, v) in zip(pts, rows):
        s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{z(4)}" fill="{th["c0"]}"/>')
        if d in (1, 7, 14):
            s.append(f'<text x="{a:.1f}" y="{T + PH + z(22)}" text-anchor="middle" {FONT} font-size="{z(14)}" fill="{th["muted"]}">Day {d}</text>')
    a, b = pts[-1]
    s.append(f'<text x="{a - 8:.1f}" y="{b - z(10):.1f}" text-anchor="end" {FONT} font-size="{z(14)}" font-weight="650" fill="{th["ink"]}">last day {rows[-1][1]:+.1f}%</text>')
    return foot(s, H, note or 'Above 0: slower than trend. Average of 235 periods. ' + SRC, th, z, bare)


def era_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Columns in seconds against a dashed bar at 600: rows [(era, seconds, periods)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(26); PH = z(200); H = T + PH + z(58) + (0 if bare else z(26))
    L, R = z(20), z(20); n = len(rows); slot = (W - L - R) / n; bw = slot * 0.5; vmax = 660
    y = lambda v: T + PH * (1 - max(v, 0) / vmax)
    s = []; head(s, W, H, title, desc, th, bare, ('te', 'de')); titles(s, title, sub, th, z, bare)
    s.append(f'<line x1="{L}" x2="{W - R}" y1="{T + PH}" y2="{T + PH}" stroke="{th["grid"]}" stroke-opacity="0.6" stroke-width="1"/>')
    s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(600):.1f}" y2="{y(600):.1f}" stroke="{th["grid"]}" stroke-opacity="0.9" stroke-width="1" stroke-dasharray="4 3"/>')
    s.append(f'<text x="{W - R}" y="{y(600) - 8:.1f}" text-anchor="end" {FONT} font-size="{z(13)}" fill="{th["muted"]}">600 seconds = smallest meaningful push</text>')
    for i, (e, v, k) in enumerate(rows):
        cx = L + slot * (i + 0.5)
        s.append(f'<rect x="{cx - bw / 2:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{T + PH - y(v):.1f}" rx="3" fill="{th["c0"]}"/>')
        s.append(f'<text x="{cx:.1f}" y="{y(v) - 8:.1f}" text-anchor="middle" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{v:.0f} s</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(22)}" text-anchor="middle" {FONT} font-size="{z(14)}" fill="{th["ink"]}">{e}</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(42)}" text-anchor="middle" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{k} periods</text>')
    return foot(s, H, note or 'Confirmation half. Era averages are descriptive, not tested. ' + SRC, th, z, bare)


# Chart titles and subtitles, shared with the page generator.
GAUGE_T = ('Both tests land well short of the bar', 'Each estimate as a share of the smallest effect worth reporting')
PHASE_T = ('No meaningful slowdown before the reset', 'Block times on each day of the two-week period, against its trend')
ERA_T = ('The timestamp shift by era, against the bar', 'Average forward shift of the period\'s last timestamp, seconds')
ERA_SHORT = {'Before 2013 (CPU/GPU)': 'To 2012', '2013-2017': '2013–17', '2018-2021': '2018–21', '2022-2026': '2022–26'}


def gauge_rows(r, x):
    h1t, h2t = r['H1']['threshold'], r['H2']['threshold']
    g = lambda v, t: 100 * v / t
    out = []
    for lab, d, hi in (('Confirmation', r, True), ('Exploration half', x, False)):
        a, b = d['H1'], d['H2']
        out.append((f'Slower last day, {lab.lower()}', g(a['estimate'], h1t), g(a['ci95'][0], h1t), g(a['ci95'][1], h1t),
                    m(f'{pct(a["estimate"]):+.1f}% ({pct(a["ci95"][0]):+.1f}% to {pct(a["ci95"][1]):+.1f}%)'), hi))
        out.append((f'Last timestamp pushed, {lab.lower()}', g(b['estimate'], h2t), g(b['ci95'][0], h2t), g(b['ci95'][1], h2t),
                    m(f'{b["estimate"]:+.0f} s ({b["ci95"][0]:+.0f} to {b["ci95"][1]:+.0f} s)'), hi))
    return [out[0], out[1], out[2], out[3]]


def phase_rows(r):
    return [(k + 1, pct(v)) for k, v in enumerate(r['phase_profile_descriptive'])]


def era_rows(r):
    return [(ERA_SHORT[k], v['H2_mean_s'], v['periods']) for k, v in r['by_era'].items()]


# Each chart says, inside the image, what it finds, what it measures, for which sample, and what its terms mean
# (founder, December 19, 2026: a chart is embedded and shared with no article around it). Text only; no number changes.
STANDALONE = {
    'thresholds.svg': ('No sign that Bitcoin miners made the next difficulty reset easier',
                       'Each estimate as a share of the smallest effect we set in advance as worth reporting (100% = an effect that matters). Lines are 95% intervals.',
                       'Bitcoin difficulty periods 16 to 485 (Dec 30, 2009 to Dec 12, 2026). Slower last day: blocks on a period\'s final day came slower than the period\'s trend. Last timestamp pushed: the final block\'s recorded time was later than expected. Confirmation: the half of the periods used for the test set in advance; exploration half: the other half, examined afterwards. Source: The Economic Node.'),
    'phase.svg': ('Bitcoin blocks did not slow meaningfully before a difficulty reset',
                  'How much slower (above 0) or faster each day of a two-week Bitcoin difficulty period came than the period\'s own trend',
                  'Average of 235 periods (the confirmation half, every other period from period 16 to 485, Dec 30, 2009 to Dec 12, 2026). The dashed 5% line is the smallest slowdown we set in advance as worth reporting. Source: The Economic Node.'),
    'eras.svg': ('In every era, Bitcoin\'s last block time was pushed far less than 600 seconds',
                 'Average forward shift of the last block\'s recorded time in each two-week Bitcoin difficulty period, in seconds, by era',
                 'Confirmation half of the periods. Era averages are descriptive, not tested. 600 seconds, the normal time between two blocks, is the smallest push we set in advance as worth reporting. Source: The Economic Node.'),
}


def restate_charts(out):
    sys.path.insert(0, HERE)
    import standalone
    for name, (t, sub, note) in STANDALONE.items():
        p = os.path.join(out, name)
        svg = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8').write(standalone.restate(svg, t, sub, note))


def main(out):
    os.makedirs(out, exist_ok=True)
    r, x = load()
    w = lambda name: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8'), lineterminator='\n')
    t = w('tests.csv')
    t.writerow(['test', 'half', 'periods', 'estimate', 'ci95_low', 'ci95_high', 'unit', 'threshold', 'outcome', 'mde80', 'rule'])
    rule = 'supported if estimate >= threshold and lower bound > 0; ruled out if upper bound < threshold; else inconclusive'
    for h, unit in (('H1', 'log ratio (last day vs trend, minus placebo)'), ('H2', 'seconds')):
        for half, d in (('even (confirmation)', r), ('odd (exploration, disclosed)', x)):
            v = d[h]
            t.writerow([h, half, d['periods'], f'{v["estimate"]:.6f}', f'{v["ci95"][0]:.6f}', f'{v["ci95"][1]:.6f}', unit, f'{v["threshold"]:.6f}', v['outcome'], f'{v["mde80"]:.6f}', rule])
    t = w('eras.csv')
    t.writerow(['era', 'half', 'periods', 'H1_mean_pct_slower', 'H2_mean_seconds', 'last12_mean_pct_slower'])
    for half, d in (('even (confirmation)', r), ('odd (exploration, disclosed)', x)):
        for k, v in d['by_era'].items():
            t.writerow([k, half, v['periods'], f'{pct(v["H1_mean"]):.2f}', f'{v["H2_mean_s"]:.1f}', f'{pct(v["last12_mean"]):.2f}'])
    t = w('phase.csv')
    t.writerow(['day_of_period', 'pct_vs_period_trend'])
    for d, v in phase_rows(r):
        t.writerow([d, f'{v:.3f}'])
    t = w('periods.csv')
    t.writerow(['period', 'first_height', 'D1_log_ratio', 'D2_seconds', 'last12_log_ratio', 'retarget_ratio'])
    for e, v in sorted(r['per_period'].items(), key=lambda kv: int(kv[0])):
        t.writerow([e, int(e) * 2016, f'{v["D1"]:.6f}', f'{v["D2"]:.3f}', f'{v["D12"]:.6f}', f'{v["ratio"]:.6f}'])
    del t
    gr = gauge_rows(r, x)
    open(os.path.join(out, 'thresholds.svg'), 'w', encoding='utf-8').write(gauge_svg(*GAUGE_T, gr,
        desc='; '.join(f'{lab}: {txt}, {p:.0f}% of the smallest meaningful effect' for lab, p, lo, hi, txt, _ in gr) + '.'))
    pr = phase_rows(r)
    open(os.path.join(out, 'phase.svg'), 'w', encoding='utf-8').write(phase_svg(*PHASE_T, pr,
        desc='Average distance from trend by day of the period: ' + ', '.join(f'day {d} {v:+.1f}%' for d, v in pr) + '.'))
    er = era_rows(r)
    open(os.path.join(out, 'eras.svg'), 'w', encoding='utf-8').write(era_svg(*ERA_T, er,
        desc='Average forward shift of the last timestamp by era: ' + '; '.join(f'{e} {v:.0f} seconds ({k} periods)' for e, v, k in er) + '; the bar is 600 seconds.'))
    restate_charts(out)
    print('outcomes:', {k: r[k]['outcome'] for k in ('H1', 'H2')})


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

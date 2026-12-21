#!/usr/bin/env python3
"""Rebuild every published table and chart of study #68 ("Unusually high Bitcoin fees peak on quiet days").

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/results068.json, the output of the frozen analysis code/study068.py exactly as the confirmation run
   wrote it (sha256 in study.json provenance.results_sha256; the run record is in study.json provenance).
2. Writes the tables: tests.csv (the four tests set in advance, with and without the 20 frozen repeated fee pairs),
   by_year.csv (quiet-day money paid above the day's typical rate, all fees, outsized-fee count), address_by_year.csv
   (yearly older-to-newer address-type ratio) and by_construction.csv (outsized-fee rates by transaction shape).
3. Draws quiet-days.svg (key chart: two bars, the share of transactions with a fee far above the day's typical rate on
   quiet days and on fee-spike days, the two shares whose ratio is the first test; from data/months068.json, the
   published month table), ratios.svg (the ratios with 95% intervals), cost-by-year.svg, patterns.svg,
   address-by-year.svg and construction.svg. The page versions are drawn from the same functions.
Standard library only; no network, no randomness, fixed number formatting.
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data', 'results068.json')
MONTHS = os.path.join(HERE, '..', 'data', 'months068.json')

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


def whisker_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Point estimates with 95% intervals; rows [(label, point, lo, hi, highlight)]; reference line at 1."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(10); RH = z(64); H = T + len(rows) * RH + z(40) + (0 if bare else z(26))
    L, R = 16, z(30); vmax = 4.6
    x = lambda v: L + (W - L - R) * min(max(v, 0), vmax) / vmax
    s = []; head(s, W, H, title, desc, th, bare, ('tw', 'dw')); titles(s, title, sub, th, z, bare)
    bottom = T + len(rows) * RH
    for g in (0, 1, 2, 3, 4):
        s.append(f'<line x1="{x(g):.1f}" x2="{x(g):.1f}" y1="{T}" y2="{bottom}" stroke="{th["grid"]}" stroke-opacity="{0.9 if g == 1 else 0.3}" stroke-width="1"'
                 + (' stroke-dasharray="4 3"' if g == 1 else '') + '/>')
        s.append(f'<text x="{x(g):.1f}" y="{bottom + z(20)}" text-anchor="middle" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{g}×</text>')
    s.append(f'<text x="{x(1) + 6:.1f}" y="{bottom + z(36)}" {FONT} font-size="{z(13)}" fill="{th["muted"]}">1× = no difference</text>')
    for i, (lab, p, lo, hi, hiv) in enumerate(rows):
        ty = T + i * RH + z(18); cy = ty + z(24)
        s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        col = th['c0' if hiv else 'c1']
        s.append(f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{cy}" y2="{cy}" stroke="{col}" stroke-width="{max(2, z(3))}" stroke-linecap="round"/>')
        s.append(f'<circle cx="{x(p):.1f}" cy="{cy}" r="{z(7)}" fill="{col}" stroke="{th["bg"] or "none"}" stroke-width="2"/>')
        lx = x(hi) + 8
        s.append(f'<text x="{lx:.1f}" y="{cy + z(5)}" {FONT} font-size="{z(14)}" fill="{th["ink"]}">{p:.2f}× ({lo:.2f}–{hi:.2f})</text>')
    return foot(s, H, note or '2022 to Dec 6, 2026. Lines: 95% intervals. ' + SRC, th, z, bare)


def bars_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """A few horizontal bars from zero, each with its value written at its end: rows [(label, percent)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(12); RH = z(74); H = T + len(rows) * RH + (0 if bare else z(26))
    L, R = 16, z(190); bh = z(30)
    vmax = max(v for _, v in rows)
    s = []; head(s, W, H, title, desc, th, bare, ('tq', 'dq')); titles(s, title, sub, th, z, bare)
    for i, (lab, v) in enumerate(rows):
        ty = T + i * RH + z(6); by = ty + z(12); bw = (W - L - R) * v / vmax
        s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<rect x="{L}" y="{by}" width="{bw:.1f}" height="{bh}" rx="3" fill="{th["c0"]}"/>')
        s.append(f'<text x="{L + bw + 10:.1f}" y="{by + z(21)}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{v:.2f}% of transactions</text>')
    return foot(s, H, note or '2022 to Dec 6, 2026. ' + SRC, th, z, bare)


def column_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Vertical columns: rows [(year, dollars_millions, share_of_fees_pct)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(26); PH = z(200); H = T + PH + z(58) + (0 if bare else z(26))
    L, R = z(20), z(20); n = len(rows); slot = (W - L - R) / n; bw = slot * 0.56
    vmax = max(v for _, v, _ in rows) * 1.08
    y = lambda v: T + PH * (1 - v / vmax)
    s = []; head(s, W, H, title, desc, th, bare, ('tc', 'dc')); titles(s, title, sub, th, z, bare)
    s.append(f'<line x1="{L}" x2="{W - R}" y1="{T + PH}" y2="{T + PH}" stroke="{th["grid"]}" stroke-opacity="0.6" stroke-width="1"/>')
    for i, (yr, v, sh) in enumerate(rows):
        cx = L + slot * (i + 0.5)
        s.append(f'<rect x="{cx - bw / 2:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{T + PH - y(v):.1f}" rx="3" fill="{th["c0"]}"/>')
        s.append(f'<text x="{cx:.1f}" y="{y(v) - 8:.1f}" text-anchor="middle" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">${v:.1f}M</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(22)}" text-anchor="middle" {FONT} font-size="{z(15)}" fill="{th["ink"]}">{yr if yr != "2026" else "2026*"}</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(42)}" text-anchor="middle" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{sh:.1f}% of fees</text>')
    return foot(s, H, note or '*2026 to Dec 6. Dollars at each day\'s close. ' + SRC, th, z, bare)


def stack_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """100% bars in two parts: rows [(label, share_0_to_1, part_label, rest_label)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(14); RH = z(92); H = T + len(rows) * RH + (0 if bare else z(26))
    L, R = 16, 16; bw = W - L - R; bh = z(30)
    s = []; head(s, W, H, title, desc, th, bare, ('ts', 'ds')); titles(s, title, sub, th, z, bare)
    for i, (lab, sh, a, b) in enumerate(rows):
        ty = T + i * RH + z(4); by = ty + z(12)
        s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        wa = bw * sh
        s.append(f'<rect x="{L}" y="{by}" width="{wa:.1f}" height="{bh}" rx="3" fill="{th["c0"]}"/>')
        s.append(f'<rect x="{L + wa + 2:.1f}" y="{by}" width="{bw - wa - 2:.1f}" height="{bh}" rx="3" fill="{th["c1"]}" fill-opacity="0.35"/>')
        s.append(f'<text x="{L}" y="{by + bh + z(20)}" {FONT} font-size="{z(14)}" fill="{th["ink"]}"><tspan font-weight="650">{100 * sh:.1f}%</tspan> {a}</text>')
        s.append(f'<text x="{W - R}" y="{by + bh + z(20)}" text-anchor="end" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{100 * (1 - sh):.1f}% {b}</text>')
    return foot(s, H, note or 'Quiet days, 2022 to Dec 6, 2026. ' + SRC, th, z, bare)


def line_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Line over years with a reference line at 1: rows [(year, value)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(20); PH = z(210); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(40), z(30); vmax = 5.5; n = len(rows)
    xs = lambda i: L + (W - L - R) * (i + 0.5) / n
    ys = lambda v: T + PH * (1 - v / vmax)
    s = []; head(s, W, H, title, desc, th, bare, ('tl', 'dl')); titles(s, title, sub, th, z, bare)
    for g in (0, 1, 2, 3, 4, 5):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{ys(g):.1f}" y2="{ys(g):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.9 if g == 1 else 0.3}" stroke-width="1"'
                 + (' stroke-dasharray="4 3"' if g == 1 else '') + '/>')
        s.append(f'<text x="{L - 8}" y="{ys(g) + z(5):.1f}" text-anchor="end" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{g}×</text>')
    s.append(f'<text x="{W - R}" y="{ys(1) + z(17):.1f}" text-anchor="end" {FONT} font-size="{z(13)}" fill="{th["muted"]}">1× = no difference</text>')
    pts = [(xs(i), ys(v)) for i, (_, v) in enumerate(rows)]
    s.append('<polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" fill="none" stroke="{th["c0"]}" stroke-width="{max(2, z(2.5))}"/>')
    for (a, b), (yr, v) in zip(pts, rows):
        s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{z(5)}" fill="{th["c0"]}" stroke="{th["bg"] or "none"}" stroke-width="2"/>')
        s.append(f'<text x="{a:.1f}" y="{b - z(12):.1f}" text-anchor="middle" {FONT} font-size="{z(14)}" font-weight="650" fill="{th["ink"]}">{v:.2f}×</text>')
        s.append(f'<text x="{a:.1f}" y="{T + PH + z(24)}" text-anchor="middle" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{yr if yr != "2026" else "2026*"}</text>')
    return foot(s, H, note or '*2026 to Dec 6. ' + SRC, th, z, bare)


def dumbbell_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Two rates per group joined by a line: rows [(label, older_pct, newer_pct)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(30); RH = z(52); H = T + len(rows) * RH + z(34) + (0 if bare else z(26))
    L, R = 16, z(40); vmax = 6.5
    x = lambda v: L + (W - L - R) * v / vmax
    s = []; head(s, W, H, title, desc, th, bare, ('tb', 'db')); titles(s, title, sub, th, z, bare)
    ly = T - z(14)
    s.append(f'<circle cx="{L + 6}" cy="{ly - 5}" r="{z(6)}" fill="{th["c0"]}"/><text x="{L + 18}" y="{ly}" {FONT} font-size="{z(14)}" fill="{th["ink"]}">Older type (P2PKH)</text>')
    s.append(f'<circle cx="{L + z(190)}" cy="{ly - 5}" r="{z(6)}" fill="{th["c1"]}"/><text x="{L + z(202)}" y="{ly}" {FONT} font-size="{z(14)}" fill="{th["ink"]}">Newer type (P2WPKH)</text>')
    bottom = T + len(rows) * RH
    for g in (0, 2, 4, 6):
        s.append(f'<line x1="{x(g):.1f}" x2="{x(g):.1f}" y1="{T}" y2="{bottom}" stroke="{th["grid"]}" stroke-opacity="0.3" stroke-width="1"/>')
        s.append(f'<text x="{x(g):.1f}" y="{bottom + z(20)}" text-anchor="middle" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{g}%</text>')
    for i, (lab, a, b) in enumerate(rows):
        ty = T + i * RH + z(14); cy = ty + z(18)
        s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(14)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<line x1="{x(a):.1f}" x2="{x(b):.1f}" y1="{cy}" y2="{cy}" stroke="{th["grid"]}" stroke-opacity="0.8" stroke-width="{max(2, z(2))}"/>')
        s.append(f'<circle cx="{x(b):.1f}" cy="{cy}" r="{z(6)}" fill="{th["c1"]}"/>')
        s.append(f'<circle cx="{x(a):.1f}" cy="{cy}" r="{z(6)}" fill="{th["c0"]}"/>')
        s.append(f'<text x="{x(max(a, b)) + 10:.1f}" y="{cy + z(5)}" {FONT} font-size="{z(13)}" fill="{th["ink"]}">{a:.2f}% vs {b:.2f}%</text>')
    return foot(s, H, note or 'Quiet days, 2022 to Dec 6, 2026. ' + SRC, th, z, bare)


# Chart titles and subtitles, shared with the page generator.
QUIET_T = ('Unusually high fees: 2.32 times as common on quiet days as on fee-spike days', 'Share of transactions with a fee far above the typical rate')
RATIO_T = ('Unusual fees: more on quiet days and older types', 'How many times as common a far-above-typical fee is, comparing two groups')
COST_T = ('Paid above the typical rate on quiet days', 'Dollars above the day\'s typical fee rate, far-above-typical fees only')
PATTERN_T = ('A third of extra Bitcoin fee money on quiet days came from round-number fees', 'How much of the extra paid above the typical fee on quiet days came from round-number fees')
ADDR_T = ('Every year, older address types paid unusually high Bitcoin fees more often', 'How many times as common an unusually high fee is for older vs newer address types')
CONS_T = ('Older addresses paid unusually high fees more often for all but one size', "Share of transactions with a fee far above the day's typical rate, by address type")


def quiet_rows(path=MONTHS):
    """The two shares whose ratio is the first test (H1): transactions meeting the spread-scaled rule, as a percent of
    all transactions, on quiet (calm) days and on fee-spike days, summed over the 60 months of the month table."""
    J = json.load(open(path, encoding='utf-8')); c = {}
    for m in J['months']['primary'].values():
        for k in ('calm_d2', 'calm_n', 'spike_d2', 'spike_n'):
            c[k] = c.get(k, 0) + m.get(k, 0)   # a month with no fee-spike day has no spike counters
    return [('Quiet days', 100 * c['calm_d2'] / c['calm_n']), ('Fee-spike days', 100 * c['spike_d2'] / c['spike_n'])]


def ratio_rows(r):
    P = r['estimates']['primary']; pt, ci = P['point'], P['ci95']
    return [('Quiet vs fee-spike days', pt['H1'], ci['H1'][0], ci['H1'][1], True),
            ('Older vs newer address type, quiet days', pt['H2_calm'], ci['H2_calm'][0], ci['H2_calm'][1], True),
            ('Older vs newer address type, rising-fee days', pt['H2_rising'], ci['H2_rising'][0], ci['H2_rising'][1], False)]


def cost_rows(r):
    return [(y, v['excess_usd'] / 1e6, 100 * v['excess_usd'] / v['fees_usd']) for y, v in sorted(r['descriptive_by_year'].items())]


def pattern_rows(r):
    pt = r['estimates']['primary']['point']
    return [('Round sat amounts or whole sat-per-byte rates', pt['H3'], 'fixed-looking', 'other fees'),
            ('The 20 most repeated fee and size pairs', pt['H4'], 'repeated pairs', 'everything else')]


def addr_rows(r):
    return sorted(r['H2']['yearly_calm_ratio'].items())


def cons_rows(r):
    s = r['secondary_H2_by_construction']
    return [(lab, 100 * s[f'{c}|pk|ofa'] / s[f'{c}|pk|n'], 100 * s[f'{c}|wpk|ofa'] / s[f'{c}|wpk|n']) for c, lab in CLASSES]


def main(out):
    os.makedirs(out, exist_ok=True)
    r = load()
    w = lambda name: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8'), lineterminator='\n')
    t = w('tests.csv')
    t.writerow(['test', 'quantity', 'outcome', 'point', 'ci95_low', 'ci95_high', 'point_without_top20', 'ci95_low_without_top20', 'ci95_high_without_top20', 'rule'])
    P, X = r['estimates']['primary'], r['estimates']['without_top20']
    for k in ('H1', 'H2_calm', 'H2_rising', 'H2_diff', 'H3', 'H4'):
        h = OUTCOME[k]
        t.writerow([h, TEST_LABEL[k], r[h]['outcome'] if k in ('H1', 'H2_calm', 'H3', 'H4') else 'component of H2 (not decided separately)', f'{P["point"][k]:.4f}', f'{P["ci95"][k][0]:.4f}', f'{P["ci95"][k][1]:.4f}',
                    f'{X["point"][k]:.4f}', f'{X["ci95"][k][0]:.4f}', f'{X["ci95"][k][1]:.4f}', r[h]['rule']])
    t = w('by_year.csv')
    t.writerow(['year', 'quiet_day_excess_usd', 'all_fees_usd', 'excess_share_of_all_fees_pct', 'quiet_day_outsized_transactions', 'mean_excess_per_outsized_usd'])
    for y, v in sorted(r['descriptive_by_year'].items()):
        t.writerow([y, v['excess_usd'], v['fees_usd'], f'{100 * v["excess_share_of_fees"]:.2f}', v['n_ofa'], f'{v["mean_excess_usd"]:.2f}'])
    t = w('address_by_year.csv')
    t.writerow(['year', 'p2pkh_to_p2wpkh_outsized_rate_ratio_quiet_days'])
    for y, v in addr_rows(r):
        t.writerow([y, f'{v:.4f}'])
    t = w('by_construction.csv')
    t.writerow(['construction', 'label', 'p2pkh_transactions', 'p2pkh_outsized', 'p2pkh_rate_pct', 'p2wpkh_transactions', 'p2wpkh_outsized', 'p2wpkh_rate_pct', 'ratio'])
    s = r['secondary_H2_by_construction']
    for c, lab in CLASSES:
        a, b = s[f'{c}|pk|ofa'] / s[f'{c}|pk|n'], s[f'{c}|wpk|ofa'] / s[f'{c}|wpk|n']
        t.writerow([c, lab, s[f'{c}|pk|n'], s[f'{c}|pk|ofa'], f'{100 * a:.3f}', s[f'{c}|wpk|n'], s[f'{c}|wpk|ofa'], f'{100 * b:.3f}', f'{a / b:.3f}'])
    del t
    qr = quiet_rows()
    assert abs((qr[0][1] / qr[1][1]) - r['estimates']['primary']['point']['H1']) < 1e-9   # the bars are the first test's two shares
    open(os.path.join(out, 'quiet-days.svg'), 'w', encoding='utf-8').write(bars_svg(*QUIET_T, qr,
        desc='; '.join(f'{lab}: {v:.2f}% of transactions' for lab, v in qr) + '.'))
    rr = ratio_rows(r)
    open(os.path.join(out, 'ratios.svg'), 'w', encoding='utf-8').write(whisker_svg(*RATIO_T, rr,
        desc='; '.join(f'{lab}: {p:.2f} times (95% interval {lo:.2f} to {hi:.2f})' for lab, p, lo, hi, _ in rr) + '.'))
    cr = cost_rows(r)
    open(os.path.join(out, 'cost-by-year.svg'), 'w', encoding='utf-8').write(column_svg(*COST_T, cr,
        desc='Quiet-day money paid above the typical rate, by year: ' + '; '.join(f'{y} ${v:.1f} million, {sh:.1f}% of all fees' for y, v, sh in cr) + '.'))
    pr = pattern_rows(r)
    open(os.path.join(out, 'patterns.svg'), 'w', encoding='utf-8').write(stack_svg(*PATTERN_T, pr,
        desc='; '.join(f'{lab}: {100 * sh:.1f}% of quiet-day excess' for lab, sh, _, _ in pr) + '.'))
    ar = addr_rows(r)
    open(os.path.join(out, 'address-by-year.svg'), 'w', encoding='utf-8').write(line_svg(*ADDR_T, ar,
        desc='Ratio by year: ' + ', '.join(f'{y} {v:.2f}' for y, v in ar) + '; above 1 in every year.'))
    cs = cons_rows(r)
    open(os.path.join(out, 'construction.svg'), 'w', encoding='utf-8').write(dumbbell_svg(*CONS_T, cs,
        desc='Quiet days, share with a far-above-typical fee, older (P2PKH) vs newer (P2WPKH) first input: ' + '; '.join(f'{lab} {a:.2f}% vs {b:.2f}%' for lab, a, b in cs) + '.'))
    sys.path.insert(0, HERE)
    import standalone  # chart text that stands alone (distribution/WRITING-STANDARD.md section 3b)
    standalone.apply(out)
    print('outcomes:', {k: r[k]['outcome'] for k in ('H1', 'H2', 'H3', 'H4')})


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

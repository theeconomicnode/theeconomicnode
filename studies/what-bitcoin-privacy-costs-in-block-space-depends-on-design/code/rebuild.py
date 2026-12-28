#!/usr/bin/env python3
"""Rebuild every published table and chart of the #48 study (the block-space cost of privacy-style transaction designs).

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/resultsp048.json, the output of the frozen analysis code/studyp048.py exactly as the confirmation run wrote
   it (every non-coinbase transaction outside the 1-in-100 discovery sample, blocks 336,000 to 980,300).
2. Writes cost.csv (allocation A by design, pooled, with 95% intervals), by_year.csv (allocations A, B, C, fees and fee-rate
   premium by design and year), t1j_counts.csv (the three JoinMarket-like series by year), tests.csv (H1, H3, H4 and the
   classification-sensitivity classes).
3. Draws room.svg (key chart: three bars, block space per mixed output, pooled, by design), room_by_year.svg (the same
   by year, three lines on a plain scale), cost.svg (the pooled values with their 95% intervals on a log scale), by_year.svg (the same by year, log scale),
   t1j_counts.svg (JoinMarket-like transactions above 10,000 sats per year) and share_2024.svg (the H3 ratio with its
   interval against the pre-set lines, and the labelled sensitivities). The page versions are drawn by the page
   generator from the same functions.
Standard library only; no network, no randomness, fixed number formatting.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', c2='#2a9d6f', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', c2='var(--c2, #2a9d6f)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node.'
m = lambda s: s.replace('-', '−')

DESIGNS = [('T1w', 'Whirlpool-like', 'c1', 'A_T1w'), ('T1j:floor10k', 'JoinMarket-like', 'c0', 'A_T1j'), ('T1b', 'Wasabi-2-like', 'c2', 'A_T1b')]
ACTIVE = {'T1w': range(2019, 2025), 'T1j:floor10k': range(2019, 2027), 'T1b': range(2022, 2027)}

COST_T = ('Three designs, very different costs', 'Block space per mixed coin, in ordinary payments, all active years from 2019 to 2026 combined (log scale)')
YEAR_T = ('The gaps held year after year', 'Block space per mixed coin, in ordinary payments, by design and year (log scale)')
COUNT_T = ('A one-year bulge in 2024', 'JoinMarket-like transactions with equal payouts above 10,000 sats each, per year (thousands; inscription-like included)')
ROOM_T = ('Room per equal coin, by design', 'Room for each equal coin, in simple transactions, 2019 to 2026')
ROOM_YEAR_T = ('Room per equal coin, by design and year', 'Room for each equal coin, in simple transactions, by year')
# Plain descriptions drawn beside each design's name in the two article charts (text only).
PLAIN = {'Whirlpool-like': 'five coins in, five equal coins out', 'JoinMarket-like': 'a few equal coins, sometimes others too',
         'Wasabi-2-like': 'very large, many coins in and out'}
SHARE_T = ('The 2024 rise: above no change, not shown to double', 'Share of JoinMarket-like transactions in 2024 as a multiple of 2022, with 95% interval')


def load():
    return json.load(open(os.path.join(DATA, 'resultsp048.json'), encoding='utf-8'))


def num(v):
    return None if v is None or (isinstance(v, float) and v != v) else v


def cost_rows(r):
    """[(label, colour key, point, lo, hi)] pooled allocation A (H1)."""
    h = r['H1']
    return [(lab, col, h['point'][k], *h['interval95'][k]) for _, lab, col, k in DESIGNS]


def year_rows(r):
    """{design label: [(year, A)]} for each design's active years."""
    out = {}
    for g, lab, col, _ in DESIGNS:
        out[lab] = (col, [(row['year'], row['A']) for row in r['descriptive']['by_tier_year']
                          if row['group'] == g and row['year'] in ACTIVE[g] and num(row['A']) is not None])
    return out


def count_rows(r):
    return [(row['year'], row['floor10k']) for row in r['descriptive']['t1j_series_counts_by_year'] if 2015 <= row['year'] <= 2026]


def share_rows(r):
    """[(label, point, lo, hi, primary?)] H3 and its labelled sensitivities."""
    h = r['H3']; s = h['sensitivities_no_decision']
    return [('The test set in advance', h['point'], *h['interval95'], True),
            ('Same, vs 3+ coins in and out', s['H3_N33']['point'], *s['H3_N33']['interval95'], False),
            ('Every match, all transactions', s['H3_C_all']['point'], *s['H3_C_all']['interval95'], False),
            ('Flagged ones added back', s['H3_B_D']['point'], *s['H3_B_D']['interval95'], False),
            ('Flagged back, vs 3+ in and out', s['H3_B_D33']['point'], *s['H3_B_D33']['interval95'], False)]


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


def logx(L, Wd, lo, hi):
    return lambda v: L + Wd * (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))


def cost_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Horizontal dot-and-interval chart on a log scale, 0.25 to 10 ordinary payments, line at 1."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(14); RH = z(58); H = T + RH * len(rows) + z(44) + (0 if bare else z(26))
    L, R = z(150), z(24); x = logx(L, W - L - R, 0.25, 10)
    s = []; head(s, W, H, title, desc, th, bare, ('tk', 'dk')); titles(s, title, sub, th, z, bare)
    PB = T + RH * len(rows)
    for gv in (0.25, 0.5, 1, 2, 5, 10):
        s.append(f'<line x1="{x(gv):.1f}" x2="{x(gv):.1f}" y1="{T}" y2="{PB}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 1 else 0.22}" stroke-width="{1.4 if gv == 1 else 1}"/>')
        s.append(f'<text x="{x(gv):.1f}" y="{PB + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv:g}</text>')
    s.append(f'<text x="{x(1) + 4:.1f}" y="{T + z(10)}" {FONT} font-size="{z(11)}" fill="{th["muted"]}">= one simple transaction</text>')
    for i, (lab, col, p, lo, hi) in enumerate(rows):
        cy = T + RH * (i + 0.6); c = th[col]
        s.append(f'<text x="{L - 10}" y="{cy + z(5):.1f}" text-anchor="end" {FONT} font-size="{z(14)}" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{cy:.1f}" y2="{cy:.1f}" stroke="{c}" stroke-width="{max(3, z(5))}" stroke-linecap="round" stroke-opacity="0.55"/>')
        s.append(f'<circle cx="{x(p):.1f}" cy="{cy:.1f}" r="{z(7)}" fill="{c}"/>')
        s.append(f'<text x="{x(p):.1f}" y="{cy - z(13):.1f}" text-anchor="middle" {FONT} font-size="{z(13)}" font-weight="600" fill="{th["ink"]}">{p:.2f}</text>')
    return foot(s, H, note or '95% intervals are narrower than the dots. ' + SRC, th, z, bare)


def room_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Three horizontal bars from zero on a plain scale, each with its value at its end: pooled allocation A (H1)."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(16); RH = z(70); H = T + len(rows) * RH + z(4) + (0 if bare else z(26))
    L, R = 16, z(96); bh = z(28); vmax = max(p for _, _, p, _, _ in rows)
    s = []; head(s, W, H, title, desc, th, bare, ('tr', 'dr')); titles(s, title, sub, th, z, bare)
    for i, (lab, col, p, lo, hi) in enumerate(rows):
        ty = T + i * RH + z(6); by = ty + z(11); bw = (W - L - R) * p / vmax
        s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(15)}" fill="{th["ink"]}"><tspan font-weight="650">{lab}:</tspan> {PLAIN[lab]}</text>')
        s.append(f'<rect x="{L}" y="{by}" width="{bw:.1f}" height="{bh}" rx="3" fill="{th[col]}"/>')
        s.append(f'<text x="{L + bw + z(8):.1f}" y="{by + z(20)}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{p:.2f} times</text>')
    return foot(s, H, note or 'Shapes of transactions, not people or tools. ' + SRC, th, z, bare)


def gaps(s, x, y, z, lab, pts, th):
    """Says on the chart itself where a design was not tested (the years its line does not cover)."""
    (a0, v0), (a1, v1) = pts[0], pts[-1]
    if a0 > 2019: s.append(f'<text x="{x(a0) - z(9):.1f}" y="{y(v0) - z(9):.1f}" text-anchor="end" {FONT} font-size="{z(11)}" fill="{th["muted"]}">not tested before {a0}</text>')
    if a1 < 2026: s.append(f'<text x="{x(a1) + z(9):.1f}" y="{y(v1) + z(17):.1f}" {FONT} font-size="{z(11)}" fill="{th["muted"]}">not tested after {a1}</text>')


def room_year_svg(title, sub, series, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Lines by year (2019 to 2026) on a plain scale from zero, one per design, each named at its end."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(16); PH = z(220); H = T + PH + z(34) + (0 if bare else z(26))
    L, R = z(30), z(118); y0, y1 = 2019, 2026; hi = 8
    x = lambda yr: L + (W - L - R) * (yr - y0) / (y1 - y0)
    y = lambda v: T + PH * (hi - v) / hi
    s = []; head(s, W, H, title, desc, th, bare, ('tm', 'dm')); titles(s, title, sub, th, z, bare)
    for gv in (0, 2, 4, 6, 8):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 0 else 0.22}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}</text>')
    for yr in range(y0, y1 + 1):
        s.append(f'<text x="{x(yr):.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{yr if scale == 1.0 else "’" + str(yr)[2:]}{"*" if yr == 2026 else ""}</text>')
    for lab, (col, pts) in series.items():
        c = th[col]
        s.append('<polyline points="' + ' '.join(f'{x(a):.1f},{y(v):.1f}' for a, v in pts) + f'" fill="none" stroke="{c}" stroke-width="{max(2, z(2.4))}"/>')
        for a, v in pts:
            s.append(f'<circle cx="{x(a):.1f}" cy="{y(v):.1f}" r="{z(4)}" fill="{c}"/>')
        a, v = pts[-1]
        s.append(f'<text x="{x(a) + z(9):.1f}" y="{y(v) + z(4):.1f}" {FONT} font-size="{z(12)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        gaps(s, x, y, z, lab, pts, th)
    return foot(s, H, note or 'Shapes of transactions, not people or tools. * To mid-December. ' + SRC, th, z, bare)


def year_svg(title, sub, series, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Lines by year (2019 to 2026) on a log scale, one per design."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(20); PH = z(210); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(40), z(120); y0, y1 = 2019, 2026
    x = lambda yr: L + (W - L - R) * (yr - y0) / (y1 - y0)
    lo, hi = 0.25, 10; y = lambda v: T + PH * (math.log(hi) - math.log(v)) / (math.log(hi) - math.log(lo))
    s = []; head(s, W, H, title, desc, th, bare, ('ty', 'dy')); titles(s, title, sub, th, z, bare)
    for gv in (0.25, 0.5, 1, 2, 5, 10):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 1 else 0.22}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv:g}</text>')
    for yr in range(y0, y1 + 1):
        s.append(f'<text x="{x(yr):.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{yr}{"*" if yr == 2026 else ""}</text>')
    for lab, (col, pts) in series.items():
        c = th[col]
        s.append('<polyline points="' + ' '.join(f'{x(a):.1f},{y(v):.1f}' for a, v in pts) + f'" fill="none" stroke="{c}" stroke-width="{max(2, z(2.4))}"/>')
        for a, v in pts:
            s.append(f'<circle cx="{x(a):.1f}" cy="{y(v):.1f}" r="{z(4)}" fill="{c}"/>')
        a, v = pts[-1]
        s.append(f'<text x="{x(a) + z(8):.1f}" y="{y(v) + z(4):.1f}" {FONT} font-size="{z(12)}" fill="{c}">{lab}</text>')
        gaps(s, x, y, z, lab, pts, th)
    return foot(s, H, note or 'Active years only. * To mid-December. ' + SRC, th, z, bare)


def count_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(16); PH = z(200); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(44), z(12); n = len(rows); slot = (W - L - R) / n; vmax = 25 * math.ceil(max(v for _, v in rows) / 25000)
    y = lambda v: T + PH * (vmax - min(v, vmax)) / vmax
    s = []; head(s, W, H, title, desc, th, bare, ('tc', 'dc')); titles(s, title, sub, th, z, bare)
    for gv in range(0, vmax + 1, 25):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 0 else 0.22}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}k</text>')
    for i, (yr, v) in enumerate(rows):
        k = v / 1000; cx = L + slot * (i + 0.5); bw = slot * 0.64; c = th['c0'] if yr in (2022, 2024) else th['c1']
        s.append(f'<rect x="{cx - bw / 2:.1f}" y="{y(k):.1f}" width="{bw:.1f}" height="{y(0) - y(k):.1f}" fill="{c}" rx="2"/>')
        s.append(f'<text x="{cx:.1f}" y="{y(k) - z(5):.1f}" text-anchor="middle" {FONT} font-size="{z(11)}" fill="{th["ink"]}">{k:.0f}</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(11)}" fill="{th["muted"]}">{"’" + str(yr)[2:]}{"*" if yr == 2026 else ""}</text>')
    return foot(s, H, note or 'Inscription-like included. Orange: years compared. * To mid-Dec. ' + SRC, th, z, bare)


def share_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Dot-and-interval rows on a log scale 1 to 10, with the pre-set 1.5 (rise ruled out below) and 2.0 (doubling) lines."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(28); RH = z(46); H = T + RH * len(rows) + z(44) + (0 if bare else z(26))
    L, R = z(215), z(20); x = logx(L, W - L - R, 1, 10); PB = T + RH * len(rows)
    s = []; head(s, W, H, title, desc, th, bare, ('ts', 'ds')); titles(s, title, sub, th, z, bare)
    for gv in (1, 2, 5, 10):
        s.append(f'<text x="{x(gv):.1f}" y="{PB + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">×{gv:g}</text>')
    for gv, lab in ((1.5, '×1.5'), (2.0, '×2: doubling')):
        s.append(f'<line x1="{x(gv):.1f}" x2="{x(gv):.1f}" y1="{T - z(4)}" y2="{PB}" stroke="{th["ink"]}" stroke-opacity="0.55" stroke-dasharray="5 4"/>')
        s.append(f'<text x="{x(gv) + (3 if gv == 2.0 else -3):.1f}" y="{T - z(10)}" text-anchor="{"start" if gv == 2.0 else "end"}" {FONT} font-size="{z(11)}" fill="{th["muted"]}">{lab}</text>')
    for i, (lab, p, lo, hi, prim) in enumerate(rows):
        cy = T + RH * (i + 0.55); c = th['c0'] if prim else th['c1']; op = 1 if prim else 0.75
        s.append(f'<text x="{L - 10}" y="{cy + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" font-weight="{650 if prim else 400}" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<line x1="{x(lo):.1f}" x2="{x(min(hi, 10)):.1f}" y1="{cy:.1f}" y2="{cy:.1f}" stroke="{c}" stroke-width="{max(3, z(5))}" stroke-linecap="round" stroke-opacity="{0.55 * op}"/>')
        s.append(f'<circle cx="{x(p):.1f}" cy="{cy:.1f}" r="{z(6)}" fill="{c}" fill-opacity="{op}"/>')
        s.append(f'<text x="{x(p):.1f}" y="{cy - z(10):.1f}" text-anchor="middle" {FONT} font-size="{z(11)}" fill="{th["ink"]}">{p:.2f}</text>')
    return foot(s, H, note or 'Orange decides; blue rows decide nothing. ' + SRC, th, z, bare)


def tests_rows(r):
    out = [('H1', r['H1']['outcome'], 'allocation A pooled: ' + '; '.join(f"{lab} {r['H1']['point'][k]:.3f} [{r['H1']['interval95'][k][0]:.3f}, {r['H1']['interval95'][k][1]:.3f}]" for _, lab, _, k in DESIGNS)),
           ('H3', r['H3']['outcome'], f"share ratio 2024/2022 {r['H3']['point']:.3f} [{r['H3']['interval95'][0]:.3f}, {r['H3']['interval95'][1]:.3f}]"),
           ('H4', r['H4']['outcome'], f"Taproot-dominant share 2024 {r['H4']['point']:.3f} [{r['H4']['interval95'][0]:.3f}, {r['H4']['interval95'][1]:.3f}]")]
    for k, v in r['classification_sensitivity'].items():
        out.append((f'sensitivity {k}', f"H1 {v['H1']}, H3 {v['H3']}, H4 {v['H4']}", 'class changes ' + json.dumps(v['class_changes'])))
    return out


def main(out):
    r = load(); os.makedirs(out, exist_ok=True)
    w = lambda name: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8'), lineterminator='\n')
    c = w('cost.csv'); c.writerow(['design', 'block_space_per_mixed_output_in_plain_payments', 'lo95', 'hi95'])
    for lab, _, p, lo, hi in cost_rows(r): c.writerow([lab, f'{p:.4f}', f'{lo:.4f}', f'{hi:.4f}'])
    c = w('by_year.csv'); c.writerow(['year', 'design', 'n', 'A', 'B', 'C', 'C_matched_share', 'fee_bp_of_equal_value', 'fee_rate_vs_base_wide', 'in_tested_years'])
    names = {g: lab for g, lab, _, _ in DESIGNS}
    for row in r['descriptive']['by_tier_year']:
        if row['group'] in names:
            f = lambda k: '' if num(row.get(k)) is None else f'{row[k]:.4f}'
            c.writerow([row['year'], names[row['group']], row['n'], f('A'), f('B'), f('C'), f('C_matched_share'), f('fee_bp_of_equal_value'),
                        f('fee_rate_vs_base_wide'), int(row['year'] in ACTIVE[row['group']])])
    c = w('t1j_monthly_taproot.csv'); c.writerow(['month', 'taproot_dominant', 'other', 'noninscription_taproot_dominant', 'noninscription_other'])
    for row in r['descriptive']['t1j_monthly_taproot_split']:  # blank = fewer than 10, not zero
        c.writerow([row['month']] + ['' if row[k] is None else row[k] for k in ('taproot_dominant', 'other', 'noninscription_taproot_dominant', 'noninscription_other')])
    c = w('h3_sensitivities.csv'); c.writerow(['measure', 'population', 'point', 'lo95', 'hi95', 'decides'])
    c.writerow(['H3', r['H3']['population'], f"{r['H3']['point']:.4f}", f"{r['H3']['interval95'][0]:.4f}", f"{r['H3']['interval95'][1]:.4f}", 'yes'])
    for k, v in r['H3']['sensitivities_no_decision'].items():
        c.writerow([k, v['population'], f"{v['point']:.4f}", f"{v['interval95'][0]:.4f}", f"{v['interval95'][1]:.4f}", 'no'])
    def strict(x):  # strict-JSON companion: NaN -> null (the raw run output is kept unchanged)
        if isinstance(x, float) and x != x: return None
        if isinstance(x, dict): return {k: strict(v) for k, v in x.items()}
        if isinstance(x, list): return [strict(v) for v in x]
        return x
    json.dump({'note': 'Strict-JSON copy of resultsp048.json: NaN (undefined, e.g. an empty group) written as null. The raw file is unchanged.',
               'results': strict(r)}, open(os.path.join(out, 'results_strict.json'), 'w'), indent=1)
    c = w('t1j_counts.csv'); c.writerow(['year', 'above_10000_sats', 'above_1000_sats', 'any_value'])
    for row in r['descriptive']['t1j_series_counts_by_year']: c.writerow([row['year'], row['floor10k'], row['token'], row['original']])
    c = w('tests.csv'); c.writerow(['test', 'outcome', 'detail'])
    for row in tests_rows(r): c.writerow(row)
    open(os.path.join(out, 'room.svg'), 'w', encoding='utf-8').write(room_svg(*ROOM_T, cost_rows(r), desc='Room per equal coin by design, all tested years combined.'))
    open(os.path.join(out, 'room_by_year.svg'), 'w', encoding='utf-8').write(room_year_svg(*ROOM_YEAR_T, year_rows(r), desc='Room per equal coin by design and year.'))
    open(os.path.join(out, 'cost.svg'), 'w', encoding='utf-8').write(cost_svg(*COST_T, cost_rows(r), desc='Pooled block space per mixed coin by design with 95% intervals.'))
    open(os.path.join(out, 'by_year.svg'), 'w', encoding='utf-8').write(year_svg(*YEAR_T, year_rows(r), desc='Block space per mixed coin by design and year.'))
    open(os.path.join(out, 't1j_counts.svg'), 'w', encoding='utf-8').write(count_svg(*COUNT_T, count_rows(r), desc='JoinMarket-like transactions above 10,000 sats per year.'))
    open(os.path.join(out, 'share_2024.svg'), 'w', encoding='utf-8').write(share_svg(*SHARE_T, share_rows(r), desc='Share ratio 2024/2022 with interval and sensitivities.'))
    sys.path.insert(0, HERE)
    import standalone  # chart text that stands alone (distribution/WRITING-STANDARD.md section 3b)
    standalone.apply(out)
    print('written', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

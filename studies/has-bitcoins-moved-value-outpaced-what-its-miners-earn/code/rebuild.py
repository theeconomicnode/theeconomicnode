#!/usr/bin/env python3
"""Rebuild every published table and chart of the study page on value moved on Bitcoin against what miners earn.

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/results_f12.json, the output of the frozen analysis exactly as the run wrote it: every transaction,
   2013-01-01 to 2025-12-17.
2. Writes eras.csv (typical-day ratio by era, all transactions and leaving out transactions of 10,000 BTC or more).
3. Draws periods.svg (key chart: four bars, one per period, all transactions) and eras.svg (page-only chart: the same
   four periods with and without transactions of 10,000 BTC or more). The page versions are drawn from the same
   functions (theme 'page', bare, 600 wide and 420 wide at scale 1.15).
Standard library only; no network, no randomness, fixed number formatting. No number is recomputed from the chain.
"""
import csv, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

# Colours copied from tools/chart_palette.py: bitcoin-side quantities are orange; ordered periods run light to dark in
# that one hue (ordered(4)); the secondary measure of the same thing is the soft orange. (fill, opacity) pairs.
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', grid='#d0d7de',
                       ramp=[('#f0c9ae', 1), ('#dc8a55', 1), ('#c2571a', 1), ('#8a3a0e', 1)], main=('#c2571a', 1), soft=('#e9b594', 1)),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--btc, #c2571a)', grid='currentColor',
                       ramp=[('var(--btc, #c2571a)', 0.4), ('var(--btc, #c2571a)', 0.6), ('var(--btc, #c2571a)', 0.8), ('var(--btc, #c2571a)', 1)],
                       main=('var(--btc, #c2571a)', 1), soft=('var(--btc, #c2571a)', 0.4))}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node, from its own Bitcoin node.'
ERAS = ['E1', 'E2', 'E3', 'E4']
ELAB = {'E1': '2013–16', 'E2': '2016–20', 'E3': '2020–24', 'E4': '2024–25'}
EDATES = {'E1': '2013-01-01 to 2016-07-08', 'E2': '2016-07-09 to 2020-05-10', 'E3': '2020-05-11 to 2024-04-19', 'E4': '2024-04-20 to 2025-12-17'}

COUNTS = 'This counts bitcoin in transactions, not people or purchases. '
PERIODS_T = ('For each bitcoin paid to miners, about 200 bitcoin moved in 2024–25, up from 38',
             'Bitcoin recorded as moving on a typical day for each bitcoin paid to miners, in four periods, 2013 to December 17, 2025')
PERIODS_AX = 'Bitcoin moved for each bitcoin paid to miners, typical day'
PERIODS_N = COUNTS + SRC
ERAS_T = ('Take away the biggest transfers and 2020–24 is no longer on top',
          'Bitcoin recorded as moving on a typical day for each bitcoin paid to miners, in four periods, 2013 to December 17, 2025')
ERAS_N = COUNTS + SRC


def load():
    f12 = json.load(open(os.path.join(DATA, 'results_f12.json'), encoding='utf-8'))
    return f12


def era_rows(f12):
    """[(era, days, all transactions, without 10,000+ BTC transfers)] typical-day ratios (unrounded)."""
    h = f12['H1']['full']
    return [(e, h['era_days'][e], h['era_medians'][e], f12['robustness']['x10k'][e]) for e in ERAS]






def pct(v):
    return f'{"+" if v > 0 else "−" if v < 0 else ""}{abs(v):.0f}%'


def head(s, W, H, title, desc, th, bare, ids):
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
             + ('' if bare else f' aria-labelledby="{ids[0]} {ids[1]}"') + '>'
             + ('' if bare else f'<title id="{ids[0]}">{title}</title><desc id="{ids[1]}">{desc}</desc>'))
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')


def titles(s, title, sub, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {FONT} font-size="{z(20)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(58)}" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{sub}</text>')


def foot(s, H, note, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{note}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def bar(s, x, w, y0, y1, fill, op):
    r = min(4, (y0 - y1) / 2, w / 2)
    s.append(f'<path d="M{x:.1f},{y0:.1f} V{y1 + r:.1f} Q{x:.1f},{y1:.1f} {x + r:.1f},{y1:.1f} H{x + w - r:.1f} '
             f'Q{x + w:.1f},{y1:.1f} {x + w:.1f},{y1 + r:.1f} V{y0:.1f} Z" fill="{fill}" fill-opacity="{op}"/>')


def eras_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Paired columns by era: all transactions (solid) and without single transfers of 10,000+ BTC (light)."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    nar = z(18) if W < 500 else 0
    T = (0 if bare else z(80)) + z(30) + nar; PH = z(220); H = T + PH + z(36) + (0 if bare else z(26))
    L, R = z(44), z(12); n = len(rows); slot = (W - L - R) / n; bw = min(slot * 0.32, z(52)); top = 400
    y = lambda v: T + PH * (1 - v / top)
    s = []; head(s, W, H, title, desc, th, bare, ('tE', 'dE')); titles(s, title, sub, th, z, bare)
    for gv in (0, 100, 200, 300, 400):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}</text>')
    ly = T - z(16) - nar; (cm, om), (cs, os_) = th['main'], th['soft']
    s.append(f'<rect x="{L}" y="{ly - z(9)}" width="{z(12)}" height="{z(12)}" rx="2" fill="{cm}" fill-opacity="{om}"/>')
    s.append(f'<text x="{L + z(17)}" y="{ly + z(2)}" {FONT} font-size="{z(12)}" fill="{th["ink"]}">All transactions</text>')
    lx = L + z(140)
    if nar:
        lx = L; ly += nar
    s.append(f'<rect x="{lx}" y="{ly - z(9)}" width="{z(12)}" height="{z(12)}" rx="2" fill="{cs}" fill-opacity="{os_}"/>')
    s.append(f'<text x="{lx + z(17)}" y="{ly + z(2)}" {FONT} font-size="{z(12)}" fill="{th["ink"]}">Leaving out transactions of 10,000+ bitcoin</text>')
    for i, (e, _days, a, b) in enumerate(rows):
        cx = L + slot * (i + 0.5); base = y(0)
        for x, v, c, op in ((cx - bw - z(2), a, cm, om), (cx + z(2), b, cs, os_)):
            bar(s, x, bw, base, y(v), c, op)
            s.append(f'<text x="{x + bw / 2:.1f}" y="{y(v) - z(6):.1f}" text-anchor="middle" {FONT} font-size="{z(12.5)}" font-weight="600" fill="{th["ink"]}">{v:.0f}</text>')
        s.append(f'<text x="{cx:.1f}" y="{base + z(18):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{ELAB[e]}</text>')
    return foot(s, H, note or ERAS_N, th, z, bare)


def periods_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Key chart: one column per period, all transactions, one hue from light (earliest) to dark (latest)."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(80)) + z(30); PH = z(220); H = T + PH + z(36) + (0 if bare else z(26))
    L, R = z(44), z(12); n = len(rows); slot = (W - L - R) / n; bw = min(slot * 0.5, z(84)); top = 400
    y = lambda v: T + PH * (1 - v / top)
    s = []; head(s, W, H, title, desc, th, bare, ('tP', 'dP')); titles(s, title, sub, th, z, bare)
    for gv in (0, 100, 200, 300, 400):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}</text>')
    s.append(f'<text x="{L}" y="{T - z(14)}" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{PERIODS_AX}</text>')
    for i, (e, _days, a, _b) in enumerate(rows):
        cx = L + slot * (i + 0.5); base = y(0); c, op = th['ramp'][i]
        bar(s, cx - bw / 2, bw, base, y(a), c, op)
        s.append(f'<text x="{cx:.1f}" y="{y(a) - z(6):.1f}" text-anchor="middle" {FONT} font-size="{z(12.5)}" font-weight="600" fill="{th["ink"]}">{a:.0f}</text>')
        s.append(f'<text x="{cx:.1f}" y="{base + z(18):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{ELAB[e]}</text>')
    return foot(s, H, note or PERIODS_N, th, z, bare)






def wrap(text, budget):
    lines, cur = [], ''
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > budget:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + [cur] if cur else lines


def balanced(text, budget):
    n = len(wrap(text, budget))
    while budget > 10 and len(wrap(text, budget - 1)) == n:
        budget -= 1
    return wrap(text, budget)


def fit_text(svg):
    """Downloadable SVG: wrap the title (20px), subtitle (13px) and note (12px) to the width and grow the canvas, so no
    line runs past the edge (e.g. when rendered as a social card)."""
    m = re.search(r'viewBox="0 0 (\d+) (\d+)" width="\d+" height="(\d+)"', svg)
    W, H = int(m.group(1)), int(m.group(2))
    t = re.search(r'<text x="16" y="34" ([^>]*font-size="20"[^>]*)>([^<]*)</text>\n<text x="16" y="58" ([^>]*)>([^<]*)</text>\n', svg)
    nt = re.search(r'<text x="16" y="(\d+)" ([^>]*font-size="12"[^>]*)>([^<]*)</text>\n</svg>', svg)
    tl, sl = balanced(t.group(2), int((W - 32) / 11.2)), balanced(t.group(4), int((W - 32) / 6.7))
    nl = balanced(nt.group(3), int((W - 32) / 6.3))
    extra = 24 * (len(tl) - 1) + 17 * (len(sl) - 1); nextra = 16 * (len(nl) - 1)
    span = lambda ls, dy: ''.join(f'<tspan x="16" dy="{0 if i == 0 else dy}">{l}</tspan>' for i, l in enumerate(ls))
    note = f'<text x="16" y="{int(nt.group(1)) + extra}" {nt.group(2)}>{span(nl, 16)}</text>\n</svg>'
    svg = svg[:nt.start()] + note
    block = (f'<text x="16" y="34" {t.group(1)}>{span(tl, 24)}</text>\n'
             f'<text x="16" y="{58 + 24 * (len(tl) - 1)}" {t.group(3)}>{span(sl, 17)}</text>\n<g transform="translate(0,{extra})">\n')
    svg = svg[:t.start()] + block + svg[t.end():]
    svg = svg.replace(note, '</g>\n' + note)
    tot = extra + nextra
    svg = svg.replace(m.group(0), f'viewBox="0 0 {W} {H + tot}" width="{W}" height="{H + tot}"', 1)
    return svg.replace(f'<rect width="{W}" height="{H}"', f'<rect width="{W}" height="{H + tot}"', 1)


def main(out):
    f12 = load(); os.makedirs(out, exist_ok=True)
    w = lambda name, head_, rows: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8')).writerows([head_] + rows)
    w('eras.csv', ['era', 'dates_utc', 'days', 'typical_day_all', 'typical_day_leaving_out_10k_btc_transactions'],
      [(ELAB[e], EDATES[e], d, f'{a:.1f}', f'{b:.1f}') for e, d, a, b in era_rows(f12)])
    open(os.path.join(out, 'periods.svg'), 'w', encoding='utf-8').write(fit_text(periods_svg(*PERIODS_T, era_rows(f12), desc='Four periods from 2013 to December 17, 2025, showing how much bitcoin moved on a typical day for every 1 bitcoin miners earned. About 38 moved in 2013–16, about 73 in 2016–20, about 363 in 2020–24, the highest, and about 200 in 2024–25.')))
    open(os.path.join(out, 'eras.svg'), 'w', encoding='utf-8').write(fit_text(eras_svg(*ERAS_T, era_rows(f12), desc='How much bitcoin moved on a typical day for every 1 bitcoin miners earned, in four periods from 2013 to December 17, 2025. With all transactions, 2020–24 is highest at about 363. Without huge ones of 10,000 bitcoin or more, it falls to about 120, below 2024–25 at about 198. The other periods barely change.')))
    print('rebuilt', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

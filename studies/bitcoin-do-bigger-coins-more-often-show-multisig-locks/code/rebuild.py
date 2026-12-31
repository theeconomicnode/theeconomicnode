#!/usr/bin/env python3
"""Rebuild every published table and chart of the study page on multisig arrangements revealed when bitcoin is spent,
by the size of the amount spent.

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/results_f96_seed_exact.json: the frozen analysis rerun with the protocol's bootstrap seed 20261219 for
   every era (the 99 in 100 transactions outside the exploration sample, 2013-01-01 to 2025-12-17). The first run,
   which seeded each era with 20261219 + k, is kept as data/results_f96.json; data/seed_comparison_f96.json compares
   every label and interval (no label and no point estimate changed).
2. Writes bands.csv (share of single-input spends revealing a multisig arrangement, by coin size and period),
   taproot.csv (2023-25: revealed share and the maximum-possible bound) and dollars.csv (the same share by the coin's dollar value,
   at the closing price two days before the spend: an error in the frozen scan, see protocol/README.md).
3. Draws gap.svg (key chart: tiny and mid-sized coins, three periods, from the same shares as bands.csv), bands.svg,
   taproot.svg and dollars.svg. The page versions are drawn by the page generator from the same functions.
Standard library only; no network, no randomness, fixed number formatting. No number is recomputed from the chain.
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

# Periods are ordered, so they share one colour, light to dark, the latest strongest (tools/chart_palette.py, ordered(4)
# without its palest step); the period set aside is dashed grey. On the page the same orange is stepped by opacity.
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', e1='#dc8a55', e2='#c2571a', e3='#8a3a0e', grid='#d0d7de', op={}),
          'page': dict(bg='', ink='currentColor', muted='currentColor', e1='var(--c0, #c2571a)', e2='var(--c0, #c2571a)', e3='var(--c0, #c2571a)',
                       grid='currentColor', op={'e1': 0.55, 'e2': 0.78})}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node, from its own Bitcoin node.'
ERAS = ['2013-16', '2017-19', '2020-22', '2023-25']
ELAB = {'2013-16': '2013–16', '2017-19': '2017–19', '2020-22': '2020–22', '2023-25': '2023–25'}
EDATES = {'2013-16': '2013-01-01 to 2016-12-31', '2017-19': '2017-01-01 to 2019-12-31', '2020-22': '2020-01-01 to 2022-12-31',
          '2023-25': '2023-01-01 to 2025-12-17'}
BANDS = ['<0.01', '0.01-0.1', '0.1-1', '1-10', '10-100', '100+']
BLAB = {'<0.01': 'Under 0.01', '0.01-0.1': '0.01–0.1', '0.1-1': '0.1–1', '1-10': '1–10', '10-100': '10–100', '100+': '100+'}
USD = ['<100', '100-1k', '1k-10k', '10k-100k', '100k-1M', '1M+']
ULAB = {'<100': 'Under $100', '100-1k': '$100–1k', '1k-10k': '$1k–10k', '10k-100k': '$10k–100k', '100k-1M': '$100k–1m', '1M+': '$1m+'}
COL = {'2013-16': 'muted', '2017-19': 'e1', '2020-22': 'e2', '2023-25': 'e3'}

# Key chart: two coin sizes in the three periods the finding covers. Mid-sized coins are the study's subject (orange,
# tools/chart_palette.py ORANGE); tiny coins are the comparison (GREY; on the page the text colour, lighter).
GAP_ERAS = ['2017-19', '2020-22', '2023-25']
GAP_SIZES = [('<0.01', 'Tiny coins (under 0.01 bitcoin)', 'grey'), ('0.1-1', 'Mid-sized coins (0.1 to 1 bitcoin)', 'e2')]
GAP_FILL = {'file': {'grey': ('#9aa3ad', 1), 'e2': ('#c2571a', 1)},
            'page': {'grey': ('currentColor', 0.38), 'e2': ('var(--c0, #c2571a)', 1)}}
GAP_T = ('Few tiny Bitcoin coins spent alone showed a lock naming several keys',
         'Percent of Bitcoin coins spent alone that showed a lock naming several keys, by coin size')
GAP_CAP = 'Among Bitcoin coins spent alone, tiny ones rarely showed a lock naming several keys. Mid-sized ones did over four times as often, from 2017 to 2025. A newer format may hide some locks.'
GAP_N = ('2023–25 ends December 17, 2025; a newer format may hide some locks then. This counts coins, not people or wealth. '
         + SRC)
GAP_FLAG = 'locks may be hidden'

BANDS_T = ('From 2017 to 2025, tiny Bitcoin coins spent alone showed a lock naming several keys least often',
           "Percent of Bitcoin coins spent alone that showed a lock naming several keys, by coin size")
BANDS_CAP = 'One line for each of four periods between 2013 and 2025: the share of Bitcoin coins showing a lock naming several keys, by coin size. Coins spent together with others are left out.'
BANDS_N = '2013–16 (dashed) was set aside in advance as deciding nothing. A lock counts only if spending showed it. ' + SRC
TAP_T = ('A newer format could hide several-key locks on small Bitcoin coins in 2023–25',
         "Percent of Bitcoin coins spent alone that showed a lock naming several keys, by coin size")
TAP_CAP = 'A newer Bitcoin format can hide a lock naming several keys. One line shows the share of coins where we saw such a lock, 2023 to 2025. The other is a what-if: the share if the newer format always hid one.'
TAP_N = 'What-if (dashed): the share if every one-key spend in the newer format had hidden such a lock; not an estimate. 2023–25 ends December 17, 2025. ' + SRC
USD_T = ('Up to $100,000, Bitcoin coins worth more dollars more often showed several-key locks in 2020–25',
         "Of every 100 Bitcoin coins spent alone, how many showed a lock naming several keys, by the coin's dollar value")
USD_CAP = "Bitcoin coins spent alone from 2020 to 2025 showed a lock naming several keys most often when worth tens of thousands of dollars. By mistake, our code used the closing price two days before each coin was spent."
USD_N = '2013–16 (dashed) was set aside in advance as deciding nothing. Dollar values at the close two days before each spend, an error in our code (Bitview). ' + SRC


def load():
    return json.load(open(os.path.join(DATA, 'results_f96_seed_exact.json'), encoding='utf-8'))


def share_rows(r, part='primary', key='share', bands=BANDS):
    """[(era, [share % per band])] unrounded."""
    src = r['primary'] if part == 'primary' else r['sensitivities'][part]
    return [(e, [src['eras'][e][key][b] * 100 for b in bands]) for e in ERAS]


def taproot_rows(r):
    e = r['primary']['eras']['2023-25']
    return [('Revealed', [e['share'][b] * 100 for b in BANDS]), ('Ceiling', [e['maximum_possible_share'][b] * 100 for b in BANDS])]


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


def lines_svg(title, sub, xlabels, series, top, ids, W=600, desc='', theme='file', scale=1.0, bare=False, note='', xname=''):
    """Lines across ordered size bands, one per series [(label, values, colour key, dashed)], labelled at the right end."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(80)) + z(16); PH = z(230); H = T + PH + z(48) + (z(15) if W < 500 else 0) + (0 if bare else z(26))
    L, R = z(44), z(78); n = len(xlabels)
    x = lambda i: L + (W - L - R) * i / (n - 1)
    y = lambda v: T + PH * (1 - v / top)
    s = []; head(s, W, H, title, desc, th, bare, ids); titles(s, title, sub, th, z, bare)
    step = 10 if top <= 40 else 20
    for gv in range(0, top + 1, step):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}%</text>')
    stag = W < 500  # narrow version: alternate label rows so neighbouring labels never overlap
    for i, lab in enumerate(xlabels):
        anchor = 'start' if i == 0 else 'end' if i == n - 1 else 'middle'
        dy = z(18) + (z(15) if stag and i % 2 else 0)
        s.append(f'<text x="{x(i):.1f}" y="{y(0) + dy:.1f}" text-anchor="{anchor}" {FONT} font-size="{z(11.5)}" fill="{th["muted"]}">{lab}</text>')
    if xname:
        s.append(f'<text x="{(L + W - R) / 2:.1f}" y="{y(0) + z(36) + (z(15) if stag else 0):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{xname}</text>')
    ends = []
    for lab, vals, ck, dashed in series:
        c = th[ck]; op = 0.7 if ck == 'muted' else th['op'].get(ck, 1)
        pts = ' '.join(f'{x(i):.1f},{y(v):.1f}' for i, v in enumerate(vals))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="2" stroke-linejoin="round"'
                 + (' stroke-dasharray="5 4"' if dashed else '') + '/>')
        for i, v in enumerate(vals):
            s.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="{z(4)}" fill="{c}" fill-opacity="{op}"/>')
        ends.append([y(vals[-1]), lab])
    ends.sort(); gap = z(15)
    for k in range(1, len(ends)):
        if ends[k][0] - ends[k - 1][0] < gap:
            ends[k][0] = ends[k - 1][0] + gap
    for yy, lab in ends:
        s.append(f'<text x="{W - R + z(8)}" y="{yy + z(4):.1f}" {FONT} font-size="{z(12)}" font-weight="600" fill="{th["ink"]}">{lab}</text>')
    return foot(s, H, note, th, z, bare)


def era_series(rows):
    return [(ELAB[e], v, COL[e], e == '2013-16') for e, v in rows]


def bands_svg(title, sub, rows, **kw):
    return lines_svg(title, sub, [BLAB[b] for b in BANDS], era_series(rows), 30, ('tB', 'dB'), note=kw.pop('note', '') or BANDS_N,
                     xname='Coin size, bitcoin', **kw)


def dollars_svg(title, sub, rows, **kw):
    return lines_svg(title, sub, [ULAB[b] for b in USD], era_series(rows), 30, ('tU', 'dU'), note=kw.pop('note', '') or USD_N,
                     xname='US dollars, closing price two days before the spend', **kw)


def taproot_svg(title, sub, rows, **kw):
    ser = [('Seen', rows[0][1], 'e3', False), ('What-if', rows[1][1], 'muted', True)]
    return lines_svg(title, sub, [BLAB[b] for b in BANDS], ser, 30, ('tT', 'dT'), note=kw.pop('note', '') or TAP_N,
                     xname='Coin size, bitcoin', **kw)


def gap_rows(r):
    """[(era, [share % for tiny coins, share % for mid-sized coins])] unrounded, from the same cells as bands.csv."""
    P = r['primary']['eras']
    return [(e, [P[e]['share'][b] * 100 for b, _, _ in GAP_SIZES]) for e in GAP_ERAS]


def gap_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Paired bars: one pair per period, tiny coins beside mid-sized coins, each bar labelled with its share."""
    th = THEMES[theme]; fill = GAP_FILL[theme]; z = lambda v: int(v * scale)
    stack = W < 500   # narrow version: the two legend entries sit on two rows
    T = (0 if bare else z(80)) + z(16); LG = z(40) if stack else z(24); PH = z(200); top = 30
    H = T + LG + PH + z(46) + (0 if bare else z(26))
    L, R = z(44), z(16)
    y = lambda v: T + LG + PH * (1 - v / top)
    s = []; head(s, W, H, title, desc, th, bare, ('tG', 'dG')); titles(s, title, sub, th, z, bare)
    lx = L
    for k, (_, lab, ck) in enumerate(GAP_SIZES):
        c, op = fill[ck]
        ly = T + z(11) + (z(17) * k if stack else 0)
        s.append(f'<rect x="{lx}" y="{ly - z(10)}" width="{z(11)}" height="{z(11)}" fill="{c}" fill-opacity="{op}"/>')
        s.append(f'<text x="{lx + z(16)}" y="{ly}" {FONT} font-size="{z(12)}" fill="{th["ink"]}">{lab}</text>')
        if not stack:
            lx += z(16) + int(len(lab) * z(12) * 0.56) + z(22)
    for gv in range(0, top + 1, 10):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}%</text>')
    n = len(rows); slot = (W - L - R) / n; bw = min(z(58), slot * 0.34); gap = z(4)
    for i, (e, vals) in enumerate(rows):
        cx = L + slot * (i + 0.5)
        for k, v in enumerate(vals):
            c, op = fill[GAP_SIZES[k][2]]
            x0 = cx - bw - gap / 2 if k == 0 else cx + gap / 2
            s.append(f'<rect x="{x0:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{y(0) - y(v):.1f}" fill="{c}" fill-opacity="{op}"/>')
            s.append(f'<text x="{x0 + bw / 2:.1f}" y="{y(v) - z(6):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" font-weight="600" fill="{th["ink"]}">{v:.1f}%</text>')
        s.append(f'<text x="{cx:.1f}" y="{y(0) + z(18):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" font-weight="600" fill="{th["ink"]}">{ELAB[e]}</text>')
        if e == '2023-25':
            s.append(f'<text x="{cx:.1f}" y="{y(0) + z(34):.1f}" text-anchor="middle" {FONT} font-size="{z(11.5)}" fill="{th["muted"]}">{GAP_FLAG}</text>')
    return foot(s, H, note or GAP_N, th, z, bare)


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
    """Downloadable SVG: wrap the title (20px), subtitle (13px) and note (12px) to the width and grow the canvas."""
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
    r = load(); os.makedirs(out, exist_ok=True)
    w = lambda name, head_, rows: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8')).writerows([head_] + rows)
    P = r['primary']['eras']
    w('bands.csv', ['period', 'dates_utc', 'band_btc', 'single_input_spends', 'revealing_multi_key', 'share_pct'],
      [(ELAB[e], EDATES[e], b, P[e]['n_inputs'][b], P[e]['n_numerator'][b], f"{P[e]['share'][b] * 100:.2f}") for e in ERAS for b in BANDS])
    w('taproot.csv', ['band_btc', 'revealed_pct', 'taproot_key_path_pct', 'maximum_possible_pct'],
      [(b, f"{P['2023-25']['share'][b] * 100:.2f}", f"{P['2023-25']['taproot_key_path_share'][b] * 100:.2f}",
        f"{P['2023-25']['maximum_possible_share'][b] * 100:.2f}") for b in BANDS])
    D = r['sensitivities']['dollar_bands']['eras']
    w('dollars.csv', ['period', 'band_usd', 'single_input_spends', 'share_pct'],
      [(ELAB[e], b, D[e]['n_inputs'][b], f"{D[e]['share'][b] * 100:.2f}") for e in ERAS for b in USD])
    open(os.path.join(out, 'gap.svg'), 'w', encoding='utf-8').write(fit_text(gap_svg(*GAP_T, gap_rows(r), desc=GAP_CAP)))
    open(os.path.join(out, 'bands.svg'), 'w', encoding='utf-8').write(fit_text(bands_svg(*BANDS_T, share_rows(r), desc=BANDS_CAP)))
    open(os.path.join(out, 'taproot.svg'), 'w', encoding='utf-8').write(fit_text(taproot_svg(*TAP_T, taproot_rows(r), desc=TAP_CAP)))
    open(os.path.join(out, 'dollars.svg'), 'w', encoding='utf-8').write(
        fit_text(dollars_svg(*USD_T, share_rows(r, 'dollar_bands', bands=USD), desc=USD_CAP)))
    print('rebuilt', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

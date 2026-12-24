#!/usr/bin/env python3
"""Rebuild the three charts and the yearly shares table of the study page on where Bitcoin's fees are assigned, by coin size (F113).

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/results_f113.json (the frozen confirmatory analysis, run once through the run gate) and
   data/publication_f113.json (year-end and time-weighted held value by value band; cells under 10 coins blanked,
   their totals kept in "suppressed").
2. Writes shares.csv: per year, the share of held bitcoin (time-weighted) in coins under 0.01 bitcoin, the share of
   fees assigned to those coins (derived as R x held share, R from the frozen analysis; a redraw, not a recount), R, and fees as a share of miners' pay.
3. Draws panels.svg (key chart: two aligned panels, own scales), shares.svg (both lines on one scale) and feeshare.svg. The page versions are drawn by the page generator from the same
   functions.
Standard library only; no network, no randomness, fixed number formatting. No number is recomputed from the chain.
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', c2='#5b8c3a', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', c2='var(--c2, #5b8c3a)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node, from its own Bitcoin node.'
YEARS = list(range(2015, 2027))   # 2026 is partial (to the end height, Dec 20, 2026) and never a test year
PRIMARY = [2018, 2020, 2022, 2024, 2025]
SMALL_BANDS = range(6)   # value band b = number of digits of the amount in sats minus 1; bands 0-5 = under 1,000,000 sats (0.01 BTC)

SH_T = ('On Bitcoin, small coins carry far more fees than value',
        'On Bitcoin, coins under 0.01 bitcoin: part of all fees, and part of all value, each year 2015 to Dec 20, 2026')
SH_CAP = ('For each year from 2015 to December 20, 2026: the share of all Bitcoin fees carried by coins under 0.01 bitcoin, and the share of all bitcoin held in them. '
          'Bigger coins take a bigger part of each fee. Coins are not owners.')
SH_N = '2026: to Dec 20. Held: average through the year. Each fee shared among the coins spent, bigger coins taking more. Coins are not owners. ' + SRC
PN_T = ('On Bitcoin, small coins carry far more fees than value',
        'On Bitcoin, coins under 0.01 bitcoin: top, part of all fees; bottom, part of all value; each year 2015 to Dec 20, 2026')
PN_CAP = ('On Bitcoin, each year from 2015 to December 20, 2026, coins under 0.01 bitcoin held under half a percent of all bitcoin, yet carried about 12% to 57% of all fees. Coins are not owners.')
PN_N = 'Each panel has its own scale. Held: average across the year\'s blocks. Coins are not owners. ' + SRC
FS_T = ('Fees were a small part of what Bitcoin paid its miners, 2015 to 2026',
        "Fees as a share of everything miners claimed (fees plus new bitcoin), 2015 to Dec 20, 2026")
FS_CAP = ("For each year from 2015 to 2025, and 2026 to December 20, transaction fees as a share of everything Bitcoin paid its miners: fees "
          "plus newly created coins.")
FS_N = '2026: to Dec 20. The rest of miners\' pay was newly created bitcoin. ' + SRC


def load():
    r = json.load(open(os.path.join(DATA, 'results_f113.json'), encoding='utf-8'))
    p = json.load(open(os.path.join(DATA, 'publication_f113.json'), encoding='utf-8'))
    return r, p


def year_rows(r, p):
    """[(year, held share, fee share, R, fees share of miner revenue)] unrounded, as fractions."""
    tw = {}
    for c in p['time_weighted_cells']:
        tw.setdefault(c['year'], {})[c['band']] = c['sat_blocks']
    out = []
    for y in YEARS:
        d = tw.get(y, {}); small = [d.get(b) for b in SMALL_BANDS]
        if None in small:   # a blanked (suppressed) or absent small band: the held share can't be shown from the public cells
            raise SystemExit(f'{y}: small band missing or suppressed in publication_f113.json; cannot derive the held share')
        total = sum(v for v in d.values() if v) + p.get('suppressed', {}).get(str(y), {}).get('tw', 0)
        held = sum(small) / total; R = r['years'][str(y)]['R']
        out.append((y, held, R * held, R, r['years'][str(y)]['fees_share_of_miner_revenue']))
    return out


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
        c = th[ck]; op = 0.7 if ck == 'muted' else 1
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




def panels_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Two aligned panels, same years, each on its own scale: fees carried (top) and bitcoin held (bottom); one dot per year."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T0 = (0 if bare else z(80)) + z(10); PH = z(130); GAP = z(46); LAB = z(18)
    H = T0 + LAB + PH + GAP + LAB + PH + z(48) + (z(15) if W < 500 else 0) + (0 if bare else z(26))
    L, R = z(48), z(24); n = len(rows)
    x = lambda i: L + (W - L - R) * i / (n - 1)
    s = []; head(s, W, H, title, desc, th, bare, ('tP', 'dP')); titles(s, title, sub, th, z, bare)
    panels = [("Share of all fees carried", [r[2] * 100 for r in rows], 'c0', 60, 20, '{:.0f}%'),
              ("Share of all bitcoin held", [r[1] * 100 for r in rows], 'c1', 0.6, 0.2, '{:.1f}%')]
    top_y = T0
    for k, (name, vals, ck, top, step, fmt) in enumerate(panels):
        ty = top_y + LAB; y = lambda v, ty=ty, top=top: ty + PH * (1 - v / top)
        s.append(f'<text x="{L}" y="{top_y + z(12)}" {FONT} font-size="{z(13)}" font-weight="600" fill="{th["ink"]}">{name}</text>')
        g = 0.0
        while g <= top + 1e-9:
            s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if g == 0 else 0.18}" stroke-width="1"/>')
            s.append(f'<text x="{L - 6}" y="{y(g) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{fmt.format(g)}</text>')
            g = round(g + step, 6)
        c = th[ck]
        pts = ' '.join(f'{x(i):.1f},{y(v):.1f}' for i, v in enumerate(vals))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-opacity="0.3" stroke-width="1" stroke-dasharray="2 4"/>')
        for i, v in enumerate(vals):
            hollow = rows[i][0] == 2026
            s.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="{z(4.5)}" fill="{th["bg"] or "none"}" stroke="{c}" stroke-width="2"/>' if hollow
                     else f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="{z(4.5)}" fill="{c}"/>')
        last_y = ty + PH
        top_y = ty + PH + GAP
    stag = W < 500
    for i, r in enumerate(rows):
        anchor = 'start' if i == 0 else 'end' if i == n - 1 else 'middle'
        dy = z(18) + (z(15) if stag and i % 2 else 0)
        lab_ = '2026*' if r[0] == 2026 else str(r[0])
        s.append(f'<text x="{x(i):.1f}" y="{last_y + dy:.1f}" text-anchor="{anchor}" {FONT} font-size="{z(11.5)}" fill="{th["muted"]}">{lab_}</text>')
    s.append(f'<text x="{L}" y="{last_y + z(38) + (z(15) if stag else 0):.1f}" {FONT} font-size="{z(11.5)}" fill="{th["muted"]}">One dot per year. *2026: to Dec 20 (hollow dot).</text>')
    return foot(s, H, note, th, z, bare)


def lab(y):
    return str(y)


def shares_svg(title, sub, rows, **kw):
    ser = [('Fees', [x[2] * 100 for x in rows], 'c0', False), ('Bitcoin held', [x[1] * 100 for x in rows], 'c1', False)]
    return lines_svg(title, sub, [lab(x[0]) for x in rows], ser, 60, ('tS', 'dS'), note=kw.pop('note', '') or SH_N, xname='Year', **kw)


def feeshare_svg(title, sub, rows, **kw):
    ser = [('Fees', [x[4] * 100 for x in rows], 'c2', False)]
    return lines_svg(title, sub, [lab(x[0]) for x in rows], ser, 20, ('tF', 'dF'), note=kw.pop('note', '') or FS_N, xname='Year', **kw)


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
    r, p = load(); rows = year_rows(r, p); os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'shares.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['year', 'primary_test_year', 'held_share_pct_coins_under_0.01_btc', 'fee_share_pct_coins_under_0.01_btc', 'R', 'fees_share_of_miner_pay_pct'])
        for y, h, f, R, fs in rows:
            w.writerow([y, 'yes' if y in PRIMARY else 'no', f'{h * 100:.3f}', f'{f * 100:.2f}', f'{R:.2f}', f'{fs * 100:.2f}'])
    open(os.path.join(out, 'panels.svg'), 'w', encoding='utf-8').write(fit_text(panels_svg(*PN_T, rows, desc=PN_CAP, note=PN_N)))
    open(os.path.join(out, 'shares.svg'), 'w', encoding='utf-8').write(fit_text(shares_svg(*SH_T, rows, desc=SH_CAP)))
    open(os.path.join(out, 'feeshare.svg'), 'w', encoding='utf-8').write(fit_text(feeshare_svg(*FS_T, rows, desc=FS_CAP)))
    print('rebuilt', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

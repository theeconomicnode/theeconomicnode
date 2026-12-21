#!/usr/bin/env python3
"""keychart.py: the two plain bar charts of the article (reading-order rebuild, December 21, 2026).

    share2021.svg   key chart. Three bars: the share of transactions that paid at least 1% of their value in fees in
                    2021, by transaction size. Read from outputs/yearly.csv (column pct_fee_ge_1pct), which
                    code/p008/rebuild_v1.py writes. The yearly lines stay on burden.svg.
    yardstick.svg   Four bars: the change in the count of small transactions relative to large ones about a year after
                    the two tested fee surges, with sizes set in dollars and in fixed amounts of bitcoin. Read from
                    data/results022.json (primary_spec.vs_large and sensitivities.price_neutral_fixed_sats.vs_large).
                    The intervals and the trend comparison stay on gaps.svg and pricecheck.svg.

No new analysis and no new number: both charts redraw figures the frozen runs already wrote. Called by code/rebuild.py
after both parts are rebuilt. Standard library only; fixed number formats, so the output is byte-for-byte reproducible.
Colours are tools/chart_palette.py's ORANGE (bitcoin-side quantities) and BLUE (dollar quantities), copied here so the
package rebuilds alone."""
import csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', grid='#d0d7de', orange='#c2571a', blue='#2f6fb3'),
          'page': dict(bg='', ink='var(--ink)', muted='var(--ink3)', grid='var(--line)', orange='var(--btc)', blue='var(--usd)')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
MINUS = '\u2212'

SHARE_T = ('In 2021, 76% of Bitcoin transactions under $100 paid 1% or more in fees',
           'Share of transactions that paid at least 1% of their value in fees, by transaction size, 2021')
SHARE_READ = 'How to read: each bar is one size of transaction. A longer bar means more of them paid at least 1% in fees.'
SHARE_NOTE = 'Bitcoin, 2021. Transactions by recorded value, not people or payments. Source: theeconomicnode.com'
SIZES = (('small', 'Under $100'), ('mid', '$100 to under $10,000'), ('large', '$10,000 or more'))

YARD_T = ('Small Bitcoin transactions: down 16% sized in dollars, up 144% sized in bitcoin',
          'Change in the count of small transactions relative to large ones, about a year after two fee surges')
YARD_READ = ('How to read: left of the line, small transactions fell relative to large ones. Right of it, they grew. '
             'The title gives the 2020–21 surge.')
YARD_NOTE = 'Bitcoin. Small against large transactions, not people or payments. Source: theeconomicnode.com'
SURGES = (('2020-07', 'After the 2020–21 fee surge'), ('2023-24', 'After the 2023–24 fee surge'))


def wrap(text, n):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + ([cur] if cur else [])


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('$', '&#36;')


def share_rows(out):
    """[(label, percent)] for 2021, from the yearly table the frozen version 1 analysis wrote."""
    with open(os.path.join(out, 'yearly.csv'), newline='') as fh:
        got = {r['size']: float(r['pct_fee_ge_1pct']) for r in csv.DictReader(fh) if r['year'] == '2021'}
    return [(label, got[key]) for key, label in SIZES]


def yard_rows():
    """[(surge label, percent with sizes in dollars, percent with sizes in fixed bitcoin amounts)]."""
    r = json.load(open(os.path.join(HERE, '..', 'data', 'results022.json'), encoding='utf-8'))['episodes']
    return [(label, r[k]['primary_spec']['vs_large']['gap'], r[k]['sensitivities']['price_neutral_fixed_sats']['vs_large']['gap'])
            for k, label in SURGES]


def pct(v):
    return f'{v:.2f}%' if v < 1 else f'{v:.0f}%'


def signed(v):
    return (MINUS if v < 0 else '+') + f'{abs(v):.0f}%'


def _frame(title, sub, read, note, W, bare, scale, plot_h, desc, th, ids):
    """Header and footer text and the plot's top edge. Returns (svg lines so far, top of plot, total height, footer)."""
    z = lambda v: int(v * scale)
    tl, sl = ([], []) if bare else (wrap(title, 43 if W >= 500 else 30), wrap(sub, 78 if W >= 500 else 52))
    top = 0 if bare else 34 + 27 * (len(tl) - 1) + 26 + 18 * (len(sl) - 1) + 20
    rl, nl = ([], []) if bare else (wrap(read, 80 if W >= 500 else 54), wrap(note, 88 if W >= 500 else 60))
    H = top + plot_h + (0 if bare else 22 + 18 * len(rl) + 6 + 17 * len(nl))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="{ids[0]} {ids[1]}"><title id="{ids[0]}">{esc(title)}</title><desc id="{ids[1]}">{esc(desc)}</desc>']
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    for i, l in enumerate(tl):
        s.append(f'<text x="16" y="{34 + 27 * i}" {FONT} font-size="22" font-weight="650" fill="{th["ink"]}">{esc(l)}</text>')
    for i, l in enumerate(sl):
        s.append(f'<text x="16" y="{34 + 27 * (len(tl) - 1) + 26 + 18 * i}" {FONT} font-size="14" fill="{th["muted"]}">{esc(l)}</text>')
    foot = []
    y0 = top + plot_h + 22
    for i, l in enumerate(rl):
        foot.append(f'<text x="16" y="{y0 + 18 * i}" {FONT} font-size="14" fill="{th["ink"]}">{esc(l)}</text>')
    for i, l in enumerate(nl):
        foot.append(f'<text x="16" y="{y0 + 18 * len(rl) + 6 + 17 * i}" {FONT} font-size="13" fill="{th["muted"]}">{esc(l)}</text>')
    return s, top, H, foot


def share_svg(rows, W=600, theme='file', scale=1.0, bare=False, ids=('kt', 'kd')):
    """Three horizontal bars from one zero line, the size named above each bar and the share at its end."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    row_h, bar_h = z(62), z(26)
    desc = ('Share of Bitcoin transactions that paid at least 1% of their value in fees in 2021, by size: '
            + '; '.join(f'{label} {pct(v)}' for label, v in rows) + '.')
    s, top, H, foot = _frame(*SHARE_T, SHARE_READ, SHARE_NOTE, W, bare, scale, row_h * len(rows) + z(8), desc, th, ids)
    L, R = 16, z(64)
    x = lambda v: L + (W - L - R) * v / 100
    for i, (label, v) in enumerate(rows):
        y = top + row_h * i
        s.append(f'<text x="{L}" y="{y + z(18)}" {FONT} font-size="{z(15)}" fill="{th["ink"]}">{esc(label)}</text>')
        w = max(x(v) - L, 2.0)
        s.append(f'<rect x="{L}" y="{y + z(26)}" width="{w:.1f}" height="{bar_h}" rx="3" fill="{th["orange"]}"/>')
        s.append(f'<text x="{L + w + 8:.1f}" y="{y + z(26) + bar_h * 0.5 + z(5):.1f}" {FONT} font-size="{z(16)}" font-weight="650" fill="{th["ink"]}">{pct(v)}</text>')
    return '\n'.join(s + foot + ['</svg>']) + '\n'


def yard_svg(rows, W=600, theme='file', scale=1.0, bare=False, ids=('yt', 'yd')):
    """Two bars for each surge from one zero line: sizes set in dollars (blue), sizes set in bitcoin (orange)."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    grp_h, bar_h, lo, hi = z(142), z(22), -45.0, 185.0
    desc = ('Change in the count of small Bitcoin transactions relative to large ones, about a year after each fee surge: '
            + '; '.join(f'{label}: sizes set in dollars {signed(d)}, sizes set in bitcoin {signed(b)}' for label, d, b in rows) + '.')
    s, top, H, foot = _frame(*YARD_T, YARD_READ, YARD_NOTE, W, bare, scale, grp_h * len(rows) + z(26), desc, th, ids)
    L, R = 16, z(16)
    x = lambda v: L + (W - L - R) * (v - lo) / (hi - lo)
    plot_bottom = top + grp_h * len(rows) - z(8)
    s.append(f'<text x="{x(0):.1f}" y="{plot_bottom + z(16)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">no change</text>')
    for i, (label, d, b) in enumerate(rows):
        y = top + grp_h * i
        s.append(f'<text x="16" y="{y + z(16)}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{esc(label)}</text>')
        s.append(f'<line x1="{x(0):.1f}" x2="{x(0):.1f}" y1="{y + z(28)}" y2="{y + grp_h - z(8)}" stroke="{th["muted"]}" stroke-width="1"/>')
        for j, (name, v, col) in enumerate((('Sizes set in dollars', d, th['blue']), ('Sizes set in bitcoin', b, th['orange']))):
            ly = y + z(42) + z(50) * j
            by = ly + z(7)
            a, e = sorted((x(0), x(v)))
            s.append(f'<text x="{x(0) + 6 if v < 0 else x(0) + 2:.1f}" y="{ly}" {FONT} font-size="{z(13)}" fill="{th["ink"]}">{name}</text>')
            s.append(f'<rect x="{a:.1f}" y="{by}" width="{e - a:.1f}" height="{bar_h}" rx="3" fill="{col}"/>')
            if v < 0:
                s.append(f'<text x="{a - 6:.1f}" y="{by + bar_h * 0.5 + z(5):.1f}" text-anchor="end" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{signed(v)}</text>')
            else:
                s.append(f'<text x="{e + 6:.1f}" y="{by + bar_h * 0.5 + z(5):.1f}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{signed(v)}</text>')
    return '\n'.join(s + foot + ['</svg>']) + '\n'


def page_svg(name, W, cls, out=None):
    """The chart as the article shows it: no title or footer (the page prints them), the site's colour variables, larger
    lettering at phone width. page_svg('share2021', 420, 'narrow')."""
    out = out or os.path.join(HERE, '..', 'outputs')
    scale = 1.0 if W >= 500 else 1.12
    n = '' if cls == 'wide' else '2'
    if name == 'share2021':
        svg = share_svg(share_rows(out), W=W, theme='page', scale=scale, bare=True, ids=('kt' + n, 'kd' + n))
    elif name == 'yardstick':
        svg = yard_svg(yard_rows(), W=W, theme='page', scale=scale, bare=True, ids=('yt' + n, 'yd' + n))
    else:
        raise SystemExit('page_svg: share2021 or yardstick')
    return svg.replace('<svg ', f'<svg class="{cls}" ', 1).rstrip('\n')


def main(out):
    open(os.path.join(out, 'share2021.svg'), 'w', encoding='utf-8').write(share_svg(share_rows(out)))
    open(os.path.join(out, 'yardstick.svg'), 'w', encoding='utf-8').write(yard_svg(yard_rows()))

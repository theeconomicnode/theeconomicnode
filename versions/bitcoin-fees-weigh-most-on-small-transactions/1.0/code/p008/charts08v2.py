#!/usr/bin/env python3
"""charts08v2.py: the three new charts of study #8 version 2, drawn from the frozen P008b output (data/results008b.json).

    python3 code/charts08v2.py <output folder>     writes elasticity.svg, mechanism.svg, composition.svg (file theme)

The page uses page_svg() for the same charts with the site's colour variables. Nothing is recomputed: every value is
read from results008b.json as the frozen run wrote it."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data', 'p008')
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', line='#d0d7de', a='#c2571a', b='#2f6fb3', c='#1f2328'),
          'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', line='var(--line)', a='var(--btc)', b='var(--usd)', c='var(--ink)')}
F = 'font-family="Inter, system-ui, sans-serif"'
FOOT = 'Transactions, not people. Source: The Economic Node, own full node.'
YEARS = [str(y) for y in range(2017, 2027)]


def get():
    R = json.load(open(os.path.join(DATA, 'results008b.json')))
    S = R['series']; G = R['H1']['grid']
    return {'years': YEARS,
            'all': [(S[y]['all_sum']['b_fee'], *G['all_sum']['by_year'][y]['ci95']) for y in YEARS],
            'exd': [(S[y]['exd_sum']['b_fee'], *G['exd_sum']['by_year'][y]['ci95']) for y in YEARS],
            'split': [(S[y]['all_sum']['b_vsize'], S[y]['all_sum']['b_rate']) for y in YEARS],
            'split_exd': [(S[y]['exd_sum']['b_vsize'], S[y]['exd_sum']['b_rate']) for y in YEARS],
            'share_raw': [S[y]['all_shares']['small_tx_share'] for y in YEARS],
            'share_exd': [S[y]['exd_shares']['small_tx_share'] for y in YEARS], 'R': R}


def frame(W, H, th, title, sub, bare):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"' + ('' if bare else ' aria-labelledby="t d"') + '>']
    if not bare: s.append(f'<title id="t">{title}</title><desc id="d">%%DESC%%</desc>')
    if th['bg']: s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="34" {F} font-size="22" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="60" {F} font-size="16" fill="{th["muted"]}">{sub}</text>')
    return s


def close(s, W, H, th, bare, desc):
    if not bare: s.append(f'<text x="16" y="{H - 10}" {F} font-size="12" fill="{th["muted"]}">{FOOT}</text>')
    s.append('</svg>'); return '\n'.join(s).replace('%%DESC%%', desc) + '\n'


def xyears(W, L, R):
    n = len(YEARS); return lambda i: L + (R - L) * (i + 0.5) / n


def elasticity_svg(d, th, W=600, bare=False, desc=''):
    """How far fees are from proportional: yearly elasticity of fee to value, all kinds (tested) and data-excluded."""
    T = 0 if bare else 76; H = T + 330 + (0 if bare else 44)
    s = frame(W, H, th, 'Fees rise far less than value', 'How much the fee rises for 1% more value moved, by year, with 95% interval', bare)
    top, bot, L, R = T + 24, T + 270, 46, W - 12
    yv = lambda v: bot - (bot - top) * v / 1.0; x = xyears(W, L, R)
    for g in (0, 0.25, 0.5, 0.75, 1.0):
        s.append(f'<line x1="{L}" y1="{yv(g):.1f}" x2="{R}" y2="{yv(g):.1f}" stroke="{th["line"]}" stroke-width="{2 if g in (0.5, 1.0) else 1}"' + (' stroke-dasharray="6 4"' if g == 0.5 else '') + '/>')
        s.append(f'<text x="{L - 6}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g:g}</text>')
    s.append(f'<text x="{R}" y="{yv(1.0) - 6:.1f}" {F} font-size="13" text-anchor="end" fill="{th["ink"]}">1 = fee grows in step with value</text>')
    s.append(f'<text x="{R}" y="{yv(0.5) - 6:.1f}" {F} font-size="13" text-anchor="end" fill="{th["ink"]}">0.5 = the bar set in advance</text>')
    off = 5 if W >= 500 else 3
    for i, ((a, al, ah), (e, el, eh)) in enumerate(zip(d['all'], d['exd'])):
        for v, lo, hi, col, dx in ((a, al, ah, th['a'], -off), (e, el, eh, th['b'], off)):
            s.append(f'<line x1="{x(i) + dx:.1f}" y1="{yv(lo):.1f}" x2="{x(i) + dx:.1f}" y2="{yv(hi):.1f}" stroke="{col}" stroke-width="3" stroke-opacity="0.45"/>')
            s.append(f'<circle cx="{x(i) + dx:.1f}" cy="{yv(v):.1f}" r="{4.5 if W >= 500 else 3.5}" fill="{col}"/>')
        if W >= 500 or i % 2 == 0:
            s.append(f'<text x="{x(i):.1f}" y="{bot + 20}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{d["years"][i]}</text>')
    s.append(f'<circle cx="22" cy="{bot + 40}" r="5" fill="{th["a"]}"/><text x="32" y="{bot + 45}" {F} font-size="13" fill="{th["ink"]}">All transactions (the test)</text>')
    s.append(f'<circle cx="{216 if W >= 500 else 22}" cy="{bot + (40 if W >= 500 else 58)}" r="5" fill="{th["b"]}"/><text x="{226 if W >= 500 else 32}" y="{bot + (45 if W >= 500 else 63)}" {F} font-size="13" fill="{th["ink"]}">Excluding data-carrying transactions</text>')
    return close(s, W, H, th, bare, desc)


def mechanism_svg(d, th, W=600, bare=False, desc=''):
    """H2a: each year's elasticity split exactly into a size part and a fee-rate part (all transactions)."""
    T = 0 if bare else 76; H = T + 300 + (0 if bare else 44)
    s = frame(W, H, th, 'For a typical transaction, the rate does most of it', 'Each year’s elasticity, split into size and fee rate (all transactions)', bare)
    top, bot, L, R = T + 20, T + 240, 46, W - 12
    yv = lambda v: bot - (bot - top) * v / 0.35; x = xyears(W, L, R); bw = (R - L) / len(YEARS) * 0.6
    for g in (0, 0.1, 0.2, 0.3):
        s.append(f'<line x1="{L}" y1="{yv(g):.1f}" x2="{R}" y2="{yv(g):.1f}" stroke="{th["line"]}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g:g}</text>')
    for i, (sz, rt) in enumerate(d['split']):
        s.append(f'<rect x="{x(i) - bw / 2:.1f}" y="{yv(sz):.1f}" width="{bw:.1f}" height="{yv(0) - yv(sz):.1f}" fill="{th["c"]}" fill-opacity="0.55"/>')
        s.append(f'<rect x="{x(i) - bw / 2:.1f}" y="{yv(sz + rt):.1f}" width="{bw:.1f}" height="{yv(sz) - yv(sz + rt):.1f}" fill="{th["a"]}"/>')
        if W >= 500 or i % 2 == 0:
            s.append(f'<text x="{x(i):.1f}" y="{bot + 20}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{d["years"][i]}</text>')
    s.append(f'<rect x="16" y="{bot + 32}" width="12" height="12" fill="{th["a"]}"/><text x="34" y="{bot + 43}" {F} font-size="13" fill="{th["ink"]}">Fee rate (pay more per byte)</text>')
    s.append(f'<rect x="{230 if W >= 500 else 16}" y="{bot + (32 if W >= 500 else 50)}" width="12" height="12" fill="{th["c"]}" fill-opacity="0.55"/><text x="{248 if W >= 500 else 34}" y="{bot + (43 if W >= 500 else 61)}" {F} font-size="13" fill="{th["ink"]}">Size (take more space)</text>')
    return close(s, W, H, th, bare, desc)


def composition_svg(d, th, W=600, bare=False, desc=''):
    """H3: share of transactions in the under-$100 class, counting everything vs excluding data-carrying patterns."""
    T = 0 if bare else 76; H = T + 300 + (0 if bare else 44)
    s = frame(W, H, th, 'Data-carrying traffic swells the small class', 'Transactions under $100 as a share of all transactions, two ways of counting', bare)
    top, bot, L, R = T + 20, T + 240, 46, W - 12
    yv = lambda v: bot - (bot - top) * v / 0.6; x = xyears(W, L, R)
    for g in (0, 0.2, 0.4, 0.6):
        s.append(f'<line x1="{L}" y1="{yv(g):.1f}" x2="{R}" y2="{yv(g):.1f}" stroke="{th["line"]}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g * 100:.0f}%</text>')
    up = ' '.join(f'{x(i):.1f},{yv(v):.1f}' for i, v in enumerate(d['share_raw']))
    lo = ' '.join(f'{x(i):.1f},{yv(v):.1f}' for i, v in reversed(list(enumerate(d['share_exd']))))
    s.append(f'<polygon points="{up} {lo}" fill="{th["a"]}" fill-opacity="0.12"/>')
    for key, col in (('share_raw', th['a']), ('share_exd', th['b'])):
        pts = ' '.join(f'{x(i):.1f},{yv(v):.1f}' for i, v in enumerate(d[key]))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3"/>')
        for i, v in enumerate(d[key]): s.append(f'<circle cx="{x(i):.1f}" cy="{yv(v):.1f}" r="3.5" fill="{col}"/>')
    for i in range(len(YEARS)):
        if W >= 500 or i % 2 == 0:
            s.append(f'<text x="{x(i):.1f}" y="{bot + 20}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{d["years"][i]}</text>')
    s.append(f'<line x1="16" y1="{bot + 38}" x2="30" y2="{bot + 38}" stroke="{th["a"]}" stroke-width="3"/><text x="36" y="{bot + 43}" {F} font-size="13" fill="{th["ink"]}">Counting everything</text>')
    s.append(f'<line x1="{200 if W >= 500 else 16}" y1="{bot + (38 if W >= 500 else 56)}" x2="{214 if W >= 500 else 30}" y2="{bot + (38 if W >= 500 else 56)}" stroke="{th["b"]}" stroke-width="3"/><text x="{220 if W >= 500 else 36}" y="{bot + (43 if W >= 500 else 61)}" {F} font-size="13" fill="{th["ink"]}">Excluding data-carrying transactions</text>')
    return close(s, W, H, th, bare, desc)


CHARTS = {'elasticity': elasticity_svg, 'mechanism': mechanism_svg, 'composition': composition_svg}


def alt(name):
    """Short text alternative with the chart's numbers, for screen readers (the page also has a numbers table)."""
    d = get(); Y = d['years']
    if name == 'elasticity':
        return ('Elasticity of fee to value by year, 2017 to 2026 (2026 through December 6). All transactions: '
                + ', '.join(f'{y} {a[0]:.2f}' for y, a in zip(Y, d['all'])) + '. Excluding data-carrying transactions: '
                + ', '.join(f'{y} {e[0]:.2f}' for y, e in zip(Y, d['exd'])) + '. Every year is below the 0.5 bar.')
    if name == 'mechanism':
        return 'Each year’s elasticity split into size and fee rate, all transactions (2026 through December 6): ' + ', '.join(
            f'{y} size {a:.3f}, rate {b:.3f}' for y, (a, b) in zip(Y, d['split'])) + '.'
    return ('Transactions under $100 as a share of all transactions, 2017 to 2026 (2026 through December 6). Counting everything: ' + ', '.join(
        f'{y} {100 * v:.0f}%' for y, v in zip(Y, d['share_raw'])) + '. Excluding data-carrying transactions: ' + ', '.join(
        f'{y} {100 * v:.0f}%' for y, v in zip(Y, d['share_exd'])) + '.')


def page_svg(name, W, cls):
    """Inline chart for the page. Wide and narrow versions are switched by CSS display, so only one is ever exposed."""
    svg = CHARTS[name](get(), THEMES['page'], W=W, bare=True)
    return svg.replace('<svg ', f'<svg class="{cls}" aria-label="{alt(name)}" ', 1)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'outputs'); os.makedirs(out, exist_ok=True); d = get()
    for n, fn in CHARTS.items():
        open(os.path.join(out, n + '.svg'), 'w').write(fn(d, THEMES['file'], desc=f'Study #8 chart: {n}'))
    print('charts written to', out)

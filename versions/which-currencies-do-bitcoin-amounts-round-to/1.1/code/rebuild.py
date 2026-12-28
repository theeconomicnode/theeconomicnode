#!/usr/bin/env python3
"""Rebuild every published table and chart of "Which currencies do Bitcoin amounts round to?" (#6).

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads the daily aggregates in data/ (daily006_x.csv.gz, daily006_n.csv.gz), exported from the confirmation run.
2. Runs the frozen analysis, analyse() in code/study006.py (sha256 in protocol/MANIFEST-2026-12-10d.txt), on them:
   tests.json equals the confirmatory results (the three transaction counts, which come from the collector,
   are added from the run record below).
3. Writes descriptive tables: by currency (whole window and 2023-26, under $10k), USD by size, and by year.
4. Draws currencies-2023-26.svg (key chart), currencies.svg (pooled), sizes.svg, by-year.svg (dollar and euro by year) and
   placebos-2023-26.svg (each currency against its 16 made-up exchange rates); page_svg() draws the page versions from the
   same functions.
Standard library only.
"""
import collections, csv, gzip, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import study006 as S  # noqa: E402

DATA = os.path.join(HERE, '..', 'data')
RUN = {'transactions_read': 995869608, 'sample_transactions_excluded': 10059755, 'sample_share': 0.010000458650494726}
CUR = ('USD', 'EUR', 'CNY', 'JPY', 'GBP')
NAMES = {'USD': 'US dollar', 'EUR': 'Euro', 'CNY': 'Chinese yuan', 'JPY': 'Japanese yen', 'GBP': 'British pound'}
BINS = (('a', 'under $3,000'), ('b', '$3,000 to $10,000'), ('c', '$10,000 to $30,000'), ('d', '$30,000 or more'))


def num(s):
    return float(s) if ('.' in s or 'e' in s or 'n' in s) else int(s)


def load():
    out = {}
    with gzip.open(os.path.join(DATA, 'daily006_n.csv.gz'), 'rt', encoding='utf-8') as f:
        next(f)
        for line in f:
            d, b, na, nc, h = line.rstrip('\n').split(',')
            e = out.setdefault(d, [{}, {}, h == '1'])
            e[1][b] = [num(na), num(nc)]
    with gzip.open(os.path.join(DATA, 'daily006_x.csv.gz'), 'rt', encoding='utf-8') as f:
        next(f)
        for line in f:
            d, nm, b, nu, ex = line.rstrip('\n').split(',')
            out[d][0][(nm, b)] = [num(nu), float(ex)]
    return {d: (v[0], v[1], v[2]) for d, v in out.items()}


def share(daily, names, bins, keep=lambda d: True):
    num_ = den = 0.0
    for d in sorted(daily):
        x, n, h = daily[d]
        if not h or not keep(d):
            continue
        num_ += sum(x.get((nm, b), (0, 0))[0] - x.get((nm, b), (0, 0))[1] for nm in names for b in bins)
        den += sum(n.get(b, (0, 0))[0] for b in bins)
    return num_ / den if den else float('nan')


# Colours from tools/chart_palette.py (December 20, 2026): the dollar, or the one currency a chart points at, is blue;
# the others are grey. c0 = the highlight, c1 = context.
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#2f6fb3', c1='#59636e', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--usd, #2f6fb3)', c1='var(--ink3, #59636e)', grid='currentColor')}


def bar_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """rows: [(label, value_in_pp, highlight)]; horizontal bars from zero; negative values drawn as zero, labelled."""
    th = THEMES[theme]; F = 'font-family="Inter, system-ui, sans-serif"'; z = lambda v: int(v * scale)
    bh, gap = z(22), z(18)
    T = (0 if bare else z(76)) + z(18)
    H = T + len(rows) * (bh + gap + z(16)) + (0 if bare else z(30))
    L, R = 16, z(96)
    vmax = max(max(v for _, v, _ in rows), 0.01) * 1.04
    x = lambda v: L + (W - L - R) * max(v, 0) / vmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         + ('' if bare else ' aria-labelledby="t d"') + '>' + ('' if bare else f'<title id="t">{title}</title><desc id="d">{desc}</desc>')]
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">{sub}</text>')
    top = T
    for lab, v, hi in rows:
        s.append(f'<text x="{L}" y="{top}" {F} font-size="{z(16)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        top += z(6)
        w = x(v) - L
        if w > 0:
            s.append(f'<rect x="{L}" y="{top}" width="{w:.1f}" height="{bh - z(4)}" fill="{th["c0" if hi else "c1"]}"/>')
        s.append(f'<text x="{L + w + 6:.1f}" y="{top + bh / 2 + z(3):.1f}" {F} font-size="{z(15)}" fill="{th["ink"]}">{v:.2f}%</text>')
        top += bh + gap + z(10)
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {F} font-size="{z(13)}" fill="{th["muted"]}">{note or "2020 to November 2026. Amounts, not people. Source: The Economic Node."}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


# Working titles only: standalone.SPEC holds the title, subtitle and note each image and the page show.
CURR_T = ('The dollar leads every other currency', 'Extra share of amounts on round figures, more than luck would give, under $10,000')
RECENT_T = ('The dollar is far ahead of the other four', 'Extra share of amounts on round figures, more than luck would give, under $10,000, 2023 to November 2026')
SIZE_T = ('The dollar habit sits in small amounts', 'Extra share of amounts on round dollar figures, more than luck would give, by size')


YEAR_T = ('The dollar pattern held in every year', 'Extra share of amounts on round figures, more than luck would give, under $10,000, by year')
PLACEBO_T = ('Only the euro beats its made-up rates, and faintly', 'Each currency (large dot) against its 16 made-up exchange rates (small dots), under $10,000, 2023 to Nov 2026')
MULTS = ('0.55', '0.646', '0.754', '0.886', '1.065', '1.175', '1.429', '1.679', '1.884', '2.304', '2.707', '3.181', '3.715', '4.365', '5.309', '5.991')


def year_svg(title, sub, yearly, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Dot-and-line chart: dollar and euro excess (percent) by year; yearly = [(year, {cur: value_pct})]."""
    th = THEMES[theme]; F = 'font-family="Inter, system-ui, sans-serif"'; z = lambda v: int(v * scale)
    compact = W < 500   # phone width: the two names sit in a row above the plot, so the seven years have room
    T = (0 if bare else z(84)) + z(14) + (z(26) if compact else 0); PH = z(230); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(46), (z(14) if compact else z(70))
    vmax = 3.5
    n = len(yearly)
    xs = lambda i: L + (W - L - R) * (i + 0.5) / n
    ys = lambda v: T + PH * (1 - max(v, 0) / vmax)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         + ('' if bare else ' aria-labelledby="ty dy"') + '>' + ('' if bare else f'<title id="ty">{title}</title><desc id="dy">{desc}</desc>')]
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(15)}" fill="{th["muted"]}">{sub}</text>')
    for g in (0, 1, 2, 3):
        y = ys(g)
        s.append(f'<line x1="{L}" x2="{W - R + z(10)}" y1="{y:.1f}" y2="{y:.1f}" stroke="{th["grid"]}" stroke-opacity="0.35" stroke-width="1"/>')
        s.append(f'<text x="{L - 8}" y="{y + z(5):.1f}" text-anchor="end" {F} font-size="{z(14)}" fill="{th["muted"]}">{g}%</text>')
    for c, col in (('USD', 'c0'), ('EUR', 'c1')):
        pts = [(xs(i), ys(v[c])) for i, (_, v) in enumerate(yearly)]
        weak = [c == 'EUR' and y < '2023' for y, _ in yearly]
        for k in range(len(pts) - 1):
            dash = ' stroke-dasharray="4 4"' if weak[k + 1] else ''
            s.append(f'<line x1="{pts[k][0]:.1f}" y1="{pts[k][1]:.1f}" x2="{pts[k + 1][0]:.1f}" y2="{pts[k + 1][1]:.1f}" stroke="{th[col]}" stroke-width="{max(2, z(2.5))}"{dash}/>')
        for (a, b), w in zip(pts, weak):
            s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{z(4.5)}" fill="{th["bg"] or "none" if w else th[col]}" stroke="{th[col]}" stroke-width="2"/>')
        name = 'US dollar' if c == 'USD' else 'Euro'
        if compact:
            kx = L + (0 if c == 'USD' else z(112)); ky = T - z(22)
            s.append(f'<line x1="{kx}" y1="{ky}" x2="{kx + z(18)}" y2="{ky}" stroke="{th[col]}" stroke-width="{max(2, z(2.5))}"/><circle cx="{kx + z(9)}" cy="{ky}" r="{z(4.5)}" fill="{th[col]}"/>')
            s.append(f'<text x="{kx + z(24)}" y="{ky + z(5)}" {F} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{name}</text>')
        else:
            a, b = pts[-1]
            s.append(f'<text x="{a + z(10):.1f}" y="{b + z(5):.1f}" {F} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{name}</text>')
    usd = [v['USD'] for _, v in yearly]
    for i, (y, v) in enumerate(yearly):
        dip = 0 < i < n - 1 and usd[i] < usd[i - 1] and usd[i] < usd[i + 1]   # at a low point the number goes under the dot, clear of the line
        s.append(f'<text x="{xs(i):.1f}" y="{ys(v["USD"]) + (z(20) if dip else -z(10)):.1f}" text-anchor="middle" {F} font-size="{z(13)}" fill="{th["ink"]}">{v["USD"]:.1f}%</text>')
        s.append(f'<text x="{xs(i):.1f}" y="{T + PH + z(24)}" text-anchor="middle" {F} font-size="{z(14)}" fill="{th["muted"]}">{y if y != "2026" else "2026*"}</text>')
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {F} font-size="{z(13)}" fill="{th["muted"]}">{note or "*2026 to November 30. Euro 2020 to 2022 not interpretable (method artefact). Source: The Economic Node."}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def strip_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """rows: [(label, real_pct, [placebo_pct x16])]; one line per currency, placebos as small dots."""
    th = THEMES[theme]; F = 'font-family="Inter, system-ui, sans-serif"'; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(18); RH = z(54); H = T + len(rows) * RH + z(34) + (0 if bare else z(26))
    L, R = z(130), z(24)
    lo, hi = -0.3, 0.45
    x = lambda v: L + (W - L - R) * (min(max(v, lo), hi) - lo) / (hi - lo)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         + ('' if bare else ' aria-labelledby="tp dp"') + '>' + ('' if bare else f'<title id="tp">{title}</title><desc id="dp">{desc}</desc>')]
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(14)}" fill="{th["muted"]}">{sub}</text>')
    bottom = T + len(rows) * RH
    for g in (-0.2, 0, 0.2, 0.4):
        s.append(f'<line x1="{x(g):.1f}" x2="{x(g):.1f}" y1="{T - z(8)}" y2="{bottom}" stroke="{th["grid"]}" stroke-opacity="{0.8 if g == 0 else 0.35}" stroke-width="1"/>')
        s.append(f'<text x="{x(g):.1f}" y="{bottom + z(20)}" text-anchor="middle" {F} font-size="{z(14)}" fill="{th["muted"]}">{f"{g:g}".replace("-", "−")}%</text>')   # the minus sign in the number only, never in the attribute names
    for i, (lab, v, nulls) in enumerate(rows):
        cy = T + i * RH + RH / 2
        s.append(f'<text x="{L - 12}" y="{cy + z(5):.1f}" text-anchor="end" {F} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        for nv in nulls:
            s.append(f'<circle cx="{x(nv):.1f}" cy="{cy:.1f}" r="{z(3.5)}" fill="{th["muted"]}" fill-opacity="0.45"/>')
        hiv = v > max(nulls)
        s.append(f'<circle cx="{x(v):.1f}" cy="{cy:.1f}" r="{z(7)}" fill="{th["c0" if hiv else "c1"]}"/>')
        s.append(f'<text x="{x(v):.1f}" y="{cy - z(12):.1f}" text-anchor="middle" {F} font-size="{z(13)}" font-weight="650" fill="{th["ink"]}">{v:.2f}%</text>'.replace('>-', '>−'))
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {F} font-size="{z(13)}" fill="{th["muted"]}">{note or "Outputs, not people. Source: The Economic Node."}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def placebo_rows(daily):
    keep = lambda d: d >= '2023'
    out = []
    for c in CUR:
        real = 100 * share(daily, [c], ('a', 'b'), keep)
        nulls = [] if c == 'USD' else [100 * share(daily, [f'{c}_x{m}'], ('a', 'b'), keep) for m in MULTS]
        out.append((NAMES[c], real, nulls))
    return out


def strip_rows(prows):
    return [r for r in prows if r[2]]


def currency_rows(tab):
    return [(NAMES[c], 100 * tab[c], c == 'USD') for c in CUR]


def size_rows(sizes):
    return [(lab, 100 * sizes[b], True) for b, lab in BINS]


def build(daily):
    res = S.analyse(daily)
    res.update(RUN)
    tab = {c: share(daily, [c], ('a', 'b')) for c in CUR}
    sizes = {b: share(daily, ['USD'], (b,)) for b, _ in BINS}
    years = sorted({d[:4] for d in daily})
    yearly = [(y, c, share(daily, [c], ('a', 'b'), lambda d, y=y: d[:4] == y)) for y in years for c in CUR]
    return res, tab, sizes, yearly, placebo_rows(daily)


def charts(res, tab, sizes, yearly, prows):
    """name -> (drawing function, working title pair, rows, description, footer) for the five charts."""
    ratio = tab['USD'] / tab['EUR'] if tab['EUR'] > 0 else float('nan')
    rec = {c: res['secondary'][f'{c}|p4|lt10k']['excess'] for c in CUR}
    yv = {}
    for y, c, v in yearly:
        yv.setdefault(y, {})[c] = 100 * v
    yrows = sorted(yv.items())
    return {
        'currencies': (bar_svg, CURR_T, currency_rows(tab),
            f'Under $10,000: US dollar {100 * tab["USD"]:.2f}%, euro {100 * tab["EUR"]:.2f}%, yuan {100 * tab["CNY"]:.2f}%, yen {100 * tab["JPY"]:.2f}%, pound {100 * tab["GBP"]:.2f}% of amounts more than luck would give; the dollar about {ratio:.0f} times the euro.', ''),
        'sizes': (bar_svg, SIZE_T, size_rows(sizes),
            'Round-dollar extra share by the dollar size of the round amount: ' + '; '.join(f'{lab} {100 * sizes[b]:.2f}%' for b, lab in BINS) + '.', ''),
        'currencies-2023-26': (bar_svg, RECENT_T, currency_rows(rec),
            'Under $10,000, 2023 to November 2026: ' + ', '.join(f'{NAMES[c]} {100 * rec[c]:.2f}%' for c in CUR) + ' of amounts more than luck would give (negative = no extra share).',
            '2023 to November 2026. Amounts, not people. Ordering descriptive. Source: The Economic Node.'),
        'by-year': (year_svg, YEAR_T, yrows,
            'Round-amount extra share under $10,000 by year. US dollar: ' + ', '.join(f'{y} {v["USD"]:.2f}%' for y, v in yrows)
            + '. Euro: ' + ', '.join(f'{y} {v["EUR"]:.2f}%' for y, v in yrows) + ' (2020 to 2022 cannot be read).', ''),
        'placebos-2023-26': (strip_svg, PLACEBO_T, strip_rows(prows),
            'Under $10,000, 2023 to November 2026, each currency against the range of its 16 made-up exchange rates: '
            + '; '.join(f'{lab} {v:.2f}%' + (f' (made-up rates {min(n):.2f} to {max(n):.2f})' if n else '') for lab, v, n in prows) + '.',
            'The US dollar, 2.57% in the same years, is far off this scale. Source: The Economic Node.'),
    }


_BUILT = []


def page_svg(name, W, cls):
    """The chart as the article shows it: no title or footer (the page prints them), colours from the site's variables,
    larger lettering at phone width. page_svg('by-year', 420, 'narrow')."""
    if not _BUILT:
        _BUILT.append(charts(*build(load())))
    fn, head, rows, desc, note = _BUILT[0][name]
    return fn(*head, rows, W=W, theme='page', scale=1.0 if W >= 500 else 1.15, bare=True).replace('<svg ', f'<svg class="{cls}" ', 1)


def main(out):
    os.makedirs(out, exist_ok=True)
    res, tab, sizes, yearly, prows = build(load())
    json.dump(res, open(os.path.join(out, 'tests.json'), 'w'), indent=1, sort_keys=True)
    with open(os.path.join(out, 'currencies.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['currency', 'excess_share_under_10k_pct'])
        for c in CUR:
            w.writerow([c, f'{100 * tab[c]:.4f}'])
    with open(os.path.join(out, 'usd_by_size.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['size_bin', 'label', 'usd_excess_share_pct'])
        for b, lab in BINS:
            w.writerow([b, lab, f'{100 * sizes[b]:.4f}'])
    with open(os.path.join(out, 'by_year.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['year', 'currency', 'excess_share_under_10k_pct'])
        for y, c, v in yearly:
            w.writerow([y, c, f'{100 * v:.4f}'])
    rec = {c: res['secondary'][f'{c}|p4|lt10k']['excess'] for c in CUR}
    with open(os.path.join(out, 'currencies_2023_26.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['currency', 'excess_share_under_10k_pct_2023_26'])
        for c in CUR:
            w.writerow([c, f'{100 * rec[c]:.4f}'])
    with open(os.path.join(out, 'placebos_2023_26.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['currency', 'real_pct'] + [f'x{m}_pct' for m in MULTS])
        for lab, v, nulls in prows:
            w.writerow([lab, f'{v:.4f}'] + [f'{n:.4f}' for n in nulls])
    for name, (fn, head, rows, desc, note) in charts(res, tab, sizes, yearly, prows).items():
        open(os.path.join(out, name + '.svg'), 'w').write(fn(*head, rows, desc=desc, note=note))
    import standalone  # chart text that stands alone (distribution/WRITING-STANDARD.md section 3b)
    standalone.apply(out)
    print('outcome:', res['outcome'])


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

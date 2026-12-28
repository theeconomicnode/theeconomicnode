#!/usr/bin/env python3
"""v1charts.py: the six charts of study #9 v1, drawn only from frozen results.

    python3 code/v1charts.py <output folder>

Inputs data/p009c_results.json (frozen P009c, run once Dec 12, 2026) and tests.json from rebuild.py (in the output folder)
(frozen P09 yearly turnover, 2014-2025). Writes gap.svg, eras.svg, heatmap.svg, slope.svg, largest.svg, heldout.svg (file theme)
and eras.csv. The page uses page_svg() for the same charts with the site's colour variables.
Standard library only; output is byte-for-byte reproducible.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
BANDS = [f'b{i}' for i in range(1, 9)]
# One unit on every label (December 20, 2026, chart audit: "sats" beside "BTC" was the label readers stopped at).
# 1,000 sats = 0.00001 BTC; the sizes themselves are unchanged. eras.csv keeps the original names (CSV_LABELS).
LABELS = {'b1': '0.00001–0.0001 BTC', 'b2': '0.0001–0.001 BTC', 'b3': '0.001–0.01 BTC', 'b4': '0.01–0.1 BTC',
          'b5': '0.1–1 BTC', 'b6': '1–10 BTC', 'b7': '10–100 BTC', 'b8': '100+ BTC'}
CSV_LABELS = dict(LABELS, b1='1k–10k sats', b2='10k–100k sats')
ERAS = [('era1_2014_2019', '2014–19'), ('era2_2020_2022', '2020–22'), ('era3_2023_2025', '2023–25')]
# Colours are the house palette (tools/chart_palette.py in the site repository, copied so the package rebuilds alone).
# The three periods are one orange from light to dark (e0, e1, e2; on the page the site's orange at three strengths,
# `eop`), because they are ordered; `a` and `b` are the orange and blue for two things compared; black is for text only.
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', line='#d0d7de', heat='#c2571a',
                       e0='#f0c9ae', e1='#dc8a55', e2='#8a3a0e', eop=(1, 1, 1), a='#c2571a', b='#2f6fb3', hi='#ffffff'),
          'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', line='var(--line)', heat='var(--btc)',
                       e0='var(--btc)', e1='var(--btc)', e2='var(--btc)', eop=(0.3, 0.6, 1), a='var(--btc)', b='var(--usd)', hi='#ffffff')}
F = 'font-family="Inter, system-ui, sans-serif"'
FOOT = 'Coins, not people; internal transfers count. Source: The Economic Node.'


def load(outdir=None):
    r = json.load(open(os.path.join(DATA, 'p009c_results.json')))
    t = json.load(open(os.path.join(outdir or os.path.join(HERE, '..', 'outputs'), 'tests.json')))
    return r, t


def frame(W, H, th, title, sub, bare, top):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         + ('' if bare else ' aria-labelledby="t d"') + '>']
    if not bare:
        s.append(f'<title id="t">{title}</title><desc id="d">%%DESC%%</desc>')
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="34" {F} font-size="22" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="60" {F} font-size="16" fill="{th["muted"]}">{sub}</text>')
    return s


def close(s, W, H, th, bare, desc, foot=FOOT):
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {F} font-size="12" fill="{th["muted"]}">{foot}</text>')
    s.append('</svg>')
    return '\n'.join(s).replace('%%DESC%%', desc) + '\n'


def legend(s, th, x, y, items):
    for col, lab in items:
        s.append(f'<circle cx="{x + 7}" cy="{y - 5}" r="6" fill="{th[col]}" fill-opacity="{th["eop"][int(col[1])]}"/><text x="{x + 18}" y="{y}" {F} font-size="15" fill="{th["ink"]}">{lab}</text>')
        x += 30 + 8.2 * len(lab)


def logx(vmin, vmax, L, R):
    a, b = math.log10(vmin), math.log10(vmax)
    return lambda v: L + (R - L) * (math.log10(v) - a) / (b - a)


def eras_svg(r, th, W=600, bare=False, desc=''):
    """Grouped dot plot: turnover by coin size, one dot per era, log scale."""
    T = 0 if bare else 76
    rows = len(BANDS); rh = 44
    H = T + 34 + rows * rh + 50 + (0 if bare else 26)
    s = frame(W, H, th, 'The size gap narrowed after 2022', 'Turnover per year by coin size, three eras (log scale)', bare, T)
    legend(s, th, 16, T + 20, [('e0', '2014–19'), ('e1', '2020–22'), ('e2', '2023–25')])
    L, R = 16, W - 24
    x = logx(0.4, 110, L + 8, R)
    y0 = T + 40
    for k, b in enumerate(BANDS):
        y = y0 + k * rh
        s.append(f'<text x="{L}" y="{y + 12}" {F} font-size="15" font-weight="650" fill="{th["ink"]}">{LABELS[b]}</text>')
        vals = [r['turnover'][e][b] for e, _ in ERAS]
        cy = y + 28
        s.append(f'<line x1="{x(min(vals)):.1f}" y1="{cy}" x2="{x(max(vals)):.1f}" y2="{cy}" stroke="{th["line"]}" stroke-width="3"/>')
        for j, v in enumerate(vals):
            s.append(f'<circle cx="{x(v):.1f}" cy="{cy}" r="7" fill="{th["bg"] or "var(--bg)"}"/><circle cx="{x(v):.1f}" cy="{cy}" r="7" fill="{th["e%d" % j]}" fill-opacity="{th["eop"][j]}"><title>{ERAS[j][1]}: {v:.1f}</title></circle>')
    ya = y0 + rows * rh + 6
    for v in (1, 3, 10, 30, 100):
        s.append(f'<line x1="{x(v):.1f}" y1="{y0 + 16}" x2="{x(v):.1f}" y2="{ya - 8}" stroke="{th["line"]}" stroke-dasharray="2 4"/>')
        s.append(f'<text x="{x(v):.1f}" y="{ya + 12}" {F} font-size="14" text-anchor="middle" fill="{th["muted"]}">{v}</text>')
    s.append(f'<text x="{R}" y="{ya + 30}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">times a year →</text>')
    return close(s, W, H, th, bare, desc)


def heat_svg(r, t, th, W=600, bare=False, desc=''):
    """Heatmap: yearly turnover (rows: years 2014-2026, columns: eight sizes), shade on log scale, values printed."""
    years = [str(y) for y in range(2014, 2026)] + ['2026']
    val = {(y, b): t['by_year'][y][b]['velocity'] for y in years[:-1] for b in BANDS}
    val.update({('2026', b): r['turnover']['heldout_2026'][b] for b in BANDS})
    T = 0 if bare else 76
    lw = 64; cw = (W - 16 - lw) / 8; ch = 28
    hh = 58
    H = T + hh + len(years) * ch + 30 + (0 if bare else 26)
    s = frame(W, H, th, 'Year by year: the middle slowed, the gap closed', 'Turnover per year by coin size; darker = faster', bare, T)
    short = ['0.00001', '0.0001', '0.001', '0.01', '0.1', '1', '10', '100+']   # each column starts at this size, in BTC
    unit = ['BTC'] * 8
    for k in range(8):
        cx = 16 + lw + k * cw + cw / 2
        s.append(f'<text x="{cx:.1f}" y="{T + 22}" {F} font-size="{13 if W >= 500 else 10}" font-weight="650" text-anchor="middle" fill="{th["ink"]}">{short[k]}</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + 40}" {F} font-size="12" text-anchor="middle" fill="{th["muted"]}">{unit[k]}</text>')
    lo, hi = math.log10(0.2), math.log10(110)
    for i, y in enumerate(years):
        yy = T + hh + i * ch
        if y in ('2020', '2023', '2026'):
            s.append(f'<line x1="16" y1="{yy - 1}" x2="{W - 8}" y2="{yy - 1}" stroke="{th["ink"]}" stroke-width="1.5"/>')
        lab = '2026*' if y == '2026' else y
        s.append(f'<text x="16" y="{yy + 19}" {F} font-size="14" fill="{th["ink"]}">{lab}</text>')
        for k, b in enumerate(BANDS):
            v = val[(y, b)]; o = max(0.06, (math.log10(v) - lo) / (hi - lo))
            x0 = 16 + lw + k * cw
            s.append(f'<rect x="{x0 + 1:.1f}" y="{yy + 1}" width="{cw - 2:.1f}" height="{ch - 2}" fill="{th["heat"]}" fill-opacity="{o:.2f}"/>')
            tc = th['hi'] if o > 0.62 else th['ink']
            s.append(f'<text x="{x0 + cw / 2:.1f}" y="{yy + 19}" {F} font-size="13" text-anchor="middle" fill="{tc}">{v:.1f}</text>')
    s.append(f'<text x="16" y="{T + hh + len(years) * ch + 20}" {F} font-size="12" fill="{th["muted"]}">*2026 to December 8, scaled up to a full year.</text>')
    return close(s, W, H, th, bare, desc)


def slope_svg(r, th, W=600, bare=False, desc=''):
    """Slope chart: each coin size's turnover across the three eras (log scale); smallest and largest highlighted."""
    T = 0 if bare else 76
    H = T + 420 + (0 if bare else 26)
    s = frame(W, H, th, 'Big and small coins converged', 'Turnover per year in each era, by coin size (log scale)', bare, T)
    top, bot = T + 40, T + 380
    a, b = math.log10(0.5), math.log10(100)
    y = lambda v: bot - (bot - top) * (math.log10(v) - a) / (b - a)
    L, R = 60, W - 166   # room for the longest size label at the right
    xs = [L + (R - L) * i / 2 for i in range(3)]
    for i, (_, lab) in enumerate(ERAS):
        s.append(f'<line x1="{xs[i]:.1f}" y1="{top - 6}" x2="{xs[i]:.1f}" y2="{bot + 6}" stroke="{th["line"]}"/>')
        s.append(f'<text x="{xs[i]:.1f}" y="{T + 22}" {F} font-size="15" font-weight="650" text-anchor="middle" fill="{th["ink"]}">{lab}</text>')
    for v in (1, 3, 10, 30, 100):
        s.append(f'<text x="{L - 12}" y="{y(v) + 5:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{v}</text>')
    order = [b_ for b_ in BANDS if b_ not in ('b1', 'b8')] + ['b1', 'b8']
    labs = []
    for bb in order:
        v = [r['turnover'][e][bb] for e, _ in ERAS]
        hl = bb in ('b1', 'b8'); col = th['a'] if bb == 'b8' else th['b'] if bb == 'b1' else th['muted']
        sw = 3.5 if hl else 1.5
        pts = ' '.join(f'{xs[i]:.1f},{y(v[i]):.1f}' for i in range(3))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-opacity="{1 if hl else 0.7}"/>')
        for i in range(3):
            s.append(f'<circle cx="{xs[i]:.1f}" cy="{y(v[i]):.1f}" r="{4.5 if hl else 3}" fill="{col}"/>')
        if hl:
            for i in (0, 2):
                s.append(f'<text x="{xs[i] + (-10 if i == 0 else 0):.1f}" y="{y(v[i]) - 9:.1f}" {F} font-size="13" text-anchor="{"end" if i == 0 else "middle"}" fill="{col}">{v[i]:.1f}</text>')
        labs.append([y(v[2]), LABELS[bb], col, hl])
    labs.sort()
    last = -99
    for lab in labs:
        lab[0] = max(lab[0], last + 15); last = lab[0]
    for yy, t_, col, hl in labs:
        s.append(f'<text x="{xs[2] + 12:.1f}" y="{yy + 5:.1f}" {F} font-size="13" font-weight="{650 if hl else 400}" fill="{col}">{t_}</text>')
    gap = 'Largest-to-smallest gap, fitted across all eight sizes: 54, 38, then 6.5 times.' if W >= 560 else 'Fitted gap: 54, 38, then 6.5 times.'
    s.append(f'<text x="16" y="{bot + 30}" {F} font-size="13" fill="{th["muted"]}">{gap}</text>')
    return close(s, W, H, th, bare, desc)


def largest_svg(r, th, W=600, bare=False, desc=''):
    """Columns: share of 100+ BTC spending from coins created at 10,000+ BTC, with their mean age at spending below."""
    per = [('era1_2014_2019', '2014–19'), ('era2_2020_2022', '2020–22'), ('era3_2023_2025', '2023–25')]
    sh = r['H3']['share_of_b8_spending_from_10k_by_period']; ag = r['H3']['mean_age_days_10k']
    T = 0 if bare else 76
    H = T + 330 + (0 if bare else 26)
    s = frame(W, H, th, 'The very largest coins: a burst of quick re-spending', 'Share of bitcoin spent from 100+ BTC coins that came from 10,000+ BTC coins', bare, T)
    top, bot = T + 30, T + 230
    cw = (W - 32) / 3
    for i, (k, lab) in enumerate(per):
        v = sh[k]; hgt = (bot - top) * v / 0.6
        x0 = 16 + i * cw + cw * 0.2; w = cw * 0.6
        col = th['a'] if k == 'era2_2020_2022' else th['muted']
        s.append(f'<rect x="{x0:.1f}" y="{bot - hgt:.1f}" width="{w:.1f}" height="{hgt:.1f}" fill="{col}"/>')
        s.append(f'<text x="{x0 + w / 2:.1f}" y="{bot - hgt - 8:.1f}" {F} font-size="16" font-weight="650" text-anchor="middle" fill="{th["ink"]}">{v * 100:.0f}%</text>')
        s.append(f'<text x="{x0 + w / 2:.1f}" y="{bot + 22}" {F} font-size="15" font-weight="650" text-anchor="middle" fill="{th["ink"]}">{lab}</text>')
        a = ag[k]; at = f'{a:.1f} days' if a < 2 else f'{a:.0f} days'
        s.append(f'<text x="{x0 + w / 2:.1f}" y="{bot + 50}" {F} font-size="15" text-anchor="middle" fill="{th["ink"]}">{at}</text>')
    s.append(f'<line x1="16" y1="{bot}" x2="{W - 16}" y2="{bot}" stroke="{th["line"]}"/>')
    s.append(f'<text x="16" y="{bot + 76}" {F} font-size="13" fill="{th["muted"]}">Second row: mean age of those coins when spent (simple average over coins).</text>')
    return close(s, W, H, th, bare, desc)


def heldout_svg(r, th, W=600, bare=False, desc=''):
    """Lollipop: 100+ BTC turnover in each era and in held-out 2026."""
    per = [('era1_2014_2019', '2014–19'), ('era2_2020_2022', '2020–22'), ('era3_2023_2025', '2023–25'), ('heldout_2026', '2026 (to Dec 8)')]
    T = 0 if bare else 76
    H = T + 4 * 52 + 40 + (0 if bare else 26)
    s = frame(W, H, th, '2026 looks like 2023–25, not 2020–22', 'Turnover per year of coins of 100 BTC or more', bare, T)
    L, R = 150, W - 70
    x = lambda v: L + (R - L) * v / 80
    for i, (k, lab) in enumerate(per):
        v = r['turnover'][k]['b8']; yy = T + 30 + i * 52
        col = th['a'] if k == 'heldout_2026' else th['muted']
        s.append(f'<text x="16" y="{yy + 5}" {F} font-size="15" font-weight="{650 if k == "heldout_2026" else 400}" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<line x1="{L}" y1="{yy}" x2="{x(v):.1f}" y2="{yy}" stroke="{col}" stroke-width="3"/>')
        if k == 'heldout_2026':
            s.append(f'<circle cx="{x(v):.1f}" cy="{yy}" r="8" fill="{th["bg"] or "var(--bg)"}" stroke="{col}" stroke-width="3"/>')
        else:
            s.append(f'<circle cx="{x(v):.1f}" cy="{yy}" r="8" fill="{col}"/>')
        s.append(f'<text x="{x(v) + 14:.1f}" y="{yy + 5}" {F} font-size="15" fill="{th["ink"]}">{v:.1f}</text>')
    s.append(f'<line x1="{L}" y1="{T + 12}" x2="{L}" y2="{T + 30 + 3 * 52 + 14}" stroke="{th["line"]}"/>')
    s.append(f'<text x="16" y="{T + 4 * 52 + 30}" {F} font-size="13" fill="{th["muted"]}">' + ('2026 to December 8, scaled up to a full year; not looked at before the test.' if W >= 500 else '2026 to December 8, scaled up to a full year.') + '</text>')
    return close(s, W, H, th, bare, desc)


def gap_svg(r, th, W=600, bare=False, desc=''):
    """Two bars (2014-19 and 2023-25): the fitted top-to-bottom gap (implied 100+ BTC over smallest-size turnover, P009c H2) in each period."""
    vals = [(lab, r['H2']['implied_b8_b1_by_era'][e]) for e, lab in (ERAS[0], ERAS[2])]  # 2020-22 depends on how the gap is counted: layer 2
    T = 0 if bare else 76
    H = T + 12 + 2 * 52 + 20 + (0 if bare else 26)
    s = frame(W, H, th, 'The size gap narrowed after 2022', 'Fitted gap in how often the biggest and smallest coins were spent', bare, T)
    L, R = 100, W - 100
    x = lambda v: L + (R - L) * v / 60
    for i, (lab, v) in enumerate(vals):
        yy = T + 16 + i * 52
        s.append(f'<text x="16" y="{yy + 24}" {F} font-size="15" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<rect x="{L}" y="{yy}" width="{x(v) - L:.1f}" height="34" fill="{th["e%d" % (2 * i)]}" fill-opacity="{th["eop"][2 * i]}"/>')
        s.append(f'<text x="{x(v) + 10:.1f}" y="{yy + 24}" {F} font-size="16" font-weight="650" fill="{th["ink"]}">{v:.2g} times</text>')
    return close(s, W, H, th, bare, desc)


CHARTS = {
    'gap': (gap_svg, 'Bar chart of the fitted top-to-bottom gap in how often coins were spent, across all eight coin sizes: about 54 times in 2014-19 and 6.5 times in 2023-25 (2020-22 depends on how the gap is counted).'),
    'eras': (eras_svg, 'Dot plot of turnover per year by coin size in 2014-19, 2020-22 and 2023-25, log scale. The smallest coins turned over 0.66, 0.65 and 1.95 times a year; coins of 100 BTC or more 43.7, 74.4 and 16.8 times. In 2023-25 the middle sizes slowed and the dots for all sizes sit much closer together.'),
    'heatmap': (heat_svg, 'Heatmap of turnover per year for eight coin sizes, 2014 to 2025 plus 2026 to December 8 (annualised). Darker cells are faster. Coins of 100 BTC or more were the busiest band in 8 of the 12 full years and never lower than third; from 2020 the middle sizes (0.01 to 1 BTC) fade while the smallest sizes darken slightly; 100+ BTC peaks at 106.8 in 2022 and is 12.7 to 19.1 from 2023.'),
    'slope': (slope_svg, 'Slope chart of turnover by coin size across three eras, log scale. Coins of 100 BTC or more go 43.7, 74.4, 16.8; the smallest coins 0.66, 0.65, 1.95. The lines converge in 2023-25: the fitted top-to-bottom gap is 54 times, 38 times, then 6.5 times.'),
    'largest': (largest_svg, 'Columns: share of all bitcoin spent from coins of 100 BTC or more that came from coins of 10,000 BTC or more: 5% in 2014-19, 54% in 2020-22, 14% in 2023-25. Mean age of those coins when spent, a simple average over coins: 31 days, 0.7 days, 19 days.'),
    'heldout': (heldout_svg, 'Lollipop chart of turnover per year of coins of 100 BTC or more: 43.7 in 2014-19, 74.4 in 2020-22, 16.8 in 2023-25 and 18.0 in 2026 to December 8, which was held out until the test.'),
}


def page_svg(name, W, scale_cls):
    r, t = load(); fn, desc = CHARTS[name]
    args = (r, t) if name == 'heatmap' else (r,)
    return fn(*args, THEMES['page'], W=W, bare=True, desc=desc).replace('<svg ', f'<svg class="{scale_cls}" ', 1)


def main(out):
    os.makedirs(out, exist_ok=True)
    r, t = load(out if os.path.exists(os.path.join(out, 'tests.json')) else None)
    for name, (fn, desc) in CHARTS.items():
        args = (r, t) if name == 'heatmap' else (r,)
        with open(os.path.join(out, name + '.svg'), 'w') as f:
            f.write(fn(*args, THEMES['file'], W=600, bare=False, desc=desc))
    with open(os.path.join(out, 'eras.csv'), 'w', newline='') as f:
        c = csv.writer(f, lineterminator='\n')
        c.writerow(['band', 'size'] + [f'turnover_{e}' for e, _ in ERAS] + ['turnover_2026_heldout'] + [f'mean_age_days_{e}' for e, _ in ERAS])
        for b in BANDS:
            c.writerow([b, CSV_LABELS[b]] + [f'{r["turnover"][e][b]:.3f}' for e, _ in ERAS] + [f'{r["turnover"]["heldout_2026"][b]:.3f}']
                       + [f'{r["mean_age_days"][e][b]:.2f}' for e, _ in ERAS])


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

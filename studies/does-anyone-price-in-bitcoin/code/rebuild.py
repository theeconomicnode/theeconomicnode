#!/usr/bin/env python3
"""Rebuild every published table and chart of study #1 from data/econ_shape.csv.

    python3 code/rebuild.py <output folder>

1. Runs the frozen test script (code/study01_tests.py, protocol v1.2, sha256 cce80148...) on the daily
   aggregate table, in a temporary folder, and keeps its outputs minus the wall-clock run time:
   yearly.csv (unchanged), tests.json and tests.md.
2. Writes the chart tables and charts on the page: trend.csv / trend.svg (outputs of 1,000 sats or more under
   $100 in simple transactions, by year) and size.csv / size.svg (2025, by size).
3. Writes sensitivity.csv: the two exploratory sensitivities on the page (token denominator cap, pooled shapes).

Standard library only. The calm-day check (A2) needs the Kraken daily high/low file, which we do not
redistribute; its frozen output is data/calm_day_results.json and its code is code/study01_a2.py.
"""
import csv, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data', 'econ_shape.csv')
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs')
os.makedirs(OUT, exist_ok=True)


def write_csv(name, header, rows):
    with open(os.path.join(OUT, name), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


# 1. Frozen tests.
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable, '-I', os.path.join(HERE, 'study01_tests.py'), '--shape', DATA, '--out', tmp],
                   check=True, stdout=subprocess.DEVNULL)
    with open(os.path.join(tmp, 'yearly.csv'), newline='') as f:
        yearly_text = f.read()
    res = json.load(open(os.path.join(tmp, 'results.json')))
    rep = open(os.path.join(tmp, 'report.md')).read().splitlines()
res.pop('run_utc', None)
with open(os.path.join(OUT, 'yearly.csv'), 'w', newline='') as f:
    f.write(yearly_text)
with open(os.path.join(OUT, 'tests.json'), 'w') as f:
    json.dump(res, f, indent=1, sort_keys=True)
    f.write('\n')
with open(os.path.join(OUT, 'tests.md'), 'w') as f:
    f.write('\n'.join(l for l in rep if not l.startswith('- run ')) + '\n')

rows = list(csv.DictReader(yearly_text.splitlines()))
G = {(int(r['year']), r['shape'], r['size']): r for r in rows}
n_ = lambda r: int(r['n'])
usd = lambda r: (int(r['usd_near']) - int(r['usd_bg']) / 2) / n_(r)
b10 = lambda r: int(r['btc_round_ge_10000']) / n_(r)
b1 = lambda r: int(r['btc_round_ge_1000']) / n_(r)
p3 = lambda v: f'{100 * v:.3f}'

# 2. Chart tables.
YEARS = list(range(2014, 2027))
trend = [[y, '2026-12-09' if y == 2026 else '', p3(usd(G[y, 'simple', 'small'])), p3(b10(G[y, 'simple', 'small'])),
          p3(b1(G[y, 'simple', 'small']))] for y in YEARS]
write_csv('trend.csv', ['year', 'partial_year_end', 'pct_round_dollars_net', 'pct_round_10000_sats', 'pct_round_1000_sats'], trend)
SIZES = [('small', 'Under $100'), ('mid', '$100 to $10,000'), ('large', 'Over $10,000')]
size = [[label, p3(usd(G[2025, 'simple', s])), p3(b10(G[2025, 'simple', s])), p3(b1(G[2025, 'simple', s]))] for s, label in SIZES]
write_csv('size.csv', ['size', 'pct_round_dollars_net', 'pct_round_10000_sats', 'pct_round_1000_sats'], size)

# 3. Sensitivities (exploratory, labelled on the page).
CAP = n_(G[2022, 'simple', 'small'])
def capped(y):
    r = G[y, 'simple', 'small']
    cap = CAP * 343 / 365 if y == 2026 else CAP
    return int(r['btc_round_ge_1000']) / min(n_(r), cap)
def pooled(y):
    rs = [G[y, s, 'small'] for s in ('simple', 'batch', 'other')]
    return sum(int(r['btc_round_ge_1000']) for r in rs) / sum(n_(r) for r in rs)
mean = lambda f, ys: sum(f(y) for y in ys) / len(ys)
EARLY, LATE = range(2015, 2020), range(2022, 2027)
sens = [['frozen T5 (simple, small, 1,000 sats)', p3(mean(lambda y: b1(G[y, 'simple', 'small']), EARLY)),
         p3(mean(lambda y: b1(G[y, 'simple', 'small']), LATE)), ''],
        ['token denominator cap', p3(mean(lambda y: b1(G[y, 'simple', 'small']), EARLY)), p3(mean(capped, LATE)),
         f'small simple outputs capped at the 2022 count ({CAP}), 2026 pro-rated 343/365; outputs above the cap counted as not round'],
        ['all shapes except consolidation', p3(mean(pooled, EARLY)), p3(mean(pooled, LATE)), 'simple, batch and other pooled']]
write_csv('sensitivity.csv', ['check', 'mean_pct_2015_2019', 'mean_pct_2022_2026', 'note'], sens)


# Charts: plain SVG, fixed formatting, no timestamps.
INK, MUTED, GRID = '#1f2328', '#59636e', '#d8dee4'
C_USD, C_B10, C_B1 = '#2f6fb3', '#c2571a', '#e08a55'
FONT = 'font-family="Inter, system-ui, sans-serif"'


def f1(v):
    return f'{v:.1f}'


def trend_svg():
    W, H, L, R, T, B = 720, 400, 56, 24, 60, 44
    ymax = 40.0
    x = lambda i: L + i * (W - L - R) / (len(YEARS) - 1)
    y = lambda v: T + (H - T - B) * (1 - v / ymax)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d"><title id="t">Round amounts among small bitcoin outputs, 2014 to 2026</title>'
         f'<desc id="d">Share of outputs under $100 in simple transactions that are round in dollars (net of chance), '
         f'multiples of 10,000 sats, and multiples of 1,000 sats, by year. 2026 runs to December 9.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="{L}" y="24" {FONT} font-size="15" font-weight="600" fill="{INK}">Round amounts among small outputs (under $100, simple transactions)</text>']
    for v in range(0, 41, 10):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{f1(y(v))}" y2="{f1(y(v))}" stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{L - 8}" y="{f1(y(v) + 4)}" {FONT} font-size="12" fill="{MUTED}" text-anchor="end">{v}%</text>')
    for i, yr in enumerate(YEARS):
        if yr % 2 == 0 or yr == 2026:
            lab = '2026*' if yr == 2026 else str(yr)
            s.append(f'<text x="{f1(x(i))}" y="{H - B + 20}" {FONT} font-size="12" fill="{MUTED}" text-anchor="middle">{lab}</text>')
    series = [(2, C_USD, '', 'Round in dollars (net of chance)'), (3, C_B10, '', 'Multiple of 10,000 sats'),
              (4, C_B1, ' stroke-dasharray="5 4"', 'Multiple of 1,000 sats')]
    lx = L
    for col, colour, dash, label in series:
        pts = ' '.join(f'{f1(x(i))},{f1(y(float(r[col])))}' for i, r in enumerate(trend))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="2.5"{dash}/>')
        s.append(f'<line x1="{lx}" x2="{lx + 22}" y1="40" y2="40" stroke="{colour}" stroke-width="2.5"{dash}/>')
        s.append(f'<text x="{lx + 28}" y="44" {FONT} font-size="12" fill="{INK}">{label}</text>')
        lx += 28 + 7 * len(label) + 22
    s.append(f'<text x="{L}" y="{H - 6}" {FONT} font-size="11" fill="{MUTED}">*2026 to December 9. Dollar share is net of a chance baseline. Source: The Economic Node, own full node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def size_svg():
    W, H, L, R, T, B = 720, 360, 150, 40, 56, 40
    xmax = 14.0
    gw = (H - T - B) / 3
    x = lambda v: L + (W - L - R) * v / xmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d"><title id="t">Round amounts by output size, 2025</title>'
         f'<desc id="d">Share of outputs in simple transactions in 2025 that are round in dollars (net of chance), '
         f'multiples of 10,000 sats, and multiples of 1,000 sats, for outputs under $100, $100 to $10,000, and over $10,000.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="20" y="24" {FONT} font-size="15" font-weight="600" fill="{INK}">Round amounts by output size, 2025 (simple transactions)</text>']
    legend = [(C_USD, 'Round in dollars'), (C_B10, 'Multiple of 10,000 sats'), (C_B1, 'Multiple of 1,000 sats')]
    lx = 20
    for colour, label in legend:
        s.append(f'<rect x="{lx}" y="36" width="12" height="12" fill="{colour}"/>')
        s.append(f'<text x="{lx + 17}" y="46" {FONT} font-size="12" fill="{INK}">{label}</text>')
        lx += 17 + 7 * len(label) + 24
    for v in range(0, 15, 2):
        s.append(f'<line x1="{f1(x(v))}" x2="{f1(x(v))}" y1="{T}" y2="{H - B}" stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{f1(x(v))}" y="{H - B + 16}" {FONT} font-size="12" fill="{MUTED}" text-anchor="middle">{v}%</text>')
    bh = gw / 4
    for g, row in enumerate(size):
        top = T + g * gw + bh / 2
        s.append(f'<text x="{L - 10}" y="{f1(top + 1.5 * bh + 4)}" {FONT} font-size="13" fill="{INK}" text-anchor="end">{row[0].replace("$", "&#36;")}</text>')
        for k, colour in enumerate((C_USD, C_B10, C_B1)):
            v = float(row[1 + k])
            yy = top + k * bh
            s.append(f'<rect x="{L}" y="{f1(yy)}" width="{f1(x(v) - L)}" height="{f1(bh - 2)}" fill="{colour}"/>')
            s.append(f'<text x="{f1(x(v) + 5)}" y="{f1(yy + bh / 2 + 3)}" {FONT} font-size="11" fill="{INK}">{v:.1f}%</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


with open(os.path.join(OUT, 'trend.svg'), 'w') as f:
    f.write(trend_svg())
with open(os.path.join(OUT, 'size.svg'), 'w') as f:
    f.write(size_svg())

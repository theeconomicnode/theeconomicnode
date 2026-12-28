#!/usr/bin/env python3
"""Rebuild every published table and chart of study #1 from data/econ_shape.csv.

    python3 code/rebuild.py <output folder>

1. Runs the frozen test script (code/study01_tests.py, protocol v1.2, sha256 cce80148...) on the daily
   aggregate table, in a temporary folder, and keeps its outputs minus the wall-clock run time:
   yearly.csv (unchanged), tests.json and tests.md.
2. Writes the chart tables and charts on the page: trend.csv / trend.svg (outputs of 1,000 sats or more under
   $100 in simple transactions, by year), size.csv / size.svg (2025, by size) and calm.csv / calm.svg (2025, small
   simple outputs by the day's price range) and gap.csv / gap.svg (dollars minus 10,000 sats by year, 2018 to 2026, on
   all days and on calm days), both read unchanged from the frozen calm-day output data/calm_day_results.json.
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
# Calm-day strata (A2): small outputs in simple transactions, 2025, by the day's price range ln(high/low). Read as published.
STRATA = json.load(open(os.path.join(HERE, '..', 'data', 'calm_day_results.json')))['strata']['2025']
BANDS = [('0-0.02', 'Under 2%'), ('0.02-0.04', '2% to 4%'), ('0.04-0.08', '4% to 8%'), ('0.08-inf', 'Over 8%')]
calm = [[label, p3(STRATA[k]['D']), p3(STRATA[k]['B'])] for k, label in BANDS]
write_csv('calm.csv', ['daily_price_range', 'pct_round_dollars_net', 'pct_round_10000_sats'], calm)
# Calm-day check (A2) per year: net round-dollar share minus 10,000-sat share, percentage points, all days and calm days.
PER_YEAR = json.load(open(os.path.join(HERE, '..', 'data', 'calm_day_results.json')))['primary']['calm']['per_year']
pp = lambda v: f'{100 * v:.2f}'
# Both 2026 bars come from the A2 series, which covers the days Kraken matched (to December 8, 342 days).
gap = [[y, '2026-12-08' if y == 2026 else '', pp(r['D_all'] - r['B_all']), pp(r['D_calm'] - r['B_calm']), pp(r['ci_lo']),
        pp(r['ci_hi']), r['status']] for y, r in ((y, PER_YEAR[str(y)]) for y in range(2018, 2027))]
# Chart labels are rounded once, from full precision (not from the two-decimal table above).
gap_full = [(100 * (PER_YEAR[str(y)]['D_all'] - PER_YEAR[str(y)]['B_all']), 100 * (PER_YEAR[str(y)]['D_calm'] - PER_YEAR[str(y)]['B_calm']))
            for y in range(2018, 2027)]
write_csv('gap.csv', ['year', 'partial_year_end', 'gap_pp_all_days', 'gap_pp_calm_days', 'calm_ci_lo_pp', 'calm_ci_hi_pp',
                      'calm_status'], gap)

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
         f'small simple outputs capped at the 2022 count ({CAP}), 2026 pro-rated 343/365; outputs above the cap assumed not round and left out of the denominator'],
        ['all shapes except consolidation', p3(mean(pooled, EARLY)), p3(mean(pooled, LATE)), 'simple, batch and other pooled']]
write_csv('sensitivity.csv', ['check', 'mean_pct_2015_2019', 'mean_pct_2022_2026', 'note'], sens)


# Charts: plain SVG, fixed formatting, no timestamps.
# Colours from tools/chart_palette.py (December 20, 2026): dollars blue, bitcoin orange, the wider bitcoin measure the soft orange.
INK, MUTED, GRID = '#1f2328', '#59636e', '#d0d7de'
C_USD, C_B10, C_B1 = '#2f6fb3', '#c2571a', '#e9b594'
FONT = 'font-family="Inter, system-ui, sans-serif"'


def f1(v):
    return f'{v:.1f}'


# Sized for phones as well as desktops (founder rule, December 10, 2026): a 600-wide canvas with large type, legends
# above the plot instead of end labels, so the text stays legible when the image is shown about 350px wide.
def trend_svg():
    W, H, L, R, T, B = 600, 560, 52, 20, 168, 64
    ymax = 40.0
    x = lambda i: L + i * (W - L - R) / (len(YEARS) - 1)
    y = lambda v: T + (H - T - B) * (1 - v / ymax)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d"><title id="t">Round amounts among small bitcoin outputs, 2014 to 2026</title>'
         f'<desc id="d">Share of outputs under $100 in simple transactions that are round in dollars (net of chance), '
         f'multiples of 0.0001 bitcoin, and multiples of 0.00001 bitcoin, by year. 2026 runs to December 9.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="20" y="36" {FONT} font-size="22" font-weight="650" fill="{INK}">Round amounts among small outputs</text>',
         f'<text x="20" y="62" {FONT} font-size="16" fill="{MUTED}">Outputs under $100 in simple transactions, by year</text>']
    series = [(4, C_B1, ' stroke-dasharray="7 5"', 'Round in bitcoin, to 1,000 sats'), (2, C_USD, '', 'Round in dollars (net of chance)'),
              (3, C_B10, '', 'Round in bitcoin, to 10,000 sats')]
    for k, (col, colour, dash, label) in enumerate(series):
        ly = 96 + k * 26
        s.append(f'<line x1="20" x2="52" y1="{ly - 5}" y2="{ly - 5}" stroke="{colour}" stroke-width="3.5"{dash}/>')
        s.append(f'<text x="62" y="{ly}" {FONT} font-size="16" fill="{INK}">{label}: <tspan font-weight="650">{float(trend[-1][col]):.1f}% in 2026*</tspan></text>')
    for v in range(0, 41, 10):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{f1(y(v))}" y2="{f1(y(v))}" stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{L - 8}" y="{f1(y(v) + 5)}" {FONT} font-size="15" fill="{MUTED}" text-anchor="end">{v}%</text>')
    for i, yr in enumerate(YEARS):
        if yr % 4 == 2 or yr == 2026:
            lab = '2026*' if yr == 2026 else str(yr)
            anchor = 'end' if yr == 2026 else 'middle'
            s.append(f'<text x="{f1(x(i) + (6 if yr == 2026 else 0))}" y="{H - B + 24}" {FONT} font-size="15" fill="{MUTED}" text-anchor="{anchor}">{lab}</text>')
    for col, colour, dash, label in series:
        pts = ' '.join(f'{f1(x(i))},{f1(y(float(r[col])))}' for i, r in enumerate(trend))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="3.5" stroke-linejoin="round"{dash}/>')
        s.append(f'<circle cx="{f1(x(len(YEARS) - 1))}" cy="{f1(y(float(trend[-1][col])))}" r="5" fill="{colour}"/>')
    s.append(f'<text x="20" y="{H - 10}" {FONT} font-size="13" fill="{MUTED}">*2026 to December 9. Source: The Economic Node, own full node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def size_svg():
    W, H = 600, 590
    T, gap, bh, L, R = 132, 18, 30, 20, 96
    xmax = 13.0
    x = lambda v: L + (W - L - R) * v / xmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d"><title id="t">Round amounts by output size, 2025</title>'
         f'<desc id="d">Share of outputs in simple transactions in 2025 that are round in dollars (net of chance), '
         f'multiples of 0.0001 bitcoin, and multiples of 0.00001 bitcoin, for outputs under $100, $100 to $10,000, and over $10,000.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="20" y="36" {FONT} font-size="22" font-weight="650" fill="{INK}">Round amounts by output size, 2025</text>',
         f'<text x="20" y="62" {FONT} font-size="16" fill="{MUTED}">Outputs in simple transactions, by value at the daily close</text>']
    legend = [(C_USD, 'Dollars'), (C_B10, 'Bitcoin, to 10,000 sats'), (C_B1, 'to 1,000 sats')]
    lx = 20
    for colour, label in legend:
        s.append(f'<rect x="{lx}" y="84" width="16" height="16" fill="{colour}"/>')
        s.append(f'<text x="{lx + 22}" y="98" {FONT} font-size="16" fill="{INK}">{label}</text>')
        lx += 22 + 9 * len(label) + 26
    top = T
    for row in size:
        s.append(f'<text x="{L}" y="{f1(top)}" {FONT} font-size="17" font-weight="650" fill="{INK}">{row[0].replace("$", "&#36;")}</text>')
        top += 12
        for k, colour in enumerate((C_USD, C_B10, C_B1)):
            v = float(row[1 + k])
            s.append(f'<rect x="{L}" y="{f1(top)}" width="{f1(max(x(v) - L, 2))}" height="{bh - 6}" fill="{colour}"/>')
            s.append(f'<text x="{f1(x(v) + 8)}" y="{f1(top + bh / 2 + 3)}" {FONT} font-size="16" fill="{INK}">{v:.1f}%</text>')
            top += bh
        top += gap + 22
    s.append(f'<text x="20" y="{H - 14}" {FONT} font-size="13" fill="{MUTED}">Source: The Economic Node, own full node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def calm_svg():
    W, H = 600, 590
    T, gap, bh, L, R = 140, 14, 30, 20, 96
    xmax = 6.0
    x = lambda v: L + (W - L - R) * v / xmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d"><title id="t">Round amounts by the day\'s price range, 2025</title>'
         f'<desc id="d">Share of outputs under $100 in simple transactions in 2025 that are round in dollars (net of chance) '
         f'and multiples of 0.0001 bitcoin, on days grouped by how far the price moved between the day\'s high and low.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="20" y="36" {FONT} font-size="22" font-weight="650" fill="{INK}">Dollar rounding shows most on calm days</text>',
         f'<text x="20" y="62" {FONT} font-size="16" fill="{MUTED}">Small outputs (under &#36;100) in simple transactions, 2025,</text>',
         f'<text x="20" y="84" {FONT} font-size="16" fill="{MUTED}">by the day\'s price range (high to low)</text>']
    legend = [(C_USD, 'Dollars (net of chance)'), (C_B10, 'Bitcoin, to 10,000 sats')]
    lx = 20
    for colour, label in legend:
        s.append(f'<rect x="{lx}" y="102" width="16" height="16" fill="{colour}"/>')
        s.append(f'<text x="{lx + 22}" y="116" {FONT} font-size="16" fill="{INK}">{label}</text>')
        lx += 22 + 9 * len(label) + 26
    top = T + 14
    for k, row in enumerate(calm):
        note = ' (calmest)' if k == 0 else ' (most volatile)' if k == len(calm) - 1 else ''
        s.append(f'<text x="{L}" y="{f1(top)}" {FONT} font-size="17" font-weight="650" fill="{INK}">Price moved {row[0].lower()}{note}</text>')
        top += 12
        for j, colour in enumerate((C_USD, C_B10)):
            v = float(row[1 + j])
            s.append(f'<rect x="{L}" y="{f1(top)}" width="{f1(max(x(v) - L, 2))}" height="{bh - 6}" fill="{colour}"/>')
            s.append(f'<text x="{f1(x(v) + 8)}" y="{f1(top + bh / 2 + 3)}" {FONT} font-size="16" fill="{INK}">{v:.1f}%</text>')
            top += bh
        top += gap + 22
    s.append(f'<text x="20" y="{H - 14}" {FONT} font-size="13" fill="{MUTED}">Source: The Economic Node, own full node; daily high and low from Kraken.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def gap_svg():
    W, H = 600, 700
    T, rowh, L, R = 150, 52, 80, 20
    span = 7.5
    mid = L + (W - L - R) / 2
    x = lambda v: mid + (W - L - R) / 2 * v / span
    C_ALL, C_CALM = '#9aa3ad', '#59636e'
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d"><title id="t">Dollars minus 10,000 sats, small outputs, 2018 to 2026</title>'
         f'<desc id="d">Net round-dollar share minus the share that are multiples of 0.0001 bitcoin, in percentage points, for '
         f'outputs under $100 in simple transactions, by year, on all days and on calm days. 2026 runs to December 8.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="20" y="36" {FONT} font-size="22" font-weight="650" fill="{INK}">Since 2025, dollars lead on all days and calm days</text>'.replace('font-size="22"', 'font-size="20"'),
         f'<text x="20" y="62" {FONT} font-size="16" fill="{MUTED}">Round in dollars minus multiples of 10,000 sats, small</text>',
         f'<text x="20" y="84" {FONT} font-size="16" fill="{MUTED}">outputs in simple transactions, percentage points</text>']
    lx = 20
    for colour, label in ((C_ALL, 'All days'), (C_CALM, 'Calm days')):
        s.append(f'<rect x="{lx}" y="102" width="16" height="16" fill="{colour}"/>')
        s.append(f'<text x="{lx + 22}" y="116" {FONT} font-size="16" fill="{INK}">{label}</text>')
        lx += 22 + 9 * len(label) + 30
    s.append(f'<text x="{f1(mid - 8)}" y="{T - 4}" {FONT} font-size="15" fill="{MUTED}" text-anchor="end">&#8592; bitcoin ahead</text>')
    s.append(f'<text x="{f1(mid + 8)}" y="{T - 4}" {FONT} font-size="15" fill="{MUTED}">dollars ahead &#8594;</text>')
    top = T + 6
    for row, full in zip(gap, gap_full):
        yr = str(row[0]) + ('*' if row[0] == 2026 else '')
        s.append(f'<text x="20" y="{f1(top + rowh / 2 + 4)}" {FONT} font-size="16" font-weight="650" fill="{INK}">{yr}</text>')
        for k, (colour, v) in enumerate(((C_ALL, full[0]), (C_CALM, full[1]))):
            y0 = top + 4 + k * 22
            x0, x1 = sorted((mid, x(v)))
            s.append(f'<rect x="{f1(x0)}" y="{f1(y0)}" width="{f1(max(x1 - x0, 2))}" height="18" fill="{colour}"/>')
            lab = f'{v:+.1f}'.replace('-', '&#8722;')
            if v >= 0:
                s.append(f'<text x="{f1(x1 + 6)}" y="{f1(y0 + 14)}" {FONT} font-size="15" fill="{INK}">{lab}</text>')
            else:
                s.append(f'<text x="{f1(x0 - 6)}" y="{f1(y0 + 14)}" {FONT} font-size="15" fill="{INK}" text-anchor="end">{lab}</text>')
        top += rowh
    s.append(f'<line x1="{f1(mid)}" x2="{f1(mid)}" y1="{T + 2}" y2="{f1(top)}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<text x="20" y="{H - 14}" {FONT} font-size="13" fill="{MUTED}">*2026 to December 8. Source: The Economic Node, own full node; Kraken.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


with open(os.path.join(OUT, 'trend.svg'), 'w') as f:
    f.write(trend_svg())
with open(os.path.join(OUT, 'size.svg'), 'w') as f:
    f.write(size_svg())
with open(os.path.join(OUT, 'calm.svg'), 'w') as f:
    f.write(calm_svg())
with open(os.path.join(OUT, 'gap.svg'), 'w') as f:
    f.write(gap_svg())

# The charts say what they show inside the image (December 19, 2026): title, subtitle, scope and definitions.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import standalone  # noqa: E402
standalone.apply(OUT)

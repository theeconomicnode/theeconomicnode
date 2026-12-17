#!/usr/bin/env python3
"""Rebuild every published table and chart of "Why Bitcoin fees are more on small transactions" (#8).

    python3 code/rebuild_v1.py <output folder>   (called by code/rebuild.py)

1. Runs the frozen analysis, study8() in code/scan2_studies.py (sha256 d1fc3790..., frozen with protocol P08 in the
   batch manifest of December 9, 2026), on data/econ_fees.csv with the frozen seed and end day 2026-12-08, and writes
   its result unchanged as tests.json.
2. Writes the tables behind the page from the same daily table: yearly.csv (counts, sums and both measures by year
   and size class, 2012-2025), months.csv (every candidate month for the costliest-month rule, with its rank and
   whether it was selected) and events.csv (the five pre-specified comparisons, from tests.json).
3. Draws the published charts, burden.svg, feerate.svg (added Dec 12, 2026; drawn from yearly.csv, no new
   analysis) and spikes.svg (600 wide, legend above the plot).

Standard library only. No timestamps, sorted rows, fixed number formats: the output is byte-for-byte reproducible.
"""
import csv, datetime as dt, json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, '..', '..', 'data', 'p008')
END_DAY = dt.date(2026, 12, 8)
SIZES = [('small', 'Under $100'), ('mid', '$100 to under $10,000'), ('large', '$10,000 or more')]
YEARS = list(range(2012, 2026))
CHART_YEARS = list(range(2014, 2026))
SPIKE_LABELS = {'2017-12': 'December 2017', '2021-04': 'April 2021', '2023-12': 'December 2023'}


def load_frozen():
    sys.dont_write_bytecode = True  # keep code/ free of __pycache__
    sys.path.insert(0, HERE)
    import scan2_studies
    return scan2_studies


def read_rows():
    rows = []
    with open(os.path.join(DATA_DIR, 'econ_fees.csv'), newline='') as f:
        for r in csv.DictReader(f):
            d = dt.date.fromisoformat(r['day'])
            if d > END_DAY:
                continue
            rows.append((d, r['size'], int(r['n_tx']), int(r['fee_usd_milli']), int(r['value_usd']), int(r['f3']) + int(r['f4'])))
    return rows


def tables(rows, res):
    agg = {}
    for d, sc, n, fee_m, val, hi in rows:
        a = agg.setdefault((d.year, sc), [0, 0, 0, 0])
        a[0] += n; a[1] += fee_m; a[2] += val; a[3] += hi
    yearly = []
    for y in YEARS:
        for sc, _ in SIZES:
            n, fee_m, val, hi = agg[(y, sc)]
            yearly.append([y, sc, n, f'{fee_m / 1000:.3f}', val, hi, f'{100 * fee_m / 1000 / val:.6f}', f'{100 * hi / n:.4f}'])
    mon = {}
    for d, sc, n, fee_m, val, hi in rows:
        m = mon.setdefault((d.year, d.month), [0, 0])
        m[0] += n; m[1] += fee_m
    cand = [(k, v) for k, v in mon.items() if v[0] and dt.date(2012, 1, 1) <= dt.date(*k, 1) <= END_DAY]
    ranked = sorted(cand, key=lambda kv: (kv[1][1] / 1000 / kv[1][0], kv[0]), reverse=True)
    selected = set(res['spikes'])
    months = [[f'{k[0]}-{k[1]:02d}', v[0], f'{v[1] / 1000:.3f}', f'{v[1] / 1000 / v[0]:.4f}', i + 1,
               'yes' if f'{k[0]}-{k[1]:02d}' in selected else '', 'partial (to 2026-12-08)' if k == (2026, 12) else '']
              for i, (k, v) in enumerate(ranked)]
    months.sort(key=lambda r: r[0])
    one, yr = dt.timedelta(days=1), dt.timedelta(days=365)
    ev = []
    for name, act, key in (('SegWit', dt.date(2017, 8, 24), 'segwit'), ('Taproot', dt.date(2021, 11, 14), 'taproot')):
        ev.append((name, f'{act - yr} to {act - one}', f'{act} to {act + yr - one}', res['events'][key]))
    for k in ('2017-12', '2021-04', '2023-12'):
        y, m = map(int, k.split('-'))
        start = dt.date(y, m, 1)
        pre0 = dt.date(y - (m <= 3), (m - 4) % 12 + 1, 1)
        end = dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1)
        ev.append((f'Costliest month {k}', f'{pre0} to {start - dt.timedelta(days=1)}', f'{start} to {end}', res['spikes'][k]))
    events = [[name, b, a, f'{100 * e["gap_before"]:.3f}', f'{100 * e["gap_after"]:.3f}', f'{100 * e["change"]:.3f}',
               f'{100 * e["ci95"][0]:.3f}', f'{100 * e["ci95"][1]:.3f}'] for name, b, a, e in ev]
    return yearly, months, events


# ---------------------------------------------------------------- charts
# theme 'file': fixed colours on white, for the published SVGs, embeds and cards.
# theme 'page': CSS variables of the study page, so the inline copy follows light and dark mode.
THEMES = {
    'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', grid='#d8dee4', soft='#eef1f4',
                 small='#c2571a', mid='#2f6fb3', large='#59636e'),
    'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', grid='var(--line)', soft='var(--soft)',
                 small='var(--btc)', mid='var(--usd)', large='var(--ink2)'),
}
FONT = 'font-family="Inter, system-ui, sans-serif"'


def f1(v):
    return f'{v:.1f}'


def esc(t):
    return t.replace('$', '&#36;')


def burden_svg(yearly, theme='file', W=600, scale=1.0, bare=False):
    c = THEMES[theme]
    fs = lambda v: f'{v * scale:.0f}'
    narrow = W < 500
    top0 = -int(72 * scale) if bare else 0
    L, R, T, B = int(52 * scale), 22, int(176 * scale) + top0, int(64 * scale)
    H = T + int(300 * scale) + B
    share = {(r[0], r[1]): float(r[7]) for r in yearly}
    x = lambda i: L + i * (W - L - R) / (len(CHART_YEARS) - 1)
    y = lambda v: T + (H - T - B) * (1 - v / 100)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="bt bd"><title id="bt">Share of transactions paying at least 1% of their value in fees, by size, 2014 to 2025</title>'
         f'<desc id="bd">Under &#36;100: between 22% and 86% a year, 42% in 2025. &#36;100 to under &#36;10,000: under 28% every year, 3.3% in 2025. '
         f'&#36;10,000 or more: under 0.6% every year, 0.03% in 2025.</desc>']
    if c['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>')
    if not bare:
        s.append(f'<text x="20" y="{fs(36)}" {FONT} font-size="{fs(22)}" font-weight="650" fill="{c["ink"]}">Small transactions bear the fee burden</text>')
        s.append(f'<text x="20" y="{fs(62)}" {FONT} font-size="{fs(16)}" fill="{c["muted"]}">Share paying at least 1% of their value in fees, by size</text>')
    for k, (sc, label) in enumerate(SIZES):
        ly = int((98 + k * 26) * scale) + top0
        v = share[(2025, sc)]
        val = f'{v:.2f}%' if v < 1 else f'{v:.1f}%'
        s.append(f'<line x1="20" x2="52" y1="{ly - 5}" y2="{ly - 5}" stroke="{c[sc]}" stroke-width="4"/>')
        s.append(f'<text x="62" y="{ly}" {FONT} font-size="{fs(16)}" fill="{c["ink"]}">{esc(label)}: <tspan font-weight="650">{val}{'' if narrow else ' in 2025'}</tspan></text>')
    for v in range(0, 101, 25):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{f1(y(v))}" y2="{f1(y(v))}" stroke="{c["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{L - 8}" y="{f1(y(v) + 5)}" {FONT} font-size="{fs(15)}" fill="{c["muted"]}" text-anchor="end">{v}%</text>')
    step = 3 if narrow else 2
    labels = [yr for yr in CHART_YEARS if (yr - 2014) % step == 0 and 2025 - yr >= 2] + [2025]
    for i, yr in enumerate(CHART_YEARS):
        if yr in labels:
            s.append(f'<text x="{f1(x(i))}" y="{H - B + int(26 * scale)}" {FONT} font-size="{fs(15)}" fill="{c["muted"]}" text-anchor="middle">{yr}</text>')
    for sc, _ in reversed(SIZES):
        pts = ' '.join(f'{f1(x(i))},{f1(y(share[(yr, sc)]))}' for i, yr in enumerate(CHART_YEARS))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{c[sc]}" stroke-width="3.5" stroke-linejoin="round"/>')
        s.append(f'<circle cx="{f1(x(len(CHART_YEARS) - 1))}" cy="{f1(y(share[(2025, sc)]))}" r="5" fill="{c[sc]}"/>')
    if not bare:
        s.append(f'<text x="20" y="{H - 12}" {FONT} font-size="{fs(13)}" fill="{c["muted"]}">Transactions by recorded value, not payments or people. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def feerate_svg(yearly, theme='file', W=600, scale=1.0, bare=False):
    """Pooled fee rate (total fees over total value) by size class and year, on a log scale (added Dec 12, 2026)."""
    c = THEMES[theme]
    fs = lambda v: f'{v * scale:.0f}'
    narrow = W < 500
    top0 = -int(72 * scale) if bare else 0
    L, R, T, B = int(78 * scale), 22, int(176 * scale) + top0, int(64 * scale)
    H = T + int(300 * scale) + B
    rate = {(r[0], r[1]): float(r[6]) for r in yearly}
    LO, HI = -4, 1  # 0.0001% to 10%
    x = lambda i: L + i * (W - L - R) / (len(CHART_YEARS) - 1)
    y = lambda v: T + (H - T - B) * (HI - math.log10(v)) / (HI - LO)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="ft fd"><title id="ft">Fees as a share of value moved, by transaction size, 2014 to 2025, log scale</title>'
         f'<desc id="fd">Under &#36;100: between 0.17% and 8.7% a year, 1.3% in 2025. &#36;100 to under &#36;10,000: between 0.004% and 0.44%, 0.085% in 2025. '
         f'&#36;10,000 or more: between 0.00017% and 0.0068%, 0.00027% in 2025.</desc>']
    if c['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>')
    if not bare:
        s.append(f'<text x="20" y="{fs(36)}" {FONT} font-size="{fs(22)}" font-weight="650" fill="{c["ink"]}">The fee bite shrinks as transactions grow</text>')
        s.append(f'<text x="20" y="{fs(62)}" {FONT} font-size="{fs(16)}" fill="{c["muted"]}">Fees as a share of value moved, by size (log scale)</text>')
    for k, (sc, label) in enumerate(SIZES):
        ly = int((98 + k * 26) * scale) + top0
        v = rate[(2025, sc)]
        val = f'{v:.2g}%' if v < 1 else f'{v:.1f}%'
        s.append(f'<line x1="20" x2="52" y1="{ly - 5}" y2="{ly - 5}" stroke="{c[sc]}" stroke-width="4"/>')
        s.append(f'<text x="62" y="{ly}" {FONT} font-size="{fs(16)}" fill="{c["ink"]}">{esc(label)}: <tspan font-weight="650">{val}{"" if narrow else " in 2025"}</tspan></text>')
    for e in range(LO, HI + 1):
        v = 10.0 ** e
        lab = f'{v:g}%' if v >= 1 else f'{v:.{-e}f}%'
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{f1(y(v))}" y2="{f1(y(v))}" stroke="{c["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{L - 8}" y="{f1(y(v) + 5)}" {FONT} font-size="{fs(15)}" fill="{c["muted"]}" text-anchor="end">{lab}</text>')
    step = 3 if narrow else 2
    labels = [yr for yr in CHART_YEARS if (yr - 2014) % step == 0 and 2025 - yr >= 2] + [2025]
    for i, yr in enumerate(CHART_YEARS):
        if yr in labels:
            s.append(f'<text x="{f1(x(i))}" y="{H - B + int(26 * scale)}" {FONT} font-size="{fs(15)}" fill="{c["muted"]}" text-anchor="middle">{yr}</text>')
    for sc, _ in reversed(SIZES):
        pts = ' '.join(f'{f1(x(i))},{f1(y(rate[(yr, sc)]))}' for i, yr in enumerate(CHART_YEARS))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{c[sc]}" stroke-width="3.5" stroke-linejoin="round"/>')
        s.append(f'<circle cx="{f1(x(len(CHART_YEARS) - 1))}" cy="{f1(y(rate[(2025, sc)]))}" r="5" fill="{c[sc]}"/>')
    if not bare:
        s.append(f'<text x="20" y="{H - 12}" {FONT} font-size="{fs(13)}" fill="{c["muted"]}">Each gridline is ten times the one below. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def spikes_svg(events, theme='file', W=600, scale=1.0, bare=False):
    c = THEMES[theme]
    fs = lambda v: f'{v * scale:.0f}'
    rows = [e for e in events if e[0].startswith('Costliest')]
    L, R, bh = 20, int(70 * scale), int(30 * scale)
    top0 = -int(72 * scale) if bare else 0
    T = int(130 * scale) + top0
    H = T + len(rows) * (int(22 * scale) + 2 * bh + int(26 * scale)) + (0 if bare else int(30 * scale))
    x = lambda v: L + (W - L - R) * v / 100
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="st sd"><title id="st">Gap between small and large transactions paying at least 1%, before and during the three costliest months</title>'
         f'<desc id="sd">Percentage points, three months before and the month itself. December 2017: 83.5 then 96.8. '
         f'April 2021: 96.2 then 97.4. December 2023: 88.7 then 98.2.</desc>']
    if c['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>')
    if not bare:
        s.append(f'<text x="20" y="{fs(36)}" {FONT} font-size="{fs(22)}" font-weight="650" fill="{c["ink"]}">The gap in the three costliest months</text>')
        s.append(f'<text x="20" y="{fs(62)}" {FONT} font-size="{fs(16)}" fill="{c["muted"]}">Small minus large, share paying at least 1%, in points</text>')
    lx = 20
    for colour, label in ((c['grid'], 'Three months before'), (c['small'], 'Costliest month')):
        s.append(f'<rect x="{lx}" y="{int(84 * scale) + top0}" width="{int(16 * scale)}" height="{int(16 * scale)}" fill="{colour}"/>')
        s.append(f'<text x="{lx + int(22 * scale)}" y="{int(98 * scale) + top0}" {FONT} font-size="{fs(16)}" fill="{c["ink"]}">{label}</text>')
        lx += int((22 + 8.6 * len(label) + 26) * scale)
    top = T
    for e in rows:
        name = SPIKE_LABELS[e[0].split()[-1]]
        s.append(f'<text x="{L}" y="{top}" {FONT} font-size="{fs(17)}" font-weight="650" fill="{c["ink"]}">{name}</text>')
        top += int(10 * scale)
        for v, colour in ((float(e[3]), c['grid']), (float(e[4]), c['small'])):
            s.append(f'<rect x="{L}" y="{top}" width="{f1(x(v) - L)}" height="{bh - 6}" fill="{colour}"/>')
            s.append(f'<text x="{f1(x(v) + 8)}" y="{f1(top + bh / 2 + 3)}" {FONT} font-size="{fs(16)}" fill="{c["ink"]}">{v:.1f}</text>')
            top += bh
        top += int(34 * scale)
    if not bare:
        s.append(f'<text x="20" y="{H - 12}" {FONT} font-size="{fs(13)}" fill="{c["muted"]}">Three comparisons, not a rule. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def build():
    s2 = load_frozen()
    res = s2.study8(DATA_DIR, END_DAY, random.Random(s2.SEED + 8))
    res = json.loads(json.dumps(res, default=str))
    rows = read_rows()
    yearly, months, events = tables(rows, res)
    return res, yearly, months, events


def main(out):
    os.makedirs(out, exist_ok=True)
    res, yearly, months, events = build()

    def write_csv(name, header, rows):
        with open(os.path.join(out, name), 'w', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(header)
            w.writerows(rows)

    with open(os.path.join(out, 'tests.json'), 'w') as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write('\n')
    write_csv('yearly.csv', ['year', 'size', 'n_tx', 'fee_usd', 'value_usd', 'n_fee_ge_1pct', 'fee_rate_pct', 'pct_fee_ge_1pct'], yearly)
    write_csv('months.csv', ['month', 'n_tx', 'fee_usd', 'mean_fee_usd', 'rank', 'selected', 'note'], months)
    write_csv('events.csv', ['comparison', 'before', 'after', 'gap_before_pp', 'gap_after_pp', 'change_pp', 'ci95_low_pp', 'ci95_high_pp'], events)
    with open(os.path.join(out, 'burden.svg'), 'w') as f:
        f.write(burden_svg(yearly))
    with open(os.path.join(out, 'feerate.svg'), 'w') as f:
        f.write(feerate_svg(yearly))
    with open(os.path.join(out, 'spikes.svg'), 'w') as f:
        f.write(spikes_svg(events))


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'outputs'))

#!/usr/bin/env python3
"""Rebuild every published table and chart of study #9 (coin size and turnover) from data/econ_coins.csv.

    python3 code/rebuild.py <output folder>

1. Runs the frozen analysis, study9() in code/scan2_studies.py (sha256 d1fc3790..., frozen with protocol P09 in the
   batch manifest of December 9, 2026), on data/econ_coins.csv with the frozen seed and end height 979,414, and
   writes its result unchanged as tests.json.
2. Writes bands.csv (per band, 2014-2025: the frozen value turnover and mean age at spending, plus the exploratory
   count turnover, pooled exactly like value turnover), yearly.csv (per year and band: the frozen value turnover and age, plus count turnover) and
   unspent.csv (per band: coins created to the end of the scan, coins never spent, stock in BTC). Count turnover and
   unspent shares are exploratory checks added after the run and are labelled as such on the page.
3. Draws turnover.svg (turnover by coin size, value and count) and age.svg (mean age at spending by coin size).
4. From data/p009b_results.json (result of the frozen construction check P009b, code/study009b.py) draws
   construction.svg (age gap, smallest vs largest coins, before and after adjustment) and narrowing.svg (adjusted age by
   coin size, 2014-2022 vs 2023-2025).

Standard library only; output is byte-for-byte reproducible.
"""
import collections, csv, datetime as dt, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, '..', 'data')
END_DAY = dt.date(2026, 12, 8)
BANDS = [f'b{i}' for i in range(1, 9)]
LABELS = {'b1': '1k–10k sats', 'b2': '10k–100k sats', 'b3': '0.001–0.01 BTC', 'b4': '0.01–0.1 BTC',
          'b5': '0.1–1 BTC', 'b6': '1–10 BTC', 'b7': '10–100 BTC', 'b8': '100+ BTC'}
YEARS = range(2014, 2026)


def frozen():
    sys.dont_write_bytecode = True
    sys.path.insert(0, HERE)
    import scan2_studies as s
    return json.loads(json.dumps(s.study9(DATA_DIR, END_DAY, random.Random(s.SEED + 9)), default=str))


def counts():
    rows = sorted(csv.DictReader(open(os.path.join(DATA_DIR, 'econ_coins.csv'), newline='')), key=lambda r: r['day'])
    byday = collections.defaultdict(list)
    for r in rows:
        byday[r['day']].append(r)
    stock_n = collections.Counter(); stock_s = collections.Counter(); tot = collections.defaultdict(lambda: [0, 0])
    yr = collections.defaultdict(lambda: [0, 0, 0])  # (year, band) -> spent_n, sum daily stock count, days
    for d in sorted(byday):
        for r in byday[d]:
            b = r['band']
            stock_n[b] += int(r['created_n']) - int(r['spent_n']); stock_s[b] += int(r['created_sats']) - int(r['spent_sats'])
            tot[b][0] += int(r['created_n']); tot[b][1] += int(r['spent_n'])
            if int(d[:4]) in YEARS:
                yr[(int(d[:4]), b)][0] += int(r['spent_n'])
        if int(d[:4]) in YEARS:
            for b in BANDS:
                a = yr[(int(d[:4]), b)]; a[1] += stock_n[b]; a[2] += 1
    ct = {(y, b): yr[(y, b)][0] / (yr[(y, b)][1] / yr[(y, b)][2]) for y in YEARS for b in BANDS}
    # pooled like the frozen value turnover: mean yearly coins spent / mean of the yearly average daily coin stock
    cp = {b: (sum(yr[(y, b)][0] for y in YEARS) / len(YEARS)) / (sum(yr[(y, b)][1] / yr[(y, b)][2] for y in YEARS) / len(YEARS)) for b in BANDS}
    return ct, cp, tot, stock_s


THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3'),
          'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', c0='var(--btc)', c1='var(--usd)')}


def bar_svg(title, sub, fmt, unit, rows, W=600, desc='', theme='file', scale=1.0, bare=False, foot='2014–2025. Coins, not people. Source: The Economic Node.'):
    """rows: [(label, [value, ...])], series colours c0, c1; horizontal grouped bars, legend above."""
    th = THEMES[theme]; F = 'font-family="Inter, system-ui, sans-serif"'; z = lambda v: int(v * scale)
    legend = rows[0][2]
    bh, gap = z(20), z(14)
    T = (0 if bare else z(72)) + (z(30) if len(legend) > 1 else 0) + z(24)
    H = T + len(rows) * (len(legend) * bh + gap + z(16)) + (0 if bare else z(26))
    L, R = 16, z(82)
    vmax = max(v for _, vs, _ in rows for v in vs) * 1.04
    x = lambda v: L + (W - L - R) * v / vmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         f'{"" if bare else f" aria-labelledby=\"t d\""}>' + ('' if bare else f'<title id="t">{title}</title><desc id="d">{desc}</desc>')]
    if th['bg']: s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">{sub}</text>')
    if len(legend) > 1:
        lx, ly = 16, (0 if bare else z(72)) + z(6)
        for k, l in enumerate(legend):
            s.append(f'<rect x="{lx}" y="{ly}" width="{z(16)}" height="{z(16)}" fill="{th["c%d" % k]}"/><text x="{lx + z(22)}" y="{ly + z(14)}" {F} font-size="{z(16)}" fill="{th["ink"]}">{l}</text>')
            lx += z(22 + 8.6 * len(l) + 26)
    top = T
    for lab, vs, _ in rows:
        s.append(f'<text x="{L}" y="{top}" {F} font-size="{z(16)}" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        top += z(6)
        for k, v in enumerate(vs):
            s.append(f'<rect x="{L}" y="{top}" width="{x(v) - L:.1f}" height="{bh - z(4)}" fill="{th["c%d" % k]}"/>')
            s.append(f'<text x="{x(v) + 6:.1f}" y="{top + bh / 2 + z(3):.1f}" {F} font-size="{z(15)}" fill="{th["ink"]}">{fmt(v)}{unit}</text>')
            top += bh
        top += gap + z(10)
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {F} font-size="{z(13)}" fill="{th["muted"]}">{foot}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def turnover_rows(bands):
    return [(r[1], [float(r[2]), float(r[3])], ['Value turnover', 'Count turnover']) for r in bands]


def age_rows(bands):
    return [(r[1], [float(r[4])], ['Mean age']) for r in bands]


TURN = ('Bigger coins turn over faster', 'Times a year each size band is spent, relative to its stock', lambda v: f'{v:.1f}', '×')
AGE = ('Bigger coins are spent younger', 'Mean age of coins when spent, in days', lambda v: f'{v:.0f}', ' days')
TURN_DESC = 'Value turnover rises from 1.1 a year for 1,000 to 10,000 sats to 44.7 a year for coins of 100 BTC or more; count turnover from 1.1 to 36.0.'
AGE_DESC = 'Mean age at spending falls from 96 days for 1,000 to 10,000 sats to about 7 to 8 days for coins of 10 BTC or more.'


def construction_rows(r):
    return [('No adjustment', [r['full']['R_raw']], ['Age gap']),
            ('Same mix of transaction kinds', [r['full']['R_std']], ['Age gap']),
            ('Simple one-coin sends only', [r['full']['R_simple1']], ['Age gap']),
            ('Same mix, 2014–2022', [r['early_2014_2022']['R_std']], ['Age gap']),
            ('Same mix, 2023–2025', [r['late_2023_2025']['R_std']], ['Age gap'])]


def narrowing_rows(r):
    return [(LABELS[b], [r['early_2014_2022']['std'][b], r['late_2023_2025']['std'][b]], ['2014–2022', '2023–2025']) for b in BANDS]


CONS = ('Construction explains part of the gap, not most', 'Age at spending, 1k–10k sats ÷ 100+ BTC; a gap of 2× was set as meaningful',
        lambda v: f'{v:.1f}', '×')
NARR = ('Since 2023, large coins are spent older', 'Mean age at spending, days, value-weighted, same mix of kinds',
        lambda v: f'{v:.0f}', ' days')
CONS_DESC = ('Ratio of mean age at spending, 1,000-10,000 sats to 100 BTC or more: 13.9 unadjusted, 4.8 with the same mix of transaction kinds, '
             '4.4 within simple one-coin sends; 9.6 in 2014-2022 and 2.0 in 2023-2025. A gap of 2 was fixed in advance as meaningful.')
NARR_DESC = ('Mean age at spending by coin size with the same mix of transaction kinds: in 2014-2022 from 55 days for 1,000-10,000 sats to 6 days for '
             '100 BTC or more; in 2023-2025 from 45 days to 23 days. The smallest coins were still the oldest when spent.')


def p009b():
    with open(os.path.join(DATA_DIR, 'p009b_results.json')) as f:
        return json.load(f)


def build():
    res = frozen()
    ct, cp, tot, stock_s = counts()
    bands = [[b, LABELS[b], f'{res["velocity_2014_2025"][b]:.3f}', f'{cp[b]:.3f}',
              f'{res["mean_age_days_2014_2025"][b]:.2f}'] for b in BANDS]
    yearly = [[y, b, f'{res["by_year"][str(y)][b]["velocity"]:.3f}', f'{ct[(y, b)]:.3f}', f'{res["by_year"][str(y)][b]["mean_age_days"]:.2f}']
              for y in YEARS for b in BANDS]
    unspent = [[b, LABELS.get(b, 'under 1k sats (not tested)'), tot[b][0], tot[b][0] - tot[b][1], f'{100 * (1 - tot[b][1] / tot[b][0]):.2f}',
                f'{stock_s[b] / 1e8:.0f}'] for b in ['b0'] + BANDS]
    return res, bands, yearly, unspent


def main(out):
    os.makedirs(out, exist_ok=True)
    res, bands, yearly, unspent = build()
    def w(name, head, rows):
        with open(os.path.join(out, name), 'w', newline='') as f:
            c = csv.writer(f, lineterminator='\n'); c.writerow(head); c.writerows(rows)
    with open(os.path.join(out, 'tests.json'), 'w') as f:
        json.dump(res, f, indent=1, sort_keys=True); f.write('\n')
    w('bands.csv', ['band', 'size', 'value_turnover_per_year', 'count_turnover_per_year_exploratory', 'mean_age_at_spending_days'], bands)
    w('yearly.csv', ['year', 'band', 'value_turnover', 'count_turnover_exploratory', 'mean_age_at_spending_days'], yearly)
    w('unspent.csv', ['band', 'size', 'coins_created', 'coins_never_spent', 'pct_never_spent_exploratory', 'stock_btc'], unspent)
    with open(os.path.join(out, 'turnover.svg'), 'w') as f:
        f.write(bar_svg(*TURN, turnover_rows(bands), desc=TURN_DESC))
    with open(os.path.join(out, 'age.svg'), 'w') as f:
        f.write(bar_svg(*AGE, age_rows(bands), desc=AGE_DESC))
    r = p009b()
    with open(os.path.join(out, 'construction.svg'), 'w') as f:
        f.write(bar_svg(*CONS, construction_rows(r), desc=CONS_DESC,
                        foot='Construction check P009b, 2014–2025. Coins, not people. Source: The Economic Node.'))
    with open(os.path.join(out, 'narrowing.svg'), 'w') as f:
        f.write(bar_svg(*NARR, narrowing_rows(r), desc=NARR_DESC,
                        foot='Construction check P009b. Coins, not people. Source: The Economic Node.'))

if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))

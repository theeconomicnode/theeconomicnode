#!/usr/bin/env python3
"""Study #1 frozen tests: T1-T6 (protocol v1.2, sha256 08938231...8614) and A1 (amendment, sha256 9d11bd5b...b117).

Written December 10, 2026, before any scan-2 output was read. Run once, unchanged:
    python3 -I protocols/p01/study01_tests.py --shape data/scan2/econ_shape.csv --out gates/study-01/run-t1-t6
Reads only econ_shape.csv. Writes results.json, yearly.csv and report.md to --out.
If T1 fails, the run stops after T1 (outcome Stopped) and nothing from T2-T6 or A1 is computed.

Interpretations fixed here, before the data was read (also in gates/study-01/RUN-LOG.md):
- "Multiple of 10,000 sats" = sum of btc_round_<L> for L >= 10,000 (the scan counts each output once, at its largest L).
  "Multiple of 1,000 sats" = that plus btc_round_1000.
- 2026 in T2-T6 runs from January 1 to the last day in the file (partial year); T1 uses January 1-December 7, 2026.
- A1 uses T5's group and measure (simple transactions, small class, bitcoin-round extended, raw), because A1b is
  defined as "the v1.2 comparison behind Q3", which is T5.
- yearly.csv (every year x shape x size, raw counts and shares) is descriptive output of this same run, for the
  article's charts; it decides nothing.
"""
import argparse, csv, datetime as dt, hashlib, json, os, sys
from collections import defaultdict

LEVELS_MAIN = ['btc_round_100000000', 'btc_round_10000000', 'btc_round_1000000', 'btc_round_100000', 'btc_round_10000']
LEVEL_EXT = 'btc_round_1000'
NEED = ['day', 'shape', 'size', 'n', 'usd_near', 'usd_bg'] + LEVELS_MAIN + [LEVEL_EXT]
SHAPES = {'simple', 'batch', 'consolidation', 'other'}
SIZES = {'small', 'mid', 'large'}
BASELINE = {  # protocol v1.2, T1 table: n, multiple of 10,000 sats, near, background
    '2025': (146220407, 3415432, 10608876, 10530784),
    '2026-01-01..2026-12-07': (186750341, 3079738, 11095045, 12363202),
}

def parse_day(s):
    s = s.strip()
    if len(s) == 10 and s[4] == '-' and s[7] == '-':
        return dt.date(int(s[:4]), int(s[5:7]), int(s[8:]))
    if len(s) == 8 and s.isdigit():
        return dt.date(int(s[:4]), int(s[4:6]), int(s[6:]))
    sys.exit(f'Unrecognised day format: {s!r}. Fix the parser only (deviation rule), log it, rerun.')

def load(path):
    """Daily rows -> dict[(day, shape, size)] = counts. Validates the header and the key values."""
    rows = {}
    with open(path, newline='') as f:
        r = csv.DictReader(f)
        missing = [c for c in NEED if c not in (r.fieldnames or [])]
        if missing:
            sys.exit(f'econ_shape.csv lacks columns {missing}. Header: {r.fieldnames}')
        for row in r:
            if row['shape'] not in SHAPES or row['size'] not in SIZES:
                sys.exit(f'Unexpected shape/size value: {row["shape"]!r}/{row["size"]!r}')
            key = (parse_day(row['day']), row['shape'], row['size'])
            rows[key] = {c: int(float(row[c] or 0)) for c in NEED[3:]}
    return rows

def total(rows, shapes, size, d0, d1):
    t = defaultdict(int)
    for (day, shape, sz), c in rows.items():
        if sz == size and shape in shapes and d0 <= day <= d1:
            for k, v in c.items():
                t[k] += v
    t['main'] = sum(t[l] for l in LEVELS_MAIN)
    t['ext'] = t['main'] + t[LEVEL_EXT]
    return t

def shares(t):
    n = t['n']
    if n == 0:
        return {'n': 0, 'usd': None, 'btc_main': None, 'btc_ext': None}
    return {'n': n, 'usd': (t['usd_near'] - t['usd_bg'] / 2) / n, 'btc_main': t['main'] / n, 'btc_ext': t['ext'] / n,
            'btc_main_adj': t['main'] / n - 0.0001, 'btc_ext_adj': t['ext'] / n - 0.001,
            'near': t['usd_near'], 'bg': t['usd_bg'], 'main_count': t['main'], 'ext_count': t['ext']}

def year_span(y, last):
    return dt.date(y, 1, 1), min(dt.date(y, 12, 31), last)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--shape', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    data_sha = hashlib.sha256(open(a.shape, 'rb').read()).hexdigest()
    code_sha = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    rows = load(a.shape)
    first, last = min(k[0] for k in rows), max(k[0] for k in rows)
    res = {'code_sha256': code_sha, 'econ_shape_sha256': data_sha, 'first_day': first.isoformat(), 'last_day': last.isoformat(),
           'run_utc': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}
    rep = [f'# Study #1 frozen test run\n', f'- code sha256 `{code_sha}`', f'- econ_shape.csv sha256 `{data_sha}`',
           f'- data days {first} to {last} (UTC)', f'- run {res["run_utc"]} UTC\n']

    # T1: all four shapes, small class, integer counts against the first scan.
    allshapes = SHAPES
    periods = {'2025': (dt.date(2025, 1, 1), dt.date(2025, 12, 31)),
               '2026-01-01..2026-12-07': (dt.date(2026, 1, 1), dt.date(2026, 12, 7))}
    t1 = {}
    t1_pass = True
    rep.append('## T1: consistency with the first scan (integer counts, no tolerance)\n')
    rep.append('| Period | Count | First scan | Second scan | Equal |\n|---|---|---|---|---|')
    for p, (d0, d1) in periods.items():
        t = total(rows, allshapes, 'small', d0, d1)
        got = (t['n'], t['main'], t['usd_near'], t['usd_bg'])
        t1[p] = {'expected': BASELINE[p], 'got': got}
        for name, e, g in zip(['n', 'multiple of 10,000 sats', 'near', 'background'], BASELINE[p], got):
            rep.append(f'| {p} | {name} | {e:,} | {g:,} | {"yes" if e == g else "NO"} |')
            t1_pass &= (e == g)
    res['T1'] = {'pass': t1_pass, 'counts': t1}
    if not t1_pass:
        res['outcome'] = 'Stopped'
        rep.append('\n**T1 failed: outcome Stopped.** T2-T6 and A1 were not computed (protocol v1.2).')
        finish(a.out, res, rep, None)
        return

    def ys(shapes, size, y):
        d0, d1 = year_span(y, last)
        return shares(total(rows, shapes, size, d0, d1))
    simple = {'simple'}
    # T2, T3: simple, small, 2025 and 2026.
    t2 = {y: ys(simple, 'small', y) for y in (2025, 2026)}
    T2 = all(t2[y]['usd'] > t2[y]['btc_main'] for y in t2)
    T3 = all(t2[y]['usd'] > t2[y]['btc_ext'] for y in t2)
    # T4: batch vs simple, small, 2025-2026 (reported, not pass/fail).
    t4 = {sh: {y: ys({sh}, 'small', y) for y in (2025, 2026)} for sh in ('batch', 'simple')}
    # T5: simple, small, extended raw; unweighted means of yearly shares.
    t5 = {y: ys(simple, 'small', y)['btc_ext'] for y in list(range(2015, 2020)) + list(range(2022, 2027))}
    m_early = sum(t5[y] for y in range(2015, 2020)) / 5
    m_late = sum(t5[y] for y in range(2022, 2027)) / 5
    T5 = m_late < m_early
    # T6: simple, large, main raw vs dollars, 2025 and 2026.
    t6 = {y: ys(simple, 'large', y) for y in (2025, 2026)}
    T6 = all(t6[y]['btc_main'] > t6[y]['usd'] for y in t6)

    if T2 and T3 and T5: outcome = 'Confirmed'
    elif T2 and T3 and not T5: outcome = 'Confirmed, crossover only'
    elif T2 and T5 and not T3: outcome = 'Confirmed, narrower'
    elif T2 and not T3 and not T5: outcome = 'Narrower, crossover only'
    elif not T2 and T5: outcome = 'Crossover withdrawn'
    else: outcome = 'Not confirmed'
    res.update({'T2': {'pass': T2, 'years': t2}, 'T3': {'pass': T3}, 'T4': t4,
                'T5': {'pass': T5, 'yearly_btc_ext': t5, 'mean_2015_2019': m_early, 'mean_2022_2026': m_late},
                'T6': {'pass': T6, 'years': t6}, 'outcome': outcome})

    pct = lambda v: 'n/a' if v is None else f'{100 * v:.3f}%'
    rep.append('\n## T2 and T3: simple transactions, small class\n')
    rep.append('| Year | n | Dollar-round | Bitcoin-round (10,000 sats) | Bitcoin-round (1,000 sats) |\n|---|---|---|---|---|')
    for y in t2:
        s = t2[y]; rep.append(f'| {y}{" (partial)" if y == 2026 else ""} | {s["n"]:,} | {pct(s["usd"])} | {pct(s["btc_main"])} | {pct(s["btc_ext"])} |')
    rep.append(f'\nT2 (dollars > bitcoin at 10,000 sats, both years): **{"pass" if T2 else "fail"}**. '
               f'T3 (dollars > bitcoin at 1,000 sats, both years): **{"pass" if T3 else "fail"}**.')
    rep.append('\n## T4: batch-shaped vs simple, small class (reported, not pass/fail)\n')
    rep.append('| Shape | Year | n | Dollar-round | Bitcoin-round (10,000) | Bitcoin-round (1,000) |\n|---|---|---|---|---|---|')
    for sh in t4:
        for y in t4[sh]:
            s = t4[sh][y]; rep.append(f'| {sh} | {y} | {s["n"]:,} | {pct(s["usd"])} | {pct(s["btc_main"])} | {pct(s["btc_ext"])} |')
    rep.append('\n## T5: bitcoin-round share (1,000 sats, raw), simple, small\n')
    rep.append('| Year | Share |\n|---|---|')
    for y, v in t5.items():
        rep.append(f'| {y}{" (partial)" if y == 2026 else ""} | {pct(v)} |')
    rep.append(f'\nMean 2015-2019 {pct(m_early)}; mean 2022-2026 {pct(m_late)}. T5: **{"pass" if T5 else "fail"}**.')
    rep.append('\n## T6: simple transactions, large class\n')
    rep.append('| Year | n | Bitcoin-round (10,000) | Dollar-round |\n|---|---|---|---|')
    for y in t6:
        s = t6[y]; rep.append(f'| {y} | {s["n"]:,} | {pct(s["btc_main"])} | {pct(s["usd"])} |')
    rep.append(f'\nT6: **{"pass" if T6 else "fail"}**.')
    rep.append(f'\n## Outcome (protocol v1.2 table): **{outcome}**')

    # A1 (amendment): T5's group and measure.
    excl0, excl1 = dt.date(2015, 7, 1), dt.date(2015, 9, 30)
    def ys_excl(y):
        d0, d1 = year_span(y, last)
        t = total(rows, simple, 'small', d0, d1)
        if y == 2015:
            ex = total(rows, simple, 'small', excl0, excl1)
            t = {k: t[k] - ex[k] for k in t}
        return shares(t)['btc_ext']
    a1a = {y: ys(simple, 'small', y)['btc_ext'] for y in range(2016, 2027)}
    e_i = sum(ys_excl(y) for y in range(2015, 2020)) / 5
    e_ii = sum(t5[y] for y in range(2016, 2020)) / 4
    A1i, A1ii = m_late < e_i, m_late < e_ii
    res['A1'] = {'a1a_yearly_btc_ext_2016_2026': a1a, 'a1b_i_mean_2015_2019_excl_jul_sep_2015': e_i,
                 'a1b_ii_mean_2016_2019': e_ii, 'mean_2022_2026': m_late, 'a1b_i_lower': A1i, 'a1b_ii_lower': A1ii,
                 'less_than_before_allowed': A1i and A1ii}
    rep.append('\n## A1 (amendment): the decline without the gambling and spam months\n')
    rep.append(f'- A1b(i): 2015-2019 mean with July-September 2015 removed {pct(e_i)} vs 2022-2026 {pct(m_late)}: '
               f'{"lower" if A1i else "not lower"}.')
    rep.append(f'- A1b(ii): 2016-2019 mean {pct(e_ii)} vs 2022-2026 {pct(m_late)}: {"lower" if A1ii else "not lower"}.')
    rep.append(f'- "Less than before" allowed on the page: **{"yes" if A1i and A1ii else "no"}**.')
    rep.append('- A1a: yearly shares 2016-2026 are in results.json and yearly.csv.')

    # yearly.csv: descriptive, every year x shape x size.
    table = []
    for y in range(first.year, last.year + 1):
        for sh in sorted(SHAPES):
            for sz in ('small', 'mid', 'large'):
                s = ys({sh}, sz, y)
                if s['n']:
                    table.append([y, sh, sz, s['n'], s['near'], s['bg'], s['main_count'], s['ext_count'],
                                  f'{s["usd"]:.6f}', f'{s["btc_main"]:.6f}', f'{s["btc_ext"]:.6f}'])
    finish(a.out, res, rep, table)

def finish(out, res, rep, table):
    files = {}
    if table is not None:
        with open(os.path.join(out, 'yearly.csv'), 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['year', 'shape', 'size', 'n', 'usd_near', 'usd_bg', 'btc_round_ge_10000', 'btc_round_ge_1000',
                        'usd_share', 'btc_main_share', 'btc_ext_share'])
            w.writerows(table)
    with open(os.path.join(out, 'results.json'), 'w') as f:
        json.dump(res, f, indent=1, default=str)
    with open(os.path.join(out, 'report.md'), 'w') as f:
        f.write('\n'.join(rep) + '\n')
    for name in sorted(os.listdir(out)):
        files[name] = hashlib.sha256(open(os.path.join(out, name), 'rb').read()).hexdigest()
    with open(os.path.join(out, 'OUTPUT-SHA256.txt'), 'w') as f:
        f.writelines(f'{h}  {n}\n' for n, h in files.items())
    print(f'Outcome: {res["outcome"]}')

if __name__ == '__main__':
    main()

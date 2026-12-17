#!/usr/bin/env python3
"""Study #1 amendment check A2 (amendment sha256 9d11bd5b...b117): is the dollar crossover real on calm days?

Written December 10, 2026, before any scan-2 output was read and before the Kraken file existed. Run once, unchanged:
    python3 -I protocols/p01/study01_a2.py --shape data/scan2/econ_shape.csv \
        --kraken data/external/kraken_xbtusd_daily.csv --out gates/study-01/run-a2
Writes results.json and report.md to --out.

Interpretations fixed here, before the data was read (also in gates/study-01/RUN-LOG.md):
- Primary group: simple transactions, small class (the group of T2, which carries the crossover headline);
  bitcoin share B uses v1.2's main definition (multiple of 10,000 sats, raw). Secondary: all shapes except
  consolidations, same measures, reported only.
- Y_frozen: the amendment's "crossover year that T1 to T6 report". T1-T6 test 2025 and 2026 only, so Y_frozen is
  computed from the same group and measures on all days: the first year from which D > B in every later year
  (point estimates), over every year in the file.
- Years for A2: whole calendar years from the first full year the Kraken file covers to 2026 (partial).
- A day counts only if it has both a scan row for the group and a Kraken high and low.
"""
import argparse, csv, datetime as dt, hashlib, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from study01_tests import load, LEVELS_MAIN  # same parser and validation as the T1-T6 run

SEED, DRAWS, MIN_DAYS = 20261209, 10000, 20
CALM, VERY_CALM = 0.03, 0.02
STRATA = [(0, 0.02), (0.02, 0.04), (0.04, 0.08), (0.08, math.inf)]

def kraken(path):
    out = {}
    with open(path) as f:
        for row in csv.DictReader(f):
            hi, lo = float(row['high']), float(row['low'])
            if hi > 0 and lo > 0 and hi >= lo:
                out[dt.date.fromisoformat(row['date'])] = math.log(hi / lo)
    return out

def daily(rows, shapes):
    """day -> (n, D numerator, B numerator) for the small class in the given shapes."""
    d = {}
    for (day, shape, size), c in rows.items():
        if size == 'small' and shape in shapes:
            n, dnum, bnum = d.get(day, (0, 0.0, 0))
            d[day] = (n + c['n'], dnum + c['usd_near'] - c['usd_bg'] / 2, bnum + sum(c[l] for l in LEVELS_MAIN))
    return d

def pooled(days, d):
    n = sum(d[x][0] for x in days)
    if n == 0: return None, None
    return sum(d[x][1] for x in days) / n, sum(d[x][2] for x in days) / n

def boot(days, d, rng):
    arr = np.array([d[x] for x in days], dtype=float)
    idx = rng.integers(0, len(arr), size=(DRAWS, len(arr)))
    n = arr[idx, 0].sum(1)
    diff = (arr[idx, 1].sum(1) - arr[idx, 2].sum(1)) / n
    return float(np.percentile(diff, 2.5)), float(np.percentile(diff, 97.5))

def persistent_start(flags):
    """First year y such that flags[z] is True for every z >= y (flags: ordered dict year -> bool)."""
    ys = sorted(flags); start = None
    for y in reversed(ys):
        if flags[y]: start = y
        else: break
    return start

def analyse(d, rng_seed, r, years, threshold):
    rng = np.random.default_rng(rng_seed)
    per = {}
    for y in years:
        days = [x for x in d if x.year == y and x in r]
        calm = [x for x in days if r[x] <= threshold]
        D_all, B_all = pooled(days, d)
        rec = {'days': len(days), 'calm_days': len(calm), 'identifiable': len(calm) >= MIN_DAYS, 'D_all': D_all, 'B_all': B_all}
        if rec['identifiable']:
            D, B = pooled(calm, d); lo, hi = boot(calm, d, rng)
            rec.update(D_calm=D, B_calm=B, ci_lo=lo, ci_hi=hi,
                       status='dollars ahead' if lo > 0 else 'bitcoin ahead' if hi < 0 else 'tied',
                       comp_ratio=(B / B_all) if B_all else None)
        per[y] = rec
    ident = [y for y in years if per[y]['identifiable']]
    y_calm = persistent_start({y: per[y]['status'] == 'dollars ahead' for y in ident}) if ident else None
    flagged = [y for y in ident if per[y]['comp_ratio'] is None or not 0.8 <= per[y]['comp_ratio'] <= 1.25]
    return per, ident, y_calm, len(flagged) > len(ident) / 3, flagged

def classify(y_calm, y_frozen, ident):
    if len([y for y in ident if y >= 2020]) < 3: return 'C4'
    if y_calm is not None and y_frozen is not None and y_calm == y_frozen: return 'C1'
    if y_calm is not None and y_frozen is not None and y_calm < y_frozen: return 'C2'
    return 'C3'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--shape', required=True); ap.add_argument('--kraken', required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
    res = {'code_sha256': sha(os.path.abspath(__file__)), 'tests_module_sha256': sha(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'study01_tests.py')),
           'econ_shape_sha256': sha(a.shape), 'kraken_sha256': sha(a.kraken),
           'run_utc': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}
    r = kraken(a.kraken)
    rows = load(a.shape)
    first_k = min(r)
    y0 = first_k.year if first_k == dt.date(first_k.year, 1, 1) else first_k.year + 1
    last = max(k[0] for k in rows)
    years = list(range(y0, last.year + 1))
    primary = daily(rows, {'simple'})
    # Y_frozen on all days, every year in the file.
    allyears = sorted({x.year for x in primary})
    pts = {y: pooled([x for x in primary if x.year == y], primary) for y in allyears}
    y_frozen = persistent_start({y: pts[y][0] is not None and pts[y][0] > pts[y][1] for y in allyears})
    out = {}
    for name, thr in (('calm', CALM), ('very_calm', VERY_CALM)):
        per, ident, y_calm, comp_flag, flagged = analyse(primary, SEED, r, years, thr)
        out[name] = {'per_year': per, 'identifiable_years': ident, 'Y_calm': y_calm, 'composition_flag': comp_flag,
                     'composition_flagged_years': flagged, 'class': classify(y_calm, y_frozen, ident)}
    strata = {}
    for y in years:
        days = [x for x in primary if x.year == y and x in r]
        strata[y] = {f'{lo}-{hi}': dict(zip(('D', 'B'), pooled([x for x in days if lo < r[x] <= hi or (lo == 0 and r[x] == 0)], primary)))
                     for lo, hi in STRATA}
    sec = daily(rows, {'simple', 'batch', 'other'})
    sper, sident, sy_calm, _, _ = analyse(sec, SEED, r, years, CALM)
    res.update({'years': years, 'Y_frozen': y_frozen, 'primary': out, 'strata': strata,
                'secondary_all_but_consolidation': {'per_year': sper, 'Y_calm': sy_calm},
                'primary_and_secondary_sets_agree': out['calm']['Y_calm'] == out['very_calm']['Y_calm']})
    pct = lambda v: 'n/a' if v is None else f'{100 * v:.3f}%'
    rep = ['# Study #1 amendment check A2\n', f'- code sha256 `{res["code_sha256"]}`', f'- econ_shape.csv sha256 `{res["econ_shape_sha256"]}`',
           f'- Kraken file sha256 `{res["kraken_sha256"]}`', f'- run {res["run_utc"]} UTC', f'- years {years[0]}-{years[-1]}\n',
           f'Y_frozen (simple, small, all days): **{y_frozen}**\n']
    for name in ('calm', 'very_calm'):
        o = out[name]
        rep.append(f'## {"Calm days, ln(high/low) <= 0.03 (primary)" if name == "calm" else "Very calm days, <= 0.02 (secondary)"}\n')
        rep.append('| Year | Days | Calm days | D calm | B calm | 95% interval of D-B | Status | B calm / B all |\n|---|---|---|---|---|---|---|---|')
        for y in years:
            p = o['per_year'][y]
            if p['identifiable']:
                rep.append(f'| {y} | {p["days"]} | {p["calm_days"]} | {pct(p["D_calm"])} | {pct(p["B_calm"])} | {pct(p["ci_lo"])} to {pct(p["ci_hi"])} | {p["status"]} | {p["comp_ratio"]:.2f} |')
            else:
                rep.append(f'| {y} | {p["days"]} | {p["calm_days"]} | not identifiable | | | | |')
        rep.append(f'\nY_calm: **{o["Y_calm"]}**. Composition flag: {"yes" if o["composition_flag"] else "no"}. Class: **{o["class"]}**.\n')
    rep.append(f'Primary and secondary sets agree on the crossover year: **{"yes" if res["primary_and_secondary_sets_agree"] else "no (the page reports both and states no single date)"}**.\n')
    rep.append('## D and B by daily-range stratum (simple, small)\n')
    rep.append('| Year | ' + ' | '.join(f'{lo}-{hi}' for lo, hi in STRATA) + ' |\n|---|' + '---|' * len(STRATA))
    for y in years:
        rep.append(f'| {y} | ' + ' | '.join(f'D {pct(v["D"])}, B {pct(v["B"])}' for v in strata[y].values()) + ' |')
    rep.append(f'\nSecondary (all shapes except consolidations), calm days: Y_calm **{sy_calm}** (reported only).')
    with open(os.path.join(a.out, 'results.json'), 'w') as f: json.dump(res, f, indent=1, default=str)
    with open(os.path.join(a.out, 'report.md'), 'w') as f: f.write('\n'.join(rep) + '\n')
    with open(os.path.join(a.out, 'OUTPUT-SHA256.txt'), 'w') as f:
        for n in ('report.md', 'results.json'): f.write(f'{sha(os.path.join(a.out, n))}  {n}\n')
    print(f'Y_frozen {y_frozen}; calm Y_calm {out["calm"]["Y_calm"]} class {out["calm"]["class"]}; very calm class {out["very_calm"]["class"]}')

if __name__ == '__main__':
    main()

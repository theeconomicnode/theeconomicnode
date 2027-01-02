#!/usr/bin/env python3
"""validate.py: mandatory checks on the F12 / F121 day parts BEFORE any hypothesis is read (F12 protocol section 3).
Reads counts, fees and totals only; it computes no hypothesis statistic except check 4 (era medians of the two F12
estimators, compared with each other, never against a threshold of a hypothesis). Writes validation.json with
'pass'. A failure stops the run.
  1  every day in range has a part; blocks read = heights the header map puts on that day; each block's transaction
     count matches nTx; tx_disc + tx_held + blocks = transactions read
  2  per block, coinbase outputs <= subsidy + fees (inputs - outputs); every shortfall listed; any excess FAILS;
     node fee field = inputs - outputs on every day
  3  discovery share of non-coinbase transactions in [0.95%, 1.05%] each full year
  4  (full run only) F12 era medians of the held-out sampling validation within 2% of the full measure
  5  discovery reproduction: per day, discovery moved value (definition B) and transaction count equal qf12_02's
     daily.csv (same sample, independent code) on every non-blank day in range (BTC to 0.0001)
Usage: python3 -I validate.py --parts DIR --headers HEADERS.json.gz --from D0 --to D1 --qf12 daily.csv --out validation.json [--full]
"""
import argparse, collections, csv, gzip, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_days, day_range
from scan_f12_f121 import day_of

def main():
    ap = argparse.ArgumentParser()
    for a in ('--parts', '--headers', '--from', '--to', '--qf12', '--out'): ap.add_argument(a, required=True)
    ap.add_argument('--full', action='store_true'); o = ap.parse_args()
    d0, d1 = getattr(o, 'from'), o.to
    D = load_days(o.parts); res = {'range': [d0, d1], 'checks': {}}
    with gzip.open(o.headers, 'rt') as f: H = json.load(f)
    per_day = collections.Counter(day_of(t) for t, _ in H)
    days = [x for x in day_range(d0, d1) if per_day[x]]
    c1 = {'missing_days': [x for x in days if x not in D], 'block_count_mismatch': [], 'nTx_mismatch_days': [], 'tx_sum_mismatch': []}
    for x in days:
        r = D.get(x)
        if not r: continue
        if r['blocks'] != per_day[x]: c1['block_count_mismatch'].append(x)
        if r['nTx_mismatch']: c1['nTx_mismatch_days'].append(x)
        if r['tx_disc'] + r['tx_held'] + r['blocks'] != r['block_tx']: c1['tx_sum_mismatch'].append(x)
    c1['pass'] = not any(c1[k] for k in c1)
    c2 = {'shortfalls': [], 'excess': [], 'fee_field_mismatch_days': []}
    for x in days:
        r = D.get(x)
        if not r: continue
        c2['shortfalls'] += r['short']; c2['excess'] += r['excess']
        if r['fee_rpc'] != r['fee_io']: c2['fee_field_mismatch_days'].append(x)
    c2['shortfall_blocks'] = len(c2['shortfalls']); c2['shortfall_sats'] = sum(s for _, s in c2['shortfalls'])
    c2['pass'] = not c2['excess'] and not c2['fee_field_mismatch_days']
    Y = collections.defaultdict(lambda: [0, 0, set()])
    for x in days:
        r = D.get(x)
        if r: Y[x[:4]][0] += r['tx_disc']; Y[x[:4]][1] += r['tx_disc'] + r['tx_held']; Y[x[:4]][2].add(x)
    c3 = {y: v[0] / v[1] for y, v in sorted(Y.items()) if v[1]}
    full_years = [y for y, v in Y.items() if len(v[2]) >= 365]
    c3 = {'share_by_year': c3, 'checked_years': sorted(full_years),
          'pass': all(0.0095 <= c3[y] <= 0.0105 for y in full_years) if full_years else
                  (0.0095 <= sum(v[0] for v in Y.values()) / max(1, sum(v[1] for v in Y.values())) <= 0.0105)}
    res['checks'] = {'1_counts': c1, '2_rewards_and_fees': c2, '3_split': c3}
    if o.full:
        from study_f12 import series, era_vals, ERAS
        Rf, Rh = series(D, 'full'), series(D, 'held')
        m = {e: (float(np.median(era_vals(Rf, *ERAS[e]))), float(np.median(era_vals(Rh, *ERAS[e])))) for e in ERAS}
        res['checks']['4_held_out_sampling_validation'] = {'era_medians_full_vs_held': m,
            'pass': all(abs(h / f - 1) <= 0.02 for f, h in m.values())}
    Q = {}
    with open(o.qf12) as fh:
        for row in csv.DictReader(l for l in fh if not l.startswith('#')):
            if row['n_tx'] and d0 <= row['day'] <= d1: Q[row['day']] = (int(row['n_tx']), float(row['value_b_btc']))
    bad = []
    for x, (n, v) in Q.items():
        r = D.get(x)
        if not r: bad.append([x, 'no part']); continue
        F = r['F12']['disc']
        if F['n'] != n or abs(F['VB'] / 1e8 - v) > 0.00011: bad.append([x, n, F['n'], v, round(F['VB'] / 1e8, 4)])
    res['checks']['5_discovery_reproduction'] = {'days_compared': len(Q), 'mismatches': bad[:50], 'n_mismatch': len(bad), 'pass': not bad and len(Q) > 0}
    res['pass'] = all(c['pass'] for c in res['checks'].values())
    json.dump(res, open(o.out, 'w'), indent=1, default=list)
    print('validation', 'PASS' if res['pass'] else 'FAIL', {k: v['pass'] for k, v in res['checks'].items()})

if __name__ == '__main__':
    main()

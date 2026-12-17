#!/usr/bin/env python3
"""validate_p048.py: checks the #48 confirmation scan BEFORE the analysis runs (protocol P048-protocol.md, section 9).
Computes no outcome. Checks: every expected part present; each part's block count = its heights; per part
tx + sample_tx + blocks = block_tx (identity); excluded discovery-sample share 0.9-1.1% overall; for the first part of
each block range, block_tx equals the node's getblockstats txs summed over its heights; for every (year, group) in
sample_expect.csv (discovery-sample yearly counts of at least 100, from the exploration outputs), the held-out count is
between 0.5x and 2x of 99 x the sample count. A failure stops the analysis and is documented. Usage:
  python3 -I validate_p048.py --parts DIR --ranges R --cookie LOGIN_FILE --out validation.json"""
import argparse, csv, gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan_p048 as S, studyp048 as A

def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--ranges', '--out'): ap.add_argument(k, required=True)
    ap.add_argument('--cookie', dest='login', required=True); ap.add_argument('--rpc', default='http://localhost:8332')
    ap.add_argument('--no-node', action='store_true', help='tests only: skip the node reconciliation')
    o = ap.parse_args(); checks = []; add = lambda c, p, d='': checks.append({'check': c, 'pass': bool(p), 'detail': d})
    jobs = S.batches(o.ranges); P = {}
    for b0, hs in jobs:
        f = os.path.join(o.parts, f'part_{b0:07d}.json.gz')
        if os.path.exists(f): P[b0] = (hs, json.load(gzip.open(f, 'rt')))
    add('all parts present', len(P) == len(jobs), f'{len(P)} of {len(jobs)}')
    add('blocks per part = heights', all(p['seen'].get('blocks') == len(hs) for hs, p in P.values()))
    add('tx + sample + coinbase = block transactions', all(p['seen'].get('tx', 0) + p['seen'].get('sample_tx', 0) + p['seen'].get('blocks', 0) == p['seen'].get('block_tx') for _, p in P.values()))
    tx = sum(p['seen'].get('tx', 0) for _, p in P.values()); sm = sum(p['seen'].get('sample_tx', 0) for _, p in P.values())
    add('excluded discovery-sample share 0.9-1.1%', 0.009 <= sm / max(tx + sm, 1) <= 0.011, f'{100 * sm / max(tx + sm, 1):.3f}%')
    rec = []
    if not o.no_node:
        rpc = S.RPC(o.rpc, o.login)
        for b0 in [int(r.split('-')[0]) for r in o.ranges.split(',')]:
            if b0 not in P: continue
            hs, p = P[b0]; node = sum(rpc.call('getblockstats', h, ['txs'])['txs'] for h in hs)
            rec.append({'b0': b0, 'node_txs': node, 'scan_block_tx': p['seen'].get('block_tx')})
        add('block transactions = node getblockstats (first part of each range)', rec and all(r['node_txs'] == r['scan_block_tx'] for r in rec))
    M, K, H = A.load(o.parts); mon = A.monthly(M); ym = A.years_months(mon); gaps = []
    for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sample_expect.csv'))):
        y = int(r['year']); exp = 99 * int(r['sample_n']); got = A.year_sum(mon, ym.get(y, []), r['group'])[0]
        ratio = got / exp
        if not 0.5 <= ratio <= 2.0: gaps.append({'year': y, 'group': r['group'], 'expected_99x': exp, 'held_out': int(got), 'ratio': round(ratio, 3)})
    add('held-out yearly counts within 0.5x-2x of 99 x sample counts', not gaps, json.dumps(gaps))
    res = {'checks': checks, 'reconciliation': rec, 'pass': all(c['pass'] for c in checks)}
    json.dump(res, open(o.out, 'w'), indent=1); print('pass' if res['pass'] else 'FAIL', flush=True)

if __name__ == '__main__':
    main()

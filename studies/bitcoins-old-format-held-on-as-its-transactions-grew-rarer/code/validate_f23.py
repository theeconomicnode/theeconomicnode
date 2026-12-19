#!/usr/bin/env python3
"""validate_f23.py: checks the F23 confirmation scan BEFORE the analysis runs (protocol PF23-protocol.md, section 8).
Computes no outcome. Checks: every expected part present; each part's block count = its heights; per part
tx + sample_tx + blocks = block_tx (identity); excluded discovery-sample share 0.9-1.1% overall; for the first part of
each block range, block_tx equals the node's getblockstats txs summed over its heights; every week of every window has
at least one R-identified leg2 transaction. Usage:
  python3 -I validate_f23.py --parts DIR --ranges R --cookie LOGIN_FILE --out validation.json"""
import argparse, base64, collections, glob, gzip, json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan_f23 as S, studyf23 as A

def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--ranges', '--out'): ap.add_argument(k, required=True)
    ap.add_argument('--cookie', dest='login', required=True); ap.add_argument('--rpc', default='http://localhost:8332')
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
    rpc = S.RPC(o.rpc, o.login); rec = []
    firsts = [int(r.split('-')[0]) for r in o.ranges.split(',')]
    for b0 in firsts:
        if b0 not in P: continue
        hs, p = P[b0]; node = sum(rpc.call('getblockstats', h, ['txs'])['txs'] for h in hs)
        rec.append({'b0': b0, 'node_txs': node, 'scan_block_tx': p['seen'].get('block_tx')})
    add('block transactions = node getblockstats (first part of each range)', rec and all(r['node_txs'] == r['scan_block_tx'] for r in rec))
    W = collections.Counter()
    for _, p in P.values(): W.update(p['W'])
    empty = [w for k in A.WIN for w in A.weeks(*A.WIN[k]) if A.rsum(W, w) == 0]
    add('every window week has R-identified transactions', not empty, f'{len(empty)} empty weeks')
    res = {'checks': checks, 'reconciliation': rec, 'pass': all(c['pass'] for c in checks)}
    json.dump(res, open(o.out, 'w'), indent=1); print('pass' if res['pass'] else 'FAIL', flush=True)

if __name__ == '__main__':
    main()

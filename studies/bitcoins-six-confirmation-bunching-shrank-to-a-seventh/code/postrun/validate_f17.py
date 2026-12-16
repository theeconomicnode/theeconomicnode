#!/usr/bin/env python3
"""validate_f17.py: independent validation of the F17 confirmation scan's age and value-band classification
(founder review Dec 15, 2026, 16:41 UTC, item B). Post-run data-pipeline check; it never reruns or changes the analysis.

For each chosen part of the frozen scan (part_<b0>.json.gz, 2,000 blocks), it recomputes the PF17 counter
(calendar month x spent-coin value band x spend age 0-24: inputs spent) by a different route and compares cell by cell:
  * age: NOT from the node's prevout height (undo data, which the scan used). Each input's previous transaction is
    looked up among the transactions of the 24 blocks before the spending block and the spending block itself, read
    with getblock verbosity 2; age = spending height - creating height. A previous transaction not found there was
    created more than 24 blocks earlier and is not counted (as in the scan).
  * value: the creating transaction's output value, parsed exactly as a decimal (never as a float), in sats.
  * band: own implementation of the protocol's bands (under 100,000; 100,000 to under 1M; 1M to under 10M;
    10M to under 100M; 100M sats and over).
  * exclusions: coinbase transactions skipped; transactions in the 1-in-100 discovery sample skipped (counted).
Also reported: inputs at exactly each band boundary (by age window 0-24), float-vs-exact rounding mismatches for the
scan's value conversion, inputs aged 0-24 spending a coinbase output (must be 0: coinbase needs 100 confirmations).
Output: aggregate counts only, no transaction ids.
Usage (read-only RPC login): python3 -I validate_f17.py --cookie LOGIN_FILE --parts DIR --b0 400000,588000,830000 --out validation_f17.json
"""
import argparse, base64, collections, datetime as dt, gzip, json, os, sys, time, urllib.error, urllib.request
from decimal import Decimal

BOUNDS = (100_000, 1_000_000, 10_000_000, 100_000_000)
NAMES = ('lt100k', '100k_1m', '1m_10m', '10m_100m', '100m_plus')

def band(sats):
    for b, name in zip(BOUNDS, NAMES):
        if sats < b: return name
    return NAMES[-1]

def sample(txid): return int(txid[-8:], 16) % 100 == 0

class Node:
    def __init__(self, url, login):
        u, p = open(os.path.expanduser(login)).read().strip().split(':', 1)
        self.url, self.auth = url, 'Basic ' + base64.b64encode(f'{u}:{p}'.encode()).decode()
    def call(self, method, *params):
        body = json.dumps({'jsonrpc': '1.0', 'id': 'vf17', 'method': method, 'params': list(params)}).encode()
        for k in range(5):
            try:
                req = urllib.request.Request(self.url, data=body, headers={'Content-Type': 'application/json', 'Authorization': self.auth})
                with urllib.request.urlopen(req, timeout=600) as r: j = json.loads(r.read(), parse_float=Decimal)
                if j.get('error'): raise RuntimeError(j['error'])
                return j['result']
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): sys.exit(f'RPC refused {method} (HTTP {e.code})')
                if k == 4: raise
                time.sleep(2 ** k)
            except Exception:
                if k == 4: raise
                time.sleep(2 ** k)
    def block(self, h): return self.call('getblock', self.call('getblockhash', h), 2)

def sats(v): return int(Decimal(v) * 100_000_000)

def check_part(node, b0, h1):
    window = collections.OrderedDict()        # height -> {txid: (is_coinbase, [sats per output])}
    for h in range(max(0, b0 - 24), b0):
        blk = node.block(h); window[h] = {t['txid']: (i == 0, [sats(o['value']) for o in t['vout']]) for i, t in enumerate(blk['tx'])}
    C = collections.Counter(); seen = collections.Counter(); edge = collections.Counter(); misc = collections.Counter()
    for h in range(b0, h1 + 1):
        blk = node.block(h)
        window[h] = {t['txid']: (i == 0, [sats(o['value']) for o in t['vout']]) for i, t in enumerate(blk['tx'])}
        while next(iter(window)) < h - 24: window.popitem(last=False)
        month = dt.datetime.fromtimestamp(blk['time'], dt.timezone.utc).strftime('%Y-%m')
        for i, tx in enumerate(blk['tx']):
            if i == 0: continue
            if sample(tx['txid']): seen['sample_tx'] += 1; continue
            seen['tx'] += 1
            for vin in tx['vin']:
                for hc in window:
                    rec = window[hc].get(vin['txid'])
                    if rec is None: continue
                    age, (cb, vals) = h - hc, rec
                    v = vals[vin['vout']]
                    C[f'{month}|{band(v)}|{age}'] += 1
                    if cb: misc['coinbase_prevout_age_0_24'] += 1
                    if v in BOUNDS: edge[f'{v}->{band(v)}'] += 1
                    if int(round(float(Decimal(v) / 100_000_000) * 1e8)) != v: misc['float_rounding_mismatch'] += 1
                    break
    return C, seen, edge, misc

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://localhost:8332'); ap.add_argument('--cookie', dest='login', required=True)
    ap.add_argument('--parts', required=True); ap.add_argument('--b0', required=True); ap.add_argument('--out', required=True)
    o = ap.parse_args(); node = Node(o.rpc, o.login); res = {'parts': []}
    for b0 in [int(x) for x in o.b0.split(',')]:
        P = json.load(gzip.open(os.path.join(o.parts, f'part_{b0:07d}.json.gz'), 'rt'))
        C, seen, edge, misc = check_part(node, P['b0'], P['h1'])
        S = collections.Counter(P['pf17']); keys = set(C) | set(S)
        diff = {k: C[k] - S[k] for k in keys if C[k] != S[k]}
        r = {'b0': P['b0'], 'h1': P['h1'], 'cells_compared': len(keys), 'cells_equal': len(keys) - len(diff),
             'inputs_independent': sum(C.values()), 'inputs_scan': sum(S.values()), 'abs_diff_total': sum(abs(v) for v in diff.values()),
             'cells_differing_by_band_age': dict(collections.Counter('|'.join(k.split('|')[1:]) for k in diff)),
             'tx_independent': seen['tx'], 'tx_scan': P['seen'].get('tx'), 'sample_tx_independent': seen['sample_tx'],
             'sample_tx_scan': P['seen'].get('sample_tx'), 'boundary_inputs': dict(edge),
             'coinbase_prevout_age_0_24': misc['coinbase_prevout_age_0_24'], 'float_rounding_mismatch': misc['float_rounding_mismatch']}
        r['pass'] = (r['abs_diff_total'] == 0 and r['tx_independent'] == r['tx_scan'] and r['sample_tx_independent'] == r['sample_tx_scan']
                     and r['coinbase_prevout_age_0_24'] == 0 and r['float_rounding_mismatch'] == 0)
        res['parts'].append(r); print(json.dumps(r), flush=True)
    res['pass'] = all(r['pass'] for r in res['parts']); res['finished_utc'] = dt.datetime.now(dt.timezone.utc).isoformat()
    json.dump(res, open(o.out, 'w'), indent=1); print('pass' if res['pass'] else 'FAIL', flush=True)

if __name__ == '__main__': main()

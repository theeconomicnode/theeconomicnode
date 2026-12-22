#!/usr/bin/env python3
"""
pay_hist.py: output-value histogram for one block range, by transaction shape (#159 payment side).
The Economic Node. AGGREGATES ONLY: no txids, scripts or addresses are written. Pure Python 3 standard library.

Usage (read-only RPC login): python3 -I pay_hist.py --cookie <read-only RPC login file> --start H0 --end H1 --out pay_hist --workers 2
Shapes (same as econ_scan.py): simple = 1-2 outputs, batch = 10+, consolidation = 1 output from 3+ inputs, other.
Counts every non-OP_RETURN output with value > 0 (change included: scan data cannot separate it).
Bands: 20 per decade as in utxo_hist.py. Restartable: finished 1,000-block parts are kept.
Writes <out>/pay_hist.csv (shape, band_lo_sats, band_hi_sats, n, sats) and <out>/pay_hist.json.
"""
import argparse, base64, collections, datetime as dt, glob, gzip, json, math, multiprocessing as mp, os, sys, time, urllib.error, urllib.request


class RPC:
    def __init__(self, url, cookie):
        try:
            user, password = open(os.path.expanduser(cookie)).read().strip().split(':', 1)
        except (PermissionError, FileNotFoundError) as e:
            sys.exit(f'Cannot read the RPC login file {cookie}: {e.strerror}.')
        self.url = url
        self.auth = 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()

    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'p', 'method': method, 'params': list(params)}).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': self.auth})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    j = json.loads(r.read())
                if j.get('error'): raise RuntimeError(j['error'])
                return j['result']
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): sys.exit(f'RPC refused {method} (HTTP {e.code})')
                if attempt == 4: raise
                time.sleep(2 ** attempt)
            except Exception:
                if attempt == 4: raise
                time.sleep(2 ** attempt)


def band(v):
    return -1 if v <= 0 else min(319, int(math.floor(math.log10(v) * 20 + 1e-9)))


def shape_of(tx):
    ni, no = len(tx['vin']), len(tx['vout'])
    return 'batch' if no >= 10 else ('consolidation' if no == 1 and ni >= 3 else ('simple' if no <= 2 else 'other'))


def worker(args):
    (h0, h1), opt = args
    part = os.path.join(opt['out'], 'parts', f'part_{h0:07d}.json.gz')
    if os.path.exists(part): return True
    rpc = RPC(opt['rpc'], opt['cookie'])
    c = collections.Counter()
    for h in range(h0, h1 + 1):
        blk = rpc.call('getblock', rpc.call('getblockhash', h), 2)
        for tx in blk['tx'][1:]:
            s = shape_of(tx)
            for o in tx['vout']:
                if o['scriptPubKey'].get('type') == 'nulldata': continue
                v = int(round(o['value'] * 1e8))
                if v <= 0: continue
                b = band(v)
                c[(s, b, 'n')] += 1; c[(s, b, 'sats')] += v
    with gzip.open(part + '.tmp', 'wt') as f: json.dump([[list(k), v] for k, v in c.items()], f)
    os.replace(part + '.tmp', part)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://localhost:8332'); ap.add_argument('--cookie', required=True)
    ap.add_argument('--start', type=int, required=True); ap.add_argument('--end', type=int, required=True)
    ap.add_argument('--out', default='pay_hist'); ap.add_argument('--workers', type=int, default=2)
    o = ap.parse_args()
    os.makedirs(os.path.join(o.out, 'parts'), exist_ok=True)
    jobs = [((h, min(h + 999, o.end)), {'rpc': o.rpc, 'cookie': vars(o)['cookie'], 'out': o.out}) for h in range(o.start, o.end + 1, 1000)]
    with mp.Pool(o.workers) as pool:
        for i, _ in enumerate(pool.imap_unordered(worker, jobs), 1):
            print(f'  {i}/{len(jobs)} parts', flush=True)
    tot = collections.Counter()
    for p in sorted(glob.glob(os.path.join(o.out, 'parts', 'part_*.json.gz'))):
        for k, v in json.load(gzip.open(p, 'rt')): tot[tuple(k)] += v
    keys = sorted({(s, b) for (s, b, _) in tot})
    with open(os.path.join(o.out, 'pay_hist.csv'), 'w') as f:
        f.write('shape,band_lo_sats,band_hi_sats,n,sats\n')
        for s, b in keys:
            lo = 0 if b < 0 else 10 ** (b / 20); hi = 0 if b < 0 else 10 ** ((b + 1) / 20)
            f.write(f'{s},{lo:.6g},{hi:.6g},{tot[(s, b, "n")]},{tot[(s, b, "sats")]}\n')
    json.dump({'start': o.start, 'end': o.end, 'finished_utc': dt.datetime.now(dt.timezone.utc).isoformat()},
              open(os.path.join(o.out, 'pay_hist.json'), 'w'), indent=1)
    print('done', o.out)


if __name__ == '__main__':
    main()

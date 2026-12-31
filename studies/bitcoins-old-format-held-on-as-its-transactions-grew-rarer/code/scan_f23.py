#!/usr/bin/env python3
"""scan_f23.py: F23 confirmation scan (protocol PF23-protocol.md). Reads every non-coinbase transaction OUTSIDE the
1-in-100 discovery sample (int(txid[-8:], 16) % 100 == 0 is skipped and only counted) in three block ranges covering
the held-out windows W-A (2016-W01..2017-W39), W-B (2019-W02..2020-W52), W-C (2023-W01..2026-W48); the analysis keeps
only blocks whose header time falls in a window (UTC, ISO weeks).

Per 2,000-block part (json.gz, kept on the PC; aggregates only, no txids, addresses or scripts leave the PC):
  W  "week|metric" -> n. Unit "leg2": all inputs legacy single-key (prevout type pubkeyhash), exactly two outputs.
     metrics: leg2; r_<legacy|p2sh|wpkh|tr|other> (type of the change R: the single non-round output when exactly one
     output is a multiple of 100,000 sats and >= 100,000); r10_<type> (same at 10,000 sats); legacy_any (any
     pubkeyhash input); mixed (a pubkeyhash input and a SegWit or P2SH input); seg2 (all inputs witness_v0_keyhash,
     exactly two outputs).
  D  "day" -> [n, fee_sats, diff_sats, vsize] over leg2 transactions; diff = fee * 79 * n_inputs / vsize (the fee at
     the transaction's own rate for 79 vB per input: the specified native-SegWit counterfactual).
  C  "year|group|var|bin" -> n, group leg (leg2) or seg (seg2); var val = floor(20*log10(total output sats)),
     nin = min(inputs, 21), age = floor(20*log10(age_blocks + 1)) per input, fee = floor(20*log10(max(sat/vB, 0.01))),
     round = 1 if R exists else 0.
  S  "month|group" -> {12-hex hash of the first input's script: n} for R-identified leg2 (group leg / sw by change
     type); private, used only for top-10 concentration shares.
  seen tx, sample_tx, blocks, block_tx (sum of transactions in the blocks read, coinbase included).
Usage: python3 -I scan_f23.py --cookie LOGIN_FILE --ranges 391300-488200,557000-663600,769600-978450 --out DIR
"""
import argparse, base64, collections, datetime as dt, gzip, hashlib, json, math, multiprocessing as mp, os, sys, time, urllib.error, urllib.request

SAMPLE_N = 100
def in_sample(txid): return int(txid[-8:], 16) % SAMPLE_N == 0
SW = {'witness_v0_keyhash': 'wpkh', 'witness_v0_scripthash': 'wpkh', 'scripthash': 'p2sh', 'witness_v1_taproot': 'tr'}
SEGWIT_IN = {'witness_v0_keyhash', 'witness_v0_scripthash', 'witness_v1_taproot', 'scripthash'}
CF_VB = 79

class RPC:
    def __init__(self, url, login):
        try: user, password = open(os.path.expanduser(login)).read().strip().split(':', 1)
        except (PermissionError, FileNotFoundError) as e: sys.exit(f'Cannot read the RPC login file: {e.strerror}.')
        self.url = url; self.auth = 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()
    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'f23', 'method': method, 'params': list(params)}).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': self.auth})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=600) as r: j = json.loads(r.read())
                if j.get('error'): raise RuntimeError(j['error'])
                return j['result']
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): sys.exit(f'RPC refused {method} (HTTP {e.code}).')
                if attempt == 4: raise
                time.sleep(2 ** attempt)
            except Exception:
                if attempt == 4: raise
                time.sleep(2 ** attempt)

def sats(o): return int(round(o['value'] * 1e8))
def ctype(t): return 'legacy' if t == 'pubkeyhash' else SW.get(t, 'other')
def cand(vals, unit):
    rnd = [v >= unit and v % unit == 0 for v in vals]
    return rnd.index(False) if sum(rnd) == 1 else None
def lbin(x): return int(math.floor(20 * math.log10(x)))

def new_agg(): return {'W': collections.Counter(), 'D': collections.defaultdict(lambda: [0, 0, 0.0, 0]), 'C': collections.Counter(),
                       'S': collections.defaultdict(collections.Counter), 'seen': collections.Counter()}

def comp(A, year, g, tx, vals, height, vsize, fee, has_r):
    C = A['C']
    C[f'{year}|{g}|val|{lbin(max(sum(vals), 1))}'] += 1
    C[f'{year}|{g}|nin|{min(len(tx["vin"]), 21)}'] += 1
    for i in tx['vin']:
        ph = (i.get('prevout') or {}).get('height')
        if ph is not None: C[f'{year}|{g}|age|{lbin(height - ph + 1)}'] += 1
    if fee is not None and vsize: C[f'{year}|{g}|fee|{lbin(max(fee / vsize, 0.01))}'] += 1
    C[f'{year}|{g}|round|{1 if has_r else 0}'] += 1

def add_block(blk, A):
    d = dt.datetime.fromtimestamp(blk['time'], dt.timezone.utc); y, wk, _ = d.isocalendar()
    week, day, month, year = f'{y}-W{wk:02d}', d.strftime('%Y-%m-%d'), d.strftime('%Y-%m'), str(y)
    A['seen']['blocks'] += 1; A['seen']['block_tx'] += len(blk['tx'])
    W = A['W']
    for pos, tx in enumerate(blk['tx']):
        if pos == 0: continue
        if in_sample(tx['txid']): A['seen']['sample_tx'] += 1; continue
        A['seen']['tx'] += 1
        itypes = [((i.get('prevout') or {}).get('scriptPubKey') or {}).get('type') for i in tx['vin']]
        vals = [sats(o) for o in tx['vout']]; ots = [o['scriptPubKey'].get('type') for o in tx['vout']]
        vsize = int(tx.get('vsize', 0) or 0); fee = tx.get('fee'); fsat = int(round(fee * 1e8)) if fee is not None else None
        r = cand(vals, 100_000) if len(vals) == 2 else None
        if len(vals) == 2 and itypes and all(t == 'witness_v0_keyhash' for t in itypes):
            W[f'{week}|seg2'] += 1; comp(A, year, 'seg', tx, vals, blk['height'], vsize, fsat, r is not None)
        if 'pubkeyhash' not in itypes: continue
        W[f'{week}|legacy_any'] += 1
        if any(t in SEGWIT_IN for t in itypes): W[f'{week}|mixed'] += 1
        if any(t != 'pubkeyhash' for t in itypes) or len(vals) != 2: continue
        W[f'{week}|leg2'] += 1
        comp(A, year, 'leg', tx, vals, blk['height'], vsize, fsat, r is not None)
        if fsat is not None and vsize:
            D = A['D'][day]; D[0] += 1; D[1] += fsat; D[2] += fsat * CF_VB * len(tx['vin']) / vsize; D[3] += vsize
        r10 = cand(vals, 10_000)
        if r10 is not None: W[f'{week}|r10_{ctype(ots[r10])}'] += 1
        if r is not None:
            c = ctype(ots[r]); W[f'{week}|r_{c}'] += 1
            key = hashlib.sha256(tx['vin'][0]['prevout']['scriptPubKey']['hex'].encode()).hexdigest()[:12]
            A['S'][f'{month}|{"leg" if c == "legacy" else "sw"}'][key] += 1

def dump(A):
    return {'W': dict(A['W']), 'D': {k: list(v) for k, v in A['D'].items()}, 'C': dict(A['C']), 'S': {k: dict(v) for k, v in A['S'].items()}, 'seen': dict(A['seen'])}

def worker(args):
    b0, heights, opt = args
    part = os.path.join(opt['out'], 'parts', f'part_{b0:07d}.json.gz')
    if os.path.exists(part): return b0
    rpc = RPC(opt['rpc'], opt['login']); A = new_agg()
    for h in heights: add_block(rpc.call('getblock', rpc.call('getblockhash', h), 3), A)
    out = dump(A); out['b0'] = b0; out['h1'] = heights[-1]
    with gzip.open(part + '.tmp', 'wt') as f: json.dump(out, f, separators=(',', ':'))
    os.replace(part + '.tmp', part)
    return b0

def batches(ranges):
    out = []
    for rg in ranges.split(','):
        a, b = map(int, rg.split('-')); hs = list(range(a, b + 1))
        out += [(hs[i], hs[i:i + 2000]) for i in range(0, len(hs), 2000)]
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://localhost:8332'); ap.add_argument('--cookie', dest='login', required=True)
    ap.add_argument('--ranges', default='391300-488200,557000-663600,769600-978450'); ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=3)
    o = ap.parse_args()
    os.makedirs(os.path.join(o.out, 'parts'), exist_ok=True)
    opt = {'rpc': o.rpc, 'login': o.login, 'out': o.out}
    jobs = [(b0, hs, opt) for b0, hs in batches(o.ranges)]
    todo = [j for j in jobs if not os.path.exists(os.path.join(o.out, 'parts', f'part_{j[0]:07d}.json.gz'))]
    print(f'{len(jobs)} batches, {len(todo)} to do', flush=True)
    with mp.Pool(o.workers) as pool:
        for i, _ in enumerate(pool.imap_unordered(worker, todo), 1):
            if i % 5 == 0 or i == len(todo): print(f'  {i}/{len(todo)} batches done', flush=True)
    json.dump({'ranges': o.ranges, 'sample_rule': 'excluded txid[-8:] % 100 == 0', 'batches': len(jobs),
               'finished_utc': dt.datetime.now(dt.timezone.utc).isoformat()}, open(os.path.join(o.out, 'run_info.json'), 'w'), indent=1)
    print('done ->', o.out, flush=True)

if __name__ == '__main__':
    main()

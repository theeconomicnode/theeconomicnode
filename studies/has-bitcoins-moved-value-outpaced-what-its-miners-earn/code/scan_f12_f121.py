#!/usr/bin/env python3
"""scan_f12_f121.py: one shared node read for two frozen confirmation plans (F12 security-budget,
protocols/pf12/PF12-protocol.md; F121 halving-supply, protocols/pf121/PF121-protocol.md). One pass, so the PC reads the
chain once. Aggregates per UTC day only leave the PC; parts (which hold per-transaction reward-coin amounts without any
identifier) stay on the PC.

Phase 1 (headers): every block header from height 0 to the first height whose median time is past --to + 2 hours
(after that no block can carry a timestamp on or before --to). Writes headers.json.gz: [[time, mediantime], ...].
Phase 2 (days): every block whose header timestamp falls on a UTC day in [--from, --to] is read with getblock
verbosity 3, grouped into whole UTC days (a day's blocks are never split across workers, so per-day thresholds are
exact). Per day, part file day_<YYYY-MM-DD>.json.gz:
  blocks, block_tx, nTx_mismatch, tx_disc, tx_held      counts (every block; tx excludes coinbase)
  W        claimed reward: sum of coinbase outputs, sats
  subsidy  schedule subsidy of the day's blocks, sats
  fee_rpc  sum of the node's per-transaction fee field, sats
  fee_io   sum of inputs minus outputs over non-coinbase transactions, sats
  short    list of [height, sats] where coinbase outputs < subsidy + fees (a miner under-claimed); excess -> 'excess'
  cb_outs  number of coinbase outputs with value > 0
  F12, per set s in {disc, held}: VB, VA, VC, VBx (B without transactions whose B >= 10,000 BTC), n (transactions with
     a spendable output), a6v, a6n, a144v, a144n (moved value and count above k x the day's W / blocks, k = 6, 144)
  F121 (held-out spends only): F30, F90, F180, F365: BTC of spent non-coinbase-origin coins at least k days old (age =
     spending block time - creating block time, from the header map); nIn30
     RS: reward-coin spends keyed by creation day "YYYY-MM-DD|set" -> [value, value_2d, value_30d, n_inputs]
     RT: held-out transactions that spend reward coins: one entry per transaction, a list of
        [creation day, value, value_2d, value_30d] pieces (no identifiers)
  CR: reward coins CREATED on this day: [value of spendable coinbase outputs, number of them]
Definitions (frozen): spendable outputs = type != nulldata and value > 0; A = their sum; B = A minus the largest (a
one-output transaction counts its output); C = B for transactions with at most two spendable outputs; coinbase excluded.
Discovery sample = txid whose last 8 hex digits, as a number, are divisible by 100.
Usage: python3 -I scan_f12_f121.py --cookie LOGIN --from 2010-01-01 --to 2025-12-17 --out DIR [--workers 3]
"""
import argparse, base64, collections, datetime as dt, gzip, json, multiprocessing as mp, os, sys, time, urllib.error, urllib.request

COIN = 100_000_000
DAY = 86400
def in_sample(txid): return int(txid[-8:], 16) % 100 == 0
def subsidy(h): return (50 * COIN) >> (h // 210_000) if h // 210_000 < 64 else 0
def day_of(ts): return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime('%Y-%m-%d')

def moved(outs):
    """outs: list of [sats, type]. Returns (A, B, C or None) in sats, or None if no spendable output."""
    sp = [s for s, t in outs if t != 'nulldata' and s > 0]
    if not sp: return None
    a = sum(sp); b = a - max(sp) if len(sp) > 1 else a
    return a, b, (b if len(sp) <= 2 else None)

def sats(v): return int(round(v * COIN))

def new_day():
    return {'blocks': 0, 'block_tx': 0, 'nTx_mismatch': 0, 'tx_disc': 0, 'tx_held': 0, 'W': 0, 'subsidy': 0, 'fee_rpc': 0,
            'fee_io': 0, 'short': [], 'excess': [], 'cb_outs': 0,
            'F12': {s: dict(VB=0, VA=0, VC=0, VBx=0, n=0, a6v=0, a6n=0, a144v=0, a144n=0) for s in ('disc', 'held')},
            'F30': 0, 'F90': 0, 'F180': 0, 'F365': 0, 'nIn30': 0, 'RS': {}, 'RT': [], 'CR': [0, 0]}

def add_day(blocks, times, D):
    """blocks: getblock v3 dicts of ONE UTC day; times: header time per height (list). Fills D (also used by tests)."""
    Bvals = {'disc': [], 'held': []}
    for blk in blocks:
        h = blk['height']; txs = blk['tx']; st = blk['time']
        D['blocks'] += 1; D['block_tx'] += len(txs)
        if 'nTx' in blk and blk['nTx'] != len(txs): D['nTx_mismatch'] += 1
        cb = txs[0]
        cbv = sum(sats(o['value']) for o in cb['vout'])
        D['W'] += cbv; D['subsidy'] += subsidy(h)
        D['cb_outs'] += sum(1 for o in cb['vout'] if sats(o['value']) > 0 and o['scriptPubKey'].get('type') != 'nulldata')
        D['CR'][0] += sum(sats(o['value']) for o in cb['vout'] if o['scriptPubKey'].get('type') != 'nulldata')
        D['CR'][1] += sum(1 for o in cb['vout'] if sats(o['value']) > 0 and o['scriptPubKey'].get('type') != 'nulldata')
        bfee = 0
        for tx in txs[1:]:
            s = 'disc' if in_sample(tx['txid']) else 'held'
            D['tx_' + s] += 1
            vin = sum(sats((i.get('prevout') or {}).get('value', 0)) for i in tx['vin'])
            vout = sum(sats(o['value']) for o in tx['vout'])
            D['fee_io'] += vin - vout; bfee += vin - vout
            if tx.get('fee') is not None: D['fee_rpc'] += sats(tx['fee'])
            m = moved([[sats(o['value']), o['scriptPubKey'].get('type')] for o in tx['vout']])
            if m:
                a, b, c = m; X = D['F12'][s]
                X['VA'] += a; X['VB'] += b; X['n'] += 1
                if c is not None: X['VC'] += c
                if b < 10_000 * COIN: X['VBx'] += b
                Bvals[s].append(b)
            rt = collections.defaultdict(lambda: [0, 0, 0])
            for i in tx['vin']:
                pv = i.get('prevout') or {}
                if 'height' not in pv: continue
                v = sats(pv.get('value', 0)); age = st - times[pv['height']]
                if pv.get('generated'):
                    cd = day_of(times[pv['height']])
                    r = D['RS'].setdefault(f'{cd}|{s}', [0, 0, 0, 0]); r[0] += v; r[3] += 1
                    if age <= 2 * DAY: r[1] += v
                    if age <= 30 * DAY: r[2] += v
                    if s == 'held':
                        t = rt[cd]; t[0] += v
                        if age <= 2 * DAY: t[1] += v
                        if age <= 30 * DAY: t[2] += v
                    continue
                if s != 'held': continue
                if age >= 30 * DAY: D['F30'] += v; D['nIn30'] += 1
                if age >= 90 * DAY: D['F90'] += v
                if age >= 180 * DAY: D['F180'] += v
                if age >= 365 * DAY: D['F365'] += v
            if rt: D['RT'].append([[cd] + t for cd, t in sorted(rt.items())])
        diff = cbv - (subsidy(h) + bfee)
        if diff < 0: D['short'].append([h, -diff])
        elif diff > 0: D['excess'].append([h, diff])
    # H3: thresholds from the same UTC-day assignment as the transactions
    if D['blocks']:
        per = D['W'] / D['blocks']
        for s in ('disc', 'held'):
            X = D['F12'][s]
            for k, kv, kn in ((6, 'a6v', 'a6n'), (144, 'a144v', 'a144n')):
                thr = k * per
                for b in Bvals[s]:
                    if b > thr: X[kv] += b; X[kn] += 1
    return D

class RPC:
    def __init__(self, url, login):
        try: user, password = open(os.path.expanduser(login)).read().strip().split(':', 1)
        except (PermissionError, FileNotFoundError) as e: sys.exit(f'Cannot read the RPC login file: {e.strerror}.')
        self.url = url; self.auth = 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()
    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'f12', 'method': method, 'params': list(params)}).encode(),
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

def headers(rpc, stop_ts, path):
    if os.path.exists(path):
        with gzip.open(path, 'rt') as f: return json.load(f)
    out = []; hsh = rpc.call('getblockhash', 0)
    while hsh:
        hd = rpc.call('getblockheader', hsh); out.append([hd['time'], hd['mediantime']])
        if hd['mediantime'] > stop_ts + 7200: break
        hsh = hd.get('nextblockhash')
        if len(out) % 50_000 == 0: print(f'  headers: {len(out)}', flush=True)
    with gzip.open(path + '.tmp', 'wt') as f: json.dump(out, f)
    os.replace(path + '.tmp', path)
    return out

def worker(args):
    day, heights, opt, times = args
    part = os.path.join(opt['out'], 'parts', f'day_{day}.json.gz')
    if os.path.exists(part): return day
    rpc = RPC(opt['rpc'], opt['login'])
    blocks = [rpc.call('getblock', rpc.call('getblockhash', h), 3) for h in heights]
    D = add_day(blocks, times, new_day()); D['day'] = day; D['heights'] = [min(heights), max(heights), len(heights)]
    with gzip.open(part + '.tmp', 'wt') as f: json.dump(D, f, separators=(',', ':'))
    os.replace(part + '.tmp', part)
    return day

_TIMES = None
def _init(t):
    global _TIMES; _TIMES = t
def _work(a): return worker((a[0], a[1], a[2], _TIMES))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://localhost:8332'); ap.add_argument('--cookie', dest='login', required=True)
    ap.add_argument('--from', dest='d0', required=True); ap.add_argument('--to', dest='d1', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--workers', type=int, default=3)
    o = ap.parse_args()
    os.makedirs(os.path.join(o.out, 'parts'), exist_ok=True)
    stop = int(dt.datetime.fromisoformat(o.d1 + 'T23:59:59+00:00').timestamp())
    rpc = RPC(o.rpc, o.login)
    H = headers(rpc, stop, os.path.join(o.out, f'headers_{o.d1}.json.gz'))
    times = [t for t, _ in H]
    days = collections.defaultdict(list)
    for h, t in enumerate(times):
        d = day_of(t)
        if o.d0 <= d <= o.d1: days[d].append(h)
    opt = {'rpc': o.rpc, 'login': o.login, 'out': o.out}
    todo = [(d, hs, opt) for d, hs in sorted(days.items()) if not os.path.exists(os.path.join(o.out, 'parts', f'day_{d}.json.gz'))]
    print(f'{len(days)} days, {len(todo)} to do', flush=True)
    with mp.Pool(o.workers, initializer=_init, initargs=(times,)) as pool:
        for i, _ in enumerate(pool.imap_unordered(_work, todo, chunksize=4), 1):
            if i % 100 == 0 or i == len(todo): print(f'  {i}/{len(todo)} days done', flush=True)
    json.dump({'from': o.d0, 'to': o.d1, 'days': len(days), 'headers': len(H), 'sample_rule': 'txid[-8:] % 100 == 0 -> disc',
               'finished_utc': dt.datetime.now(dt.timezone.utc).isoformat()}, open(os.path.join(o.out, f'run_info_{o.d0}_{o.d1}.json'), 'w'), indent=1)
    print('done ->', o.out, flush=True)

if __name__ == '__main__':
    main()

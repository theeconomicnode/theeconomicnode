#!/usr/bin/env python3
"""scan_f95_f96.py: one shared node read for two frozen confirmation plans (F95 tax-timing, protocols/pf95/PF95-protocol.md;
F96 multisig-by-stake, protocols/pf96/PF96-protocol.md). One pass, so the PC reads the chain once. Only aggregates per UTC
day leave the PC. The regenerated discovery records (disc/, same format as the scan-2 discovery sample) stay on the PC:
they are used only to prove that this code rebuilds the discovery sample exactly.

Phase 1 (headers): every block header from height 0 to the first height whose median time is past --to + 2 hours.
Writes headers_<to>.json.gz: [[time, mediantime], ...]. Creation times of spent coins come from this map (exact).
Phase 2 (days): every block whose header timestamp falls on a UTC day in [--from, --to] is read with getblock verbosity 3,
grouped into whole UTC days. Per day, part file day_<YYYY-MM-DD>.json.gz:
  blocks, block_tx, nTx_mismatch, tx_disc, tx_held, in_disc, in_held   counts (tx and inputs exclude coinbase)
  F96  "set|nic|basis|band|ptype|arr" -> [n inputs, sats]; every input of every non-coinbase transaction.
       nic = inputs in the transaction (1, 2-9, 10+); basis btc (bands <0.01, 0.01-0.1, 0.1-1, 1-10, 10-100, 100+ BTC)
       or usd (the input's value at the day's close, external price file: <100, 100-1k, 1k-10k, 10k-100k, 100k-1M, 1M+);
       ptype = script type of the spent output; arr = arrangement revealed when spent (frozen classifier: spend_kind,
       identical to the scan-2 code, mapped exactly as qf96_03): single_key, multisig_2of2, multisig_2of3,
       multisig_other, timelock, hashlock, tr_key, other.
  F95  "set|sg|age|clean" -> [n transactions, eligible sats, sats of eligible inputs within +-3 days of the placing d]
       Eligible inputs: not coinbase-origin. A transaction with no eligible input is not placed (counted in F95x).
       Placing input = the largest eligible input (first in input order on ties); sg = its size group (<0.1, 0.1-1, 1+
       BTC); age = spend date - creation date in UTC calendar days, kept for 90..640; d = spend date - first anniversary
       of the creation date (29 February -> 1 March); clean = every eligible input has |d_i - d| <= 3.
  F95v "set|sgT|age" -> weight: value-weighted placement: each eligible input adds (its sats / eligible sats) at its own
       age (one transaction in total); sgT = size group of the total eligible value. Ages 90..640.
  F95u "set|ug|age" -> n transactions by the placing input's dollar value (<1k, 1k-10k, 10k-100k, 100k+). Ages 90..640.
  F95x [eligible transactions, transactions with only coinbase-origin inputs] per set.
Discovery sample = txid whose last 8 hex digits, as a number, are divisible by 100 (scan 2, Dec 10, 2026).
Usage: python3 -I scan_f95_f96.py --cookie LOGIN --price price_close.json --from 2009-01-03 --to 2025-12-17 --out DIR [--workers 3]
"""
import argparse, base64, collections, datetime as dt, gzip, json, multiprocessing as mp, os, re, sys, time, urllib.error, urllib.request

COIN = 100_000_000
UTC = dt.timezone.utc
DAY0 = dt.date(2009, 1, 3)          # index 0 of the price file (as qf96_03)
AGE_MIN, AGE_MAX = 90, 640
SINGLE = {'pubkeyhash', 'pubkey', 'witness_v0_keyhash'}
MS = re.compile(r'multisig_(\d+)of(\d+)')

def in_sample(txid): return int(txid[-8:], 16) % 100 == 0
def day_of(ts): return dt.datetime.fromtimestamp(ts, UTC).strftime('%Y-%m-%d')
def date_of(ts): return dt.datetime.fromtimestamp(ts, UTC).date()
def sats(v): return int(round(v * 1e8))

# ---- frozen classifier: verbatim from tools/scan2/econ_scan.py (scan 2) ----
def parse_script(hexs):
    """return list of opcodes (ints); pushes are recorded as -1"""
    try: b = bytes.fromhex(hexs)
    except Exception: return None
    ops, i = [], 0
    while i < len(b):
        op = b[i]; i += 1
        if 1 <= op <= 75: i += op; ops.append(-1)
        elif op == 76: n = b[i] if i < len(b) else 0; i += 1 + n; ops.append(-1)
        elif op == 77: n = int.from_bytes(b[i:i + 2], 'little'); i += 2 + n; ops.append(-1)
        elif op == 78: n = int.from_bytes(b[i:i + 4], 'little'); i += 4 + n; ops.append(-1)
        else: ops.append(op)
    return ops

def script_kind(ops):
    """classify a revealed spending script: multisig m-of-n, hashlock, timelock (aggregate labels only)"""
    if not ops: return 'other'
    tags = []
    if ops[-1] in (0xae, 0xaf) and 0x51 <= ops[0] <= 0x60 and len(ops) >= 3 and 0x51 <= ops[-2] <= 0x60:
        tags.append(f'multisig_{ops[0] - 0x50}of{ops[-2] - 0x50}')
    if 0xa8 in ops or 0xa9 in ops: tags.append('hashlock')
    if 0xb1 in ops or 0xb2 in ops: tags.append('timelock')
    return '+'.join(tags) if tags else 'other'

def spend_kind(vin):
    pv = vin.get('prevout') or {}
    t = (pv.get('scriptPubKey') or {}).get('type', '')
    w = vin.get('txinwitness') or []
    if t == 'witness_v0_scripthash' and len(w) >= 1:
        return 'p2wsh:' + script_kind(parse_script(w[-1]))
    if t == 'witness_v1_taproot':
        ww = w[:-1] if len(w) >= 2 and w[-1].startswith('50') else w      # drop annex
        if len(ww) >= 2 and ww[-1][:2] in ('c0', 'c1'):
            return 'tr_script:' + script_kind(parse_script(ww[-2]))
        return 'tr_key'
    if t == 'scripthash':
        asm = (vin.get('scriptSig') or {}).get('asm', '').split()
        if asm and len(w) == 0:
            return 'p2sh:' + script_kind(parse_script(asm[-1]))
        if len(w) >= 2:
            return 'p2sh_wsh:' + script_kind(parse_script(w[-1]))
    return None

def sample_record(tx, pos, height, btime):
    """the scan-2 discovery-sample record of one transaction (tools/scan2/econ_scan.py, field for field)"""
    vin0 = tx['vin'][0]; lt = tx.get('locktime', 0) or 0
    fee = tx.get('fee'); vsz = int(tx.get('vsize', 0) or 0)
    ins = []
    for i in tx['vin']:
        pv = i.get('prevout') or {}
        ins.append([int(round(pv.get('value', 0) * 1e8)), (height - pv['height']) if 'height' in pv else None,
                    (pv.get('scriptPubKey') or {}).get('type'), i.get('sequence'), len(i.get('txinwitness') or []),
                    spend_kind(i), bool(pv.get('generated'))])
    outs = [[int(round(o['value'] * 1e8)), o['scriptPubKey'].get('type')] for o in tx['vout']]
    return {'h': height, 't': btime, 'pos': pos, 'ver': tx.get('version'), 'lt': lt, 'vs': vsz, 'w': int(tx.get('weight', 0) or 0),
            'fee': int(round(fee * 1e8)) if fee is not None else None, 'in': ins, 'out': outs}

# ---- F96 arrangement: exactly as explore/queries/qf96_03 (applied to the same record fields) ----
def arrangement(typ, kind, nwit):
    kind = kind or ''
    if typ in SINGLE: return 'single_key'
    if typ == 'multisig': return 'multisig_other'
    if typ == 'witness_v1_taproot' and kind == 'tr_key': return 'tr_key'
    tags = kind.split(':', 1)[1] if ':' in kind else ''
    m = MS.search(tags)
    if m:
        mn = (m.group(1), m.group(2))
        return 'multisig_2of2' if mn == ('2', '2') else 'multisig_2of3' if mn == ('2', '3') else 'multisig_other'
    if 'timelock' in tags: return 'timelock'
    if 'hashlock' in tags: return 'hashlock'
    if typ == 'scripthash' and kind.startswith('p2sh_wsh:') and nwit == 2: return 'single_key'
    return 'other'

def btc_band(s):
    btc = s / 1e8
    for lim, lab in ((0.01, '<0.01'), (0.1, '0.01-0.1'), (1, '0.1-1'), (10, '1-10'), (100, '10-100')):
        if btc < lim: return lab
    return '100+'

def usd_band(u):
    for lim, lab in ((100, '<100'), (1e3, '100-1k'), (1e4, '1k-10k'), (1e5, '10k-100k'), (1e6, '100k-1M')):
        if u < lim: return lab
    return '1M+'

def nic_class(n): return '1' if n == 1 else '2-9' if n < 10 else '10+'
def size_group(s): return '<0.1' if s < 0.1 * COIN else '0.1-1' if s < COIN else '1+'
def usd_group(u): return '<1k' if u < 1e3 else '1k-10k' if u < 1e4 else '10k-100k' if u < 1e5 else '100k+'

def anniversary(d):
    try: return d.replace(year=d.year + 1)
    except ValueError: return d.replace(year=d.year + 1, day=28) + dt.timedelta(days=1)

def new_day():
    return {'blocks': 0, 'block_tx': 0, 'nTx_mismatch': 0, 'tx_disc': 0, 'tx_held': 0, 'in_disc': 0, 'in_held': 0,
            'F96': {}, 'F95': {}, 'F95v': {}, 'F95u': {}, 'F95x': {'disc': [0, 0], 'held': [0, 0]}}

def add_day(blocks, times, price, D, disc_out=None):
    """blocks: getblock v3 dicts of ONE UTC day; times: header time per height; price: USD close of the day or 0.
    Fills D. disc_out: list that receives the discovery-sample records (non-coinbase, as scan 2)."""
    F96, F95, F95v, F95u = D['F96'], D['F95'], D['F95v'], D['F95u']
    for blk in blocks:
        h = blk['height']; txs = blk['tx']; st = blk['time']; sd = date_of(st)
        D['blocks'] += 1; D['block_tx'] += len(txs)
        if 'nTx' in blk and blk['nTx'] != len(txs): D['nTx_mismatch'] += 1
        for pos, tx in enumerate(txs):
            if 'coinbase' in tx['vin'][0]: continue          # coinbase: not in F95, F96 or the sample (as scan 2)
            s = 'disc' if in_sample(tx['txid']) else 'held'
            if s == 'disc' and disc_out is not None: disc_out.append(sample_record(tx, pos, h, st))
            D['tx_' + s] += 1; D['in_' + s] += len(tx['vin'])
            nic = nic_class(len(tx['vin']))
            elig = []
            for i in tx['vin']:
                pv = i.get('prevout') or {}
                v = sats(pv.get('value', 0)); typ = (pv.get('scriptPubKey') or {}).get('type')
                a = arrangement(typ, spend_kind(i), len(i.get('txinwitness') or []))
                for basis, band in (('btc', btc_band(v)), ('usd', usd_band(v / 1e8 * price) if price else None)):
                    if band is None: continue
                    k = f'{s}|{nic}|{basis}|{band}|{typ}|{a}'
                    r = F96.get(k)
                    if r is None: F96[k] = [1, v]
                    else: r[0] += 1; r[1] += v
                if 'height' in pv and not pv.get('generated'):
                    cd = date_of(times[pv['height']])
                    elig.append((v, (sd - cd).days, (sd - anniversary(cd)).days))
            if not elig:
                D['F95x'][s][1] += 1; continue
            D['F95x'][s][0] += 1
            tot = sum(v for v, _, _ in elig)
            jmax = max(range(len(elig)), key=lambda j: (elig[j][0], -j))
            vmax, age, d = elig[jmax]
            if AGE_MIN <= age <= AGE_MAX:
                w3 = sum(v for v, _, di in elig if abs(di - d) <= 3)
                clean = int(all(abs(di - d) <= 3 for _, _, di in elig))
                k = f'{s}|{size_group(vmax)}|{age}|{clean}'
                r = F95.get(k)
                if r is None: F95[k] = [1, tot, w3]
                else: r[0] += 1; r[1] += tot; r[2] += w3
                if price:
                    k = f'{s}|{usd_group(vmax / 1e8 * price)}|{age}'; F95u[k] = F95u.get(k, 0) + 1
            if tot > 0:
                sgT = size_group(tot)
                for v, ai, _ in elig:
                    if AGE_MIN <= ai <= AGE_MAX and v > 0:
                        k = f'{s}|{sgT}|{ai}'; F95v[k] = F95v.get(k, 0.0) + v / tot
    return D

def finish_day(D):
    for k in D['F95v']: D['F95v'][k] = round(D['F95v'][k], 9)
    return D

class RPC:
    def __init__(self, url, login):
        try: user, password = open(os.path.expanduser(login)).read().strip().split(':', 1)
        except (PermissionError, FileNotFoundError) as e: sys.exit(f'Cannot read the RPC login file: {e.strerror}.')
        self.url = url; self.auth = 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()
    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'f95', 'method': method, 'params': list(params)}).encode(),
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

def load_price(path):
    px = json.load(open(path))['data']
    return lambda day: (px[j] if 0 <= (j := (dt.date.fromisoformat(day) - DAY0).days) < len(px) else 0) or 0

def worker(args):
    day, heights, opt, times = args
    part = os.path.join(opt['out'], 'parts', f'day_{day}.json.gz')
    if os.path.exists(part): return day
    rpc = RPC(opt['rpc'], opt['login'])
    disc = []; D = new_day(); px = load_price(opt['price'])(day)
    for h in heights:                                   # one block in memory at a time
        add_day([rpc.call('getblock', rpc.call('getblockhash', h), 3)], times, px, D, disc)
    finish_day(D)
    D['day'] = day; D['heights'] = [min(heights), max(heights), len(heights)]
    dp = os.path.join(opt['out'], 'disc', f'sample_{day}.jsonl.gz')
    with gzip.open(dp + '.tmp', 'wt') as f:
        for r in disc: f.write(json.dumps(r, separators=(',', ':')) + '\n')
    os.replace(dp + '.tmp', dp)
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
    ap.add_argument('--price', required=True)
    ap.add_argument('--from', dest='d0', required=True); ap.add_argument('--to', dest='d1', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--workers', type=int, default=3)
    o = ap.parse_args()
    for sub in ('parts', 'disc'): os.makedirs(os.path.join(o.out, sub), exist_ok=True)
    stop = int(dt.datetime.fromisoformat(o.d1 + 'T23:59:59+00:00').timestamp())
    rpc = RPC(o.rpc, o.login)
    H = headers(rpc, stop, os.path.join(o.out, f'headers_{o.d1}.json.gz'))
    times = [t for t, _ in H]
    days = collections.defaultdict(list)
    for h, t in enumerate(times):
        d = day_of(t)
        if o.d0 <= d <= o.d1: days[d].append(h)
    opt = {'rpc': o.rpc, 'login': o.login, 'out': o.out, 'price': o.price}
    todo = [(d, hs, opt) for d, hs in sorted(days.items()) if not os.path.exists(os.path.join(o.out, 'parts', f'day_{d}.json.gz'))]
    print(f'{len(days)} days, {len(todo)} to do', flush=True)
    with mp.Pool(o.workers, initializer=_init, initargs=(times,)) as pool:
        for i, _ in enumerate(pool.imap_unordered(_work, todo, chunksize=4), 1):
            if i % 100 == 0 or i == len(todo): print(f'  {i}/{len(todo)} days done', flush=True)
    json.dump({'from': o.d0, 'to': o.d1, 'days': len(days), 'headers': len(H), 'sample_rule': 'txid[-8:] % 100 == 0 -> disc',
               'finished_utc': dt.datetime.now(UTC).isoformat()}, open(os.path.join(o.out, f'run_info_{o.d0}_{o.d1}.json'), 'w'), indent=1)
    print('done ->', o.out, flush=True)

if __name__ == '__main__':
    main()

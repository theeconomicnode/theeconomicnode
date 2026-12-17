#!/usr/bin/env python3
"""scan_p048.py: #48 confirmation scan (protocol P048-protocol.md). Reads every non-coinbase transaction OUTSIDE the
1-in-100 discovery sample (int(txid[-8:], 16) % 100 == 0 is skipped and only counted), builds the same per-transaction
record as the discovery-sample scan (tools/scan2/econ_scan.py: 'in' items [sats, age_blocks, prevout type, sequence,
n_witness, spend_kind, generated], 'out' items [sats, type]) and classifies it with the FROZEN tier rules (tier()
copied unchanged from explore/queries/q048_03_cost_of_privacy.py; spend_kind, parse_script, script_kind copied
unchanged from tools/scan2/econ_scan.py). Aggregates only leave the PC: no txids, addresses, scripts or single
transactions.

Per 2,000-block part (json.gz):
  M  "month|cls|r100|mt|tap|insc" -> [n, eq_outs, ins, outs, vb, fee_sats, eq_sats]
       cls: T1w T1a T1b T2, T1j_0 / T1j_1 / T1j_5 / T1j_10 (T1j by equal value: <= 1,000 / 1,001-5,000 /
       5,001-10,000 / > 10,000 sats), base_simple, base_wide (q048_03 definitions)
       r100: 1 if the equal value is a multiple of 100,000 sats (tiers only, else 0)
       mt:   1 if the inputs carry at least two different prevout script types
       tap:  three digits for T1j (else '-'): plurality-by-count Taproot (q048_07 rule), strict count majority Taproot,
             value majority Taproot
       insc: 1 if the transaction fails the q048_03 non-inscription rule (tiers only; base rows always 0)
  K  "year|cls|in_band|out_band|itype" -> [n, ins, outs, eq_outs, vb]  (cells for allocation C; cls adds 'ordinary' =
       not a tier, not an exclusion, passing the non-inscription rule; itype = most common input type by count)
  H  "month" -> [n_all, n_D, n_D33, n_N, n_N33]  (H3 denominators. N = non-coinbase transactions passing the
       non-inscription rule (PRIMARY, founder Dec 15 21:53Z: the same population as the primary numerator); N33 = N with
       >= 3 inputs and >= 3 non-OP_RETURN outputs. D, D33 = the q048_08 definitions (N plus every T1j above 10,000 sats
       that fails the rule; sensitivity B). n_all = every non-coinbase transaction (sensitivity C).)
  seen tx, sample_tx, blocks, block_tx
Usage: python3 -I scan_p048.py --cookie LOGIN_FILE --ranges 336000-END --out DIR
"""
import argparse, base64, collections, datetime as dt, gzip, json, multiprocessing as mp, os, sys, time, urllib.error, urllib.request

SAMPLE_N = 100
def in_sample(txid): return int(txid[-8:], 16) % SAMPLE_N == 0

# ---- frozen classification: copied unchanged from q048_03 (sha ccb4402b...) ----
POOLS = {100_000, 1_000_000, 5_000_000, 50_000_000}
DEN = set()
for e in range(0, 40):
    for m in (1, 3):
        if m * 2 ** e >= 5000: DEN.add(m * 2 ** e)
for e in range(3, 11):
    for m in (1, 2, 5):
        if m * 10 ** e >= 5000: DEN.add(m * 10 ** e)

def band(n): return '1' if n == 1 else '2' if n == 2 else '3_4' if n < 5 else '5_9' if n < 10 else '10_49' if n < 50 else '50p'

def tier(r):
    ins, outs = r['in'], [(s, t) for s, t in r['out'] if t != 'nulldata' and s is not None]
    ni, no = len(ins), len(outs)
    if not outs: return None
    val, k = collections.Counter(s for s, t in outs).most_common(1)[0]
    if ni == 5 and no == 5 and k == 5 and val in POOLS: return 'T1w'
    if k >= 10 and 8_000_000 <= val <= 12_000_000 and ni >= k: return 'T1a'
    if ni >= 50 and no >= 50 and sum(s in DEN for s, t in outs) >= 0.5 * no: return 'T1b'
    if 3 <= k <= 20 and val % 10_000 and k <= no <= 2 * k + 1 and ni >= k and len({i[1] for i in ins}) >= 2: return 'T1j'
    if k >= 5 and ni >= k:
        if val <= 1000 or any(s == val and t == 'witness_v1_taproot' and val in (330, 546) for s, t in outs): return 'x_postage'
        if val % 10_000 == 0 and len({(i[1], i[2]) for i in ins}) == 1: return 'x_onecoin'
        return 'T2'
    return None
# ---- end of copied classification ----

def inscish(ins, outs):
    """q048_03 non-inscription rule (fails it): Taproot script-path input, or a 330/546-sat Taproot output."""
    return any((i[5] or '').startswith('tr_script') for i in ins) or any(s in (330, 546) and t == 'witness_v1_taproot' for s, t in outs)

def t1j_cls(val): return 'T1j_0' if val <= 1000 else 'T1j_1' if val <= 5000 else 'T1j_5' if val <= 10_000 else 'T1j_10'

def tap_flags(ins):
    """plurality by count (q048_07: Counter(i[2]).most_common(1), ties = first input's type in input order), strict count
    majority, value majority."""
    tr = 'witness_v1_taproot'
    plur = collections.Counter(i[2] for i in ins).most_common(1)[0][0] == tr
    maj = sum(i[2] == tr for i in ins) * 2 > len(ins)
    tot = sum(i[0] for i in ins); vmaj = tot > 0 and sum(i[0] for i in ins if i[2] == tr) * 2 > tot
    return f'{int(plur)}{int(maj)}{int(vmaj)}'

# ---- copied unchanged from tools/scan2/econ_scan.py ----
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
# ---- end of copied code ----

def record(tx, height, btime):
    """the discovery-sample record of econ_scan.py (same fields, same construction)."""
    ins = []
    for i in tx['vin']:
        pv = i.get('prevout') or {}
        ins.append([int(round(pv.get('value', 0) * 1e8)), (height - pv['height']) if 'height' in pv else None,
                    (pv.get('scriptPubKey') or {}).get('type'), i.get('sequence'), len(i.get('txinwitness') or []),
                    spend_kind(i), bool(pv.get('generated'))])
    outs = [[int(round(o['value'] * 1e8)), o['scriptPubKey'].get('type')] for o in tx['vout']]
    fee = tx.get('fee')
    return {'h': height, 't': btime, 'vs': int(tx.get('vsize', 0) or 0), 'fee': int(round(fee * 1e8)) if fee is not None else None,
            'in': ins, 'out': outs}

def new_agg(): return {'M': collections.defaultdict(lambda: [0] * 7), 'K': collections.defaultdict(lambda: [0] * 5),
                       'H': collections.defaultdict(lambda: [0] * 5), 'seen': collections.Counter()}

def add_record(r, A):
    """classify one non-coinbase, non-sample record and add it to the aggregates (also used by the tests)."""
    d = dt.datetime.fromtimestamp(r['t'], dt.timezone.utc); month, year = d.strftime('%Y-%m'), str(d.year)
    ins = r['in']; outs = [(s, t) for s, t in r['out'] if t != 'nulldata' and s is not None]
    vs = r.get('vs') or 0; fee = r.get('fee') or 0
    k = tier(r); insc = inscish(ins, outs)
    val = kk = None
    if outs: val, kk = collections.Counter(s for s, t in outs).most_common(1)[0]
    # H3 denominators (q048_08): D = passes the non-inscription rule, plus every T1j above 10,000 sats
    H = A['H'][month]; H[0] += 1
    t1j10 = k == 'T1j' and val > 10_000
    big = len(ins) >= 3 and len(outs) >= 3
    if t1j10 or not insc:
        H[1] += 1
        if big: H[2] += 1
    if not insc:
        H[3] += 1
        if big: H[4] += 1
    if k is None:
        if insc: return
        cls = 'base_simple' if (1 <= len(ins) <= 2 and 1 <= len(outs) <= 2) else 'base_wide' if (len(ins) >= 5 and len(outs) >= 5) else None
        if ins and outs:
            it = collections.Counter(i[2] for i in ins).most_common(1)[0][0]
            c = A['K'][f'{year}|ordinary|{band(len(ins))}|{band(len(outs))}|{it}']
            c[0] += 1; c[1] += len(ins); c[2] += len(outs); c[4] += vs
        if cls is None: return
        m = A['M'][f'{month}|{cls}|0|{int(len({i[2] for i in ins}) >= 2)}|-|0']
        m[0] += 1; m[2] += len(ins); m[3] += len(outs); m[4] += vs; m[5] += fee
        return
    if k.startswith('x_'): return
    cls = t1j_cls(val) if k == 'T1j' else k
    tap = tap_flags(ins) if k == 'T1j' else '-'
    m = A['M'][f'{month}|{cls}|{int(val % 100_000 == 0)}|{int(len({i[2] for i in ins}) >= 2)}|{tap}|{int(insc)}']
    m[0] += 1; m[1] += kk; m[2] += len(ins); m[3] += len(outs); m[4] += vs; m[5] += fee; m[6] += val * kk
    it = collections.Counter(i[2] for i in ins).most_common(1)[0][0]
    c = A['K'][f'{year}|{cls}|{band(len(ins))}|{band(len(outs))}|{it}']
    c[0] += 1; c[1] += len(ins); c[2] += len(outs); c[3] += kk; c[4] += vs

def add_block(blk, A):
    A['seen']['blocks'] += 1; A['seen']['block_tx'] += len(blk['tx'])
    for pos, tx in enumerate(blk['tx']):
        if pos == 0: continue
        if in_sample(tx['txid']): A['seen']['sample_tx'] += 1; continue
        A['seen']['tx'] += 1
        add_record(record(tx, blk['height'], blk['time']), A)

class RPC:
    def __init__(self, url, login):
        try: user, password = open(os.path.expanduser(login)).read().strip().split(':', 1)
        except (PermissionError, FileNotFoundError) as e: sys.exit(f'Cannot read the RPC login file: {e.strerror}.')
        self.url = url; self.auth = 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()
    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'p048', 'method': method, 'params': list(params)}).encode(),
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

def dump(A):
    return {'M': {k: v for k, v in A['M'].items()}, 'K': {k: v for k, v in A['K'].items()},
            'H': {k: v for k, v in A['H'].items()}, 'seen': dict(A['seen'])}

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
    ap.add_argument('--ranges', required=True); ap.add_argument('--out', required=True)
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

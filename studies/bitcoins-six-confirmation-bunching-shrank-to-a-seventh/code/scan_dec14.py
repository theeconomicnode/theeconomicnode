#!/usr/bin/env python3
"""
scan_dec14.py: ONE confirmation-data pass for three protocols (P154, P022, PF17; protocols/p154, p022, pf17).
The Economic Node. AGGREGATES ONLY: no txids, addresses or single transactions are written.
Reads every non-coinbase transaction NOT in the 1-in-100 discovery sample (txid[-8:] as an integer divisible by 100,
the econ_scan.py rule), so the confirmation data share nothing with the explorations (q154_*, q022_*, qf17_*).
Definitions are copied from the exploration queries named in each protocol and are not changed here.

Per 2,000-block batch, one part file with three sections:
  p154  per UTC day: totals (n_tx all, vbytes, fee sats, inscriptions, blocks, block weight), non-inscription fee-rate histogram
        (log10 bins 0.005 wide; 'z' = zero fee); per merge class (strict/probable/ambiguous/multi): n, inputs, vbytes,
        fee sats, input value sats; strict merges by input-count bin: n, inputs; strict-merge inputs by input-count bin x
        input value band x input type; strict-merge inputs by input type x break-even band (R = input vB x the merge's
        own fee rate / input value).
  p022  per UTC day x shape (1x1, 1x2, 2x1, 2x2) x flags (OP_RETURN present, smallest output <= 1,000 sats, all inputs
        Taproot key-path): counts by the smallest output's value in log10 bins 0.01 wide.
  pf17  per calendar month x spent-coin value band x spend age in blocks (0-24): count of inputs spent.
Usage (read-only RPC login): python3 -I scan_dec14.py --cookie LOGIN_FILE --start H0 --end H1 --workers 3 --out ~/pdec14
Restartable: finished batches are skipped. Output: <out>/parts/part_<height>.json.gz, <out>/run_info.json
"""
import argparse, base64, collections, datetime as dt, gzip, json, math, multiprocessing as mp, os, re, sys, time, urllib.error, urllib.request

SAMPLE_N = 100
CLS = ('strict', 'probable', 'ambiguous', 'multi')

def in_sample(txid): return int(txid[-8:], 16) % SAMPLE_N == 0

# ---- script helpers (copied from tools/scan2/econ_scan.py, unchanged) ----
def parse_script(hexs):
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
    if t == 'witness_v0_scripthash' and len(w) >= 1: return 'p2wsh:' + script_kind(parse_script(w[-1]))
    if t == 'witness_v1_taproot':
        ww = w[:-1] if len(w) >= 2 and w[-1].startswith('50') else w
        if len(ww) >= 2 and ww[-1][:2] in ('c0', 'c1'): return 'tr_script:' + script_kind(parse_script(ww[-2]))
        return 'tr_key'
    if t == 'scripthash':
        asm = (vin.get('scriptSig') or {}).get('asm', '').split()
        if asm and len(w) == 0: return 'p2sh:' + script_kind(parse_script(asm[-1]))
        if len(w) >= 2: return 'p2sh_wsh:' + script_kind(parse_script(w[-1]))
    return None

# ---- shared record, same fields as the discovery sample: [value, age, type, sequence, n_witness, spend_kind] ----
def inputs_of(tx, height):
    out = []
    for i in tx['vin']:
        pv = i.get('prevout') or {}
        out.append([int(round(pv.get('value', 0) * 1e8)), (height - pv['height']) if 'height' in pv else None,
                    (pv.get('scriptPubKey') or {}).get('type'), i.get('sequence'), len(i.get('txinwitness') or []), spend_kind(i)])
    return out

def insc(ins, outs):   # q154_03 / q022_04 / P068 rule
    return any((i[5] or '').startswith('tr_script') for i in ins) or any(s in (330, 546) and t == 'witness_v1_taproot' for s, t in outs)

# ---- P154 definitions (q154_03, q154_04, q154_05) ----
def klass(ins, outs):
    if len(outs) == 1: return 'strict'
    if len(outs) >= 3: return 'multi'
    (s1, t1), (s2, t2) = outs
    r1, r2 = s1 % 100_000 == 0 and s1 > 0, s2 % 100_000 == 0 and s2 > 0
    if r1 != r2: return 'ambiguous'
    dom = collections.Counter(i[2] for i in ins).most_common(1)[0][0]
    if t1 != t2 and (t1 == dom) != (t2 == dom): return 'ambiguous'
    return 'probable'

def ibin(n): return '3_9' if n < 10 else '10_49' if n < 50 else '50_99' if n < 100 else '100_499' if n < 500 else '500p'
def vband(v): return 'lt1k' if v < 1_000 else '1k_10k' if v < 10_000 else '10k_100k' if v < 100_000 else '100k_1m' if v < 1_000_000 else '1m_10m' if v < 10_000_000 else '10m_plus'

def ms(kind):
    m = re.search(r'multisig_(\d+)of(\d+)', kind or '')
    return (int(m.group(1)), int(m.group(2))) if m else None

def vbytes(i):   # q154_05, unchanged
    t, nw, kind = i[2], i[4] or 0, i[5] or ''
    if t == 'pubkeyhash': return 148.0, 'legacy'
    if t == 'pubkey': return 114.0, 'legacy'
    if t == 'witness_v0_keyhash': return 68.0, 'wpkh'
    if t == 'witness_v1_taproot': return (57.5, 'taproot') if kind == 'tr_key' else (100.0, 'other_type')
    mm = ms(kind)
    if t == 'scripthash':
        if kind.startswith('p2sh:') and mm: return 44.0 + 73 * mm[0] + 34 * mm[1], 'multisig'
        if kind.startswith('p2sh_wsh') and mm: return 76.0 + (5 + 73 * mm[0] + 34 * mm[1]) / 4, 'multisig'
        if not kind and nw == 2: return 91.0, 'p2sh_wpkh'
    if t == 'witness_v0_scripthash' and mm: return 41.0 + (5 + 73 * mm[0] + 34 * mm[1]) / 4, 'multisig'
    return 100.0, 'other_type'

def rband(r): return 'lt0.5' if r < 0.005 else '0.5_1' if r < 0.01 else '1_5' if r < 0.05 else '5_20' if r < 0.20 else '20_50' if r < 0.50 else '50p'

def rate_bin(fee, vs):
    if fee <= 0: return 'z'
    return str(math.floor(math.log10(fee / vs) * 200))

OTYPE = {'pubkeyhash': 'legacy', 'pubkey': 'legacy', 'scripthash': 'p2sh', 'witness_v0_keyhash': 'wpkh',   # as q022_05
         'witness_v0_scripthash': 'wsh', 'witness_v1_taproot': 'taproot'}

# ---- PF17 (qf17_04) ----
def f17band(v): return 'lt100k' if v < 100_000 else '100k_1m' if v < 1_000_000 else '1m_10m' if v < 10_000_000 else '10m_100m' if v < 100_000_000 else '100m_plus'

def new_agg():
    C = lambda: collections.defaultdict(collections.Counter)
    return {'tot': C(), 'fee': C(), 'cls': C(), 'sbin': C(), 'sval': C(), 'srb': C(), 'p022': C(), 'p022t': C(), 'f17': collections.Counter(), 'seen': collections.Counter()}

def add_block(blk, A):
    height = blk['height']
    d = dt.datetime.fromtimestamp(blk['time'], dt.timezone.utc)
    day, month = d.strftime('%Y-%m-%d'), d.strftime('%Y-%m')
    A['tot'][day]['n_blk'] += 1; A['tot'][day]['blk_w'] += int(blk.get('weight', 0) or 0)   # block fullness (P154 control)
    for pos, tx in enumerate(blk['tx']):
        if pos == 0: continue
        if in_sample(tx['txid']): A['seen']['sample_tx'] += 1; continue
        A['seen']['tx'] += 1
        ins = inputs_of(tx, height)
        allout = [(int(round(o['value'] * 1e8)), o['scriptPubKey'].get('type')) for o in tx['vout']]
        outs = [(s, t) for s, t in allout if t != 'nulldata']
        vs = int(tx.get('vsize', 0) or 0); fee = tx.get('fee'); fsat = int(round(fee * 1e8)) if fee is not None else 0
        # PF17: every input, no inscription filter (as qf17_04)
        for i in ins:
            if i[1] is not None and 0 <= i[1] <= 24: A['f17'][f'{month}|{f17band(i[0])}|{i[1]}'] += 1
        # P154 day totals
        T = A['tot'][day]; T['n_tx'] += 1; T['vb'] += vs; T['sat'] += fsat
        if insc(ins, outs): T['n_insc'] += 1; continue
        if fee is not None and vs > 0: A['fee'][day][rate_bin(fsat, vs)] += 1
        # P154 merges
        if len(ins) >= 3 and outs:
            k = klass(ins, outs); val = sum(i[0] or 0 for i in ins)
            c = A['cls'][f'{day}|{k}']; c['n'] += 1; c['inputs'] += len(ins); c['vb'] += vs; c['sat'] += fsat; c['val'] += val
            if k == 'strict':
                b = ibin(len(ins)); sb = A['sbin'][f'{day}|{b}']; sb['n'] += 1; sb['inputs'] += len(ins)
                fr = fsat / vs if vs > 0 else 0.0
                for i in ins:
                    ivb, it = vbytes(i)
                    A['sval'][f'{day}|{b}|{it}'][vband(i[0])] += 1
                    if i[0] > 0: A['srb'][f'{day}|{it}'][rband(ivb * fr / i[0])] += 1
        # P022 payment shapes
        if 1 <= len(ins) <= 2 and 1 <= len(outs) <= 2:
            s = min(x for x, t in outs)
            op = int(any(t == 'nulldata' for _, t in allout)); du = int(s <= 1000)
            tap = int(all(i[2] == 'witness_v1_taproot' and i[5] == 'tr_key' for i in ins))
            vb = 'z' if s <= 0 else str(math.floor(math.log10(s) * 100))
            A['p022'][f'{day}|{len(ins)}x{len(outs)}|{op}{du}{tap}'][vb] += 1
            if not op:   # P022 descriptive: script type of the smallest output, OP_RETURN-excluded specification
                st = min(outs)[1]; A['p022t'][f'{day}|{OTYPE.get(st, "other")}'][vb] += 1


class RPC:
    def __init__(self, url, cookie):
        user, password = open(os.path.expanduser(cookie)).read().strip().split(':', 1)
        self.url, self.auth = url, 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()

    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'dec14', 'method': method, 'params': list(params)}).encode(),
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


def dump(A):
    plain = lambda D: {k: dict(v) for k, v in D.items()}
    return {'p154': {'tot': plain(A['tot']), 'fee': plain(A['fee']), 'cls': plain(A['cls']), 'sbin': plain(A['sbin']),
                     'sval': plain(A['sval']), 'srb': plain(A['srb'])},
            'p022': plain(A['p022']), 'p022t': plain(A['p022t']), 'pf17': dict(A['f17']), 'seen': dict(A['seen'])}


def worker(args):
    b0, heights, opt = args
    part = os.path.join(opt['out'], 'parts', f'part_{b0:07d}.json.gz')
    if os.path.exists(part): return b0
    rpc = RPC(opt['rpc'], opt['cookie']); A = new_agg()
    for h in heights: add_block(rpc.call('getblock', rpc.call('getblockhash', h), 3), A)
    out = dump(A); out['b0'] = b0; out['h1'] = heights[-1]
    with gzip.open(part + '.tmp', 'wt') as f: json.dump(out, f, separators=(',', ':'))
    os.replace(part + '.tmp', part)
    return b0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://localhost:8332'); ap.add_argument('--cookie', dest='login', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--start', type=int, required=True); ap.add_argument('--end', type=int, required=True)
    ap.add_argument('--workers', type=int, default=3)
    o = ap.parse_args()
    os.makedirs(os.path.join(o.out, 'parts'), exist_ok=True)
    opt = {'rpc': o.rpc, 'cookie': o.login, 'out': o.out}
    hs = list(range(o.start, o.end + 1))
    jobs = [(hs[i], hs[i:i + 2000], opt) for i in range(0, len(hs), 2000)]
    todo = [j for j in jobs if not os.path.exists(os.path.join(o.out, 'parts', f'part_{j[0]:07d}.json.gz'))]
    print(f'{len(jobs)} batches, {len(todo)} to do', flush=True)
    with mp.Pool(o.workers) as pool:
        for i, _ in enumerate(pool.imap_unordered(worker, todo), 1):
            if i % 5 == 0 or i == len(todo): print(f'  {i}/{len(todo)} batches done', flush=True)
    json.dump({'start': o.start, 'end': o.end, 'sample_rule': 'excluded txid[-8:] % 100 == 0', 'batches': len(jobs),
               'finished_utc': dt.datetime.now(dt.timezone.utc).isoformat()}, open(os.path.join(o.out, 'run_info.json'), 'w'), indent=1)
    print('done ->', o.out, flush=True)


if __name__ == '__main__':
    main()

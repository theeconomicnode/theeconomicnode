#!/usr/bin/env python3
"""
econ_scan.py: second full-chain scan for The Economic Node. Writes AGGREGATES ONLY: no addresses, txids or keys.

One pass over every block collects the data for several Tier 1 articles:
  hourly   payments by UTC hour and size class, with round-dollar counts   -> Bitcoin's clock (#5), regulation (#45)
  fees     fee as a share of the payment, by payment size                   -> fees as a regressive tax (#8)
  coins    coins created and spent by size band, with the age of spent coins -> Bitcoin's banknotes (#9)
  fx       payments that are round in other currencies (optional --fx file) -> which currency payers think in (#6), crises (#44)
  shape    round in dollars vs round in bitcoin by transaction shape         -> #1: buying (batched exchange payouts) vs spending (simple)
           shapes: batch = 10+ outputs, consolidation = 1 output from 3+ inputs, simple = 1-2 outputs, other
  lead3    first three digits of every output amount in sats, by month       -> lucky numbers (#66), Benford's law (#18)
  feehour  fees and size of all transactions by UTC hour                     -> time-zone fee inequality (#69)
  script   spending conditions revealed when coins move, by month: multisig m-of-n, hashlocks,
           timelocks, Taproot key vs script path                             -> who controls the money (P13), swaps (#74)
  block    blocks, weight and empty blocks per day                           -> miner behaviour
  vintage  coins spent each month by the 10,000-block period they were created in -> which vintages move (P9, #53, tax lots)
  ln       Lightning commitment transactions (BOLT 3 fingerprint) by month   -> force-closes, the Lightning economy
  dust     outputs of 294/330/546 sats and under 1,000 sats per day          -> the UTXO commons, inscription postage
  large    outputs of 100+ and 1,000+ BTC per day                            -> wholesale settlement, reporting-date clustering
  feeint   fee rates that are exact whole numbers (sat/vB) by month          -> how people and wallets bid for block space
  policy   transactions below 1 and 0.1 sat/vB or over 400k weight by month  -> blocks mined outside normal relay rules
  sample   DISCOVERY SAMPLE: a fixed 1-in-N sample of all transactions (default N=100, chosen by txid so it is
           reproducible), one JSON line each with the fields discovery mode needs: height, time, position in block,
           version, locktime, size, weight, fee; per input value, age, script type, sequence, witness item count,
           revealed spending condition, mined-coin flag; per output value and script type. No txids or addresses,
           but exact amounts and heights are public chain data that point to the transaction: use the sample for
           research and publish only aggregates. --sample 0 turns it off.

Size classes: small < $100, mid $100-$10k, large > $10k (same as uoa_scan.py).
Round amounts: within +-1% of 1, 2, 2.5, 5 x 10^k; background = 3-5% away (twice as wide, so halve it in analysis).

Usage (read-only RPC login recommended; any user:password file works with --cookie):
  python3 -I econ_scan.py --price ~/btc/prices/price_close.json --cookie ~/btc/.scanner_rpc --workers 4 --out ~/btc/econ
  Optional: --fx fx_daily.json  {"EUR": {"2015-01-02": 0.83, ...}, ...} (units of currency per US dollar)
            --block-price price_height.json  Bitview-style per-block price {"start": h0, "data": [...]} for sharper conversion
            --start 0 --end -1 --every 1
Restartable: finished 2,000-block batches are skipped on rerun. Needs Bitcoin Core with full blocks (getblock verbosity 3).

Outputs in <out>: sample/*.jsonl.gz (discovery sample), econ_hourly.csv, econ_shape.csv, econ_lead3.csv, econ_feehour.csv, econ_script.csv, econ_fees.csv, econ_coins.csv, econ_fx.csv (if --fx), run_info.json
"""
import argparse, base64, bisect, collections, datetime as dt, glob, gzip, json, math, multiprocessing as mp, os, sys, time, urllib.error, urllib.request

try:
    import orjson; jloads = orjson.loads
except Exception:
    jloads = json.loads

class RPC:
    def __init__(self, url, user=None, password=None, cookie=None):
        self.url = url
        if cookie:
            try:
                user, password = open(os.path.expanduser(cookie)).read().strip().split(':', 1)
            except (PermissionError, FileNotFoundError) as e:
                sys.exit(f'Cannot read the RPC login file {cookie}: {e.strerror}.')
        self.auth = 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode() if user else None
    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'e', 'method': method, 'params': list(params)}).encode(),
                                     headers={'Content-Type': 'application/json', **({'Authorization': self.auth} if self.auth else {})})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    j = jloads(r.read())
                if j.get('error'): raise RuntimeError(j['error'])
                return j['result']
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): sys.exit(f'RPC refused {method} (HTTP {e.code}): check the login and its whitelist.')
                if attempt == 4: raise
                time.sleep(2 ** attempt)
            except Exception:
                if attempt == 4: raise
                time.sleep(2 ** attempt)

def load_daily(path):
    j = json.load(open(os.path.expanduser(path)))
    st = j.get('start', 0) or 0
    d0 = dt.date(2009, 1, 1)
    return {(d0 + dt.timedelta(days=st + i)).isoformat(): v for i, v in enumerate(j['data']) if v}

def load_block_price(path):
    if not path: return None
    j = json.load(open(os.path.expanduser(path)))
    st = j.get('start', 0) or 0
    return {st + i: v for i, v in enumerate(j['data']) if v}

ROUND = sorted(m * 10 ** k for k in range(0, 10) for m in (1, 2, 2.5, 5))
LOG_R = [math.log(x) for x in ROUND]
BTC_LEVELS = (100_000_000, 10_000_000, 1_000_000, 100_000, 10_000, 1_000)   # round in bitcoin: 1, 0.1, 0.01 BTC, 100k, 10k, 1k sats (1k: subtract the 0.1% chance level in analysis)
SIZE_BANDS = [10 ** k for k in range(3, 11)]          # 1k sats .. 100 BTC band edges (sats)

def round_dist(amount):
    """relative distance to the nearest round value (1, 2, 2.5, 5 x 10^k)"""
    if amount < 0.5: return None
    lu = math.log(amount)
    i = bisect.bisect_left(LOG_R, lu)
    best = min(abs(lu - LOG_R[j]) for j in (i - 1, i) if 0 <= j < len(LOG_R))
    return math.exp(best) - 1

def round_tag(amount):
    d = round_dist(amount)
    if d is None: return None
    if d <= 0.01: return 'near'
    if 0.03 <= d <= 0.05: return 'bg'
    return None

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

def size_class(usd):
    return 'small' if usd < 100 else ('mid' if usd < 10_000 else 'large')

def size_band(sats):
    i = bisect.bisect_right(SIZE_BANDS, sats)
    return f'b{i}'          # b0 <1k sats, b1 1k-10k, ... b8 >=100 BTC

FEE_BINS = (0.0001, 0.001, 0.01, 0.1)     # fee share edges: 0.01%, 0.1%, 1%, 10%

def fee_bin(share):
    return f'f{bisect.bisect_right(FEE_BINS, share)}'

def process_block(blk, height, agg, daily_price, block_price, fx, sample_n=0, sample=None):
    t = dt.datetime.fromtimestamp(blk['time'], dt.timezone.utc)
    day, hour = t.strftime('%Y-%m-%d'), t.hour
    px = (block_price or {}).get(height) or daily_price.get(day)
    agg[('block', day, 'blocks')] += 1
    agg[('block', day, 'weight')] += int(blk.get('weight', 0))
    if len(blk['tx']) == 1: agg[('block', day, 'empty')] += 1
    month = day[:7]
    for pos, tx in enumerate(blk['tx']):
        vin0 = tx['vin'][0]
        if 'coinbase' in vin0:
            for o in tx['vout']:
                sats = int(round(o['value'] * 1e8))
                if sats > 0: agg[('coins', day, size_band(sats), 'created_n')] += 1; agg[('coins', day, size_band(sats), 'created_sats')] += sats
            continue
        # coins spent (prevouts, verbosity 3)
        for i in tx['vin']:
            pv = i.get('prevout')
            if not pv: continue
            sats = int(round(pv['value'] * 1e8)); b = size_band(sats)
            agg[('coins', day, b, 'spent_n')] += 1; agg[('coins', day, b, 'spent_sats')] += sats
            sk = spend_kind(i)
            if sk: agg[('script', day[:7], sk, 'n')] += 1; agg[('script', day[:7], sk, 'sats')] += sats
            if 'height' in pv:
                agg[('coins', day, b, 'spent_age_blocks')] += max(0, height - pv['height'])
                vb = pv['height'] // 10000 * 10000
                agg[('vintage', month, vb, 'n')] += 1; agg[('vintage', month, vb, 'sats')] += sats
        lt, sq = tx.get('locktime', 0) or 0, vin0.get('sequence', 0) or 0
        if (lt >> 24) == 0x20 and (sq >> 24) == 0x80: agg[('ln', month, 'commitment_tx', 'n')] += 1
        pay_sats = 0
        n_in, n_out_tx = len(tx['vin']), len(tx['vout'])
        shape = 'batch' if n_out_tx >= 10 else ('consolidation' if n_out_tx == 1 and n_in >= 3 else ('simple' if n_out_tx <= 2 else 'other'))
        for o in tx['vout']:
            spk = o['scriptPubKey']
            if spk.get('type') == 'nulldata': continue
            sats = int(round(o['value'] * 1e8))
            if sats <= 0: continue
            b = size_band(sats)
            agg[('coins', day, b, 'created_n')] += 1; agg[('coins', day, b, 'created_sats')] += sats
            if sats in (294, 330, 546): agg[('dust', day, f'out_{sats}')] += 1
            if sats < 1000: agg[('dust', day, 'out_lt1000')] += 1
            if sats >= 10_000_000_000: agg[('large', day, 'out_ge100btc')] += 1
            if sats >= 100_000_000_000: agg[('large', day, 'out_ge1000btc')] += 1
            if sats < 1000: continue
            pay_sats += sats
            agg[('lead3', day[:7], str(sats)[:3], 'n')] += 1
            if not px: continue
            usd = sats / 1e8 * px
            sc = size_class(usd)
            agg[('hourly', day, hour, sc, 'n')] += 1
            tag = round_tag(usd)
            if tag: agg[('hourly', day, hour, sc, tag)] += 1
            agg[('shape', day, shape, sc, 'n')] += 1
            if tag: agg[('shape', day, shape, sc, 'usd_' + tag)] += 1
            lvl = next((L for L in BTC_LEVELS if sats % L == 0), None)
            if lvl: agg[('shape', day, shape, sc, f'btc_round_{lvl}')] += 1
            for cur, rates in fx.items():
                r = rates.get(day)
                if not r: continue
                tag = round_tag(usd * r)
                if tag: agg[('fx', day, cur, sc, tag)] += 1
                agg[('fx', day, cur, sc, 'n')] += 1
        fee = tx.get('fee')
        vsz = int(tx.get('vsize', 0) or 0)
        if fee is not None and vsz > 0:
            fsat = int(round(fee * 1e8)); fr = fsat / vsz; r = round(fr)
            agg[('feeint', month, str(r) if (1 <= r <= 500 and abs(fsat - r * vsz) <= 2) else 'non_integer', 'n')] += 1
            if fr < 0.1: agg[('policy', month, 'feerate_below_0.1', 'n')] += 1
            elif fr < 1: agg[('policy', month, 'feerate_0.1_to_1', 'n')] += 1
            if int(tx.get('weight', 0) or 0) > 400_000: agg[('policy', month, 'weight_over_400k', 'n')] += 1
        if fee is not None:
            agg[('feehour', day, hour, 'n_tx')] += 1
            agg[('feehour', day, hour, 'fee_sats')] += int(round(fee * 1e8))
            agg[('feehour', day, hour, 'vsize')] += int(tx.get('vsize', 0))
        if sample_n and sample is not None:
            tid = tx.get('txid') or f'{height:08x}{pos:08x}'
            if int(tid[-8:], 16) % sample_n == 0:
                ins = []
                for i in tx['vin']:
                    pv = i.get('prevout') or {}
                    ins.append([int(round(pv.get('value', 0) * 1e8)), (height - pv['height']) if 'height' in pv else None,
                                (pv.get('scriptPubKey') or {}).get('type'), i.get('sequence'), len(i.get('txinwitness') or []),
                                spend_kind(i), bool(pv.get('generated'))])
                outs = [[int(round(o['value'] * 1e8)), o['scriptPubKey'].get('type')] for o in tx['vout']]
                sample.append({'h': height, 't': blk['time'], 'pos': pos, 'ver': tx.get('version'), 'lt': lt,
                               'vs': vsz, 'w': int(tx.get('weight', 0) or 0),
                               'fee': int(round(fee * 1e8)) if fee is not None else None, 'in': ins, 'out': outs})
        if px and fee is not None and pay_sats > 0:
            fee_sats = int(round(fee * 1e8)); usd_val = pay_sats / 1e8 * px
            sc = size_class(usd_val)
            agg[('fees', day, sc, 'n_tx')] += 1
            agg[('fees', day, sc, 'fee_usd_milli')] += int(fee_sats / 1e8 * px * 1000)
            agg[('fees', day, sc, 'value_usd')] += int(usd_val)
            agg[('fees', day, sc, fee_bin(fee_sats / pay_sats))] += 1

def worker(args):
    batches, opt = args
    rpc = RPC(opt['rpc'], opt['user'], opt['password'], opt['cookie'])
    daily = load_daily(opt['price']); bprice = load_block_price(opt['block_price'])
    fx = json.load(open(os.path.expanduser(opt['fx']))) if opt['fx'] else {}
    for (b0, heights) in batches:
        part = os.path.join(opt['out'], 'parts', f'part_{b0:07d}.json.gz')
        if os.path.exists(part): continue
        agg = collections.Counter(); sample = []
        for h in heights:
            blk = rpc.call('getblock', rpc.call('getblockhash', h), 3)
            process_block(blk, h, agg, daily, bprice, fx, opt['sample'], sample)
        if opt['sample']:
            sp = os.path.join(opt['out'], 'sample', f'sample_{b0:07d}.jsonl.gz')
            with gzip.open(sp + '.tmp', 'wt') as f:
                for r in sample: f.write(json.dumps(r, separators=(',', ':')) + '\n')
            os.replace(sp + '.tmp', sp)
        with gzip.open(part + '.tmp', 'wt') as f: json.dump([[list(k), v] for k, v in agg.items()], f)
        os.replace(part + '.tmp', part)
    return True

def write_tables(out, total, has_fx):
    groups = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for k, v in total.items():
        kind, rowkey, col = k[0], tuple(k[1:-1]), k[-1]
        groups[kind][rowkey][col] += v
    spec = {'hourly': ['day', 'hour', 'size'], 'shape': ['day', 'shape', 'size'], 'fees': ['day', 'size'], 'coins': ['day', 'band'], 'fx': ['day', 'currency', 'size'], 'lead3': ['month', 'lead3'], 'feehour': ['day', 'hour'], 'script': ['month', 'kind'], 'block': ['day'], 'vintage': ['month', 'created_height'], 'ln': ['month', 'kind'], 'dust': ['day'], 'large': ['day'], 'feeint': ['month', 'feerate'], 'policy': ['month', 'kind']}
    for kind, idx in spec.items():
        if kind == 'fx' and not has_fx: continue
        rows = groups.get(kind, {})
        cols = sorted({c for r in rows.values() for c in r})
        with open(os.path.join(out, f'econ_{kind}.csv'), 'w') as f:
            f.write(','.join(idx + cols) + '\n')
            for rk in sorted(rows, key=lambda x: tuple(str(y).zfill(2) for y in x)):
                f.write(','.join([str(x) for x in rk] + [str(rows[rk].get(c, 0)) for c in cols]) + '\n')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://127.0.0.1:8332'); ap.add_argument('--user'); ap.add_argument('--password'); ap.add_argument('--cookie')
    ap.add_argument('--price', required=True); ap.add_argument('--block-price'); ap.add_argument('--fx'); ap.add_argument('--out', default='econ_out')
    ap.add_argument('--start', type=int, default=0); ap.add_argument('--end', type=int, default=-1); ap.add_argument('--every', type=int, default=1)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--sample', type=int, default=100, help='1-in-N discovery sample of transactions; 0 = off')
    o = ap.parse_args()
    os.makedirs(os.path.join(o.out, 'parts'), exist_ok=True)
    if o.sample: os.makedirs(os.path.join(o.out, 'sample'), exist_ok=True)
    rpc = RPC(o.rpc, o.user, o.password, o.cookie)
    info = rpc.call('getblockchaininfo')
    if info.get('pruned'): sys.exit('Node is pruned: this scan needs full blocks.')
    tip = info['blocks'] if o.end < 0 else o.end
    heights = list(range(o.start, tip + 1, o.every))
    batches = [(heights[i], heights[i:i + 2000]) for i in range(0, len(heights), 2000)]
    opt = {'rpc': o.rpc, 'user': o.user, 'password': o.password, 'cookie': o.cookie, 'price': o.price,
           'block_price': o.block_price, 'fx': o.fx, 'out': o.out, 'sample': max(0, o.sample)}
    todo = [b for b in batches if not os.path.exists(os.path.join(o.out, 'parts', f'part_{b[0]:07d}.json.gz'))]
    print(f'{len(batches)} batches, {len(todo)} to do, tip {tip}', flush=True)
    with mp.Pool(o.workers) as pool:
        for i, _ in enumerate(pool.imap_unordered(worker, [([b], opt) for b in todo]), 1):
            if i % 10 == 0 or i == len(todo): print(f'  {i}/{len(todo)} batches done', flush=True)
    total = collections.Counter()
    for p in sorted(glob.glob(os.path.join(o.out, 'parts', 'part_*.json.gz'))):
        with gzip.open(p, 'rt') as f:
            for k, v in json.load(f): total[tuple(k)] += v
    write_tables(o.out, total, bool(o.fx))
    json.dump({'start': o.start, 'end': tip, 'every': o.every, 'sample_1_in': o.sample, 'block_price': bool(o.block_price), 'fx': sorted(json.load(open(os.path.expanduser(o.fx)))) if o.fx else [],
               'finished_utc': dt.datetime.now(dt.timezone.utc).isoformat(), 'core_version': rpc.call('getnetworkinfo').get('subversion')},
              open(os.path.join(o.out, 'run_info.json'), 'w'), indent=1)
    print('done ->', o.out, flush=True)

if __name__ == '__main__':
    main()

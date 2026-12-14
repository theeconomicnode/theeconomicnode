#!/usr/bin/env python3
"""
cohort_scan_q.py: QUARTER-SPLIT variant of cohort_scan.py (founder Dec 13, 2026 00:08Z, after outside review study-16-v1-r1
finding 11). Identical except that every 1,000-block bin is split at each calendar-quarter start (UTC) that falls inside it,
so no coin created after a quarter start can enter that quarter's starting stock. Sub-bin id = hbin*10 + part (part 0 =
blocks before the first boundary in the bin, part 1 after it, ...); boundary = first height whose block time >= quarter
start (binary search on headers). bin_times.csv gives each sub-bin's start time (the bin start for part 0, the boundary
block's time otherwise). Validation against the snapshot sums sub-bins back to 1,000-block bins.

Original description (cohort_scan.py): full-chain cohort flow scan for #16 (age-standardised circulation). AGGREGATES ONLY: no txids, addresses or keys.

Why: the 1-in-100 discovery sample could not rebuild the coin stock by age (validation against snapshot-now failed by
value). This pass counts EVERY coin, so stock by creation cohort = created - spent exactly, and must agree with the
UTXO snapshot at the same height (data/p016/snapshot-now-979718, made with the same 1,000-block bins and sats decades).

Keys (identical on the created and spent side, so the stock reconciles exactly):
  hbin   creation height // 1000                     (snapshot's height_bin)
  dec    floor(log10(sats)), -1 for 0 sats           (snapshot's decade_sats)
  cb     1 if a coinbase output, else 0              (snapshot's coinbase)
  ucls   USD class at creation, using the daily close on the UTC day the creation bin STARTS (both sides use the
         same bin price so a coin keeps one class): early (no price) / small <$100 / mid $100-10k / large >=$10k
Tables written to --out:
  cohort_created.csv.gz   hbin,dec,cb,ucls,n,sats,usd_created
  cohort_spent.csv.gz     hbin,dec,cb,ucls,spend_month,n,sats,usd_at_spend,age_blocks_sum
  month_fees.csv       month,txs,fee_sats,vsize,inputs,outputs      (non-coinbase; fee conditions for regime tests)
  bin_times.csv        hbin,time                                    (start time of every 1,000-block bin)
  validation.json      unspent (created - spent) by hbin,dec,cb vs snapshot, if --snapshot given
  run_info.json
Excluded on both sides: OP_RETURN (nulldata) outputs (never in the UTXO set) and the genesis coinbase (unspendable,
not in the UTXO set). BIP30 duplicate coinbases (heights 91,812 and 91,842, overwritten) are reported in validation.

Usage (read-only RPC login; restartable by 2,000-block batch):
  python3 -I cohort_scan.py --price <repo>/data/prices/price_close.json --cookie ~/btc/.scanner_rpc --workers 4 \
      --end 979718 --snapshot <repo>/data/p016/snapshot-now-979718 --out ~/btc/p016_cohort
"""
import argparse, base64, collections, csv, datetime as dt, glob, gzip, json, math, multiprocessing as mp, os, sys, time, urllib.error, urllib.request
try:
    import orjson; jloads = orjson.loads
except Exception:
    jloads = json.loads

class RPC:
    def __init__(self, url, user=None, password=None, cookie=None):
        self.url = url
        if cookie:
            try: user, password = open(os.path.expanduser(cookie)).read().strip().split(':', 1)
            except (PermissionError, FileNotFoundError) as e: sys.exit(f'Cannot read the RPC login file {cookie}: {e.strerror}.')
        self.auth = 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode() if user else None
    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'c', 'method': method, 'params': list(params)}).encode(),
                                     headers={'Content-Type': 'application/json', **({'Authorization': self.auth} if self.auth else {})})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=600) as r: j = jloads(r.read())
                if j.get('error'): raise RuntimeError(j['error'])
                return j['result']
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): sys.exit(f'RPC refused {method} (HTTP {e.code}): check the login and its whitelist.')
                if attempt == 4: raise
                time.sleep(2 ** attempt)
            except Exception:
                if attempt == 4: raise
                time.sleep(2 ** attempt)

def load_daily(path):  # same reader as scan 2 (Bitview day1 series from 2009-01-01)
    j = json.load(open(os.path.expanduser(path)))
    st = j.get('start', 0) or 0
    d0 = dt.date(2009, 1, 1)
    return {(d0 + dt.timedelta(days=st + i)).isoformat(): v for i, v in enumerate(j['data']) if v}

def dec(sats): return -1 if sats <= 0 else int(math.floor(math.log10(sats)))
def day_of(ts): return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime('%Y-%m-%d')
def ucls(sats, px):
    if not px: return 'early'
    usd = sats / 1e8 * px
    return 'small' if usd < 100 else ('mid' if usd < 10_000 else 'large')

BOUNDS = []   # sorted boundary heights (first height with block time >= a quarter start), set in main / worker
def sbin(h):
    hb = h // 1000; part = 0
    for b in BOUNDS:
        if hb * 1000 < b <= h: part += 1
    return hb * 10 + part

def process_block(blk, height, agg, daily, binpx):
    t = blk['time']; day = day_of(t); month = day[:7]; px_now = daily.get(day); hb = height // 1000; px_bin = binpx.get(hb)
    for tx in blk['tx']:
        cb = 1 if 'coinbase' in tx['vin'][0] else 0
        if cb and height == 0: continue
        if not cb:
            fee = 0
            for i in tx['vin']:
                pv = i.get('prevout')
                if not pv: continue
                s = int(round(pv['value'] * 1e8)); ph = pv.get('height', height); phb = ph // 1000
                k = ('S', sbin(ph), dec(s), 1 if pv.get('generated') else 0, ucls(s, binpx.get(phb)), month)
                agg[k + ('n',)] += 1; agg[k + ('sats',)] += s; agg[k + ('age',)] += max(0, height - ph)
                if px_now: agg[k + ('usd',)] += s / 1e8 * px_now
                fee += s
            agg[('F', month, 'txs')] += 1; agg[('F', month, 'vsize')] += tx.get('vsize', 0)
            agg[('F', month, 'inputs')] += len(tx['vin']); agg[('F', month, 'outputs')] += len(tx['vout'])
            fee -= sum(int(round(o['value'] * 1e8)) for o in tx['vout'])
            agg[('F', month, 'fee_sats')] += fee
        for o in tx['vout']:
            if o['scriptPubKey'].get('type') == 'nulldata': continue
            s = int(round(o['value'] * 1e8))
            k = ('C', sbin(height), dec(s), cb, ucls(s, px_bin))
            agg[k + ('n',)] += 1; agg[k + ('sats',)] += s
            if px_bin: agg[k + ('usd',)] += s / 1e8 * px_bin

def worker(args):
    (b0, heights), opt = args
    part = os.path.join(opt['out'], 'parts', f'part_{b0:07d}.json.gz')
    if os.path.exists(part): return b0
    rpc = RPC(opt['rpc'], opt['user'], opt['password'], opt['cookie'])
    global BOUNDS; BOUNDS = opt['bounds']
    daily = load_daily(opt['price']); binpx = {int(k): v for k, v in opt['binpx'].items()}
    agg = collections.Counter()
    for h in heights:
        process_block(rpc.call('getblock', rpc.call('getblockhash', h), 3), h, agg, daily, binpx)
    with gzip.open(part + '.tmp', 'wt') as f: json.dump([[list(k), v] for k, v in agg.items()], f)
    os.replace(part + '.tmp', part)
    return b0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://127.0.0.1:8332'); ap.add_argument('--user'); ap.add_argument('--password'); ap.add_argument('--cookie')
    ap.add_argument('--price', required=True); ap.add_argument('--out', default='p016_cohort'); ap.add_argument('--snapshot')
    ap.add_argument('--start', type=int, default=0); ap.add_argument('--end', type=int, default=-1); ap.add_argument('--workers', type=int, default=4)
    o = ap.parse_args()
    os.makedirs(os.path.join(o.out, 'parts'), exist_ok=True)
    rpc = RPC(o.rpc, o.user, o.password, o.cookie)
    info = rpc.call('getblockchaininfo')
    if info.get('pruned'): sys.exit('Node is pruned: this scan needs full blocks.')
    tip = info['blocks'] if o.end < 0 else o.end
    if tip > info['blocks']: sys.exit(f'--end {tip} is above the node tip {info["blocks"]}.')
    daily = load_daily(o.price)
    bt = {}
    for hb in range(0, tip // 1000 + 1):
        bt[hb] = rpc.call('getblockheader', rpc.call('getblockhash', hb * 1000))['time']
    hdr = lambda h: rpc.call('getblockheader', rpc.call('getblockhash', h))['time']
    global BOUNDS; BOUNDS = []; btq = {}
    y, q = 2009, 2
    while True:
        t0 = int(dt.datetime(y, 3 * q - 2, 1, tzinfo=dt.timezone.utc).timestamp())
        if t0 > hdr(tip): break
        lo, hi = 0, tip
        while lo < hi:
            mid = (lo + hi) // 2
            if hdr(mid) >= t0: hi = mid
            else: lo = mid + 1
        if lo % 1000: BOUNDS.append(lo); btq[lo] = hdr(lo)
        y, q = (y + (q == 4), q % 4 + 1)
    BOUNDS.sort()
    sbt = {}
    for hb, t in bt.items():
        sbt[hb * 10] = t
        for i, b in enumerate([b for b in BOUNDS if hb * 1000 < b < hb * 1000 + 1000], 1): sbt[hb * 10 + i] = btq[b]
    binpx = {hb: daily.get(day_of(t)) for hb, t in bt.items()}
    binpx = {hb: p for hb, p in binpx.items() if p}
    heights = list(range(o.start, tip + 1))
    batches = [(heights[i], heights[i:i + 2000]) for i in range(0, len(heights), 2000)]
    opt = {'rpc': o.rpc, 'user': o.user, 'password': o.password, 'cookie': o.cookie, 'price': o.price, 'out': o.out, 'binpx': binpx, 'bounds': BOUNDS}
    todo = [b for b in batches if not os.path.exists(os.path.join(o.out, 'parts', f'part_{b[0]:07d}.json.gz'))]
    print(f'{len(batches)} batches, {len(todo)} to do, end {tip}', flush=True)
    with mp.Pool(o.workers) as pool:
        for i, _ in enumerate(pool.imap_unordered(worker, [(b, opt) for b in todo]), 1):
            if i % 10 == 0 or i == len(todo): print(f'  {i}/{len(todo)} batches done', flush=True)
    C = collections.defaultdict(collections.Counter); S = collections.defaultdict(collections.Counter); F = collections.defaultdict(collections.Counter)
    for p in sorted(glob.glob(os.path.join(o.out, 'parts', 'part_*.json.gz'))):
        with gzip.open(p, 'rt') as f:
            for k, v in json.load(f):
                {'C': C, 'S': S, 'F': F}[k[0]][tuple(k[1:-1])][k[-1]] += v
    with gzip.open(os.path.join(o.out, 'cohort_created.csv.gz'), 'wt', newline='') as f:
        w = csv.writer(f); w.writerow(['hbin', 'dec', 'cb', 'ucls', 'n', 'sats', 'usd_created'])
        for k in sorted(C): w.writerow(list(k) + [C[k]['n'], C[k]['sats'], round(C[k]['usd'], 2)])
    with gzip.open(os.path.join(o.out, 'cohort_spent.csv.gz'), 'wt', newline='') as f:
        w = csv.writer(f); w.writerow(['hbin', 'dec', 'cb', 'ucls', 'spend_month', 'n', 'sats', 'usd_at_spend', 'age_blocks_sum'])
        for k in sorted(S): w.writerow(list(k) + [S[k]['n'], S[k]['sats'], round(S[k]['usd'], 2), S[k]['age']])
    with open(os.path.join(o.out, 'month_fees.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['month', 'txs', 'fee_sats', 'vsize', 'inputs', 'outputs'])
        for k in sorted(F): w.writerow([k[0]] + [F[k][c] for c in ['txs', 'fee_sats', 'vsize', 'inputs', 'outputs']])
    with open(os.path.join(o.out, 'bin_times.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['hbin', 'time']); [w.writerow([sb, sbt[sb]]) for sb in sorted(sbt)]
    val = None
    if o.snapshot:
        snap = json.load(open(os.path.join(o.snapshot, 'snapshot.json')))
        U = collections.Counter(); Un = collections.Counter()
        for k, v in C.items(): kk = (k[0] // 10,) + k[1:3]; U[kk] += v['sats']; Un[kk] += v['n']
        for k, v in S.items(): kk = (k[0] // 10,) + k[1:3]; U[kk] -= v['sats']; Un[kk] -= v['n']
        Z = collections.Counter(); Zn = collections.Counter(); blanks = 0
        for r in csv.DictReader(l for l in open(os.path.join(o.snapshot, 'utxo_age_hist.csv')) if not l.startswith('#')):
            k = (int(r['height_bin']), int(r['decade_sats']), int(r['coinbase']))
            if r['n'] == '': blanks += 1; continue
            Z[k] += int(r['sats']); Zn[k] += int(r['n'])
        keys = set(U) | set(Z)
        diff = sorted(((k, Un[k] - Zn[k], U[k] - Z[k]) for k in keys if (Un[k] - Zn[k]) or (U[k] - Z[k])), key=lambda x: -abs(x[2]))
        val = {'snapshot_height': snap['height'], 'scan_end': tip, 'heights_match': snap['height'] == tip,
               'scan_unspent_n': sum(Un.values()), 'snapshot_n': sum(Zn.values()), 'scan_unspent_sats': sum(U.values()), 'snapshot_sats': sum(Z.values()),
               'snapshot_blank_cells': blanks, 'cells_differing': len(diff), 'largest_differences': [[list(k), dn, ds] for k, dn, ds in diff[:40]],
               'note': 'Expected residue: BIP30 duplicate coinbases at heights 91,812 and 91,842 (2 x 50 BTC counted twice when created, once in the UTXO set); snapshot cells with n<10 are blank.'}
        json.dump(val, open(os.path.join(o.out, 'validation.json'), 'w'), indent=1)
    json.dump({'start': o.start, 'end': tip, 'quarter_boundaries': BOUNDS, 'finished_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
               'core_version': rpc.call('getnetworkinfo').get('subversion'), 'validation_ok': (val or {}).get('cells_differing')},
              open(os.path.join(o.out, 'run_info.json'), 'w'), indent=1)
    print('done ->', o.out, '| validation cells differing:', (val or {}).get('cells_differing'), flush=True)

if __name__ == '__main__':
    main()

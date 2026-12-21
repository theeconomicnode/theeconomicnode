#!/usr/bin/env python3
"""
p006_scan.py: confirmation-data collector for study #6 ("Which currencies do Bitcoin amounts round to?").
The Economic Node. AGGREGATES ONLY: per UTC day, a histogram of output amounts (log10 sats, bins of 1e-4).
No txids, addresses or single transactions are written.

It reads every transaction that is NOT in the 1-in-100 discovery sample (the sample is the transactions whose
txid's last 8 hex digits, read as an integer, are divisible by 100: the rule in econ_scan.py), so the
confirmation data share nothing with the data used in exploration.

Per transaction: outputs that are not OP_RETURN (nulldata) and hold at least 1,000 sats.
Pools per day:  a = all such outputs
                c = "clean": not within 5% of a round US-dollar amount at the day's close, and not a multiple of
                    100,000 sats (0.001 BTC)
Bin = floor(10000 * log10(sats)).

Usage (read-only RPC login):
  python3 -I p006_scan.py --price price_close.json --cookie ~/btc/.scanner_rpc --start 610000 --end 979414 --workers 4 --out ~/btc/p006
Restartable: finished 2,000-block batches are skipped. Output: <out>/parts/part_<height>.json.gz, <out>/run_info.json
"""
import argparse, base64, bisect, collections, datetime as dt, gzip, json, math, multiprocessing as mp, os, sys, time, urllib.error, urllib.request

SAMPLE_N = 100
ROUND = sorted(m * 10 ** k for k in range(-2, 12) for m in (1, 2, 2.5, 5))
LOG_R = [math.log(x) for x in ROUND]


def round_dist(a):
    if a < 0.5:
        return None
    lu = math.log(a); i = bisect.bisect_left(LOG_R, lu)
    return math.exp(min(abs(lu - LOG_R[j]) for j in (i - 1, i) if 0 <= j < len(LOG_R))) - 1


def in_sample(txid):
    return int(txid[-8:], 16) % SAMPLE_N == 0


def add_tx(outs, px, hist):
    """outs: [(sats, script_type)]; adds the transaction's eligible outputs to hist[pool][bin]."""
    for sats, typ in outs:
        if typ == 'nulldata' or sats < 1000:
            continue
        b = math.floor(10000 * math.log10(sats))
        hist['a'][b] += 1
        usd = sats / 1e8 * px
        du = round_dist(usd)
        if (du is None or du > 0.05) and sats % 100_000:
            hist['c'][b] += 1


class RPC:
    def __init__(self, url, cookie):
        user, password = open(os.path.expanduser(cookie)).read().strip().split(':', 1)
        self.url, self.auth = url, 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()

    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'p6', 'method': method, 'params': list(params)}).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': self.auth})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    j = json.loads(r.read())
                if j.get('error'):
                    raise RuntimeError(j['error'])
                return j['result']
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    sys.exit(f'RPC refused {method} (HTTP {e.code})')
                if attempt == 4:
                    raise
                time.sleep(2 ** attempt)
            except Exception:
                if attempt == 4:
                    raise
                time.sleep(2 ** attempt)


def load_daily(path):
    j = json.load(open(os.path.expanduser(path))); st = j.get('start', 0) or 0; d0 = dt.date(2009, 1, 1)
    return {(d0 + dt.timedelta(days=st + i)).isoformat(): v for i, v in enumerate(j['data']) if v}


def worker(args):
    b0, heights, opt = args
    part = os.path.join(opt['out'], 'parts', f'part_{b0:07d}.json.gz')
    if os.path.exists(part):
        return b0
    rpc = RPC(opt['rpc'], opt['cookie']); daily = load_daily(opt['price'])
    days = collections.defaultdict(lambda: {'a': collections.Counter(), 'c': collections.Counter()})
    seen = collections.Counter()
    for h in heights:
        blk = rpc.call('getblock', rpc.call('getblockhash', h), 2)
        day = dt.datetime.fromtimestamp(blk['time'], dt.timezone.utc).date().isoformat()
        px = daily.get(day)
        for tx in blk['tx']:
            if in_sample(tx['txid']):
                seen[(day, 'sample_tx')] += 1
                continue
            seen[(day, 'tx')] += 1
            if not px:
                continue
            add_tx([(round(v['value'] * 1e8), v['scriptPubKey'].get('type', '')) for v in tx['vout']], px, days[day])
    out = {'b0': b0, 'h1': heights[-1],
           'days': {d: {p: sorted(c.items()) for p, c in v.items()} for d, v in sorted(days.items())},
           'tx_counts': {f'{d}|{k}': n for (d, k), n in sorted(seen.items())}}
    with gzip.open(part + '.tmp', 'wt') as f:
        json.dump(out, f, separators=(',', ':'))
    os.replace(part + '.tmp', part)
    return b0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://127.0.0.1:8332'); ap.add_argument('--cookie', required=True)
    ap.add_argument('--price', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--start', type=int, required=True); ap.add_argument('--end', type=int, required=True)
    ap.add_argument('--workers', type=int, default=4)
    o = ap.parse_args()
    os.makedirs(os.path.join(o.out, 'parts'), exist_ok=True)
    opt = {'rpc': o.rpc, 'cookie': o.cookie, 'price': o.price, 'out': o.out}
    hs = list(range(o.start, o.end + 1))
    jobs = [(hs[i], hs[i:i + 2000], opt) for i in range(0, len(hs), 2000)]
    todo = [j for j in jobs if not os.path.exists(os.path.join(o.out, 'parts', f'part_{j[0]:07d}.json.gz'))]
    print(f'{len(jobs)} batches, {len(todo)} to do', flush=True)
    with mp.Pool(o.workers) as pool:
        for i, _ in enumerate(pool.imap_unordered(worker, todo), 1):
            if i % 5 == 0 or i == len(todo):
                print(f'  {i}/{len(todo)} batches done', flush=True)
    json.dump({'start': o.start, 'end': o.end, 'sample_rule': 'excluded txid[-8:] % 100 == 0', 'bin': '1e-4 log10 sats',
               'finished_utc': dt.datetime.now(dt.timezone.utc).isoformat()}, open(os.path.join(o.out, 'run_info.json'), 'w'), indent=1)
    print('done ->', o.out, flush=True)


if __name__ == '__main__':
    main()

"""PF113 runner (DRAFT, not frozen, NOT run on the chain). Modes:
  validate --login LOGIN_FILE --end 30000 [--out DIR]
      early-chain validation: runs the streaming pass on blocks 0..END from getblock verbosity 3 AND an independent
      map-based reference (outpoint -> value, height) on the same blocks; they must agree on every input's value and
      creation height, the unspent set must equal the reference, every year-end snapshot must reconcile to 0 sats,
      every transaction's allocated fees must sum to its fee, and the block-170 case (output created in block 9,
      spent inside the range) must match the public record. Writes aggregates only; no txids or addresses.
Stdlib only. Run as user research through the run gate once the validation is authorised."""
import argparse, base64, calendar, datetime as dt, json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pass113 as P


class RPC:
    def __init__(self, url, login):
        u, p = open(os.path.expanduser(login)).read().strip().split(':', 1)
        self.url, self.auth = url, 'Basic ' + base64.b64encode(f'{u}:{p}'.encode()).decode()

    def call(self, calls):
        body = json.dumps([{'method': m, 'params': a, 'id': i} for i, (m, a) in enumerate(calls)]).encode()
        req = urllib.request.Request(self.url, data=body, headers={'Content-Type': 'application/json', 'Authorization': self.auth})
        res = json.loads(urllib.request.urlopen(req, timeout=600).read(), parse_float=str)
        res.sort(key=lambda r: r['id'])
        for r in res:
            if r.get('error'):
                raise RuntimeError(r['error'])
        return [r['result'] for r in res]


def sats(x):   # decimal string (parse_float=str) -> int satoshis, exact
    s = str(x)
    a, _, b = s.partition('.')
    return int(a) * 10 ** 8 + int((b + '0' * 8)[:8])


def to_block(b):
    h = b['height']
    txs = []
    for t in b['tx']:
        cbt = 'coinbase' in t['vin'][0]
        vin = [] if cbt else [{'value': sats(i['prevout']['value']), 'height': i['prevout']['height'],
                               'coinbase': bool(i['prevout'].get('generated'))} for i in t['vin']]
        vout = []
        for o in t['vout']:
            sp = o['scriptPubKey']
            hexlen = len(sp.get('hex', '')) // 2
            inset = not (sp.get('type') == 'nulldata' or sp.get('hex', '').startswith('6a') or hexlen > 10000 or h == 0)
            vout.append({'value': sats(o['value']), 'inset': inset, 'n': o['n']})
        txs.append({'coinbase': cbt, 'vin': vin, 'vout': vout, 'txid': t['txid'], 'inputs': [] if cbt else [(i['txid'], i['vout']) for i in t['vin']]})
    return {'height': h, 'time': b['time'], 'txs': txs}


def year_ends(rpc, end):
    """E_Y = last height with timestamp <= Dec 31 23:59:59 UTC of Y; the final year ends at END."""
    maxh = {}
    for lo in range(0, end + 1, 2000):
        hs = rpc.call([('getblockhash', [h]) for h in range(lo, min(lo + 2000, end + 1))])
        for k, hd in enumerate(rpc.call([('getblockheader', [x]) for x in hs])):
            y = dt.datetime.fromtimestamp(hd['time'], dt.timezone.utc).year
            maxh[y] = max(maxh.get(y, -1), lo + k)
    ye, run = {}, -1
    for y in range(min(maxh), max(maxh) + 1):
        run = max(run, maxh.get(y, -1))          # last height whose timestamp is <= Dec 31 23:59:59 UTC of y
        ye[y] = run
    ye[max(ye)] = end                            # final (partial) year ends at the end height
    return ye


def validate(rpc, end, out):
    ye = year_ends(rpc, end)
    acc = P.Acc(ye)
    ref = {}                      # (txid, vout) -> (value, height, coinbase)
    mism = 0
    ins_seen = 0
    b170 = None
    cbseen, bip30, progress, t0 = {}, [], [], time.time()
    import resource
    split = end // 2              # inputs spent after the split whose output was created before it (cross-window)
    cross = cross_bad = 0
    b170_tx = None
    for lo in range(0, end + 1, 50):
        hs = rpc.call([('getblockhash', [h]) for h in range(lo, min(lo + 50, end + 1))])
        for raw in rpc.call([('getblock', [x, 3]) for x in hs]):
            blk = to_block(raw)
            h = blk['height']
            for t in blk['txs']:
                if t['coinbase']:   # BIP30 duplicate coinbase: the older output is overwritten and leaves the UTXO set
                    v0 = sum(o['value'] for o in t['vout'] if o['inset'])
                    if t['txid'] in cbseen:
                        oh, ov = cbseen[t['txid']]
                        bip30.append({'height': h, 'overwrote_height': oh, 'value_sats': ov})
                        acc.lost[h] += ov
                    cbseen[t['txid']] = (h, v0)
                for k, (txid, vo) in enumerate(t['inputs']):
                    v, c, cbf = ref.pop((txid, vo))
                    i = t['vin'][k]
                    ins_seen += 1
                    if (i['value'], i['height'], i['coinbase']) != (v, c, bool(cbf)):
                        mism += 1
                    if h >= split and c < split:
                        cross += 1
                        cross_bad += (i['value'], i['height'], i['coinbase']) != (v, c, bool(cbf))
                    if h == 170:
                        b170 = (i['value'], i['height'])
                for o in t['vout']:
                    if o['inset']:
                        ref[(t['txid'], o['n'])] = (o['value'], h, 1 if t['coinbase'] else 0)
            if h == 170:
                t = [x for x in blk['txs'] if not x['coinbase']][0]
                b170_tx = {'outputs_sats': [o['value'] for o in t['vout']], 'fee_sats': sum(i['value'] for i in t['vin']) - sum(o['value'] for o in t['vout'])}
            acc.add_block(blk)
            if h % 10000 == 0 and h:
                progress.append({'height': h, 'seconds': round(time.time() - t0, 1),
                                 'blocks_per_hour_so_far': round(h / (time.time() - t0) * 3600),
                                 'max_rss_mb': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024})
                print('progress', progress[-1], file=sys.stderr, flush=True)
    n, tot = acc.finish_unspent([(v, c, cb) for v, c, cb in ref.values()], end)
    rec = acc.reconcile()
    res = {'end_height': end, 'year_ends': ye, 'inputs_checked': ins_seen, 'prevout_mismatches_vs_reference_map': mism,
           'allocation_failures': acc.alloc_failures, 'unspent_outputs': n, 'unspent_sats': tot,
           'reconciliation': rec, 'block170_input_value_height': b170,
           'block170_expected_public_record': [5_000_000_000, 9],
           'block170_tx': b170_tx, 'block170_tx_expected': {'outputs_sats': [1_000_000_000, 4_000_000_000], 'fee_sats': 0},
           'cross_window_split_height': split, 'cross_window_inputs_checked': cross, 'cross_window_mismatches': cross_bad,
           'fees_by_year': dict(acc.fees), 'revenue_by_year': dict(acc.rev), 'blocks_by_year': dict(acc.blocks)}
    res['bip30_events'] = bip30
    res['bip30_expected'] = [{'height': 91842, 'overwrote_height': 91812, 'value_sats': 5_000_000_000},
                             {'height': 91880, 'overwrote_height': 91722, 'value_sats': 5_000_000_000}] if end >= 91880 else []
    pub = P.publish(acc)
    res['publication_mismatch_years'] = P.publication_check(acc, pub)
    res['publication_suppressed_cells'] = sum(1 for r in pub['year_end_cells'] if r['sats'] is None)
    res['publication_cells'] = len(pub['year_end_cells'])
    res['publication_suppressed_by_year'] = pub['suppressed']
    res['progress'] = progress
    res['max_rss_mb'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
    res['seconds'] = round(time.time() - t0, 1)
    os.makedirs(out, exist_ok=True)
    json.dump(pub, open(os.path.join(out, 'publication_multiyear.json'), 'w'))
    res['invariant_unspent_equals_coinbase_minus_fees_minus_genesis'] = (tot == sum(acc.rev.values()) - sum(acc.fees.values()) - 5_000_000_000)
    res['PASS'] = (bip30 == res['bip30_expected'] and not res['publication_mismatch_years'] and cross > 0 and cross_bad == 0 and (b170_tx == res['block170_tx_expected'] if end >= 170 else True) and mism == 0 and res['invariant_unspent_equals_coinbase_minus_fees_minus_genesis'] and acc.alloc_failures == 0 and all(r['residual'] == 0 for r in rec)
                   and (b170 == (5_000_000_000, 9) if end >= 170 else True))
    os.makedirs(out, exist_ok=True)
    json.dump(res, open(os.path.join(out, 'validation_early.json'), 'w'), indent=1, default=str)
    print(json.dumps({k: res[k] for k in ('PASS', 'inputs_checked', 'prevout_mismatches_vs_reference_map', 'allocation_failures', 'block170_input_value_height')}))
    return res


def chunk_blocks(rpc, lo, hi):
    for a in range(lo, hi, 50):
        hs = rpc.call([('getblockhash', [h]) for h in range(a, min(a + 50, hi))])
        for raw in rpc.call([('getblock', [x, 3]) for x in hs]):
            yield to_block(raw)


def chunktest(rpc, end, size, out):
    """restart/merge test on real blocks 0..END: one single pass vs chunked passes with a simulated crash (one chunk file
    deleted, then the driver run again skipping finished chunks); merged state must equal the single pass exactly."""
    ye = year_ends(rpc, end - 1)
    single = P.Acc(ye)
    t = time.time()
    for b in chunk_blocks(rpc, 0, end):
        single.add_block(b)
    t_single = time.time() - t
    d = os.path.join(out, 'chunks'); os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        os.remove(os.path.join(d, f))

    def run_chunks():
        done = skipped = 0
        for lo in range(0, end, size):
            f = os.path.join(d, f'chunk_{lo}.json')
            if os.path.exists(f):
                skipped += 1; continue
            a = P.Acc(ye)
            for b in chunk_blocks(rpc, lo, min(lo + size, end)):
                a.add_block(b)
            json.dump(P.to_json(a), open(f + '.tmp', 'w')); os.replace(f + '.tmp', f); done += 1
        return done, skipped

    first = run_chunks()
    victim = os.path.join(d, f'chunk_{size}.json')
    os.remove(victim)                     # simulated crash: one chunk lost
    second = run_chunks()                 # recompute only the missing one
    merged = P.Acc(ye)
    for lo in range(0, end, size):
        merged.merge(P.from_json(json.load(open(os.path.join(d, f'chunk_{lo}.json')))))
    equal = P.to_json(merged) == P.to_json(single)
    res = {'end': end, 'chunk_size': size, 'first_run_done_skipped': first, 'after_simulated_crash_done_skipped': second,
           'merged_equals_single_pass': equal, 'seconds_single': round(t_single, 1), 'PASS': bool(equal and second == (1, end // size - 1 if end % size == 0 else second[1]))}
    json.dump(res, open(os.path.join(out, 'chunktest.json'), 'w'), indent=1)
    print(json.dumps(res))
    return res


def feecheck(rpc, windows, out):
    """compare the pass's per-block fees (value- and equal-allocation sums), input count and non-coinbase output value with
    Core's getblockstats (totalfee, ins, total_out), exact satoshis, every block reported."""
    rows, bad = [], 0
    for start, n in windows:
        heights = list(range(start, start + n))
        hs = rpc.call([('getblockhash', [h]) for h in heights])
        raws = rpc.call([('getblock', [x, 3]) for x in hs])
        sts = rpc.call([('getblockstats', [h, ['totalfee', 'ins', 'total_out', 'txs']]) for h in heights])
        acc = P.Acc({1: heights[-1]})
        for raw, st, h in zip(raws, sts, heights):
            blk = to_block(raw)
            acc.add_block(blk)
            bf = acc.blk.get(h, (0,) * 8)
            ins = sum(len(t['vin']) for t in blk['txs'] if not t['coinbase'])
            tout = sum(o['value'] for t in blk['txs'] if not t['coinbase'] for o in t['vout'])
            r = {'height': h, 'core_totalfee': st['totalfee'], 'pass_fee_value_alloc': bf[3], 'pass_fee_equal_alloc': bf[7],
                 'core_ins': st['ins'], 'pass_ins': ins, 'core_total_out': st['total_out'], 'pass_total_out': tout}
            r['ok'] = (r['core_totalfee'] == bf[3] == bf[7] and r['core_ins'] == ins and r['core_total_out'] == tout)
            bad += (not r['ok'])
            rows.append(r)
        assert acc.alloc_failures == 0
    res = {'windows': windows, 'blocks_checked': len(rows), 'mismatching_blocks': bad, 'PASS': bad == 0, 'rows': rows}
    os.makedirs(out, exist_ok=True)
    json.dump(res, open(os.path.join(out, 'feecheck.json'), 'w'), indent=1)
    print(json.dumps({k: res[k] for k in ('windows', 'blocks_checked', 'mismatching_blocks', 'PASS')}))
    for r in rows:
        if not r['ok']:
            print('MISMATCH', r)
    return res


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['validate', 'feecheck', 'chunktest'])
    ap.add_argument('--rpc', default='http://localhost:8332'); ap.add_argument('--login', required=True)
    ap.add_argument('--end', type=int, default=30000); ap.add_argument('--out', default='pF113-validation')
    o = ap.parse_args()
    if o.mode == 'validate':
        validate(RPC(o.rpc, o.login), o.end, o.out)
    elif o.mode == 'chunktest':
        chunktest(RPC(o.rpc, o.login), o.end, 20000, o.out)
    else:   # five 40-block windows across eras, fixed in advance
        feecheck(RPC(o.rpc, o.login), [(300000, 40), (500000, 40), (700000, 40), (800000, 40), (950000, 40)], o.out)

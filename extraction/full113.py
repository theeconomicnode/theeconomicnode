"""PF113 full historical pass and analysis (protocols/pf113/PF113-protocol.md; code amendment A1, Dec 20, 2026).

The validated pieces are reused unchanged: pass113.py (accumulator, publication, ratio, bootstrap, dump format) and
run_pf113.py (RPC, block adapter, year ends). This file adds only what the full pass needs:

  yearends  --cookie C --end E --out W            year-end heights for blocks 0..E (header pass)
  dumpread  --dump F --meta M --out W              read the UTXO dump at E once: unspent coins into the accumulator,
                                                   outpoint multiset, immature-coinbase time; then the dump is deleted
  scan      --cookie C --out W --workers N         blocks 0..E in 10,000-block chunks, restartable (finished chunks are
                                                   kept and skipped); N worker processes
  check     --cookie C --out W                     merge, then every pass-level check (decides nothing about H):
                                                   per-snapshot reconciliation residual 0, single-count (outpoint
                                                   multiset and counts), allocation, named-items identity, BIP30
                                                   cases, publication accounting, end block unchanged
  analyse   --out W --result R                     the confirmatory analysis, ONCE, through the run gate

Aggregates only: no txids, addresses or outpoints are written anywhere (outpoints enter only a 128-bit running sum).
Stdlib only, except numpy in analyse (bootstrap).
"""
import argparse, collections, datetime as dt, hashlib, heapq, json, os, struct, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pass113 as P
import run_pf113 as R

CHUNK = 10_000
MOD = 1 << 128
PRIMARY_YEARS = [2018, 2020, 2022, 2024, 2025]          # protocol section 3
ALL_YEARS = list(range(2015, 2027))                       # shown, 2026 partial
R_MIN, LO_MIN, SENS_MIN = 3.0, 1.5, 1.5                   # protocol section 2 and 5
# BIP30: the only two duplicate coinbase transactions in Bitcoin's history (a later coinbase overwrote an earlier,
# unspent one with the same txid). The older outputs leave the UTXO set at the later block. Checked, not assumed:
# scan() compares the two coinbase txids and the check fails if they differ.
BIP30 = {91842: 91812, 91880: 91722}
BIP30_EXPECTED = [(91842, 91812, 5_000_000_000, True), (91880, 91722, 5_000_000_000, True)]
GENESIS_SATS = 5_000_000_000
IMMATURE = 100                                            # coinbase maturity: ages 0..99 blocks


def write_json(path, obj, **kw):
    """durable atomic write: temp file, flush, fsync, rename, fsync the folder (a crash never leaves a cut file)."""
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, **kw); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)
    fd = os.open(os.path.dirname(os.path.abspath(path)), os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def read_json(path):
    with open(path) as f:
        return json.load(f)


def subsidy(h):
    return (50 * 10 ** 8) >> (h // 210_000) if h // 210_000 < 64 else 0


def oph(txid_internal, n):
    """128-bit hash of an outpoint, for the order-free multiset sum (the outpoint itself is never stored)."""
    return int.from_bytes(hashlib.blake2b(txid_internal + struct.pack('<I', n), digest_size=16).digest(), 'little')


def rpc_txid(txid_hex):
    return bytes.fromhex(txid_hex)[::-1]        # display order -> internal byte order (as in the dump)


class Extra:
    """chunk side data the accumulator does not hold."""
    def __init__(self):
        self.ms = 0                                   # created outpoints minus removed outpoints, mod 2^128
        self.n_created = 0                            # outputs entering the UTXO set
        self.n_spent = 0                              # inputs
        self.n_same_block = 0                         # inputs whose output was created in the same block
        self.n_removed_bip30 = 0
        self.n_dump = 0
        self.tw_imm = collections.Counter()           # (Y, band) -> sat-blocks of immature coinbase outputs
        self.unspendable = collections.Counter()      # height -> sats of outputs that never enter the set (h > 0)
        self.zero_inset = collections.Counter()       # 'Y|output type' -> zero-value outputs entering the set
        self.zero_unspendable = collections.Counter() # 'Y|output type' -> zero-value outputs that never enter the set
        self.day_fee = collections.Counter()          # 'YYYY-MM-DD' -> fees of blocks timestamped that UTC day
        self.top_tx = collections.defaultdict(list)   # Y -> min-heap of the 100 largest transaction fees (values only)
        self.bip30 = []                               # [{height, overwrote_height, value_sats, txids_equal}]
        self.end_hash_ok = None

    def to_json(self):
        d = {k: getattr(self, k) for k in ('ms', 'n_created', 'n_spent', 'n_same_block', 'n_removed_bip30', 'n_dump', 'bip30')}
        d['ms'] = str(self.ms)
        d['tw_imm'] = {f'{y}|{b}': v for (y, b), v in self.tw_imm.items()}
        for k in ('unspendable', 'zero_inset', 'zero_unspendable', 'day_fee'):
            d[k] = {str(x): v for x, v in getattr(self, k).items()}
        d['top_tx'] = {str(y): sorted(v) for y, v in self.top_tx.items()}
        return d

    @classmethod
    def from_json(cls, d):
        e = cls()
        for k in ('n_created', 'n_spent', 'n_same_block', 'n_removed_bip30', 'n_dump', 'bip30'):
            setattr(e, k, d[k])
        e.ms = int(d['ms'])
        e.tw_imm.update({tuple(int(x) for x in k.split('|')): v for k, v in d['tw_imm'].items()})
        e.unspendable.update({int(k): v for k, v in d['unspendable'].items()})
        e.zero_inset.update(d['zero_inset'])
        e.zero_unspendable.update(d['zero_unspendable'])
        e.day_fee.update(d['day_fee'])
        for y, v in d['top_tx'].items():
            e.top_tx[int(y)] = list(v); heapq.heapify(e.top_tx[int(y)])
        return e

    def merge(self, o):
        self.ms = (self.ms + o.ms) % MOD
        for k in ('n_created', 'n_spent', 'n_same_block', 'n_removed_bip30', 'n_dump'):
            setattr(self, k, getattr(self, k) + getattr(o, k))
        for k in ('tw_imm', 'unspendable', 'zero_inset', 'zero_unspendable', 'day_fee'):
            getattr(self, k).update(getattr(o, k))
        for y, v in o.top_tx.items():
            self.top_tx[y] = heapq.nlargest(100, self.top_tx[y] + v); heapq.heapify(self.top_tx[y])
        self.bip30 += o.bip30


def imm_interval(acc, ex, v, c, last):
    """immature part of a coinbase output's life: ends of blocks c..min(last, c+99), split by year."""
    last = min(last, c + IMMATURE - 1)
    if last < c or v <= 0:
        return
    b = P.band(v)
    i = acc.year_index(c)
    while i < len(acc.years) and acc.los[i] <= last:
        lo, hi = max(c, acc.los[i]), min(last, acc.his[i])
        if hi >= lo:
            ex.tw_imm[(acc.years[i], b)] += v * (hi - lo + 1)
        i += 1


def process_block(acc, ex, blk, raw_time, cb_seen):
    """everything one block adds: the validated accumulator plus the side data."""
    h = blk['height']
    Y = acc.years[acc.year_index(h)]
    for t in blk['txs']:
        tid = rpc_txid(t['txid'])
        for o in t['vout']:
            if o['inset']:
                ex.ms = (ex.ms + oph(tid, o['n'])) % MOD; ex.n_created += 1
                if o['value'] == 0:
                    ex.zero_inset[f"{Y}|{o.get('type', 'unknown')}"] += 1
            elif h > 0:
                ex.unspendable[h] += o['value']
                if o['value'] == 0:
                    ex.zero_unspendable[f"{Y}|{o.get('type', 'unknown')}"] += 1
        if t['coinbase']:
            if h in BIP30.values() or h in BIP30:
                cb_seen[h] = (t['txid'], [(o['n'], o['value']) for o in t['vout'] if o['inset']])
            continue
        fee = sum(i['value'] for i in t['vin']) - sum(o['value'] for o in t['vout'])
        heap = ex.top_tx[Y]
        if len(heap) < 100:
            heapq.heappush(heap, fee)
        elif fee > heap[0]:
            heapq.heapreplace(heap, fee)
        for k, (txid, n) in enumerate(t['inputs']):
            i = t['vin'][k]
            ex.ms = (ex.ms - oph(rpc_txid(txid), n)) % MOD; ex.n_spent += 1
            ex.n_same_block += (i['height'] == h)
            if i['coinbase']:
                imm_interval(acc, ex, i['value'], i['height'], h - 1)
    before = acc.blk.get(h)
    acc.add_block(blk)
    assert before is None, f'block {h} added twice'
    ex.day_fee[dt.datetime.fromtimestamp(raw_time, dt.timezone.utc).strftime('%Y-%m-%d')] += acc.blk.get(h, (0,) * 8)[3]
    if h in BIP30 and BIP30[h] in cb_seen:      # the older coinbase leaves the set at this block
        old_h = BIP30[h]
        old_txid, outs = cb_seen[old_h]
        new_txid = cb_seen[h][0]
        val = sum(v for _, v in outs)
        for n, v in outs:
            ex.ms = (ex.ms - oph(rpc_txid(old_txid), n)) % MOD; ex.n_removed_bip30 += 1
            acc.interval(v, old_h, h - 1, True)
            imm_interval(acc, ex, v, old_h, h - 1)
        acc.lost[h] += val
        ex.bip30.append({'height': h, 'overwrote_height': old_h, 'value_sats': val, 'txids_equal': old_txid == new_txid})


def batch_size(h):
    return 50 if h < 150_000 else 10 if h < 300_000 else 3


def blocks(rpc, lo, hi):
    a = lo
    while a < hi:
        n = min(batch_size(a), hi - a)
        hs = rpc.call([('getblockhash', [x]) for x in range(a, a + n)])
        for raw in rpc.call([('getblock', [x, 3]) for x in hs]):
            blk = R.to_block(raw)
            for t, rt in zip(blk['txs'], raw['tx']):          # output type, for the zero-value table only
                for o, ro in zip(t['vout'], rt['vout']):
                    o['type'] = ro['scriptPubKey'].get('type', 'unknown')
            yield blk, raw['time']
        a += n


def run_chunk(args):
    url, cookie, ye, lo, hi, path = args
    for attempt in range(4):
        try:
            rpc = R.RPC(url, cookie)
            acc, ex, cb_seen = P.Acc(ye), Extra(), {}
            for new_h, old_h in BIP30.items():          # the older coinbase may sit in an earlier chunk
                if lo <= new_h < hi and old_h < lo:
                    blk, _ = next(blocks(rpc, old_h, old_h + 1))
                    t = blk['txs'][0]
                    cb_seen[old_h] = (t['txid'], [(o['n'], o['value']) for o in t['vout'] if o['inset']])
            for blk, t in blocks(rpc, lo, hi):
                process_block(acc, ex, blk, t, cb_seen)
            assert acc.blocks and sum(acc.blocks.values()) == hi - lo, f'chunk {lo}: wrong block count'
            write_json(path, {'lo': lo, 'hi': hi, 'acc': P.to_json(acc), 'extra': ex.to_json()})
            return lo
        except Exception as e:      # node busy or restarted: retry the whole chunk (nothing partial is kept)
            print(f'chunk {lo}: attempt {attempt + 1} failed: {e!r}', file=sys.stderr, flush=True)
            time.sleep(60 * (attempt + 1))
    raise RuntimeError(f'chunk {lo} failed 4 times')


def load_meta(w):
    return read_json(os.path.join(w, 'meta.json'))


def cmd_yearends(o):
    rpc = R.RPC(o.rpc, o.cookie)
    ye = R.year_ends(rpc, o.end)
    m = {'chunk': CHUNK, 'end_height': o.end, 'end_hash': rpc.call([('getblockhash', [o.end])])[0], 'year_ends': ye}
    os.makedirs(o.out, exist_ok=True)
    write_json(os.path.join(o.out, 'meta.json'), m, indent=1)
    print(json.dumps({'end_height': o.end, 'years': len(ye)}))


def read_dump_outpoints(path):
    """the Core dump format exactly as pass113.read_dump reads it, keeping txid and output index for the multiset."""
    with open(path, 'rb') as f:
        head = f.read(51)
        assert head[:5] == b'utxo\xff', 'not a UTXO snapshot'
        base = head[11:43][::-1].hex()
        count = struct.unpack('<Q', head[43:51])[0]
        seen = 0
        while seen < count:
            txid = f.read(32)
            for _ in range(P._compact(f)):
                n = P._compact(f)
                code = P._varint(f)
                v = P.decompress_amount(P._varint(f))
                z = P._varint(f)
                f.read(20 if z in (0, 1) else 32 if z < 6 else z - 6)
                yield base, txid, n, v, code >> 1, code & 1
                seen += 1
        assert seen == count


def cmd_dumpread(o):
    m = load_meta(o.out)
    E = m['end_height']
    res = read_json(o.meta)
    assert res['base_height'] == E, f"dump base height {res['base_height']} is not the end height {E}"
    ye = {int(y): e for y, e in m['year_ends'].items()}
    acc, ex = P.Acc(ye), Extra()
    tot = 0
    t0 = time.time()
    for base, txid, n, v, c, cb in read_dump_outpoints(o.dump):
        assert base == m['end_hash'], 'dump is not at the end block'
        acc.interval(v, c, E, bool(cb))
        if cb:
            imm_interval(acc, ex, v, c, E)
        ex.ms = (ex.ms - oph(txid, n)) % MOD
        ex.n_dump += 1; tot += v
    assert ex.n_dump == res['coins_written'], 'coins read differ from the node count'
    write_json(os.path.join(o.out, 'unspent.json'), {'acc': P.to_json(acc), 'extra': ex.to_json(), 'dump_sats': tot,
                                                       'dump_coins': ex.n_dump, 'read_seconds': round(time.time() - t0)})
    print(json.dumps({'dump_coins': ex.n_dump, 'dump_sats': tot}))


def chunk_list(m):
    return [(lo, min(lo + m['chunk'], m['end_height'] + 1)) for lo in range(0, m['end_height'] + 1, m['chunk'])]


def cmd_scan(o):
    m = load_meta(o.out)
    ye = {int(y): e for y, e in m['year_ends'].items()}
    d = os.path.join(o.out, 'chunks'); os.makedirs(d, exist_ok=True)
    for lo, hi in chunk_list(m):                  # a chunk that does not read back whole is scanned again
        f = os.path.join(d, f'chunk_{lo}.json')
        if os.path.exists(f):
            try:
                c = read_json(f)
                assert (c['lo'], c['hi']) == (lo, hi)
            except Exception:
                print(f'chunk {lo}: unreadable, scanning it again', file=sys.stderr, flush=True)
                os.remove(f)
    todo = [(o.rpc, o.cookie, ye, lo, hi, os.path.join(d, f'chunk_{lo}.json'))
            for lo, hi in chunk_list(m) if not os.path.exists(os.path.join(d, f'chunk_{lo}.json'))]
    print(f'{len(todo)} chunks to scan, {len(chunk_list(m)) - len(todo)} already done', file=sys.stderr, flush=True)
    t0 = time.time()
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor
    # 'fork' explicitly: Python 3.14 changed the Linux default to 'forkserver' (workers would not see the parent's
    # settings, e.g. the test's fake node); the PC runs 3.14.
    with ProcessPoolExecutor(max_workers=o.workers, mp_context=multiprocessing.get_context('fork')) as pool:
        for k, lo in enumerate(pool.map(run_chunk, todo), 1):
            print(f'chunk {lo} done ({k}/{len(todo)}, {round((time.time() - t0) / 3600, 2)} h)', file=sys.stderr, flush=True)


def merged(w):
    m = load_meta(w)
    u = read_json(os.path.join(w, 'unspent.json'))
    acc, ex = P.from_json(u['acc']), Extra.from_json(u['extra'])
    for lo, hi in chunk_list(m):
        c = read_json(os.path.join(w, 'chunks', f'chunk_{lo}.json'))
        assert (c['lo'], c['hi']) == (lo, hi)
        acc.merge(P.from_json(c['acc'])); ex.merge(Extra.from_json(c['extra']))
    return m, u, acc, ex


def named_items(acc, ex):
    """per snapshot: UTXO total = subsidy claimed - genesis - unspendable outputs - BIP30-removed, exactly; unclaimed shown."""
    rows = []
    for Y, E in zip(acc.years, acc.his):
        claimed = sum(v for y, v in acc.rev.items() if y <= Y) - sum(v for y, v in acc.fees.items() if y <= Y)
        issued = sum(subsidy(h) for h in range(0, E + 1)) if E < 2_000_000 else None
        uns = sum(v for h, v in ex.unspendable.items() if h <= E)
        lost = sum(v for h, v in acc.lost.items() if h <= E)
        stock = sum(c[1] for k, c in acc.ye.items() if k[0] == Y)
        rows.append({'year': Y, 'end_height': E, 'utxo_total_sats': stock, 'subsidy_issued_sats': issued,
                     'subsidy_claimed_sats': claimed, 'unclaimed_subsidy_sats': issued - claimed,
                     'genesis_output_sats': GENESIS_SATS, 'unspendable_outputs_sats': uns, 'bip30_removed_sats': lost,
                     'residual': stock - (claimed - GENESIS_SATS - uns - lost)})
    return rows


def snapshot_accounting(acc, pub, rec):
    """protocol section 4, per snapshot: total UTXO value; of which immature coinbase (age under 100 blocks); mature;
    of which in suppressed cells (n<10, amounts kept); unexplained residual (must be 0)."""
    rows = []
    for r in rec:
        Y = r['year']
        tot = sum(c[1] for k, c in acc.ye.items() if k[0] == Y)
        imm = sum(c[1] for (y, b, a, cb), c in acc.ye.items() if y == Y and cb == 1 and a < P.age_class(IMMATURE))
        rows.append({'year': Y, 'end_height': r['end_height'], 'utxo_total_sats': tot, 'immature_coinbase_sats': imm,
                     'mature_sats': tot - imm, 'suppressed_cells_sats': pub['suppressed'].get(str(Y), {}).get('sats', 0),
                     'unexplained_residual_sats': r['residual']})
    return rows


def cmd_check(o):
    m, u, acc, ex = merged(o.out)
    E = m['end_height']
    rpc = R.RPC(o.rpc, o.cookie)
    end_hash_now = rpc.call([('getblockhash', [E])])[0]
    rec = acc.reconcile()
    pub = P.publish(acc)
    items = named_items(acc, ex)
    bip_ok = sorted((b['height'], b['overwrote_height'], b['value_sats'], b['txids_equal']) for b in ex.bip30) == BIP30_EXPECTED
    v = {'end_height': E, 'end_block_unchanged': end_hash_now == m['end_hash'],
         'blocks_scanned': sum(acc.blocks.values()), 'blocks_expected': E + 1,
         'reconciliation': rec, 'reconciliation_all_zero': all(r['residual'] == 0 for r in rec),
         'final_snapshot_equals_dump': rec[-1]['stock_sats'] == u['dump_sats'],
         'single_count': {'outputs_created': ex.n_created, 'inputs_spent': ex.n_spent, 'in_dump': ex.n_dump,
                          'removed_bip30': ex.n_removed_bip30, 'same_block_create_and_spend': ex.n_same_block,
                          'count_identity': ex.n_created == ex.n_spent + ex.n_dump + ex.n_removed_bip30,
                          'outpoint_multiset_zero': ex.ms == 0},
         'allocation_failures': acc.alloc_failures, 'bip30_events': ex.bip30, 'bip30_ok': bip_ok,
         'named_items': items, 'named_items_all_zero': all(r['residual'] == 0 for r in items),
         'publication_mismatch_years': P.publication_check(acc, pub),
         'zero_value_outputs': {'in_set_by_year_and_type': dict(ex.zero_inset),
                                'not_in_set_by_year_and_type': dict(ex.zero_unspendable)},
         'snapshot_accounting': snapshot_accounting(acc, pub, rec)}
    v['pass'] = bool(v['end_block_unchanged'] and v['blocks_scanned'] == v['blocks_expected'] and v['reconciliation_all_zero']
                     and v['final_snapshot_equals_dump'] and v['single_count']['count_identity']
                     and v['single_count']['outpoint_multiset_zero'] and acc.alloc_failures == 0 and bip_ok
                     and v['named_items_all_zero'] and not v['publication_mismatch_years'])
    write_json(os.path.join(o.out, 'publication_f113.json'), pub, indent=1)
    write_json(os.path.join(o.out, 'validation.json'), v, indent=1)       # written last: its presence means complete
    print(json.dumps({'pass': v['pass']}))


# ---- confirmatory analysis (run once, through the run gate) --------------------------------------------------------
def bootstrap(acc, Y, reps=10_000, seed=20261217, edge=P.PRIMARY, rows=100):
    """pass113.bootstrap with the same draws (same seed, same order of the random stream), drawn 100 replications at a
    time so memory stays small (one full year at once would need about 8 GB). test_full113 checks the two agree."""
    import numpy as np
    j = list(P.SMALL_EDGES).index(edge)
    k = P.SMALL_EDGES[edge]
    lo, hi = acc.los[acc.years.index(Y)], acc.his[acc.years.index(Y)]
    hs = list(range(lo, hi + 1))
    small = np.array([acc.blk.get(h, (0,) * 8)[j] for h in hs], dtype=float)
    allf = np.array([acc.blk.get(h, (0,) * 8)[3] for h in hs], dtype=float)
    t_small = sum(v for (y, b), v in acc.tw.items() if y == Y and 0 <= b < k)
    t_all = sum(v for (y, b), v in acc.tw.items() if y == Y)
    rng = np.random.default_rng(seed)
    out, done = [], 0
    while done < reps:
        n = min(rows, reps - done)
        idx = rng.integers(0, len(hs), size=(n, len(hs)))
        fs, fa = small[idx].sum(1), allf[idx].sum(1)
        ok = fa > 0
        out.append((fs[ok] / fa[ok]) / (t_small / t_all))
        done += n
    r = np.concatenate(out)
    return float(np.percentile(r, 5)), float(np.percentile(r, 50)), float(np.percentile(r, 95))


def tw_share(acc, Y, k, minus=None):
    t = collections.Counter({b: v for (y, b), v in acc.tw.items() if y == Y})
    if minus:
        for (y, b), v in minus.items():
            if y == Y:
                t[b] -= v
    small, allv = sum(v for b, v in t.items() if 0 <= b < k), sum(t.values())
    return small / allv if allv and small else None


def ye_share(acc, Y, k):
    small = sum(c[1] for (y, b, a, cb), c in acc.ye.items() if y == Y and 0 <= b < k)
    allv = sum(c[1] for (y, b, a, cb), c in acc.ye.items() if y == Y)
    return small / allv if allv and small else None


def fee_share(acc, Y, k, alloc='val', drop=()):
    fee = acc.fee_val if alloc == 'val' else acc.fee_eq
    if not drop:
        s = sum(v for (y, b), v in fee.items() if y == Y and 0 <= b < k)
        a = sum(v for (y, b), v in fee.items() if y == Y and b >= 0)
        return s / a if a else None
    j = list(P.SMALL_EDGES.values()).index(k)
    hs = [h for h in acc.blk if acc.years[acc.year_index(h)] == Y and h not in drop]
    s, a = sum(acc.blk[h][j] for h in hs), sum(acc.blk[h][3] for h in hs)
    return s / a if a else None


def div(a, b):
    return a / b if a is not None and b else None


def analyse(acc, ex, reps=10_000):
    k0 = P.SMALL_EDGES[P.PRIMARY]
    years = {}
    for Y in [y for y in ALL_YEARS if y in acc.years]:
        n_in = sum(v for (y, b), v in acc.n_spent.items() if y == Y and 0 <= b < k0)
        held = sum(c[0] for (y, b, a, cb), c in acc.ye.items() if y == Y and 0 <= b < k0)
        fee_pct = div(acc.fees[Y], acc.rev[Y])
        r = P.ratio(acc, Y)
        boot = bootstrap(acc, Y, reps=reps) if r is not None else (None, None, None)
        hs = sorted((h for h in acc.blk if acc.years[acc.year_index(h)] == Y), key=lambda h: -acc.blk[h][3])
        top1 = set(hs[:max(1, len(hs) // 100)])
        fy = acc.fees[Y]
        days = sorted((v for d_, v in ex.day_fee.items() if int(d_[:4]) == Y), reverse=True)
        sens = {
            'a_equal_input': div(fee_share(acc, Y, k0, 'eq'), tw_share(acc, Y, k0)),
            'b_immature_coinbase_excluded': div(fee_share(acc, Y, k0), tw_share(acc, Y, k0, ex.tw_imm)),
            'c_edge_below_0.001_btc': P.ratio(acc, Y, edge='lt1e5'),
            'c_edge_below_0.1_btc': P.ratio(acc, Y, edge='lt1e7'),
            'd_year_end_denominator': div(fee_share(acc, Y, k0), ye_share(acc, Y, k0)),
            'e_stress_top1pct_blocks_removed': div(fee_share(acc, Y, k0, drop=top1), tw_share(acc, Y, k0)),
        }
        eligible = bool(fee_pct is not None and fee_pct >= 0.01 and n_in >= 1000 and held >= 10_000)
        years[Y] = {
            'R': r, 'block_concentration_interval_5_50_95': boot, 'eligible': eligible,
            'fees_share_of_miner_revenue': fee_pct, 'primary_band_inputs_spent': n_in, 'primary_band_coins_held_year_end': held,
            'passes': bool(eligible and r is not None and r >= R_MIN and boot[0] is not None and boot[0] > LO_MIN),
            'sensitivities': sens,
            'concentration_shares_of_fees': {
                'top_1pct_blocks': div(sum(acc.blk[h][3] for h in hs[:max(1, len(hs) // 100)]), fy),
                'top_10_blocks': div(sum(acc.blk[h][3] for h in hs[:10]), fy),
                'top_100_blocks': div(sum(acc.blk[h][3] for h in hs[:100]), fy),
                'top_10_days': div(sum(days[:10]), fy),
                'top_100_transactions': div(sum(ex.top_tx.get(Y, [])), fy)},
            'descriptive_fee_share_5y_plus_coins': div(sum(v for (y, b, a), v in acc.fee_val_age.items() if y == Y and a >= len(P.AGE_EDGES)), fy),
            'partial_year': Y == acc.years[-1] and Y >= 2026, 'primary': Y in PRIMARY_YEARS}
    prim = [years[Y] for Y in PRIMARY_YEARS if Y in years]
    elig = [y for y in prim if y['eligible']]
    passes = sum(y['passes'] for y in prim)
    label = 'INCONCLUSIVE' if len(elig) < 4 else 'SUPPORTED' if passes >= 4 else 'INCONCLUSIVE' if passes >= 2 else 'NOT SUPPORTED'
    weak = [f'{Y} {s}' for Y in PRIMARY_YEARS if Y in years and years[Y]['eligible']
            for s, v in years[Y]['sensitivities'].items() if s[0] in 'abcd' and (v is None or v <= SENS_MIN)]
    divergence = [Y for Y in PRIMARY_YEARS if Y in years and years[Y]['eligible']
                  and (years[Y]['R'] is not None and years[Y]['R'] >= R_MIN) != ((years[Y]['sensitivities']['d_year_end_denominator'] or 0) >= R_MIN)]
    return {'protocol': 'protocols/pf113/PF113-protocol.md', 'primary_years': PRIMARY_YEARS, 'label': label,
            'primary_passes': passes, 'primary_eligible': len(elig),
            'sensitivity': 'HOLDS' if label == 'SUPPORTED' and not weak else 'WEAKENS' if weak else 'n/a',
            'weakening_causes': weak, 'divergence_primary_vs_year_end': divergence, 'years': years,
            'bootstrap': {'reps': reps, 'seed': 20261217, 'note': 'block-concentration sensitivity interval, never a sampling interval'}}


def cmd_analyse(o):
    m, u, acc, ex = merged(o.out)
    v = read_json(os.path.join(o.out, 'validation.json'))
    assert v['pass'], 'validation did not pass: no analysis'
    res = analyse(acc, ex)
    res['end_height'] = m['end_height']
    write_json(o.result, json.loads(json.dumps(res, default=str)), indent=1)
    print(json.dumps({'label': res['label'], 'passes': res['primary_passes'], 'eligible': res['primary_eligible'], 'sensitivity': res['sensitivity']}))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['yearends', 'dumpread', 'scan', 'check', 'analyse'])
    ap.add_argument('--rpc', default='http://127.0.0.1:8332'); ap.add_argument('--cookie')
    ap.add_argument('--end', type=int); ap.add_argument('--out', required=True)
    ap.add_argument('--dump'); ap.add_argument('--meta'); ap.add_argument('--workers', type=int, default=3)
    ap.add_argument('--result')
    o = ap.parse_args()
    {'yearends': cmd_yearends, 'dumpread': cmd_dumpread, 'scan': cmd_scan, 'check': cmd_check, 'analyse': cmd_analyse}[o.mode](o)

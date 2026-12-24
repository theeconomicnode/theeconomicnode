"""PF113 streaming pass (DRAFT code, not frozen, not run on the chain). stdlib only (numpy only in bootstrap()).

Implements protocols/pf113/PF113-protocol.md: time-weighted and year-end stock by value band (x age class), fee
attribution per spent input (value-weighted primary, equal-input sensitivity), reconciliation per year-end snapshot.

Input model (an adapter turns getblock verbosity 3 into this; tests use hand-made blocks):
  block = {'height': h, 'txs': [tx, ...]}   tx = {'coinbase': bool, 'vin': [{'value','height','coinbase'}], 'vout': [{'value','inset'}]}
  values in satoshis (int); 'inset' = the output enters the node's UTXO set (False: OP_RETURN, >10,000-byte scripts,
  genesis output). Block year = which (E_{Y-1}, E_Y] contains the height; year_ends = {Y: E_Y} comes from a header pass.
Alive convention (protocol 1): an output created in block c and spent in block s is alive at the end of block h for
c <= h < s (same-block create-and-spend: never alive); unspent at end height E: alive for c <= h <= E.
"""
import bisect, collections, struct

AGE_EDGES = [6, 100, 144, 1008, 4320, 26280, 52560, 105120, 262800]   # blocks; 100 = coinbase maturity, 144 = one day
NB = 12                                                               # value bands: b = digits-1 (b0 <10 sats ... b11)
SMALL_EDGES = {'lt1e5': 5, 'lt1e6': 6, 'lt1e7': 7}                    # bands 0..k-1 are 'below 10^k sats'
PRIMARY = 'lt1e6'                                                     # below 0.01 BTC


def band(v):
    return -1 if v <= 0 else min(len(str(v)) - 1, NB - 1)


def age_class(a):
    return bisect.bisect_right(AGE_EDGES, a)


class Acc:
    def __init__(self, year_ends):
        ys = sorted(year_ends.items())
        self.years = [y for y, _ in ys]
        self.his = [e for _, e in ys]
        self.los = [0] + [e + 1 for e in self.his[:-1]]
        self.fee_val = collections.Counter()      # (Y, band) -> sats, value-weighted
        self.fee_eq = collections.Counter()       # (Y, band) -> sats, equal-input
        self.fee_val_age = collections.Counter()  # (Y, band, age class at spend)
        self.n_spent = collections.Counter()      # (Y, band) -> inputs
        self.tw = collections.Counter()           # (Y, band) -> sats x blocks
        self.ye = collections.defaultdict(lambda: [0, 0])   # (Y, band, age class, coinbase) -> [n, sats] at E_Y
        self.rev = collections.Counter()          # Y -> coinbase output sats (subsidy + fees claimed)
        self.fees = collections.Counter()         # Y -> sum of transaction fees
        self.blocks = collections.Counter()       # Y -> blocks
        self.blk = {}                             # height -> (val<1e5, val<1e6, val<1e7, all, eq<1e5, eq<1e6, eq<1e7, all)
        self.created = collections.Counter()      # height -> sats entering the set
        self.spent = collections.Counter()        # height -> sats leaving the set
        self.alloc_failures = 0
        self.lost = collections.Counter()         # height -> sats of named exceptions (BIP30 overwritten coinbases)

    def year_index(self, h):
        return bisect.bisect_left(self.his, h)

    def interval(self, v, c, last, cb):
        """output alive at the end of blocks c..last (inclusive)."""
        if last < c or v <= 0:
            return
        b = band(v)
        i = self.year_index(c)
        while i < len(self.years) and self.los[i] <= last:
            lo, hi = max(c, self.los[i]), min(last, self.his[i])
            if hi >= lo:
                self.tw[(self.years[i], b)] += v * (hi - lo + 1)
            if c <= self.his[i] <= last:
                cell = self.ye[(self.years[i], b, age_class(self.his[i] - c), int(bool(cb)))]
                cell[0] += 1; cell[1] += v
            i += 1

    def add_block(self, blk):
        h = blk['height']
        Y = self.years[self.year_index(h)]
        self.blocks[Y] += 1
        bf = [0] * 8
        for tx in blk['txs']:
            out_sum = sum(o['value'] for o in tx['vout'])
            for o in tx['vout']:
                if o['inset']:
                    self.created[h] += o['value']
            if tx['coinbase']:
                self.rev[Y] += out_sum
                continue
            ins = tx['vin']
            in_sum = sum(i['value'] for i in ins)
            fee = in_sum - out_sum
            assert fee >= 0, f'negative fee at height {h}'
            self.fees[Y] += fee
            n = len(ins)
            share_v = [fee * i['value'] // in_sum if in_sum else 0 for i in ins]
            share_e = [fee // n] * n
            if in_sum:
                share_v[max(range(n), key=lambda k: ins[k]['value'])] += fee - sum(share_v)
            share_e[0] += fee - sum(share_e)
            if (in_sum and sum(share_v) != fee) or sum(share_e) != fee:
                self.alloc_failures += 1
            for k, i in enumerate(ins):
                v, c = i['value'], i['height']
                b = band(v)
                self.spent[h] += v
                self.n_spent[(Y, b)] += 1
                self.fee_val[(Y, b)] += share_v[k]
                self.fee_eq[(Y, b)] += share_e[k]
                self.fee_val_age[(Y, b, age_class(h - c))] += share_v[k]
                for j, kb in enumerate(SMALL_EDGES.values()):
                    if b < kb:
                        bf[j] += share_v[k]; bf[4 + j] += share_e[k]
                bf[3] += share_v[k]; bf[7] += share_e[k]
                self.interval(v, c, h - 1, bool(i['coinbase']))
        if bf[3] or bf[7]:
            self.blk[h] = tuple(bf)

    def finish_unspent(self, coins, E):
        """coins: iterable of (value, creation height, coinbase) from the UTXO dump at end height E."""
        n = tot = 0
        for v, c, cb in coins:
            self.interval(v, c, E, bool(cb)); n += 1; tot += v
        return n, tot

    def reconcile(self):
        """per year-end snapshot: stock built from intervals must equal chain-derived created - spent - named exceptions."""
        rows = []
        for Y, E in zip(self.years, self.his):
            ye_total = sum(c[1] for k, c in self.ye.items() if k[0] == Y)
            chain = sum(v for h, v in self.created.items() if h <= E) - sum(v for h, v in self.spent.items() if h <= E) \
                - sum(v for h, v in self.lost.items() if h <= E)
            rows.append({'year': Y, 'end_height': E, 'stock_sats': ye_total, 'chain_sats': chain, 'residual': ye_total - chain})
        return rows

    def merge(self, o):
        for name in ('fee_val', 'fee_eq', 'fee_val_age', 'n_spent', 'tw', 'rev', 'fees', 'blocks', 'created', 'spent', 'lost'):
            getattr(self, name).update(getattr(o, name))
        for k, c in o.ye.items():
            m = self.ye[k]; m[0] += c[0]; m[1] += c[1]
        self.blk.update(o.blk); self.alloc_failures += o.alloc_failures


_COUNTERS = ('fee_val', 'fee_eq', 'fee_val_age', 'n_spent', 'tw', 'rev', 'fees', 'blocks', 'created', 'spent', 'lost')


def to_json(acc):
    """chunk state (restartable). Tuple keys become 'a|b|c' strings."""
    d = {'year_ends': dict(zip(acc.years, acc.his)), 'alloc_failures': acc.alloc_failures,
         'ye': {'|'.join(map(str, k)): v for k, v in acc.ye.items()},
         'blk': {str(h): list(v) for h, v in acc.blk.items()}}
    for n in _COUNTERS:
        d[n] = {'|'.join(map(str, k)) if isinstance(k, tuple) else str(k): v for k, v in getattr(acc, n).items()}
    return d


def from_json(d):
    acc = Acc({int(y): e for y, e in d['year_ends'].items()})
    acc.alloc_failures = d['alloc_failures']
    key = lambda s: tuple(int(x) for x in s.split('|')) if '|' in s else int(s)
    for n in _COUNTERS:
        getattr(acc, n).update({key(k): v for k, v in d[n].items()})
    for k, v in d['ye'].items():
        acc.ye[key(k)] = list(v)
    acc.blk = {int(h): tuple(v) for h, v in d['blk'].items()}
    return acc


def publish(acc, min_n=10):
    """publication tables with suppression (protocol 2): a year-end cell with fewer than min_n coins has n and sats blanked,
    but its BTC is kept in a separate per-year 'suppressed' row, so reported + suppressed = total, exactly. Time-weighted
    cells are blanked when the year-end count of that value band is below min_n and carried the same way."""
    rows, sup, band_n = [], {}, collections.Counter()
    for (Y, b, ac, cb), (n, v) in acc.ye.items():
        band_n[(Y, b)] += n
    for (Y, b, ac, cb), (n, v) in sorted(acc.ye.items()):
        if n < min_n:
            s = sup.setdefault(Y, {'n': 0, 'sats': 0, 'tw': 0}); s['n'] += n; s['sats'] += v
            rows.append({'year': Y, 'band': b, 'age_class': ac, 'coinbase': cb, 'n': None, 'sats': None})
        else:
            rows.append({'year': Y, 'band': b, 'age_class': ac, 'coinbase': cb, 'n': n, 'sats': v})
    tw_rows = []
    for (Y, b), v in sorted(acc.tw.items()):
        if band_n[(Y, b)] < min_n:
            sup.setdefault(Y, {'n': 0, 'sats': 0, 'tw': 0})['tw'] += v
            tw_rows.append({'year': Y, 'band': b, 'sat_blocks': None})
        else:
            tw_rows.append({'year': Y, 'band': b, 'sat_blocks': v})
    return {'year_end_cells': rows, 'time_weighted_cells': tw_rows,
            'suppressed': {str(Y): v for Y, v in sup.items()}}


def publication_check(acc, pub):
    """reported + suppressed must equal the pass's own totals exactly, per year."""
    bad = []
    for Y in acc.years:
        ye_all = sum(v for (y, b, a, c), (n, v) in acc.ye.items() if y == Y)
        ye_rep = sum(r['sats'] for r in pub['year_end_cells'] if r['year'] == Y and r['sats'] is not None)
        ye_sup = pub['suppressed'].get(str(Y), {}).get('sats', 0)
        tw_all = sum(v for (y, b), v in acc.tw.items() if y == Y)
        tw_rep = sum(r['sat_blocks'] for r in pub['time_weighted_cells'] if r['year'] == Y and r['sat_blocks'] is not None)
        tw_sup = pub['suppressed'].get(str(Y), {}).get('tw', 0)
        if ye_rep + ye_sup != ye_all or tw_rep + tw_sup != tw_all:
            bad.append(Y)
    return bad


def ratio(acc, Y, edge=PRIMARY, alloc='val'):
    """R = (fee share of coins below the edge) / (share of the year's time-weighted stock below the edge)."""
    k = SMALL_EDGES[edge]
    fee = acc.fee_val if alloc == 'val' else acc.fee_eq
    f_small = sum(v for (y, b), v in fee.items() if y == Y and 0 <= b < k)
    f_all = sum(v for (y, b), v in fee.items() if y == Y and b >= 0)
    t_small = sum(v for (y, b), v in acc.tw.items() if y == Y and 0 <= b < k)
    t_all = sum(v for (y, b), v in acc.tw.items() if y == Y)
    if not f_all or not t_all or not t_small:
        return None
    return (f_small / f_all) / (t_small / t_all)


def bootstrap(acc, Y, reps=10000, seed=20261217, edge=PRIMARY):
    """block-concentration sensitivity interval (NOT a sampling interval): resample the year's blocks, denominator fixed."""
    import numpy as np
    j = list(SMALL_EDGES).index(edge)
    k = SMALL_EDGES[edge]
    lo, hi = acc.los[acc.years.index(Y)], acc.his[acc.years.index(Y)]
    hs = [h for h in range(lo, hi + 1)]
    small = np.array([acc.blk.get(h, (0,) * 8)[j] for h in hs], dtype=float)
    allf = np.array([acc.blk.get(h, (0,) * 8)[3] for h in hs], dtype=float)
    t_small = sum(v for (y, b), v in acc.tw.items() if y == Y and 0 <= b < k)
    t_all = sum(v for (y, b), v in acc.tw.items() if y == Y)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(hs), size=(reps, len(hs)))
    fs, fa = small[idx].sum(1), allf[idx].sum(1)
    ok = fa > 0
    r = (fs[ok] / fa[ok]) / (t_small / t_all)
    return float(np.percentile(r, 5)), float(np.percentile(r, 50)), float(np.percentile(r, 95))


# ---- UTXO dump reader (Core dumptxoutset format) -------------------------------------------------------------------
def _varint(f):
    n = 0
    while True:
        c = f.read(1)[0]
        n = (n << 7) | (c & 0x7F)
        if c & 0x80:
            n += 1
        else:
            return n


def _compact(f):
    c = f.read(1)[0]
    if c < 253: return c
    if c == 253: return struct.unpack('<H', f.read(2))[0]
    if c == 254: return struct.unpack('<I', f.read(4))[0]
    return struct.unpack('<Q', f.read(8))[0]


def decompress_amount(x):
    if x == 0: return 0
    x -= 1
    e = x % 10; x //= 10
    if e < 9:
        d = x % 9 + 1; x //= 9; n = x * 10 + d
    else:
        n = x + 1
    return n * 10 ** e


def read_dump(path):
    """yields (value sats, creation height, coinbase); returns metadata through the first yield-free header read."""
    with open(path, 'rb') as f:
        head = f.read(51)
        assert head[:5] == b'utxo\xff', 'not a UTXO snapshot'
        count = struct.unpack('<Q', head[43:51])[0]
        seen = 0
        while seen < count:
            f.read(32)
            for _ in range(_compact(f)):
                _compact(f)
                code = _varint(f)
                v = decompress_amount(_varint(f))
                z = _varint(f)
                f.read(20 if z in (0, 1) else 32 if z < 6 else z - 6)
                yield v, code >> 1, code & 1
                seen += 1
        assert seen == count

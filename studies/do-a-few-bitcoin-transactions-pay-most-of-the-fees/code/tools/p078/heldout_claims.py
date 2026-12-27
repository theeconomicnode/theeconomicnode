#!/usr/bin/env python3
# study: 78
"""heldout_claims.py: the #78 held-out analysis (design note v7, explore/p078/17-...). NOT frozen and NOT run on any held-out data yet.

  python3 -I tools/p078/heldout_claims.py --table W --reference tools/p078/reference.json --out OUT [--boot 200] [--min-tx 2000]

Reads the kept raw-fields table W (parts/part_*.zip written by tools/kept/kept_scan.py), keeps non-coinbase transactions of
2016-2025 before the cutoff, and scores the claims on the held-out 99% only (txs/in_sample == 0). Order of work and output:
  1. diagnostic_4b.json  partition diagnostic, discovery 1% (in_sample == 1) against held-out. A DIAGNOSTIC, not proof of
                         independence. A material discrepancy stops the run (exit 3) before any claim is scored.
  2. claims_records.jsonl  one machine-readable record per claim and year, written as soon as it is computed, in this order:
                         C1 (primary), C2a, C2b, C4a, then the descriptive C3, C4b, C5.
  3. summary.json        overall C1 rule, every recorded error, hashes of this script, claims.py and the reference file.
Fail-soft (process/freeze-readiness.md section 2): a measure that is undefined for a year (empty or zero window, too few
transactions or days, a class missing) writes {"status": "error", "reason": ...} with NO pass field and the run carries on;
an undefined value is never counted as pass or fail, and one failing measure never changes another's result.
Output is aggregates only; counts of 1-9 are blanked. The claims themselves are computed by the pure functions of
explore/p078/analysis/claims.py (the C3 reweighting runs on a (fee, class, count) table, which is the same calculation with
tied transactions merged; test_heldout_claims.py checks the two agree). A run writes into a NEW output directory (it refuses one that already holds an output set).
Stdlib and numpy only.
"""
import argparse, datetime as dt, glob, hashlib, json, math, os, sys, time, zipfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CLAIMS_PATH = os.path.join(ROOT, 'explore', 'p078', 'analysis')
sys.path.insert(0, CLAIMS_PATH)
import claims as C

YEARS = list(range(2016, 2026))
CUTOFF = '2025-12-18'
CLASSES = ['inscription', 'batch', 'consolidation', 'simple1', 'simple', 'multi_in', 'other']    # code = index (as qf078_07)
BURST, CALM = [2018, 2023, 2024], [2016, 2017, 2022, 2025]
HALVINGS = {2016: 420000, 2020: 630000, 2024: 840000}                                            # block heights
MIN_TX, MIN_DAYS, BOOT, PERM, SEED = 2000, 30, 200, 200, 78
# 4B stop rules, PROPOSED (a diagnostic is not a test of independence; these only decide whether to stop for review)
DIAG = {'count_share_lo': 0.0095, 'count_share_hi': 0.0105, 'z_stop': 5.0, 'day_min_tx': 2000}
TAP_SCRIPT = 2
# column layout of the kept table, copied from kept_scan.py (test_heldout_claims.py checks it still matches)
DT = {'I': '<u4', 'Q': '<u8', 'H': '<u2', 'B': 'u1'}
NEED = {'blocks': {'height': 'I', 'time': 'I'},
        'txs': {'height': 'I', 'pos': 'I', 'weight': 'I', 'n_in': 'I', 'n_out': 'I', 'fee': 'Q', 'n_tr_330_546': 'H', 'in_sample': 'B'},
        'ins': {'height': 'I', 'pos': 'I', 'tap_path': 'B'}}


class Undefined(Exception):
    """A value that cannot be defined for this year or window: recorded as an error, never as pass or fail."""


def blank(n):
    return None if 1 <= int(n) <= 9 else int(n)


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def dump(obj, path, **kw):
    with open(path, 'w') as f:
        json.dump(obj, f, indent=1, default=_j, **kw)


def finite(x, what):
    if x is None or not math.isfinite(x):
        raise Undefined(f'{what} is undefined')
    return x


# ------------------------------------------------------------------ reader
def classify(n_in, n_out, inscription):
    """Seven construction classes, rules and order as qf078_07 cons_of (code = index in CLASSES)."""
    k = np.full(len(n_in), 6, np.uint8)                                   # other
    k[(n_out == 2) & (n_in >= 3)] = 5                                     # multi_in
    k[(n_out <= 2) & (n_in == 2)] = 4                                     # simple
    k[(n_out <= 2) & (n_in == 1)] = 3                                     # simple1
    k[(n_out == 1) & (n_in >= 3)] = 2                                     # consolidation
    k[n_out >= 10] = 1                                                    # batch
    k[inscription] = 0                                                    # inscription (script-path input or Taproot 330/546-sat output)
    return k


def _col(z, kind, name, code):
    return np.frombuffer(z.read(f'{kind}/{name}'), dtype=DT[code])


class Table:
    """Reads the parts once and keeps per (year, partition) arrays: fee (f8), vsize (f4), class (u1), day-number (i4)."""
    def __init__(self, cutoff=CUTOFF, years=YEARS, partitions=(0, 1)):
        self.years = list(years); self.parts = tuple(partitions)
        self.cut = int(dt.datetime.fromisoformat(cutoff).replace(tzinfo=dt.timezone.utc).timestamp())
        self.start = int(dt.datetime(self.years[0], 1, 1, tzinfo=dt.timezone.utc).timestamp())
        self.chunks = {(y, p): [[], [], [], []] for y in self.years for p in (0, 1)}
        self.cache = {}
        self.days = {(y, p): set() for y in self.years for p in (0, 1)}
        self.blocks_with_tx = {(y, p): 0 for y in self.years for p in (0, 1)}
        self.block_time = {}                                  # halving heights only
        self.stats = {'parts': 0, 'tx_rows': 0, 'tx_without_block_time': 0, 'tx_at_or_after_cutoff': 0, 'tx_before_first_year': 0,
                      'tx_bad_in_sample_flag': 0, 'coinbase_excluded': 0, 'ins_missing': 0}

    def add_part(self, path):
        S = self.stats
        with zipfile.ZipFile(path) as z:
            names = set(z.namelist())
            for kind, cols in NEED.items():
                if kind == 'ins':
                    continue
                for c in cols:
                    if f'{kind}/{c}' not in names:
                        raise KeyError(f'{os.path.basename(path)}: missing column {kind}/{c}')
            bh, bt = _col(z, 'blocks', 'height', 'I'), _col(z, 'blocks', 'time', 'I')
            for h in HALVINGS.values():
                w = np.nonzero(bh == h)[0]
                if len(w):
                    self.block_time[h] = int(bt[w[0]])
            T = {c: _col(z, 'txs', c, code) for c, code in NEED['txs'].items()}
            ins_ok = all(f'ins/{c}' in names for c in NEED['ins'])
            ins = {c: _col(z, 'ins', c, code) for c, code in NEED['ins'].items()} if ins_ok else None
        if self.parts == (1,):                  # rehearsal: held-out rows are dropped here, before any count or computation (the column bytes are read, as a column is one block)
            keep = T['in_sample'] == 1; T = {c: a[keep] for c, a in T.items()}
        n = len(T['height']); S['parts'] += 1; S['tx_rows'] += n
        if len(bh):
            S['height_min'] = int(bh.min()) if 'height_min' not in S else min(S['height_min'], int(bh.min())); S['height_max'] = max(S.get('height_max', 0), int(bh.max()))
        if n == 0:
            return
        o = np.argsort(bh, kind='stable'); bh, bt = bh[o], bt[o]
        i = np.clip(np.searchsorted(bh, T['height']), 0, max(len(bh) - 1, 0))
        known = (bh[i] == T['height']) if len(bh) else np.zeros(n, bool)
        t = np.where(known, bt[i] if len(bh) else 0, 0).astype(np.int64)
        cb = T['pos'] == 0
        S['coinbase_excluded'] += int(cb.sum()); S['tx_without_block_time'] += int((~known & ~cb).sum())
        live = known & ~cb
        S['tx_at_or_after_cutoff'] += int((live & (t >= self.cut)).sum()); S['tx_before_first_year'] += int((live & (t < self.start)).sum())
        live &= (t < self.cut) & (t >= self.start)
        flag = T['in_sample']; S['tx_bad_in_sample_flag'] += int((live & (flag > 1)).sum()); live &= flag <= 1
        if not live.any():
            return
        absday = (t // 86400).astype(np.int32)
        yr = absday.astype('datetime64[D]').astype('datetime64[Y]').astype(int) + 1970
        if ins is not None:
            tk = (ins['tap_path'] == TAP_SCRIPT)
            key_in = np.unique((ins['height'][tk].astype(np.int64) << 32) | ins['pos'][tk].astype(np.int64))
            insc = np.isin((T['height'].astype(np.int64) << 32) | T['pos'].astype(np.int64), key_in) | (T['n_tr_330_546'] > 0)
        else:
            S['ins_missing'] += 1; insc = T['n_tr_330_546'] > 0
        cls = classify(T['n_in'], T['n_out'], insc)
        vs = np.ceil(T['weight'].astype(np.float64) / 4).astype(np.float32)
        for y in self.years:
            for p in self.parts:
                s = live & (yr == y) & (flag == p)
                if not s.any():
                    continue
                c = self.chunks[(y, p)]
                c[0].append(T['fee'][s].astype(np.float64)); c[1].append(vs[s]); c[2].append(cls[s]); c[3].append(absday[s])
                self.days[(y, p)].update(np.unique(absday[s]).tolist()); self.blocks_with_tx[(y, p)] += len(np.unique(T['height'][s]))

    def read(self, table_dir):
        files = sorted(glob.glob(os.path.join(table_dir, 'parts', 'part_*.zip')))
        if not files:
            raise FileNotFoundError('no parts/part_*.zip under the table directory')
        for f in files:
            self.add_part(f)
        return self

    def year(self, y, p=0):
        """The year's arrays, concatenated once; the per-part chunks are freed so each year is held in memory once."""
        if (y, p) not in self.cache:
            c = self.chunks[(y, p)]
            self.cache[(y, p)] = (np.zeros(0), np.zeros(0, np.float32), np.zeros(0, np.uint8), np.zeros(0, np.int32)) if not c[0] else tuple(np.concatenate(a) for a in c)
            self.chunks[(y, p)] = [[], [], [], []]
        return self.cache[(y, p)]


def doy(y, absday):
    return (absday - int(np.datetime64(f'{y}-01-01', 'D').astype(int))).astype(float)


# ------------------------------------------------------------------ 4B partition diagnostic
def diagnostic_4b(tab, min_tx=MIN_TX):
    rows, stops = [], []
    for y in tab.years:
        h, d = tab.year(y, 0), tab.year(y, 1)
        nh, nd = len(h[0]), len(d[0]); r = {'year': y, 'n_heldout': blank(nh), 'n_discovery': blank(nd), 'checks': {}}
        if nh < min_tx:                         # an undefined year is an error row, not a stop: its claims will be recorded as errors and the other years go on
            r['status'] = 'error'; r['reason'] = 'too few held-out transactions to compare (below the minimum)'
            rows.append(r); continue
        if nd == 0:
            r['status'] = 'error'; r['reason'] = 'no discovery transactions for this year'; r['checks']['count_share_in_band'] = False
            rows.append(r); stops.append(f'{y}: no discovery transactions'); continue
        share = nd / (nh + nd); r['discovery_count_share'] = share
        r['checks']['count_share_in_band'] = bool(DIAG['count_share_lo'] <= share <= DIAG['count_share_hi'])
        r['total_fee_sats'] = {'heldout': float(h[0].sum()), 'discovery': float(d[0].sum())}
        rate = lambda a: (a[0] / a[1])[(a[0] > 0) & (a[1] > 0)]
        r['median_vsize'] = {'heldout': float(np.median(h[1])), 'discovery': float(np.median(d[1]))}
        rh, rd = rate(h), rate(d)
        r['median_fee_rate'] = {'heldout': float(np.median(rh)) if len(rh) else None, 'discovery': float(np.median(rd)) if len(rd) else None}
        for name, ah, ad in (('fee', h[0], d[0]), ('vsize', h[1].astype(float), d[1].astype(float)), ('fee_rate', rh, rd)):
            if len(ah) == 0 or len(ad) == 0:
                continue
            m = float(np.median(ah)); sh = (ah > m) + 0.5 * (ah == m); p0 = float(sh.mean()); sd = float(sh.std())
            p = float(((ad > m) + 0.5 * (ad == m)).mean())      # robust to heavy tails and ties: the discovery rows' mid-rank share above the held-out median, against the held-out's own
            z = (p - p0) / (sd / math.sqrt(len(ad))) if sd > 0 else 0.0
            r[f'{name}_discovery_share_above_heldout_median'] = {'value': p, 'z': z}
            r['checks'][f'{name}_median_z_within_{DIAG["z_stop"]:g}'] = abs(z) <= DIAG['z_stop']
        cs = {}
        for k, c in enumerate(CLASSES):
            a, b = int((h[2] == k).sum()), int((d[2] == k).sum())
            ph, pd_ = a / nh, b / nd; pp = (a + b) / (nh + nd)
            se = math.sqrt(pp * (1 - pp) * (1 / nh + 1 / nd)); z = (pd_ - ph) / se if se > 0 else None
            cs[c] = {'heldout_count': blank(a), 'discovery_count': blank(b), 'heldout_share': ph, 'discovery_share': pd_, 'z': z}
            r['checks'][f'class_{c}_z_within_{DIAG["z_stop"]:g}'] = (z is None) or abs(z) <= DIAG['z_stop']
        r['class_shares'] = cs
        dh, dd = len(tab.days[(y, 0)]), len(tab.days[(y, 1)])
        r['days_covered'] = {'heldout': dh, 'discovery': dd}; r['blocks_with_transactions'] = {'heldout': blank(tab.blocks_with_tx[(y, 0)]), 'discovery': blank(tab.blocks_with_tx[(y, 1)])}
        uh, ch = np.unique(h[3], return_counts=True); gone = ~np.isin(uh, d[3])      # a busy held-out day (expected >= 20 discovery rows) with none
        r['checks']['discovery_covers_busy_heldout_days'] = bool(not (gone & (ch >= DIAG['day_min_tx'])).any())
        r['status'] = 'ok'
        for k, v in r['checks'].items():
            if not v:
                stops.append(f'{y}: {k}')
        rows.append(r)
    for k, why in (('tx_bad_in_sample_flag', 'transactions with an in_sample value other than 0 or 1'), ('tx_without_block_time', 'transactions whose block is not in the table'),
                   ('ins_missing', 'parts without the inputs columns (the inscription class would be incomplete)')):
        if tab.stats[k]:
            stops.append(f'some {why}')
    return {'what': 'PARTITION DIAGNOSTIC (not proof of independence: a hash rule is deterministic, not an independent draw)',
            'thresholds_proposed': DIAG, 'years': rows, 'table_stats': {k: blank(v) for k, v in tab.stats.items()}, 'material_discrepancy': bool(stops), 'stop_reasons': stops}


# ------------------------------------------------------------------ claim records (every function raises Undefined, never returns NaN)
def need_year(h, y, min_tx):
    if len(h[0]) == 0:
        raise Undefined(f'empty window: no held-out transactions in {y}')
    if len(h[0]) < min_tx:
        raise Undefined(f'too few held-out transactions in {y} ({len(h[0])} < {min_tx})')
    if h[0].sum() <= 0:
        raise Undefined(f'zero window: total fees are zero in {y}')


def rec_c1(y, h, ref, min_tx):
    need_year(h, y, min_tx); out = []
    for meas, frac in (('top10', .10), ('top1', .01)):
        try:                                     # one measure failing never removes the other's record
            r = ref['c1'][str(y)][meas]
            s, k = C.share_top(h[0], frac); finite(s, f'{meas} share')
            rec = C.c1_record(y, meas, s, r['share'], C.C1_MARGIN[meas], r.get('lo'), r.get('hi'))
            rec.update(realised_group_size=blank(k), n_tx=blank(len(h[0]))); out.append(rec)
        except Exception as e:
            out.append({'claim': 'C1', 'scope': y, 'measure': meas, 'status': 'error', 'reason': f'{type(e).__name__}: {e}'})
    return out


def rec_c2a(y, h, ref, min_tx):
    need_year(h, y, min_tx)
    num, den, ratio, k = C.size_ratio(h[0], h[1].astype(float), .001)
    if den <= 0:
        raise Undefined('median vsize of all transactions is zero')
    rec = C.c2a_record(y, num, den, finite(ratio, 'size ratio'), ref['c2a'][str(y)]); rec['realised_group_size'] = blank(k)
    return [rec]


def rec_c2b(y, h, ref, min_tx):
    need_year(h, y, min_tx)
    s, k, ex = C.rate_share_top(h[0], h[1].astype(float), .01)
    if k == 0:
        raise Undefined('no transaction with both a positive fee and a positive vsize')
    rec = C.c2b_record(y, finite(s, 'top-1% rate share'), ref['c2b'][str(y)]); rec.update(realised_group_size=blank(k), excluded_zero_fee_or_vsize=blank(ex))
    return [rec]


def rec_c4a(y, h, ref, min_tx, min_days=MIN_DAYS):
    need_year(h, y, min_tx)
    d = doy(y, h[3]); s, nd, incl = C.day_share(h[0], d, .10)
    if nd < min_days:
        raise Undefined(f'too few observed days in {y} ({nd} < {min_days})')
    finite(s, 'top-10% day share')
    if y in BURST or y in CALM:
        rec = C.c4a_record(y, s, 'burst' if y in BURST else 'calm')
    else:
        rec = {'claim': 'C4a', 'year': y, 'group': 'reported, not tested', 'estimate': s}
    rec.update(days_used=nd, fees_on_included_days=incl)      # transactions with no block time never reach a year (table_stats)
    return [rec]


def compress(fee, cls):
    """(fee, class) table with counts: tied transactions merged (their order never matters to the weighted share)."""
    key = fee.astype(np.uint64) * np.uint64(8) + cls.astype(np.uint64)
    u, n = np.unique(key, return_counts=True)
    return (u // np.uint64(8)).astype(float), (u % np.uint64(8)).astype(np.uint8), n.astype(float)


def reweighted(f, c, n, mix_target, classes=range(len(CLASSES))):
    """C.reweighted_share on a compressed table. None when a class with target share > 0 has no source transactions."""
    cnt = np.bincount(c, weights=n, minlength=len(CLASSES))
    for k in classes:
        if mix_target[k] > 0 and cnt[k] == 0:
            return None
    per = np.array([mix_target[k] / cnt[k] if cnt[k] else 0.0 for k in range(len(CLASSES))])
    return C.weighted_top_share(f, per[c] * n, .10)


def mix_of(c, n):
    t = np.bincount(c, weights=n, minlength=len(CLASSES)); return t / t.sum()


def comp_pair(fa, ca, na, fb, cb, nb, SA, SB):
    ab = reweighted(fa, ca, na, mix_of(cb, nb)); ba = reweighted(fb, cb, nb, mix_of(ca, na))
    return (None if ab is None else ab - SA), (None if ba is None else SB - ba)


def ci(xs):
    xs = np.array([x for x in xs if x is not None and np.isfinite(x)], float)
    return (None, None) if len(xs) < 20 else (float(np.percentile(xs, 2.5)), float(np.percentile(xs, 97.5)))


def rec_c3(Yc, boot, seed=SEED):
    """Yc: year -> (fee, cls, compressed table). Descriptive; one record per pair, computable or not, with the reason."""
    out, ys = [], sorted(Yc)
    def wts(y, j):                      # replicate j of year y: seeded, so it is regenerated on demand instead of stored (memory)
        return np.random.default_rng([seed, y, j]).poisson(Yc[y][2][2])
    SW = {y: [(lambda w: C.weighted_top_share(Yc[y][2][0], w.astype(float), .10) if w.sum() > 0 else None)(wts(y, j)) for j in range(boot)] for y in ys} if boot else {}
    S = {y: C.weighted_top_share(Yc[y][2][0], Yc[y][2][2], .10) for y in ys}      # base-year share on the fractional-cut rule (counts as weights), the same rule as the counterfactual and the bootstrap; C1 keeps ties included
    for i, a in enumerate(ys):
        for b in ys[i + 1:]:
            try:
                fa, ca, na = Yc[a][2]; fb, cb, nb = Yc[b][2]
                fwd, bwd = comp_pair(fa, ca, na, fb, cb, nb, S[a], S[b])
                comp = fwd is not None and bwd is not None
                reason = None
                if not comp:
                    miss = [CLASSES[k] for k in range(len(CLASSES)) if (np.bincount(ca, weights=na, minlength=7)[k] == 0 and mix_of(cb, nb)[k] > 0)
                            or (np.bincount(cb, weights=nb, minlength=7)[k] == 0 and mix_of(ca, na)[k] > 0)]
                    reason = 'class absent in one year of the pair: ' + ', '.join(miss)
                lof = hif = lob = hib = None
                if comp and boot:
                    bf, bb = [], []
                    for j in range(boot):
                        wa, wb = wts(a, j), wts(b, j)
                        if wa.sum() == 0 or wb.sum() == 0 or SW[a][j] is None or SW[b][j] is None:
                            continue
                        f2, b2 = comp_pair(fa, ca, wa.astype(float), fb, cb, wb.astype(float), SW[a][j], SW[b][j])
                        bf.append(f2); bb.append(b2)
                    lof, hif = ci(bf); lob, hib = ci(bb)
                r = C.c3_record((a, b), fwd, bwd, comp, lof, hif, lob, hib); r['reason_not_computable'] = reason
                out.append(r)
            except Exception as e:
                out.append({'claim': 'C3', 'status': 'error', 'pair': (a, b), 'reason': f'{type(e).__name__}: {e}'})
    return out


# ---- C4b: persistence (functions follow qf078_07: runs_of, persist_stats, lag1, trend_of, all_persist, null_persist)
def runs_of(top):
    if not top.any():
        return []
    d = np.diff(np.concatenate(([0], top.astype(np.int8), [0]))); s, e = np.where(d == 1)[0], np.where(d == -1)[0]
    return (e - s).tolist()


def persist_stats(score, obs, min_days=MIN_DAYS):
    use = np.isfinite(score) & obs; n = int(use.sum())
    if n < min_days:
        return None
    vals = np.sort(score[use])[::-1]; cut = vals[max(1, int(round(n * .1))) - 1]; top = use & (score >= cut)
    nxt = top[:-1] & obs[1:]; rs = runs_of(top)
    return {'top_days': int(top.sum()), 'next_also_top': float(top[1:][nxt].mean()) if nxt.any() else None,
            'median_run': float(np.median(rs)) if rs else None, 'longest_run': float(max(rs)) if rs else None}


def trend_of(x, win):
    h = (win - 1) // 2; ok = np.isfinite(x)
    c = np.concatenate(([0.0], np.cumsum(np.where(ok, x, 0.0)))); k = np.concatenate(([0], np.cumsum(ok.astype(np.int64))))
    n = len(x); lo = np.clip(np.arange(n) - h, 0, n); hi = np.clip(np.arange(n) + h + 1, 0, n); cnt = k[hi] - k[lo]
    with np.errstate(invalid='ignore', divide='ignore'):
        return np.where(cnt > 0, (c[hi] - c[lo]) / cnt, np.nan)


def persistence(sums, obs, win=91, min_days=MIN_DAYS):
    raw = persist_stats(np.where(obs, sums, np.nan), obs, min_days)
    if raw is None:
        return None
    lg = np.log(np.where(obs & (sums > 0), sums, np.nan)); resid = lg - trend_of(lg, win)
    return {'raw': raw, f'det{win}': persist_stats(resid, obs, min_days)}


def null_persistence(sums, obs, rng, perm, win=91, min_days=MIN_DAYS):
    lg = np.log(np.where(obs & (sums > 0), sums, np.nan)); tr = trend_of(lg, win); resid = lg - tr
    idx = np.where(np.isfinite(resid))[0]; res = []
    for _ in range(perm):
        x = np.full(lg.shape, np.nan); x[idx] = tr[idx] + rng.permutation(resid[idx])
        p = persist_stats(x, np.isfinite(x), min_days)
        if p is not None:
            res.append(p)
    return res


def rec_c4b(y, h, boot, perm, seed=SEED, min_days=MIN_DAYS):
    if len(h[0]) == 0:
        raise Undefined(f'empty window: no held-out transactions in {y}')
    if h[0].sum() <= 0:
        raise Undefined(f'zero window: total fees are zero in {y}')
    d = doy(y, h[3]).astype(int); n = int(d.max()) + 1
    sums = np.bincount(d, weights=h[0], minlength=n); sq = np.bincount(d, weights=h[0] ** 2, minlength=n)
    obs = np.bincount(d, minlength=n) > 0
    p = persistence(sums, obs, 91, min_days)
    if p is None or p['det91'] is None:
        raise Undefined(f'too few observed days for persistence in {y} ({int(obs.sum())} < {min_days})')
    rng = np.random.default_rng(seed + y); bs = {'raw': [], 'det91': []}
    out = []
    for _ in range(boot):                     # Poisson-weight bootstrap of day sums: mean sums, variance sum of squared fees (normal approximation)
        s2 = np.maximum(sums + rng.normal(0, 1, n) * np.sqrt(sq), 0.0)
        q = persistence(s2, obs, 91, min_days)
        if q is not None and q['det91'] is not None:
            bs['raw'].append(q['raw']['next_also_top']); bs['det91'].append(q['det91']['next_also_top'])
    for v in ('raw', 'det91'):
        lo, hi = ci(bs[v]); out.append({'claim': 'C4b', 'status': 'descriptive', 'year': y, 'variant': v, **p[v], 'interval_next_also_top': [lo, hi],
                                       'observed_days': int(obs.sum())})
    try:                                          # the null model failing leaves the raw and detrended records in place
        nl = null_persistence(sums, obs, rng, perm, 91, min_days)
        xs = [q['next_also_top'] for q in nl if q['next_also_top'] is not None]
        lo, hi = ci(xs)
        out.append({'claim': 'C4b', 'status': 'descriptive', 'year': y, 'variant': 'null91', 'next_also_top': float(np.mean(xs)) if xs else None,
                    'interval_next_also_top': [lo, hi], 'observed_days': int(obs.sum()), 'shuffles': len(xs)})
    except Exception as e:
        out.append({'claim': 'C4b', 'scope': y, 'variant': 'null91', 'status': 'error', 'reason': f'{type(e).__name__}: {e}'})
    return out


def rec_c5(tab_year, halving_block_time, boot, seed=SEED):
    """Top-10% fee share in the 365 days before and 365 days after each halving block's UTC date (descriptive)."""
    out = []
    for hy, hh in HALVINGS.items():
        try:
            if hh not in halving_block_time:
                raise Undefined(f'halving block {hh} not found in the table')
            hd = halving_block_time[hh] // 86400
            first = int(np.datetime64(f'{YEARS[0]}-01-01', 'D').astype(int)); last = int(np.datetime64(f'{YEARS[-1]}-12-31', 'D').astype(int))
            if hd - 365 < first or hd + 364 > last:
                out.append({'claim': 'C5', 'status': 'not_applicable', 'halving_year': hy, 'reason': 'the 365 days before or after this halving fall outside the 2016-2025 population (designed gap, not a failure)'})
                continue
            for yy in sorted({int(np.datetime64(x, 'D').astype('datetime64[Y]').astype(int)) + 1970 for x in (hd - 365, hd + 364)}):
                if len(tab_year(yy)[0]) == 0:
                    raise Undefined(f'empty window: no held-out transactions in {yy}, inside the halving window')
            parts = {'before': [], 'after': []}
            for y in YEARS:
                f, _, _, dday = tab_year(y)
                if len(f) == 0:
                    continue
                for nm, lo, hi in (('before', hd - 365, hd - 1), ('after', hd, hd + 364)):
                    m = (dday >= lo) & (dday <= hi)
                    if m.any():
                        parts[nm].append(f[m])
            if not parts['before'] or not parts['after']:
                raise Undefined('empty window before or after the halving')
            b, a = np.concatenate(parts['before']), np.concatenate(parts['after'])
            sb, kb = C.share_top(b, .10); sa, ka = C.share_top(a, .10)
            finite(sb, 'share before'); finite(sa, 'share after')
            lo = hi = None
            if boot:
                rng = np.random.default_rng(seed + hh); ds = []
                ub, nb = np.unique(b, return_counts=True); ua, na = np.unique(a, return_counts=True)
                for _ in range(boot):
                    wb, wa = rng.poisson(nb).astype(float), rng.poisson(na).astype(float)
                    if wb.sum() and wa.sum():
                        ds.append(C.weighted_top_share(ua, wa) - C.weighted_top_share(ub, wb))
                lo, hi = ci(ds)
            out.append({'claim': 'C5', 'status': 'descriptive', 'halving_year': hy, 'share_before': sb, 'share_after': sa, 'change': sa - sb,
                        'interval_change': [lo, hi], 'n_before': blank(len(b)), 'n_after': blank(len(a))})
        except Exception as e:
            out.append({'claim': 'C5', 'status': 'error', 'halving_year': hy, 'reason': f'{type(e).__name__}: {e}'})
    return out


# ------------------------------------------------------------------ run
class Writer:
    def __init__(self, out):
        os.makedirs(out, exist_ok=True); self.out = out; self.f = open(os.path.join(out, 'claims_records.jsonl'), 'w'); self.records = []

    def add(self, recs):
        for r in recs:
            self.records.append(r); self.f.write(json.dumps(r, default=_j) + '\n')
        self.f.flush(); os.fsync(self.f.fileno())

    def close(self):
        self.f.close()


def _j(o):
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.floating,)): return float(o)
    if isinstance(o, (np.bool_,)): return bool(o)
    raise TypeError(type(o))


def guarded(W, claim, scope, fn):
    """Run one measure for one scope. Any failure becomes an error record with its reason; nothing else is touched."""
    try:
        W.add(fn())
    except Undefined as e:
        W.add([{'claim': claim, 'scope': scope, 'status': 'error', 'reason': str(e)}])
    except Exception as e:
        W.add([{'claim': claim, 'scope': scope, 'status': 'error', 'reason': f'{type(e).__name__}: {e}'}])


def c1_summary(records, years):
    out = []
    for meas in ('top10', 'top1'):
        rs = [r for r in records if r.get('claim') == 'C1' and r.get('measure') == meas and r.get('status') != 'error']
        missing = [y for y in years if y not in {r['year'] for r in rs}]
        if missing:
            out.append({'claim': 'C1', 'measure': meas, 'status': 'undefined', 'reason': f'years undefined: {missing}'})
        else:
            out.append(C.c1_overall(rs, meas))
    return out


OUTPUTS = ('diagnostic_4b.json', 'claims_records.jsonl', 'summary.json', 'RUN_STATUS.json')


def table_fingerprint(table_dir):
    """Data hash: sha256 over every part's name, size and the CRC-32 of each member (from the zip directory, so cheap): changes if any column changes."""
    h = hashlib.sha256()
    for f in sorted(glob.glob(os.path.join(table_dir, 'parts', 'part_*.zip'))):
        h.update(f'{os.path.basename(f)}:{os.path.getsize(f)}\n'.encode())
        with zipfile.ZipFile(f) as z:
            for i in z.infolist():
                h.update(f'{i.filename}:{i.file_size}:{i.CRC}\n'.encode())
    return h.hexdigest()


def run(table_dir, ref_path, out, boot=BOOT, perm=PERM, min_tx=MIN_TX, min_days=MIN_DAYS, years=YEARS, tab=None, rehearsal=False):
    t0 = time.time()
    if any(os.path.exists(os.path.join(out, f)) for f in OUTPUTS):
        raise FileExistsError(f'{out} already holds an output set: a repeated run is a new set in a new directory (AGENTS.md rule 10)')
    os.makedirs(out, exist_ok=True)
    with open(ref_path) as f:
        ref = json.load(f)
    hashes = {'script': sha(__file__), 'claims.py': sha(os.path.join(CLAIMS_PATH, 'claims.py')), 'reference': sha(ref_path), 'table_data_crc': table_fingerprint(table_dir)}
    status = lambda **k: dump({**k, 'hashes': hashes, 'seconds': round(time.time() - t0)}, os.path.join(out, 'RUN_STATUS.json'))
    mode = 'REHEARSAL on the discovery 1% (in_sample == 1; explored data, machinery check only, not a result)' if rehearsal else 'held-out 99% (in_sample == 0)'
    status(stage='reading', mode=mode)
    tab = tab or Table(years=years, partitions=(1,) if rehearsal else (0, 1)).read(table_dir)
    diag = ({'what': 'not computed in rehearsal mode: the rehearsal reads the discovery rows only, so no held-out row is read or summarised', 'material_discrepancy': False, 'stop_reasons': []}
            if rehearsal else diagnostic_4b(tab, min_tx))
    diag['mode'] = mode
    dump(diag, os.path.join(out, 'diagnostic_4b.json'))           # first output
    hashes['diagnostic_4b.json'] = sha(os.path.join(out, 'diagnostic_4b.json'))
    if diag['material_discrepancy']:
        status(stage='stopped_at_4b', reason=diag['stop_reasons'])
        dump({'stopped': True, 'reason': 'partition diagnostic found a material discrepancy; no claim scored', 'stop_reasons': diag['stop_reasons'], 'hashes': hashes},
             os.path.join(out, 'summary.json'))
        print('4B diagnostic: STOP', diag['stop_reasons'][:5]); return 3
    W = Writer(out); status(stage='scoring')
    try:
        H = {y: tab.year(y, 1 if rehearsal else 0) for y in years}
        for claim, fn in (('C1', rec_c1), ('C2a', rec_c2a), ('C2b', rec_c2b), ('C4a', rec_c4a)):
            for y in years:
                guarded(W, claim, y, lambda: fn(y, H[y], ref, min_tx) if fn is not rec_c4a else fn(y, H[y], ref, min_tx, min_days))
            if claim == 'C1':
                guarded(W, 'C1', 'overall', lambda: c1_summary(W.records, years))
        Yc = {}

        def build_c3():                                   # descriptive claims after all primary records are on disk
            for y in years:
                try:
                    need_year(H[y], y, min_tx); Yc[y] = (H[y][0], H[y][2], compress(H[y][0], H[y][2]))
                except Undefined as e:
                    W.add([{'claim': 'C3', 'scope': y, 'status': 'error', 'reason': str(e)}])
            return rec_c3(Yc, boot)
        guarded(W, 'C3', 'all', build_c3)
        for y in years:
            guarded(W, 'C4b', y, lambda: rec_c4b(y, H[y], boot, perm, SEED, min_days))
        guarded(W, 'C5', 'all', lambda: rec_c5(lambda y: H[y], tab.block_time, boot))
    finally:
        W.close()
    hashes['claims_records.jsonl'] = sha(os.path.join(out, 'claims_records.jsonl'))
    errs = [r for r in W.records if r.get('status') == 'error']
    dump({'stopped': False, 'mode': mode, 'records': len(W.records), 'errors': errs, 'overall_c1': [r for r in W.records if r.get('claim') == 'C1' and ('mean_signed_deviation' in r or r.get('status') == 'undefined' or r.get('scope') == 'overall')],
          'table_stats': {k: blank(v) for k, v in tab.stats.items()}, 'hashes': hashes}, os.path.join(out, 'summary.json'))
    status(stage='done', errors=len(errs)); print(f'done: {len(W.records)} records, {len(errs)} errors'); return 0


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--table', required=True); ap.add_argument('--reference', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--boot', type=int, default=BOOT); ap.add_argument('--perm', type=int, default=PERM); ap.add_argument('--min-tx', type=int, default=MIN_TX)
    ap.add_argument('--rehearsal-on-discovery', action='store_true', help='dress rehearsal: score the discovery 1%% (explored) instead of the held-out 99%%')
    o = ap.parse_args(argv)
    try:
        return run(o.table, o.reference, o.out, o.boot, o.perm, o.min_tx, rehearsal=o.rehearsal_on_discovery)
    except FileExistsError as e:
        print('refused:', e); return 4
    except Exception as e:                           # reading or the 4B step failed: nothing was scored; say why
        dump({'stopped': True, 'reason': f'run stopped before scoring or outside a measure: {type(e).__name__}: {e}'}, os.path.join(o.out, 'run_failed.json'))
        print('stopped:', e); return 2


if __name__ == '__main__':
    sys.exit(main())

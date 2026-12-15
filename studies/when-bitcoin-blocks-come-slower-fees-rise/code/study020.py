#!/usr/bin/env python3
"""P020 (#20) same-history frozen analysis (not an independent confirmation): block supply and fee rates. See P020-protocol.md.
Usage: python3 study020.py BLOCKS_CSV_GZ PRICE_JSON POOLS_CSV OUT_JSON [--window 2016 2024]
Runs ONCE on the real data after the freeze. Pool tags are proxies; nothing here shows intent."""
import csv, gzip, json, math, datetime as dt, sys, collections, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pools020 as PM

FULL_WU, FULL_WU_ALT = 3_998_000, 3_990_000
B_REPS, BLOCK_LEN, SEED = 2000, 8, 20020
BAR_SLOPE = -0.5          # H1: smallest meaningful median-fee elasticity to blocks/day
BAR_REL = 0.25            # H2/H3: smallest meaningful change, as a share of |base slope|

def price_fn(P):
    D0 = dt.date(2009, 1, 1)
    def price(t):
        d = dt.datetime.fromtimestamp(t, dt.timezone.utc).date(); i = (d - D0).days - P.get('start', 0)
        return P['data'][i] if 0 <= i < len(P['data']) and P['data'][i] else None
    return price

def periods(blocks_path, price, M):
    per = collections.defaultdict(list)
    for r in csv.DictReader(gzip.open(blocks_path, 'rt')):
        per[int(r['height']) // 2016].append(r)
    rows = []
    for e in sorted(per):
        B = per[e]
        if len(B) < 2016: continue
        t0, t1 = int(B[0]['time']), int(B[-1]['time']); span = (t1 - t0) / 86400
        if span <= 0: continue
        fb = [b for b in B if int(b['ntx']) >= 2]
        if len(fb) < 100: continue
        cnt = collections.Counter(PM.pool_of(b['tag'], M) for b in B)
        named = {p: n for p, n in cnt.items() if p not in ('untagged', 'unmatched')}
        other = cnt['untagged'] + cnt['unmatched']
        hn = sum((n / 2016) ** 2 for n in named.values())
        p0, p1 = price(t0), price(t1)
        rows.append(dict(e=e, y=dt.datetime.fromtimestamp(t0, dt.timezone.utc).year, bpd=(len(B) - 1) / span,  # 2,015 intervals between first and last block
                         full=float(np.mean([int(b['weight']) >= FULL_WU for b in B])),
                         full_alt=float(np.mean([int(b['weight']) >= FULL_WU_ALT for b in B])),
                         hl=hn + other / 2016 ** 2, hu=hn + (other / 2016) ** 2,
                         ret=math.log(p1 / p0) if p0 and p1 else None,
                         **{q: float(np.median([float(b[q]) for b in fb])) for q in ('fr10', 'fr50', 'fr90')}))
    return rows

def pairs(rows, lo, hi):
    out = []
    for a, b in zip(rows, rows[1:]):
        if b['e'] != a['e'] + 1 or not (lo <= b['y'] <= hi) or b['ret'] is None: continue
        if min(a[q] for q in ('fr10', 'fr50', 'fr90')) <= 0 or min(b[q] for q in ('fr10', 'fr50', 'fr90')) <= 0: continue
        out.append(dict(dx=math.log(b['bpd'] / a['bpd']), ret=b['ret'], y=b['y'], full=b['full'], full_alt=b['full_alt'],
                        hl=b['hl'], hu=b['hu'], **{'d' + q: math.log(b[q] / a[q]) for q in ('fr10', 'fr50', 'fr90')}))
    return out

def ols(Z, Y):
    b, *_ = np.linalg.lstsq(Z, Y, rcond=None); e = Y - Z @ b; n, k = Z.shape
    ZtZi = np.linalg.pinv(Z.T @ Z); V = ZtZi @ (Z.T * e ** 2) @ Z @ ZtZi * n / (n - k)
    return b, np.sqrt(np.abs(np.diag(V)))

class Fixed:
    """Quantities fixed on the observed window and held constant in every bootstrap draw."""
    def __init__(self, P):
        self.med_full = float(np.median([p['full'] for p in P]))
        self.med_full_alt = float(np.median([p['full_alt'] for p in P]))
        self.hmean = {k: float(np.mean([p[k] for p in P])) for k in ('hl', 'hu')}
        self.hiqr = {k: float(np.percentile([p[k] for p in P], 75) - np.percentile([p[k] for p in P], 25)) for k in ('hl', 'hu')}
        self.ymid = float(np.mean([p['y'] for p in P]))

def stats(P, F, alt_full=False):
    """All estimands on one (possibly resampled) list of pairs."""
    Y = lambda q: np.array([p['d' + q] for p in P])
    base = lambda q: ols(np.array([[1, p['dx'], p['ret']] for p in P]), Y(q))
    s = {}
    for q in ('fr10', 'fr50', 'fr90'):
        b, se = base(q); s['slope_' + q] = b[1]; s['se_' + q] = se[1]
    s['cheap_minus_dear'] = s['slope_fr10'] - s['slope_fr90']
    fk, med = ('full_alt', F.med_full_alt) if alt_full else ('full', F.med_full)
    Z = np.array([[1, p['dx'], p['ret'], float(p[fk] > med), p['dx'] * float(p[fk] > med)] for p in P])
    b, se = ols(Z, Y('fr50'))
    s['full_diff'] = b[4]; s['se_full_diff'] = se[4]
    s['full_diff_rel'] = b[4] / abs(s['slope_fr50']) if s['slope_fr50'] != 0 else float('nan')
    s['slope_slacker'] = b[1]; s['slope_fuller'] = b[1] + b[4]
    for k in ('hl', 'hu'):
        Z = np.array([[1, p['dx'], p['ret'], p['dx'] * (p[k] - F.hmean[k]), p[k] - F.hmean[k]] for p in P])
        b, se = ols(Z, Y('fr50'))
        s['hhi_rel_' + k] = b[3] * F.hiqr[k] / abs(b[1]) if b[1] != 0 else float('nan')
        s['se_hhi_rel_' + k] = se[3] * F.hiqr[k] / abs(b[1]) if b[1] != 0 else float('nan')
        # sensitivity: era-adjusted (adds supply x centred year)
        Z = np.array([[1, p['dx'], p['ret'], p['dx'] * (p[k] - F.hmean[k]), p[k] - F.hmean[k], p['dx'] * (p['y'] - F.ymid)] for p in P])
        b2, _ = ols(Z, Y('fr50'))
        s['hhi_rel_era_' + k] = b2[3] * F.hiqr[k] / abs(b2[1]) if b2[1] != 0 else float('nan')
    return s

def boot(P, F, reps=B_REPS, L=BLOCK_LEN, seed=SEED, alt_full=False):
    rng = np.random.default_rng(seed); n = len(P); nb = -(-n // L); draws = collections.defaultdict(list)
    for _ in range(reps):
        idx = [(st + j) % n for st in rng.integers(0, n, nb) for j in range(L)][:n]
        for k, v in stats([P[i] for i in idx], F, alt_full).items():
            if not k.startswith('se_'): draws[k].append(v)
    ci = lambda v: [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))]
    return {k: ci(v) for k, v in draws.items()}

def classify(s, ci):
    out = {}
    lo, hi = ci['slope_fr50']
    out['H1'] = 'supported' if hi < BAR_SLOPE else ('not supported' if lo > BAR_SLOPE else 'unresolved')
    lo, hi = ci['cheap_minus_dear']
    out['H1b'] = 'supported' if hi < 0 else ('contradicted' if lo > 0 else 'unresolved')
    lo, hi = ci['full_diff_rel']
    out['H2'] = ('supported' if hi <= -BAR_REL else
                 'detected, below materiality bar' if hi < 0 else
                 'contradicted (weaker when fuller)' if lo > 0 else
                 'no material difference' if lo > -BAR_REL else 'unresolved')
    per = {}
    for k in ('hl', 'hu'):   # founder's table (Dec 13 12:56Z), applied in this order; first match wins
        lo, hi = ci['hhi_rel_' + k]
        per[k] = ('material restriction-direction interaction' if hi < -BAR_REL else
                  'restriction direction, not shown to be material' if hi < 0 else
                  'opposite direction' if lo > 0 else
                  'no material interaction' if lo > -BAR_REL and hi < BAR_REL else 'unresolved')
    out['H3_by_bound'] = per
    out['H3'] = ('consistent with restriction prediction' if all(v == 'material restriction-direction interaction' for v in per.values()) else
                 'restriction prediction not supported' if all(v in ('opposite direction', 'no material interaction') for v in per.values())
                 else 'unresolved')
    return out

def run(blocks, prices, pools, out, lo=2016, hi=2024):
    M = PM.load_map(pools); price = price_fn(json.load(open(prices)))
    rows = periods(blocks, price, M); res = {'protocol': 'P020', 'window': [lo, hi]}
    P = pairs(rows, lo, hi); F = Fixed(P); s = stats(P, F); ci = boot(P, F)
    res['primary'] = {'n_pairs': len(P), 'fixed': vars(F), 'point': s, 'ci95': ci, 'decisions': classify(s, ci)}
    sens = {}
    sens['hc1'] = {'slope_fr50': [s['slope_fr50'] - 1.96 * s['se_fr50'], s['slope_fr50'] + 1.96 * s['se_fr50']],
                   'full_diff': [s['full_diff'] - 1.96 * s['se_full_diff'], s['full_diff'] + 1.96 * s['se_full_diff']],
                   **{'hhi_rel_' + k: [s['hhi_rel_' + k] - 1.96 * s['se_hhi_rel_' + k], s['hhi_rel_' + k] + 1.96 * s['se_hhi_rel_' + k]] for k in ('hl', 'hu')}}
    for L in (4, 16):
        c = boot(P, F, L=L); sens[f'block_len_{L}'] = {'ci95': c, 'decisions': classify(s, c)}
    sa = stats(P, F, alt_full=True); ca = boot(P, F, alt_full=True)
    sens['full_3990000'] = {'point': {k: sa[k] for k in ('full_diff', 'full_diff_rel')}, 'ci95': {k: ca[k] for k in ('full_diff_rel',)},
                            'H2': classify(sa, ca)['H2']}
    sens['era_adjusted_hhi'] = {k: s['hhi_rel_era_' + k] for k in ('hl', 'hu')}
    sens['drop_one_year'] = {}
    for yy in range(lo, hi + 1):
        Q = [p for p in P if p['y'] != yy]; sq = stats(Q, F)
        sens['drop_one_year'][yy] = {k: sq[k] for k in ('slope_fr50', 'cheap_minus_dear', 'full_diff_rel', 'hhi_rel_hl', 'hhi_rel_hu')}
    res['sensitivity'] = sens
    # Reported separately, descriptive: 2025-26 (fee floor)
    P2 = pairs(rows, 2025, 2026)
    if len(P2) >= 10:
        F2 = Fixed(P2); s2 = stats(P2, F2)
        res['descriptive_2025_26'] = {'n_pairs': len(P2), 'point': {k: v for k, v in s2.items() if not k.startswith('se_')},
                                      'hc1_se': {k: v for k, v in s2.items() if k.startswith('se_')}}
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(res, open(out, 'w'), indent=1, default=float)
    return res

if __name__ == '__main__':
    a = sys.argv[1:]; w = (2016, 2024)
    if '--window' in a:
        i = a.index('--window'); w = (int(a[i + 1]), int(a[i + 2])); a = a[:i] + a[i + 3:]
    r = run(*a[:4], *w)
    print(json.dumps({'n_pairs': r['primary']['n_pairs'], 'decisions': r['primary']['decisions']}, indent=1))

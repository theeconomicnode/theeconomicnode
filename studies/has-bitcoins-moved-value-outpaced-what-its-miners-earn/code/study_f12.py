#!/usr/bin/env python3
"""study_f12.py: F12 security-budget confirmation analysis (protocols/pf12/PF12-protocol.md, v3). Reads the day parts,
writes results_f12.json. Run ONCE through the run gate, only after validate.py passed.
Usage: python3 -I study_f12.py --parts DIR --prices PRICE_JSON --out results_f12.json
"""
import argparse, json, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_days, day_range, shift, HALVINGS

COIN = 1e8
ERAS = {'E1': ('2013-01-01', '2016-07-08'), 'E2': ('2016-07-09', '2020-05-10'),
        'E3': ('2020-05-11', '2024-04-19'), 'E4': ('2024-04-20', '2025-12-17')}
SEED, DRAWS, BLOCK = 20261218, 2000, 28
RANK = {'Contradicted': 1, 'Not supported': 2, 'Widened by less than the meaningful amount': 3,
        'Widened, not in steady steps': 4, 'Supported': 5}

def series(D, kind):
    """daily ratio R(d) by kind: full, held (x100/99), disc (x100); and robustness variants. Days with no block -> None."""
    out = {}
    for day, r in D.items():
        W = r['W']
        if not r['blocks'] or W <= 0: out[day] = None; continue
        Fd, Fh = r['F12']['disc'], r['F12']['held']
        if kind == 'full': v = Fd['VB'] + Fh['VB']
        elif kind == 'held': v = Fh['VB'] * 100 / 99
        elif kind == 'disc': v = Fd['VB'] * 100
        elif kind == 'A': v = Fd['VA'] + Fh['VA']
        elif kind == 'C': v = Fd['VC'] + Fh['VC']
        elif kind == 'x10k': v = Fd['VBx'] + Fh['VBx']
        out[day] = v / W
    return out

def era_vals(R, a, b): return np.array([R[x] for x in day_range(a, b) if R.get(x) is not None], dtype=float)

def mbb_median(x, rng):
    """moving-block bootstrap of one era: overlapping 28-day blocks inside the era, drawn with replacement and joined
    in draw order until n days; the last block is cut to fit (its days stay in chronological order); median of the
    resulting DAILY values (never of block averages)."""
    n = len(x); starts = rng.integers(0, n - BLOCK + 1, size=n // BLOCK + 1)
    idx = np.concatenate([np.arange(s, s + BLOCK) for s in starts])[:n]
    return float(np.median(x[idx]))

def h1(R):
    rng = np.random.default_rng(SEED)
    X = {e: era_vals(R, *ERAS[e]) for e in ERAS}
    med = {e: float(np.median(X[e])) for e in X}
    draws = np.array([[mbb_median(X[e], rng) for e in ('E1', 'E2', 'E3', 'E4')] for _ in range(DRAWS)])
    q41 = draws[:, 3] / draws[:, 0]; q42 = draws[:, 3] / draws[:, 1]
    ci41 = [float(np.percentile(q41, 2.5)), float(np.percentile(q41, 97.5))]
    ci42 = [float(np.percentile(q42, 2.5)), float(np.percentile(q42, 97.5))]
    p41 = med['E4'] / med['E1']; p42 = med['E4'] / med['E2']
    size = p41 >= 2; unc = ci41[0] > 1; order = med['E1'] < med['E2'] < med['E3'] < med['E4']
    if ci42[1] < 1: cls = 'Contradicted'
    elif not unc: cls = 'Not supported'
    elif size and order: cls = 'Supported'
    elif size: cls = 'Widened, not in steady steps'
    else: cls = 'Widened by less than the meaningful amount'
    return {'era_medians': med, 'era_days': {e: int(len(X[e])) for e in X}, 'E4_E1': p41, 'E4_E1_ci95': ci41,
            'E4_E2': p42, 'E4_E2_ci95': ci42, 'size': bool(size), 'uncertainty': bool(unc), 'order': bool(order),
            'ordering_share': {'E1<E2': float(np.mean(draws[:, 0] < draws[:, 1])), 'E2<E3': float(np.mean(draws[:, 1] < draws[:, 2])),
                               'E3<E4': float(np.mean(draws[:, 2] < draws[:, 3]))}, 'class': cls}

def step(R, e):
    b = era_vals(R, shift(e, -180), shift(e, -1)); a = era_vals(R, e, shift(e, 179))
    return math.log(np.median(a)) - math.log(np.median(b))

def h2(R):
    hv = {k: v for k, v in HALVINGS.items() if k != '2012'}
    pl = []; x = '2013-07-01'
    while x <= '2025-06-20':
        if all(abs((np.datetime64(x) - np.datetime64(v)).astype(int)) >= 180 for v in HALVINGS.values()): pl.append(x)
        x = shift(x, 30)
    P = np.array([step(R, p) for p in pl])
    out = {'placebo_dates': len(pl), 'placebo_values': [float(v) for v in P], 'placebo_p90': float(np.percentile(P, 90)), 'halvings': {}}
    for k, e in hv.items():
        s = step(R, e); out['halvings'][k] = {'change_log': s, 'percentile_rank': float((np.sum(P < s) + 0.5 * np.sum(P == s)) / len(P) * 100),
                                              'above_p90': bool(s > out['placebo_p90'])}
    out['screen'] = 'steps up around halvings' if all(v['above_p90'] for v in out['halvings'].values()) else 'no consistent step around halvings'
    return out

def h3(D):
    out = {}
    for e, (a, b) in ERAS.items():
        t = dict(V=0, n=0, a6v=0, a6n=0, a144v=0, a144n=0)
        for x in day_range(a, b):
            r = D.get(x)
            if not r: continue
            for s in ('disc', 'held'):
                F = r['F12'][s]; t['V'] += F['VB']; t['n'] += F['n']
                for k in ('a6v', 'a6n', 'a144v', 'a144n'): t[k] += F[k]
        out[e] = {'share_value_above_6': t['a6v'] / t['V'] if t['V'] else None, 'share_tx_above_6': t['a6n'] / t['n'] if t['n'] else None,
                  'share_value_above_144': t['a144v'] / t['V'] if t['V'] else None, 'share_tx_above_144': t['a144n'] / t['n'] if t['n'] else None}
    return out

def h4(D, d0):
    R = series(D, 'full'); vals = [R[x] for x in day_range(d0, shift(d0, 27)) if R.get(x) is not None]
    if len(vals) < 28: return {'status': 'not yet observed', 'days': len(vals)}
    m = float(np.median(vals)); return {'median_R': m, 'prediction': 'median R >= 100', 'result': 'confirmed' if m >= 100 else 'not confirmed'}

def dollars(D, prices):
    import datetime as dt
    P = json.load(open(prices))['data']; base = dt.date(2009, 1, 3); out = {}   # Bitview day1 index (external label)
    for x, r in D.items():
        k = (dt.date.fromisoformat(x) - base).days
        p = P[k] if 0 <= k < len(P) else None
        if not p or not r['blocks']: continue
        y = x[:4]; o = out.setdefault(y, {'W': [], 'V': []})
        o['W'].append(r['W'] / COIN * p); o['V'].append((r['F12']['disc']['VB'] + r['F12']['held']['VB']) / COIN * p)
    return {y: {'median_reward_usd_day': float(np.median(v['W'])), 'median_moved_usd_day': float(np.median(v['V']))} for y, v in sorted(out.items())}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--parts', required=True); ap.add_argument('--prices'); ap.add_argument('--out', required=True)
    ap.add_argument('--h4-from', help='first post-freeze day (H4 only, separate run)')
    o = ap.parse_args(); D = load_days(o.parts)
    if o.h4_from: json.dump({'H4': h4(D, o.h4_from)}, open(o.out, 'w'), indent=1); return
    Rf, Rh = series(D, 'full'), series(D, 'held')
    a, b = h1(Rf), h1(Rh)
    cls = a['class'] if RANK[a['class']] <= RANK[b['class']] else b['class']
    res = {'H1': {'full': a, 'held_out_sampling_validation': b, 'class': cls, 'outcome': cls},
           'H2': h2(Rf), 'H3': h3(D),
           'robustness': {k: h1(series(D, k))['era_medians'] for k in ('A', 'C', 'x10k')},
           'robustness_means': {e: float(np.mean(era_vals(Rf, *ERAS[e]))) for e in ERAS}}
    if o.prices: res['dollar_levels'] = dollars(D, o.prices)
    json.dump(res, open(o.out, 'w'), indent=1)
    print('H1:', cls)

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""studyf23.py: F23 confirmatory analysis (protocol PF23-protocol.md). Runs ONCE on scan_f23.py parts.
Imports: standard library and numpy only.
Usage: python3 -I studyf23.py --parts DIR --kraken FILE --out resultsf23.json"""
import argparse, collections, csv, datetime as dt, glob, gzip, json, math, os
import numpy as np

TYPES = ('legacy', 'p2sh', 'wpkh', 'tr', 'other')
WIN = {'W-A': ('2016-W01', '2017-W39'), 'W-B': ('2019-W02', '2020-W52'), 'W-C': ('2023-W01', '2026-W48')}
H1_SUP, H1_CON = 0.80, 0.70
H2_EVENT, H2_RISE, H2_FLOOR = '2020-W23', 0.02, 0.005
EXCLUDED = [('2020-W15', '2020-W26'), ('2019-W40', '2019-W51')]   # 0.20.0 and 0.19.0 spans (8 baseline + 4 event weeks)
SEC_EVENT = '2019-W48'                                               # Core 0.19.0, November 24, 2019 (secondary)
H3_LATE, H3_EARLY, H3_BAR = ('2023-W01', '2025-W52'), ('2019-W02', '2020-W52'), 0.25
H4_BAR = 1 / 3
B, SEED, BLOCK = 2000, 23, 4

def monday(w): y, n = w.split('-W'); return dt.date.fromisocalendar(int(y), int(n), 1)
def wlabel(d): y, n, _ = d.isocalendar(); return f'{y}-W{n:02d}'
def weeks(a, b):
    out, d = [], monday(a)
    while d <= monday(b): out.append(wlabel(d)); d += dt.timedelta(days=7)
    return out
def shift(w, k): return wlabel(monday(w) + dt.timedelta(days=7 * k))

def load(parts):
    W = collections.Counter(); D = collections.defaultdict(lambda: np.zeros(4)); C = collections.Counter()
    S = collections.defaultdict(collections.Counter); seen = collections.Counter(); files = sorted(glob.glob(os.path.join(parts, 'part_*.json.gz')))
    for f in files:
        p = json.load(gzip.open(f, 'rt'))
        W.update(p['W']); C.update(p['C']); seen.update(p['seen'])
        for k, v in p['D'].items(): D[k] += np.array(v, dtype=float)
        for k, c in p['S'].items(): S[k].update(c)
    return W, D, C, S, seen, len(files)

def rsum(W, w, pre='r_'): return sum(W.get(f'{w}|{pre}{t}', 0) for t in TYPES)
def nonleg(W, w, pre='r_'): return rsum(W, w, pre) - W.get(f'{w}|{pre}legacy', 0)
def span_share(W, ws, pre='r_'):   # non-legacy share, transaction-weighted over a span of weeks
    n = sum(rsum(W, w, pre) for w in ws); return (sum(nonleg(W, w, pre) for w in ws) / n) if n else None
def rise(W, t, pre='r_'):
    a, b = span_share(W, [shift(t, k) for k in range(0, 4)], pre), span_share(W, [shift(t, k) for k in range(-8, 0)], pre)
    return None if a is None or b is None else a - b

def h1(W, rng, pre='r_'):
    blocks = {k: [weeks(*WIN[k])[i:i + BLOCK] for i in range(0, len(weeks(*WIN[k])), BLOCK)] for k in ('W-B', 'W-C')}
    tot = lambda bl: (sum(rsum(W, w, pre) for b_ in bl for w in b_), sum(W.get(f'{w}|{pre}legacy', 0) for b_ in bl for w in b_))
    n, l = tot(blocks['W-B'] + blocks['W-C']); point = l / n
    reps = []
    for _ in range(B):
        bl = []
        for k in ('W-B', 'W-C'):
            idx = rng.integers(0, len(blocks[k]), len(blocks[k])); bl += [blocks[k][i] for i in idx]
        nn, ll = tot(bl); reps.append(ll / nn)
    lo, hi = float(np.percentile(reps, 2.5)), float(np.percentile(reps, 97.5))
    out = 'SUPPORTED' if lo >= H1_SUP else 'CONTRADICTED' if hi < H1_CON else 'MIXED'
    return {'pooled_legacy_share': point, 'ci': {'lo': lo, 'hi': hi}, 'outcome': out, 'n_R': n}

def annual(W, pre='r_'):
    out = {}
    for k, (a, b) in WIN.items():
        for w in weeks(a, b):
            y = str(monday(w).isocalendar()[0]); s = out.setdefault(y, [0, 0]); s[0] += rsum(W, w, pre); s[1] += W.get(f'{w}|{pre}legacy', 0)
    return {y: {'n_R': n, 'legacy_share': (l / n if n else None)} for y, (n, l) in sorted(out.items())}

def placebo_weeks(win='W-B'):   # every week t whose 12-week span (t-8..t+3) lies inside the window and avoids both excluded spans
    ex = set().union(*[set(weeks(a, b)) for a, b in EXCLUDED]); ws = set(weeks(*WIN[win]))
    return [t for t in weeks(*WIN[win]) if all(shift(t, k) in ws and shift(t, k) not in ex for k in range(-8, 4))]

def nonoverlapping(pw):   # greedy subset in time order: each kept span starts after the previous kept span ends
    out, last = [], None
    for t in pw:
        if last is None or monday(t) >= monday(last) + dt.timedelta(days=7 * 12): out.append(t); last = t
    return out

def h2(W, pre='r_'):
    ev = rise(W, H2_EVENT, pre)
    pw = placebo_weeks('W-B'); pl = [x for x in (rise(W, t, pre) for t in pw) if x is not None]
    med = float(np.median(pl)) if pl else None
    if ev is None: out = 'NOT ESTIMABLE'
    elif ev >= H2_RISE and pl and ev > max(pl): out = 'SUPPORTED'
    elif ev < H2_FLOOR or (med is not None and ev <= med): out = 'CONTRADICTED'
    else: out = 'MIXED'
    no = [x for x in (rise(W, t, pre) for t in nonoverlapping(pw)) if x is not None]
    wc = [x for x in (rise(W, t, pre) for t in nonoverlapping(placebo_weeks('W-C'))) if x is not None]
    frac = lambda xs, v: (sum(x >= v for x in xs) / len(xs)) if xs and v is not None else None
    sec = rise(W, SEC_EVENT, pre)
    return {'event_rise': ev, 'placebos_W-B_weekly': {'n': len(pl), 'max': max(pl) if pl else None, 'median': med, 'share_at_or_above_event': frac(pl, ev),
            'note': 'overlapping, correlated windows: the share is a rank, not a p-value'},
            'outcome': out,
            'reported_W-B_nonoverlapping': {'n': len(no), 'max': max(no) if no else None, 'share_at_or_above_event': frac(no, ev)},
            'reported_W-C_nonoverlapping': {'n': len(wc), 'max': max(wc) if wc else None, 'share_at_or_above_event': frac(wc, ev)},
            'secondary_0_19_0': {'rise': sec, 'share_W-B_weekly_placebos_at_or_above': frac(pl, sec)}}

def h3(W):
    late, early = weeks(*H3_LATE), weeks(*H3_EARLY)
    m = lambda ws, f: sum(f(w) for w in ws) / len(ws)
    r = m(late, lambda w: rsum(W, w)) / m(early, lambda w: rsum(W, w))
    ctx = {k: m(late, lambda w: W.get(f'{w}|{k}', 0)) / m(early, lambda w: W.get(f'{w}|{k}', 0)) if m(early, lambda w: W.get(f'{w}|{k}', 0)) else None
           for k in ('leg2', 'legacy_any', 'seg2')}
    return {'ratio_R_identified': r, 'outcome': 'SUPPORTED' if r < H3_BAR else 'NOT SUPPORTED', 'context_ratios': ctx}

def h4(W, pre='r_'):
    out = {}
    for k in ('W-B', 'W-C'):
        ws = weeks(*WIN[k]); bl = [ws[i:i + 4] for i in range(0, len(ws) - 3, 4)]
        sh = [span_share(W, b, pre) for b in bl]; ch = [b - a for a, b in zip(sh, sh[1:]) if a is not None and b is not None]
        pos = [c for c in ch if c > 0]
        contrib = (max(pos) / sum(pos)) if pos else None
        out[k] = {'blocks': len(bl), 'positive_changes': len(pos), 'largest_rise_contribution': contrib,
                  'episodic': None if contrib is None else contrib >= H4_BAR, 'net_change_reported_only': (sh[-1] - sh[0]) if sh and sh[0] is not None and sh[-1] is not None else None}
    return out

def prices(path):
    P = {}
    for x in csv.DictReader(open(path)):
        h, l = float(x['high']), float(x['low'])
        if h > 0 and l > 0: P[x['date']] = math.sqrt(h * l)
    return P

def fees(D, P):
    Y = collections.defaultdict(lambda: np.zeros(5)); keep = set().union(*[set(weeks(a, b)) for a, b in WIN.values()])
    for day, v in D.items():
        if wlabel(dt.date.fromisoformat(day)) not in keep: continue
        y = str(dt.date.fromisoformat(day).isocalendar()[0]); p = P.get(day)
        Y[y] += np.array([v[0], v[1], v[2], (v[1] * p / 1e8) if p else 0.0, (v[2] * p / 1e8) if p else 0.0])
    return {y: {'n': int(v[0]), 'actual_fee_sats': int(v[1]), 'hypothetical_fee_sats': float(v[1] - v[2]), 'estimated_difference_sats': float(v[2]),
                'difference_share_of_fees': float(v[2] / v[1]) if v[1] else None, 'actual_fee_usd': float(v[3]), 'estimated_difference_usd': float(v[4])}
            for y, v in sorted(Y.items())}

BANDS = {'val': [(0, 100), (100, 120), (120, 140), (140, 160), (160, 999)],        # 20*log10(sats): <100k, 100k-1M, 1M-10M, 10M-100M, >=100M
         'age': [(-1, 43), (43, 73), (73, 94), (94, 999)],                          # 20*log10(age+1): under ~1 day, ~1 day to ~1 month, ~1 month to ~1 year, over ~1 year (bin-approximate)
         'fee': [(-99, 14), (14, 26), (26, 40), (40, 999)],                         # 20*log10(sat/vB): under ~5, ~5-20, ~20-100, ~100+ (bin-approximate)
         'nin': [(1, 2), (2, 3), (3, 6), (6, 99)]}

def comp(C):
    H = collections.defaultdict(collections.Counter)
    for k, n in C.items():
        y, g, var, b = k.split('|'); H[(y, g, var)][int(b)] += n
    out = {}
    for (y, g, var), h in sorted(H.items()):
        tot = sum(h.values()); xs = sorted(h); cum = np.cumsum([h[x] for x in xs]) / tot
        q = {p: xs[int(np.searchsorted(cum, p))] for p in (0.25, 0.5, 0.75)}
        d = {'n': tot}
        if var == 'round': d['share_R_identified'] = h[1] / tot
        else:
            d['quartile_bins'] = q
            d['bands'] = [sum(v for x, v in h.items() if lo <= x < hi) / tot for lo, hi in BANDS[var]]
        out.setdefault(y, {}).setdefault(g, {})[var] = d
    for y in out:
        if 'leg' in out[y] and 'seg' in out[y]:
            out[y]['band_max_abs_diff_points'] = {v: max(abs(a - b) for a, b in zip(out[y]['leg'][v]['bands'], out[y]['seg'][v]['bands'])) * 100
                                                  for v in BANDS if v in out[y]['leg'] and v in out[y]['seg']}
    return out

def conc(S):
    out = {}
    for k, c in S.items():
        m, g = k.split('|'); n = sum(c.values())
        if n < 10: continue
        out.setdefault(g, {})[m] = sum(sorted(c.values(), reverse=True)[:10]) / n
    return {g: {'months': len(v), 'median_top10_share': float(np.median(list(v.values())))} for g, v in out.items()}

def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--kraken', '--out'): ap.add_argument(k, required=True)
    o = ap.parse_args(); rng = np.random.default_rng(SEED)
    W, D, C, S, seen, nparts = load(o.parts)
    res = {'protocol': 'PF23', 'parts': nparts, 'seen': dict(seen), 'windows': WIN}
    res['H1'] = h1(W, rng); res['H1_annual_reported'] = annual(W)
    res['H2'] = h2(W); res['H3'] = h3(W); res['H4'] = h4(W)
    res['R10_sensitivity_reported'] = {'H1': h1(W, np.random.default_rng(SEED + 1), 'r10_'), 'H2': h2(W, 'r10_'), 'annual': annual(W, 'r10_')}
    res['weekly_nonlegacy_share'] = {w: span_share(W, [w]) for k in WIN for w in weeks(*WIN[k])}
    res['fees'] = fees(D, prices(o.kraken)); res['composition'] = comp(C); res['concentration'] = conc(S)
    json.dump(res, open(o.out, 'w'), indent=1)
    print(json.dumps({k: res[k]['outcome'] for k in ('H1', 'H2', 'H3')}))

if __name__ == '__main__':
    main()

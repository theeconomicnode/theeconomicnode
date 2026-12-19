#!/usr/bin/env python3
"""studyf17.py: F17 confirmatory analysis (protocol PF17-protocol.md, rev 4). Runs ONCE on scan_dec14.py parts.
Monthly spend-age histograms (ages 0-24) by spent-coin value band; excess at age k over baselines that never use the
convention window (ages 6-7); primary measure = combined window excess E67 = (n6+n7)/(e6+e7) - 1 (rev 4, founder review
14:54Z), E6 and E7 descriptive; placebo depths 4, 9, 10, 11; month-block bootstrap within year (1,000, seed 17, 95%).
Usage: python3 -I studyf17.py --parts DIR --end-month YYYY-MM --out resultsf17.json
"""
import argparse, collections, glob, gzip, json, os
import numpy as np

BANDS = ['lt100k', '100k_1m', '1m_10m', '10m_100m', '100m_plus']; MID = ['100k_1m', '1m_10m']; TOP = ['100m_plus']
PL = [4, 9, 10, 11]; WIN = {6, 7}; S = 5.0; H2B = 0.25; H2B_MIN_DEN = 5.0; B = 1000   # S = 5: founder rule "2 subject to power, else 5" (power rev 4)

def nb(k):
    lo = k - 1
    while lo in WIN: lo -= 1
    hi = k + 1
    while hi in WIN: hi += 1
    return lo, hi
def b1(n, k): lo, hi = nb(k); w = (k - lo) / (hi - lo); return np.exp((1 - w) * np.log(n[lo]) + w * np.log(n[hi]))
def b2(n, k):
    a = np.array([j for j in range(3, 15) if j != k and j not in WIN]); c = np.polyfit(a, np.log(n[a]), 2); return np.exp(np.polyval(c, k))
def b3(n, k, p):
    lo, hi = nb(k); return p[k] * (n[lo] + n[hi]) / (p[lo] + p[hi])
def expct(n, k, f, p=None): return b1(n, k) if f == 'b1' else b2(n, k) if f == 'b2' else b3(n, k, p)
def ex(n, k, f, p=None):
    e = expct(n, k, f, p); return 100 * (n[k] - e) / e
def ewin(n, f, p=None):   # combined convention-window excess: B1 gives e6 = n5^(2/3) n8^(1/3), e7 = n5^(1/3) n8^(2/3)
    e = expct(n, 6, f, p) + expct(n, 7, f, p); return 100 * (n[6] + n[7] - e) / e
def six_net(n, f, p=None): return ewin(n, f, p) - np.mean([ex(n, k, f, p) for k in PL])   # window minus placebo mean
def six_max(n, f): return ewin(n, f) - max(ex(n, k, f) for k in PL)

def load(parts, end_month):
    H = collections.defaultdict(lambda: np.zeros(25)); seen = collections.Counter(); files = sorted(glob.glob(os.path.join(parts, 'part_*.json.gz')))
    for f in files:
        p = json.load(gzip.open(f, 'rt')); seen.update(p.get('seen', {}))
        for k, n in p['pf17'].items():
            m, b, a = k.split('|')
            if '2015-01' <= m <= end_month: H[(m, b)][int(a)] += n
    return H, seen, len(files)

END = ['9999-12']   # set from --end-month: months after it (not yet scanned) never enter a year's histogram
def months(y): return [f'{y}-{m:02d}' for m in range(1, 13) if f'{y}-{m:02d}' <= END[0]]
def year(H, y, bands): return np.array([sum((H[(m, b)] for b in bands), np.zeros(25)) for m in months(y)])

def boot(rng, M, stat, P=None):
    out = []
    for _ in range(B):
        i = rng.integers(0, len(M), len(M)); out.append(stat(M[i].sum(0), None if P is None else P[i].sum(0)))
    return np.array(out)

def iv(v): return {'lo': float(np.percentile(v, 2.5)), 'hi': float(np.percentile(v, 97.5))}

def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--end-month', '--out'): ap.add_argument(k, required=True)
    o = ap.parse_args(); rng = np.random.default_rng(17); H, seen, nparts = load(o.parts, o.end_month); END[0] = o.end_month
    res = {'protocol': 'PF17 rev 4', 'parts': nparts, 'seen': dict(seen), 'years': {}}
    last = int(o.end_month[:4])
    for y in range(2016, last + 1):
        M = year(H, y, BANDS); Pv = year(H, y - 1, BANDS); n = M.sum(0); p = Pv.sum(0); r = {}
        for f in ('b1', 'b2', 'b3'):
            r[f] = {'E67': ewin(n, f, p), 'E6': ex(n, 6, f, p), 'E7': ex(n, 7, f, p), 'placebo': {k: ex(n, k, f, p) for k in PL}, 'six_net': six_net(n, f, p),
                    'six_net_ci': iv(boot(rng, M, lambda a, b: six_net(a, f, b), Pv))}
            if f != 'b3': r[f]['six_minus_max_ci'] = iv(boot(rng, M, lambda a, b: six_max(a, f)))
            if f != 'b3': r[f]['E_low_descriptive'] = {k: ex(n, k, f) for k in (1, 2, 3)}   # depths 1-3: baseline unstable, no migration claim
        res['years'][str(y)] = r
    # 2015 has no prior year for B3
    M = year(H, 2015, BANDS); n = M.sum(0)
    res['years']['2015'] = {f: {'E67': ewin(n, f), 'E6': ex(n, 6, f), 'E7': ex(n, 7, f), 'six_net': six_net(n, f), 'six_minus_max_ci': iv(boot(rng, M, lambda a, b: six_max(a, f)))} for f in ('b1', 'b2')}
    Y = res['years']
    h1 = [all(Y[str(y)][f]['six_minus_max_ci']['lo'] > 0 for f in ('b1', 'b2')) for y in range(2015, 2019)]
    res['H1'] = {'outcome': 'SUPPORTED' if all(h1) else 'NOT SUPPORTED' if not any(h1) else 'INCONCLUSIVE', 'years_pass': h1}
    yrs = [str(y) for y in range(2022, 2026) if str(y) in Y]
    inside = [(-S < Y[y]['b1']['six_net_ci']['lo'] and Y[y]['b1']['six_net_ci']['hi'] < S) for y in yrs]
    above = [Y[y]['b1']['six_net_ci']['lo'] > S for y in yrs]
    res['H2'] = {'outcome': 'SUPPORTED' if len(yrs) == 4 and all(inside) else 'CONTRADICTED' if any(above) else 'INCONCLUSIVE', 'S': S, 'years_inside': inside}
    # baseline sensitivity, reported prominently (founder 14:54Z): the same H2 rule under B2, never deciding
    in2 = [(-S < Y[y]['b2']['six_net_ci']['lo'] and Y[y]['b2']['six_net_ci']['hi'] < S) for y in yrs]
    ab2 = [Y[y]['b2']['six_net_ci']['lo'] > S for y in yrs]
    res['H2']['under_b2_reported'] = {'outcome': 'SUPPORTED' if len(yrs) == 4 and all(in2) else 'CONTRADICTED' if any(ab2) else 'INCONCLUSIVE',
                                      'b1_minus_b2_points': {y: Y[y]['b1']['six_net'] - Y[y]['b2']['six_net'] for y in yrs}}
    # H2b: R = W(2022-25 pooled) / W(2015-18 pooled), W = B1 window excess minus placebo mean on the period's pooled
    # histogram; bootstrap: in each resample, months redrawn within each of the eight years (both periods independently),
    # R recomputed; SUPPORTED if the 95% upper endpoint < 0.25
    E = np.vstack([year(H, y, BANDS) for y in range(2015, 2019)]); L = np.vstack([year(H, y, BANDS) for y in range(2022, 2026)])
    rb, dens = [], []
    for _ in range(B):   # pooled histograms rebuilt and BOTH W values recomputed inside every replicate
        ie = np.concatenate([12 * j + rng.integers(0, 12, 12) for j in range(4)]); il = np.concatenate([12 * j + rng.integers(0, 12, 12) for j in range(4)])
        d = six_net(E[ie].sum(0), 'b1'); dens.append(d); rb.append(six_net(L[il].sum(0), 'b1') / d if d > 0 else np.nan)
    d0 = six_net(E.sum(0), 'b1'); r0 = six_net(L.sum(0), 'b1') / d0 if d0 > 0 else None
    bad = int(sum(1 for d in dens if d < H2B_MIN_DEN))   # denominator must stay well away from zero
    if r0 is None or bad: ci, out = None, 'INCONCLUSIVE'
    else:
        ci = iv(np.array(rb)); out = 'SUPPORTED' if ci['hi'] < H2B else 'NOT SUPPORTED' if ci['lo'] >= H2B else 'INCONCLUSIVE'
    # the same ratio under B2, reported beside the B1 decision (protocol: B1 and B2 side by side for every hypothesis)
    d2 = six_net(E.sum(0), 'b2'); res['H2b_under_b2_reported'] = {'ratio': six_net(L.sum(0), 'b2') / d2 if d2 > 0 else None, 'denominator_point': d2}
    res['H2b'] = {'ratio': r0, 'ci': ci, 'line': H2B, 'outcome': out, 'denominator_point': d0, 'denominator_min_replicate': float(min(dens)),
                  'replicates_below_min_denominator': bad, 'min_denominator': H2B_MIN_DEN}
    # H3: 2015-18 pooled, top band minus middle band (B1 window minus placebo mean)
    T = np.vstack([year(H, y, TOP) for y in range(2015, 2019)]); Mi = np.vstack([year(H, y, MID) for y in range(2015, 2019)])
    d0 = six_net(T.sum(0), 'b1') - six_net(Mi.sum(0), 'b1'); db = []
    for _ in range(B):
        i = np.concatenate([12 * j + rng.integers(0, 12, 12) for j in range(4)]); db.append(six_net(T[i].sum(0), 'b1') - six_net(Mi[i].sum(0), 'b1'))
    ci3 = iv(np.array(db))
    res['H3'] = {'diff_top_minus_mid': d0, 'ci': ci3, 'outcome': 'SUPPORTED' if not ci3['lo'] > 0 else 'CONTRADICTED',
                 'inside_S': bool(-S < ci3['lo'] and ci3['hi'] < S)}   # asymmetric wording: protocol H3
    res['H3']['under_b2_reported'] = {'diff_top_minus_mid': six_net(T.sum(0), 'b2') - six_net(Mi.sum(0), 'b2')}
    # timing (reported): monthly B1 six_net series, single break by least squares; Jan->Feb 2019 step
    ser = []
    for y in range(2015, last + 1):
        for m in months(y):
            n = sum((H[(m, b)] for b in BANDS), np.zeros(25))
            if n[3:15].min() > 0: ser.append((m, six_net(n, 'b1')))
    v = np.array([x for _, x in ser]); best = min(range(6, len(v) - 6), key=lambda k: ((v[:k] - v[:k].mean()) ** 2).sum() + ((v[k:] - v[k:].mean()) ** 2).sum())
    idx = {m: i for i, (m, _) in enumerate(ser)}
    step = float(np.mean([x for m, x in ser if '2019-02' <= m <= '2019-04']) - np.mean([x for m, x in ser if '2018-11' <= m <= '2019-01']))
    res['timing'] = {'break_month': ser[best][0], 'step_jan_feb_2019': step, 'monthly_b1_six_net': dict(ser)}
    json.dump(res, open(o.out, 'w'), indent=1)
    print(json.dumps({k: res[k]['outcome'] for k in ('H1', 'H2', 'H2b', 'H3')}))

if __name__ == '__main__':
    main()

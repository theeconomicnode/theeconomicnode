#!/usr/bin/env python3
"""
study008b.py: #8 confirmatory analysis (protocol P008b-protocol.md). Runs ONCE on the p008b_scan.py parts.
Reads per-day aggregates only. Writes one JSON with H1 (aggregate relationship), H2a/H2b (mechanisms, separate claims),
H3 (composition of the small class), the frozen descriptive series and the robustness grid.
Usage: python3 -I study008b.py --parts DIR --start 2017-01-01 --end YYYY-MM-DD --out results008b.json
"""
import argparse, collections, glob, gzip, json, math, os, random

BAR_H1 = 0.5          # elasticity bar: substantially below proportional (1.0)
BAR_H2 = 0.5          # "most" of the relationship / of the gap
BAR_H3 = 0.10         # 10 percentage points
H3_YEARS_FROM = 2024
MIN_DAYS = 90         # a calendar year with fewer days in the window is descriptive only
B, BLOCK, SEED = 1000, 7, 8
DATA_KINDS = ('inscription', 'op_return')
SMALL, LARGE = ('v0', 'v1', 'v2'), ('v5', 'v6', 'v7')
XS = ('sum', 'max', 'usd')
# per-day compact vector layout: moments for ALL (19) + EXD (19), then cell sums
# cells: for sub in (ALL, EXD): small n, small fee, small vsize, large n, large fee, large vsize, all n, all fee, all value_sats,
#        small value_sats -> 10 each
NM, NC = 19, 10


def load(parts, start, end):
    day = collections.defaultdict(lambda: [0.0] * (2 * NM + 2 * NC))
    seen = collections.Counter(); files = sorted(glob.glob(os.path.join(parts, 'part_*.json.gz')))
    for f in files:
        p = json.load(gzip.open(f, 'rt'))
        seen.update(p.get('seen', {}))
        for k, m in p['mom'].items():
            d, kind = k.split('|')
            if not (start <= d <= end): continue
            v = day[d]
            for off in ((0,) if kind in DATA_KINDS else (0, NM)):
                for i in range(NM): v[off + i] += m[i]
        for k, c in p['cells'].items():
            d, kind, vc = k.split('|')
            if not (start <= d <= end): continue
            v = day[d]; n, val, fee, vb = c[0], c[1], c[2], c[3]
            for off in ((2 * NM,) if kind in DATA_KINDS else (2 * NM, 2 * NM + NC)):
                if vc in SMALL: v[off] += n; v[off + 1] += fee; v[off + 2] += vb; v[off + 9] += val
                if vc in LARGE: v[off + 3] += n; v[off + 4] += fee; v[off + 5] += vb
                v[off + 6] += n; v[off + 7] += fee; v[off + 8] += val
    return day, seen, len(files)


def slopes(m, off, xi):
    """beta_fee, beta_vs, beta_rate from summed moments; xi indexes XS."""
    n = m[off]
    if n < 2: return None
    b = off + 4 + 5 * xi; sx, sxx = m[b], m[b + 1]
    vx = sxx - sx * sx / n
    if vx <= 0: return None
    return tuple((m[b + 2 + j] - sx * m[off + 1 + j] / n) / vx for j in range(3))


def gap(m, off):
    """large/small mean fee ratio and mean vsize ratio (logs)."""
    sn, sf, sv, ln_, lf, lv = m[off:off + 6]
    if min(sn, ln_, sf, lf, sv, lv) <= 0: return None
    return math.log((lf / ln_) / (sf / sn)), math.log((lv / ln_) / (sv / sn))


def shares(m, off):
    a = m[off:off + NC]
    return {'small_tx_share': a[0] / a[6] if a[6] else None, 'small_fee_share': a[1] / a[7] if a[7] else None,
            'small_value_share': a[9] / a[8] if a[8] else None}


def vsum(vecs, idx=None):
    out = [0.0] * len(vecs[0])
    for i in (range(len(vecs)) if idx is None else idx):
        v = vecs[i]
        for j in range(len(out)): out[j] += v[j]
    return out


def boot_idx(n, rng):
    """circular moving-block bootstrap of n days, blocks of BLOCK days."""
    idx = []
    while len(idx) < n:
        s = rng.randrange(n); idx.extend((s + k) % n for k in range(BLOCK))
    return idx[:n]


def pct(xs, q):
    xs = sorted(xs); k = (len(xs) - 1) * q; f = math.floor(k); c = min(f + 1, len(xs) - 1)
    if xs[f] == -math.inf: return -math.inf
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def ratio_draws(num, den):
    """share = num/den per draw; draws with den <= 0 are undefined and ranked BELOW every defined value."""
    return [n / d if d > 0 else -math.inf for n, d in zip(num, den)]


def ci(draws):
    lo, hi = pct(draws, 0.025), pct(draws, 0.975)
    return [lo, hi]


def classify(lo, hi, bar, below_is_support):
    if below_is_support:
        return 'supported' if hi < bar else ('not supported' if lo >= bar else 'unresolved')
    return 'supported' if lo >= bar else ('not supported' if hi < bar else 'unresolved')


def mech(name, num, den, dnum, dden):
    """Contribution share num/den with the P008b denominator rules: a draw with den <= 0 is undefined and ranked below
    every defined value (never dropped, never set to zero); if the denominator's own 95% interval reaches zero or below,
    the mechanism cannot be supported through the ratio (at most unresolved). Components are always reported."""
    dd = ratio_draws(dnum, dden); lo, hi = ci(dd); dlo, dhi = ci(dden)
    out = classify(lo, hi, BAR_H2, False)
    den_ok = dlo > 0
    if not den_ok and out == 'supported': out = 'unresolved'
    return {'contribution_share_' + name: (num / den) if (den is not None and den > 0) else None, 'ci95': [lo, hi],
            'undefined_draws': sum(1 for x in dd if x == -math.inf), 'denominator_ci95': [dlo, dhi],
            'denominator_excludes_zero': den_ok, 'bar': BAR_H2, 'outcome': out}


def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--start', '--end', '--out'): ap.add_argument(k, required=True)
    o = ap.parse_args()
    day, seen, nparts = load(o.parts, o.start, o.end)
    years = collections.defaultdict(list)
    for d in sorted(day): years[int(d[:4])].append(day[d])
    test_years = [y for y in sorted(years) if len(years[y]) >= MIN_DAYS]
    rng = random.Random(SEED)
    draws = {y: [vsum(v, boot_idx(len(v), rng)) for _ in range(B)] for y, v in years.items() if y in test_years}
    point = {y: vsum(v) for y, v in years.items()}
    res = {'protocol': 'P008b', 'window': [o.start, o.end], 'parts': nparts, 'seen': {k: v for k, v in seen.items() if '|' not in k},
           'days_by_year': {y: len(v) for y, v in years.items()}, 'test_years': test_years,
           'bootstrap': {'B': B, 'block_days': BLOCK, 'seed': SEED, 'scheme': 'circular moving-block of days within each year'}}

    # descriptive series (frozen), every year
    ser = {}
    for y in sorted(point):
        m = point[y]; row = {'days': len(years[y])}
        for sub, mo, co in (('all', 0, 2 * NM), ('exd', NM, 2 * NM + NC)):
            for xi, x in enumerate(XS):
                s = slopes(m, mo, xi); row[f'{sub}_{x}'] = None if s is None else dict(zip(('b_fee', 'b_vsize', 'b_rate'), s))
            g = gap(m, co); row[f'{sub}_gap'] = None if g is None else {'ln_fee_ratio': g[0], 'ln_vsize_ratio': g[1],
                                                                         'size_share': g[1] / g[0] if g[0] > 0 else None}
            row[f'{sub}_shares'] = shares(m, co)
        ser[y] = row
    res['series'] = ser

    # H1: aggregate relationship, every test year, primary = all kinds, x = ln value sats
    h1 = {}
    for y in test_years:
        ds = [s[0] for s in (slopes(m, 0, 0) for m in draws[y]) if s is not None]
        p = slopes(point[y], 0, 0)[0]; lo, hi = ci(ds)
        h1[y] = {'b_fee': p, 'ci95': [lo, hi], 'status': classify(lo, hi, BAR_H1, True)}
    st = [v['status'] for v in h1.values()]
    out1 = 'not supported' if 'not supported' in st else ('supported' if all(s == 'supported' for s in st) else 'unresolved')
    grid = {}
    for sub, mo in (('all', 0), ('exd', NM)):
        for xi, x in enumerate(XS):
            by = {}
            for y in test_years:
                ds = [t[0] for t in (slopes(m, mo, xi) for m in draws[y]) if t is not None]
                lo, hi = ci(ds); by[y] = {'b_fee': slopes(point[y], mo, xi)[0], 'ci95': [lo, hi], 'status': classify(lo, hi, BAR_H1, True)}
            grid[f'{sub}_{x}'] = {'by_year': by, 'max_b_fee': max(v['b_fee'] for v in by.values()),
                                  'max_upper': max(v['ci95'][1] for v in by.values()),
                                  'all_years_supported': all(v['status'] == 'supported' for v in by.values())}
    robust = all(g['all_years_supported'] for g in grid.values())
    consistent = all(g['max_b_fee'] < BAR_H1 for g in grid.values())
    res['H1'] = {'claim': 'fee elasticity to value is below 0.5 in every year (proportional = 1)', 'bar': BAR_H1,
                 'by_year': h1, 'outcome': out1, 'grid': grid, 'robust': robust,
                 'sensitivity_consistent': consistent,
                 'robustness_label': 'robust' if robust else ('sensitivity-consistent only (point estimates)' if consistent else 'not robust')}

    # H2a: typical-transaction mechanism, equal-weight years, rate CONTRIBUTION share of the elasticity
    def h2a_stat(ms):
        sl = [slopes(m, 0, 0) for m in ms]
        return sum(t[2] for t in sl) / len(sl), sum(t[1] for t in sl) / len(sl), sum(t[0] for t in sl) / len(sl)
    pr, pv_, pf = h2a_stat([point[y] for y in test_years])
    dr = [h2a_stat([draws[y][i] for y in test_years]) for i in range(B)]
    res['H2a'] = mech('rate', pr, pf, [a for a, _, _ in dr], [c for _, _, c in dr])
    res['H2a'].update({'claim': 'for the typical transaction, most of the elasticity comes from fee rate (sat/vB), not size',
                       'components': {'mean_b_rate': pr, 'mean_b_vsize': pv_, 'mean_b_fee': pf,
                                      'ci95_b_rate': ci([a for a, _, _ in dr]), 'ci95_b_vsize': ci([b for _, b, _ in dr]),
                                      'ci95_b_fee': ci([c for _, _, c in dr])},
                       'years_rate_gt_size': sum(1 for y in test_years if slopes(point[y], 0, 0)[2] > slopes(point[y], 0, 0)[1]),
                       'years': len(test_years),
                       'note': 'not supported means size carries most of the typical-transaction relationship'})

    # H2b: average-gap mechanism, data-excluded primary, raw beside; size CONTRIBUTION share of the log gap
    def h2b(ms, off):
        g = [gap(m, off) for m in ms]
        if any(x is None for x in g): return None
        return sum(x[1] for x in g) / len(g), sum(x[0] for x in g) / len(g)
    h2b_res = {}
    for sub, off in (('exd', 2 * NM + NC), ('all', 2 * NM)):
        pv = h2b([point[y] for y in test_years], off)
        dv = [h2b([draws[y][i] for y in test_years], off) for i in range(B)]
        nnone = sum(1 for x in dv if x is None)
        dv = [x if x is not None else (0.0, 0.0) for x in dv]   # a missing class in a resample = undefined share, kept
        r = mech('size', pv[0] if pv else None, pv[1] if pv else None, [a for a, _ in dv], [b for _, b in dv])
        r['components'] = {'mean_ln_vsize_ratio': pv[0] if pv else None, 'mean_ln_fee_ratio': pv[1] if pv else None,
                           'ci95_ln_vsize_ratio': ci([a for a, _ in dv]), 'ci95_ln_fee_ratio': ci([b for _, b in dv])}
        r['resamples_missing_a_class'] = nnone
        h2b_res[sub] = r
    res['H2b'] = {'claim': 'transaction size (vbytes) accounts for most of the average-fee gap between large (>= $10k) and small (< $100) transactions',
                  'bar': BAR_H2, 'primary': 'exd', 'outcome': h2b_res['exd']['outcome'], 'by_series': h2b_res,
                  'qualification': 'operational comparison of log mean-size and log mean-fee gaps; not an exact accounting decomposition of average fees '
                                   '(mean(vbytes x rate) != mean(vbytes) x mean(rate)); the complement is NOT an exact fee-rate contribution'}

    # H3: data-carrying patterns materially distort the recent small class
    h3 = {}
    for y in [y for y in test_years if y >= H3_YEARS_FROM]:
        f = lambda m: shares(m, 2 * NM)['small_tx_share'] - shares(m, 2 * NM + NC)['small_tx_share']
        lo, hi = ci([f(m) for m in draws[y]])
        h3[y] = {'raw_minus_exd': f(point[y]), 'ci95': [lo, hi], 'status': classify(lo, hi, BAR_H3, False)}
    def prevalence(m):
        a, e = m[2 * NM:2 * NM + NC], m[2 * NM + NC:2 * NM + 2 * NC]
        dsmall = a[0] - e[0]
        return (dsmall / a[0] if a[0] else None, dsmall / a[6] if a[6] else None)
    prev = {}
    for y in sorted(point):
        p1, p2 = prevalence(point[y]); row = {'data_share_of_raw_small_class': p1, 'data_small_share_of_all_tx': p2}
        if y in draws:
            row['ci95_of_raw_small_class'] = ci([prevalence(m)[0] for m in draws[y]])
            row['ci95_of_all_tx'] = ci([prevalence(m)[1] for m in draws[y]])
        prev[y] = row
    st = [v['status'] for v in h3.values()]
    res['H3'] = {'measures': 'raw small share (small / all tx) minus data-excluded small share (non-data small / all non-data tx): '
                             'two classification universes with different denominators; NOT the share of all transactions that are data-carrying small transactions',
                 'descriptive_prevalence': prev,'claim': f'raw small-transaction share exceeds the data-excluded share by >= 10 points in every year from {H3_YEARS_FROM}',
                 'bar': BAR_H3, 'by_year': h3,
                 'outcome': 'not supported' if 'not supported' in st else ('supported' if st and all(s == 'supported' for s in st) else 'unresolved')}
    def clean(x):
        if isinstance(x, float): return x if math.isfinite(x) else None
        if isinstance(x, dict): return {str(k): clean(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)): return [clean(v) for v in x]
        return x
    json.dump(clean(res), open(o.out, 'w'), indent=1)
    print({k: res[k]['outcome'] for k in ('H1', 'H2a', 'H2b', 'H3')}, 'H1 robust:', res['H1']['robust'])


if __name__ == '__main__':
    main()

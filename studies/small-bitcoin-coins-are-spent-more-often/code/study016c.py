#!/usr/bin/env python3
"""study016c.py: P016c, #16 confirmation of the age decomposition of value-weighted spending velocity (frozen Dec 12, 2026).
The Economic Node. AGGREGATES ONLY. Coins (UTXOs), not people. Reads data/p016/fullchain-979718 (cohort_created.csv.gz,
cohort_spent.csv.gz, bin_times.csv): every coin, keyed by 1,000-block creation bin and sats decade (dec = floor(log10 sats)).
Velocity(Q) = 4 x (spent during Q from the stock existing at Q start) / (that stock). Same-quarter create-and-spend is outside
the measure by construction (it is the circulation of the existing stock). Ages at Q start from the bin START time (trap T8).
Decomposition per quarter: actual A = sum_b mix_b h_b; ageing-only M = sum_b mix_b H_b; fixed-mix F = sum_b MIX_b h_b;
residual R = A - M; H, MIX = base-period hazards and age mix. Window value = mean of its quarters.
Intervals: circular moving-block bootstrap of quarters (block 2 quarters) within each window (base, early, late) separately,
2,000 resamples, seed 16. They show dependence on particular quarters; eras are not independent samples.
Run ONCE after the stamp: python3 -I study016c.py --chain data/p016/fullchain-979718 --out results016c.json
"""
import argparse, collections, csv, datetime as dt, gzip, json, math, random, statistics

END_TS = 1796553333            # time of the last bin (height 979,000); the data end at 979,718 (Dec 9, 2026)
B, SEED, BLOCK = 2000, 16, 2
BANDS = {  # name -> list of (label, lo_years, hi_years)
    'primary6': [('<1q', 0, .25), ('2-3q', .25, 1), ('1-2y', 1, 2), ('2-4y', 2, 4), ('4-8y', 4, 8), ('8y+', 8, 99)],
    'coarse5': [('<1y', 0, 1), ('1-2y', 1, 2), ('2-4y', 2, 4), ('4-8y', 4, 8), ('8y+', 8, 99)],
    'alt6': [('<6m', 0, .5), ('6-12m', .5, 1), ('1-3y', 1, 3), ('3-5y', 3, 5), ('5-8y', 5, 8), ('8y+', 8, 99)]}
BASES = {'2013-16': (2013, 2016), '2012-15': (2012, 2015), '2014-17': (2014, 2017)}
MIN_DECS = {'dec>=3': 3, 'dec>=4': 4, 'all': 0}
EARLY, EARLY_ALT, MID, LATE, Y2026 = (2016, 2017), (2015, 2017), (2020, 2022), (2023, 2025), (2026, 2026)
SIZE = lambda d: 'small' if d <= 5 else 'mid' if d <= 7 else 'large'
THIN = 0.005   # a band with < 0.5% of base-period stock borrows the hazard of the next younger band


def qstart(y, q): return int(dt.datetime(y, 3 * q - 2, 1, tzinfo=dt.timezone.utc).timestamp())


def qfrac(y, q):
    s = qstart(y, q); e = qstart(y + (q == 4), q % 4 + 1)
    return min(1.0, max(0.0, (END_TS - s) / (e - s)))


def load(chain):
    """-> rows[(y,q)] = list of (age_years, dec, stock_n, stock_sats, spent_n, spent_sats) at quarter start."""
    bt = {int(r['hbin']): int(r['time']) for r in csv.DictReader(open(chain + '/bin_times.csv'))}
    cre = collections.defaultdict(lambda: [0, 0])
    for r in csv.DictReader(gzip.open(chain + '/cohort_created.csv.gz', 'rt')):
        c = cre[(int(r['hbin']), int(r['dec']))]; c[0] += int(r['n']); c[1] += int(r['sats'])
    sp = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))   # (y,q) -> key -> [n, sats]
    for r in csv.DictReader(gzip.open(chain + '/cohort_spent.csv.gz', 'rt')):
        y, m = int(r['spend_month'][:4]), int(r['spend_month'][5:7])
        c = sp[(y, (m - 1) // 3 + 1)][(int(r['hbin']), int(r['dec']))]; c[0] += int(r['n']); c[1] += int(r['sats'])
    cum = collections.defaultdict(lambda: [0, 0])
    rows = {}
    for y in range(2010, 2027):
        for q in (1, 2, 3, 4):
            t0 = qstart(y, q)
            if t0 > END_TS: break
            cur = sp.get((y, q), {})
            L = []
            for k, (n, s) in cre.items():
                if bt[k[0]] >= t0: continue
                cn, cs = cum[k]; sn, ss = n - cn, s - cs
                if sn <= 0 and ss <= 0: continue
                v = cur.get(k, (0, 0))
                L.append(((t0 - bt[k[0]]) / 86400 / 365.25, k[1], sn, ss, v[0], v[1]))
            rows[(y, q)] = L
            for k, v in cur.items():
                cum[k][0] += v[0]; cum[k][1] += v[1]
    return rows


def tabulate(rows, bands, min_dec, sizes=None):
    """-> T[(y,q)] = {band: [stock_n, stock_sats, spent_n, spent_sats]} restricted to dec >= min_dec (and size classes)."""
    T = {}
    for yq, L in rows.items():
        t = {b[0]: [0, 0, 0, 0] for b in bands}
        for age, d, sn, ss, pn, ps in L:
            if d < min_dec or (sizes and SIZE(d) not in sizes): continue
            lab = next(b[0] for b in bands if b[1] <= age < b[2])
            a = t[lab]; a[0] += sn; a[1] += ss; a[2] += pn; a[3] += ps
        T[yq] = t
    return T


def in_win(yq, w): return w[0] <= yq[0] <= w[1]


def base_params(T, bands, base_qs, w):
    labs = [b[0] for b in bands]
    st = {b: sum(T[q][b][w] for q in base_qs) for b in labs}; spd = {b: sum(T[q][b][2 + w] for q in base_qs) for b in labs}
    tot = sum(st.values())
    H = {b: (4 * spd[b] / st[b] if st[b] else 0.0) for b in labs}
    for i, b in enumerate(labs):              # thin old bands borrow the next younger band's hazard
        if i and st[b] < THIN * tot: H[b] = H[labs[i - 1]]
    MIX = {b: st[b] / tot for b in labs}
    return H, MIX


def quarter_vals(T, bands, w, H, MIX, qs):
    labs = [b[0] for b in bands]; out = []
    for q in qs:
        f = qfrac(*q); t = T[q]; tot = sum(t[b][w] for b in labs)
        if f <= 0 or tot <= 0: continue
        h = {b: (4 * t[b][2 + w] / f / t[b][w] if t[b][w] > 0 else 0.0) for b in labs}
        mix = {b: t[b][w] / tot for b in labs}
        A = sum(mix[b] * h[b] for b in labs); M = sum(mix[b] * H[b] for b in labs); F = sum(MIX[b] * h[b] for b in labs)
        out.append((A, M, F, A - M))
    return out


def window(vals):
    return tuple(statistics.fmean(v[i] for v in vals) for i in range(4)) if vals else (math.nan,) * 4


def stats(T, bands, w, base_qs, early_qs, late_qs, mid_qs=()):
    H, MIX = base_params(T, bands, base_qs, w)
    E = window(quarter_vals(T, bands, w, H, MIX, early_qs)); Lt = window(quarter_vals(T, bands, w, H, MIX, late_qs))
    d_act = E[0] - Lt[0]
    out = {'early': dict(zip('AMFR', E)), 'late': dict(zip('AMFR', Lt)),
           'decline_actual': d_act, 'decline_ageing_only': E[1] - Lt[1],
           'share_accounted': (E[1] - Lt[1]) / d_act if d_act > 0 else math.nan,
           'fixed_mix_ratio': Lt[2] / E[2] if E[2] else math.nan}
    if mid_qs:
        Md = window(quarter_vals(T, bands, w, H, MIX, mid_qs)); out['mid'] = dict(zip('AMFR', Md))
        out['fixed_mix_ratio_vs_2020_22'] = Lt[2] / Md[2] if Md[2] else math.nan
    return out


def resample(qs, rng):
    n = len(qs); k = math.ceil(n / BLOCK); out = []
    for _ in range(k):
        s = rng.randrange(n); out += [qs[(s + j) % n] for j in range(BLOCK)]
    return out[:n]


def boot(T, bands, w, base_qs, early_qs, late_qs, keys, mid_qs=()):
    """Returns (ci, draws). The same seed and window lengths give the SAME resampled quarters in every call, so draws of
    different size classes are aligned resample by resample. H1 share: a resample whose actual early->late fall is zero or
    negative has no defined share; it is kept and ranked BELOW every defined value (-inf), so it can only lower the bound.
    Intervals: percentile, 2.5th and 97.5th of all B draws (undefined ones included as -inf)."""
    rng = random.Random(SEED); draws = {k: [] for k in keys}
    for _ in range(B):
        s = stats(T, bands, w, resample(base_qs, rng), resample(early_qs, rng), resample(late_qs, rng),
                  resample(mid_qs, rng) if mid_qs else ())
        for k in keys:
            v = get(s, k)
            draws[k].append(-math.inf if (k == 'share_accounted' and (s['decline_actual'] <= 0 or math.isnan(v))) else v)
    return {k: pct(v) for k, v in draws.items()}, draws


def pct(v):
    v = sorted(v); return [v[int(.025 * len(v))], v[int(.975 * len(v)) - 1]]


def get(s, k):
    a, *b = k.split('.'); return s[a][b[0]] if b else s[a]


def classify(lo, hi, bar, above=True):
    if above: return 'supported' if lo >= bar else 'not supported' if hi < bar else 'unresolved'
    return 'supported' if hi <= bar else 'not supported' if lo > bar else 'unresolved'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--chain', required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    rows = load(a.chain); allq = sorted(rows)
    qsel = lambda win: [q for q in allq if in_win(q, win) and qfrac(*q) > 0]
    res = {'protocol': 'P016c', 'B': B, 'seed': SEED, 'block_quarters': BLOCK}
    # ---- primary specification
    Tv = tabulate(rows, BANDS['primary6'], 3)
    base, early, late, mid = qsel(BASES['2013-16']), qsel(EARLY), qsel(LATE), qsel(MID)
    P = stats(Tv, BANDS['primary6'], 1, base, early, late, mid)
    ci, dv = boot(Tv, BANDS['primary6'], 1, base, early, late,
                  ['share_accounted', 'fixed_mix_ratio', 'fixed_mix_ratio_vs_2020_22', 'late.R', 'decline_actual'], mid)
    res['primary_value'] = {'point': P, 'ci95': ci}
    res['H1'] = {'rule': 'share of the early->late fall in value velocity predicted by ageing alone; lower 95% bound >= 0.5',
                 'point': P['share_accounted'], 'ci95': ci['share_accounted'],
                 'resamples_with_no_fall': sum(1 for x in dv['share_accounted'] if x == -math.inf),
                 'outcome': classify(*ci['share_accounted'], 0.5)}
    res['H2'] = {'rule': 'fixed-mix value velocity, late / early; no material fall if lower 95% bound >= 0.75; '
                         'material fall if upper bound < 0.75', 'point': P['fixed_mix_ratio'], 'ci95': ci['fixed_mix_ratio'],
                 'outcome': classify(*ci['fixed_mix_ratio'], 0.75),
                 'reported_vs_2020_22': {'point': P['fixed_mix_ratio_vs_2020_22'], 'ci95': ci['fixed_mix_ratio_vs_2020_22']}}
    # ---- sensitivity grid (27 specs, value): H1 share and H2 ratio, point only
    grid = []
    for bn, bands in BANDS.items():
        for mn, md in MIN_DECS.items():
            T = tabulate(rows, bands, md)
            for kn, kw in BASES.items():
                s = stats(T, bands, 1, qsel(kw), early, late)
                grid.append({'bands': bn, 'min_size': mn, 'base': kn, 'share_accounted': s['share_accounted'],
                             'fixed_mix_ratio': s['fixed_mix_ratio']})
    n_ok = sum(1 for g in grid if g['share_accounted'] >= 0.5); n_h2 = sum(1 for g in grid if g['fixed_mix_ratio'] >= 0.75)
    res['sensitivity'] = {'specs': grid, 'H1_share_ge_0.5': f'{n_ok}/{len(grid)}', 'H2_ratio_ge_0.75': f'{n_h2}/{len(grid)}',
                          'H1_robust': n_ok >= 18, 'H2_robust': n_h2 >= 18,
                          'early_2015_17': stats(Tv, BANDS['primary6'], 1, base, qsel(EARLY_ALT), late)['share_accounted']}
    # ---- H3 count, by size class
    Tc = tabulate(rows, BANDS['primary6'], 3)
    C = stats(Tc, BANDS['primary6'], 0, base, early, late)
    cic, dc = boot(Tc, BANDS['primary6'], 0, base, early, late, ['late.R'])
    sz, dz = {}, {}
    for k in ('small', 'mid', 'large'):
        Ts = tabulate(rows, BANDS['primary6'], 3, {k})
        ck, dk = boot(Ts, BANDS['primary6'], 0, base, early, late, ['late.R'])
        sz[k] = {'late_R': stats(Ts, BANDS['primary6'], 0, base, early, late)['late']['R'], 'ci95': ck['late.R']}
        dz[k] = dk['late.R']
    gap_pt = sz['small']['late_R'] - max(sz['mid']['late_R'], sz['large']['late_R'])
    gap_ci = pct([a - max(b, c) for a, b, c in zip(dz['small'], dz['mid'], dz['large'])])   # aligned resamples
    a_pass, a_contra = cic['late.R'][0] >= 0.05, cic['late.R'][1] < 0.05
    b_pass, b_contra = gap_ci[0] >= 0.05, gap_ci[1] < 0.05
    res['H3'] = {'rule': '(a) count residual 2023-25 >= 0.05; (b) small-coin (<0.01 BTC) residual exceeds the larger of the '
                         '0.01-1 BTC and 1+ BTC residuals by >= 0.05 (gap bootstrapped on aligned resamples). Supported: '
                         'both lower bounds clear 0.05. Not supported: either upper bound below 0.05. Otherwise unresolved.',
                 'count_late_R': C['late']['R'], 'ci95': cic['late.R'], 'by_size': sz,
                 'small_gap': gap_pt, 'small_gap_ci95': gap_ci,
                 'conditions': {'a': 'pass' if a_pass else 'contradicted' if a_contra else 'not established',
                                'b': 'pass' if b_pass else 'contradicted' if b_contra else 'not established'},
                 'outcome': 'supported' if a_pass and b_pass else 'not supported' if a_contra or b_contra else 'unresolved'}
    # ---- 2026 (seen in session 5; descriptive recomputation, NOT held out)
    y26 = qsel(Y2026); H, MIX = base_params(Tv, BANDS['primary6'], base, 1)
    res['y2026_descriptive'] = {'value': dict(zip('AMFR', window(quarter_vals(Tv, BANDS['primary6'], 1, H, MIX, y26)))),
                                'note': 'seen in exploration (session 5); partial Q4; not a held-out test'}
    json.dump(res, open(a.out, 'w'), indent=1, default=float)
    for k in ('H1', 'H2', 'H3'): print(k, res[k]['outcome'])


if __name__ == '__main__':
    main()

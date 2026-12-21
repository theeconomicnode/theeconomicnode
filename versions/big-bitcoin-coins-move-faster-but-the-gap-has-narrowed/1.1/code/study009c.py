#!/usr/bin/env python3
"""study009c.py: P009c, #9 v1 frozen test (turnover by coin size, by era, with and without 10,000+ BTC coins).
The Economic Node. AGGREGATES ONLY. Coins (UTXOs), not people. Reads:
  --coins   scan 2 econ_coins.csv (day, band b0..b8; created_sats, spent_n, spent_sats, spent_age_blocks), every coin
  --chain   data/p016/fullchain-979718 (cohort_created/spent.csv.gz, bin_times.csv): only coins of 10,000+ BTC (dec >= 12)
Writes one JSON. Run ONCE after the stamp. Seed 9, 1,000 month-block bootstrap resamples (3-month blocks within period).
Turnover(period, band) = 365.25 x (BTC spent in the period) / (sum over the period's days of end-of-day stock), i.e.
spent / average stock, per year. Intervals describe dependence on particular months; eras are not independent samples.
Usage: python3 -I study009c.py --coins data/scan2/econ_coins.csv --chain data/p016/fullchain-979718 --out results009c.json
"""
import argparse, bisect, collections, csv, datetime as dt, gzip, json, math, random

BANDS = ['b%d' % i for i in range(1, 9)]
PERIODS = {'full_2014_2025': ('2014-01-01', '2025-12-31'), 'era1_2014_2019': ('2014-01-01', '2019-12-31'),
           'era2_2020_2022': ('2020-01-01', '2022-12-31'), 'era3_2023_2025': ('2023-01-01', '2025-12-31'),
           'heldout_2026': ('2026-01-01', '2026-12-08')}
ERAS = ['era1_2014_2019', 'era2_2020_2022', 'era3_2023_2025']
B, SEED, BLOCK = 1000, 9, 3
DAY = 86400


def months(a, z):
    out, d = [], dt.date.fromisoformat(a)
    while d <= dt.date.fromisoformat(z):
        out.append(d.strftime('%Y-%m')); d = (d.replace(day=28) + dt.timedelta(days=4)).replace(day=1)
    return out


def load_coins(path):
    """Monthly per band: S spent sats, K stock-days (sats x days, end-of-day stock), N spent coins, A age-blocks sum."""
    rows = collections.defaultdict(dict)
    for r in csv.DictReader(open(path)):
        rows[r['day']][r['band']] = r
    stock = collections.defaultdict(float)
    M = collections.defaultdict(lambda: collections.defaultdict(lambda: [0.0, 0.0, 0.0, 0.0]))
    d, last = dt.date.fromisoformat(min(rows)), dt.date.fromisoformat(PERIODS['heldout_2026'][1])
    while d <= last:
        k = d.isoformat(); day = rows.get(k, {})
        for b in ['b0'] + BANDS:
            r = day.get(b)
            if r:
                stock[b] += float(r['created_sats']) - float(r['spent_sats'])
            if b == 'b0': continue
            m = M[k[:7]][b]
            if r:
                m[0] += float(r['spent_sats']); m[2] += float(r['spent_n']); m[3] += float(r['spent_age_blocks'])
            m[1] += stock[b]
        d += dt.timedelta(days=1)
    return M


def load_10k(chain):
    """Coins created at >= 10,000 BTC (dec >= 12). Exact monthly spending (S, N, A) and stock-day BOUNDS (KL, KU):
    creation is known only to its 1,000-block bin and spending to its month, so a coin is surely present from its bin's
    END to the START of its spend month (lower) and at most from its bin's START to the END of its spend month (upper)."""
    bt = {int(r['hbin']): int(r['time']) for r in csv.DictReader(open(chain + '/bin_times.csv'))}
    hb = sorted(bt)
    bend = {h: bt[hb[i + 1]] if i + 1 < len(hb) else bt[h] + 1000 * 600 for i, h in enumerate(hb)}
    created = collections.defaultdict(float)
    for r in csv.DictReader(gzip.open(chain + '/cohort_created.csv.gz', 'rt')):
        if int(r['dec']) >= 12: created[int(r['hbin'])] += float(r['sats'])
    spent = collections.defaultdict(float)
    S = collections.defaultdict(lambda: [0.0, 0.0, 0.0])
    for r in csv.DictReader(gzip.open(chain + '/cohort_spent.csv.gz', 'rt')):
        if int(r['dec']) < 12: continue
        h, sm = int(r['hbin']), r['spend_month']
        spent[(h, sm)] += float(r['sats'])
        s = S[sm]; s[0] += float(r['sats']); s[1] += float(r['n']); s[2] += float(r['age_blocks_sum'])
    mstart = lambda m: dt.datetime(int(m[:4]), int(m[5:7]), 1, tzinfo=dt.timezone.utc).timestamp()
    mend = lambda m: mstart(dt.date(int(m[:4]) + (m[5:7] == '12'), int(m[5:7]) % 12 + 1, 1).strftime('%Y-%m'))
    cut = mend('2026-12')
    allm = months('2009-01-01', '2026-12-31')
    KL, KU = collections.defaultdict(float), collections.defaultdict(float)
    def add(K, sats, a, z):
        if z <= a: return
        for m in allm:
            lo, hi = max(a, mstart(m)), min(z, mend(m))
            if hi > lo: K[m] += sats * (hi - lo) / DAY
    left = dict(created)
    for (h, sm), sats in spent.items():
        left[h] -= sats
        add(KL, sats, bend[h], mstart(sm)); add(KU, sats, bt[h], mend(sm))
    for h, sats in left.items():
        if sats > 0: add(KL, sats, bend[h], cut); add(KU, sats, bt[h], cut)
    return S, KL, KU


def turnover(M, ms, b):
    S = sum(M[m][b][0] for m in ms); K = sum(M[m][b][1] for m in ms)
    return 365.25 * S / K if K > 0 else float('nan')


def age_days(M, ms, b):
    n = sum(M[m][b][2] for m in ms)
    return sum(M[m][b][3] for m in ms) / n / 144 if n else float('nan')


def slope_ratio(T):
    """exp(7 x OLS slope of ln turnover on band index 1..8): implied b8/b1 ratio from all eight bands."""
    x = list(range(1, 9)); y = [math.log(T[b]) for b in BANDS]
    mx, my = sum(x) / 8, sum(y) / 8
    return math.exp(7 * sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x))


def spearman(v):
    r = sorted(range(len(v)), key=lambda i: v[i]); rk = [0] * len(v)
    for pos, i in enumerate(r): rk[i] = pos + 1
    n = len(v); return 1 - 6 * sum((rk[i] - (i + 1)) ** 2 for i in range(n)) / (n * (n * n - 1))


def ex10k(M, X, ms, which):
    """b8 turnover without coins created at 10,000+ BTC; which = 'KU' (conservative: largest stock removed) or 'KL'."""
    S10, KL, KU = X; K10 = KU if which == 'KU' else KL
    S = sum(M[m]['b8'][0] for m in ms) - sum(S10[m][0] for m in ms if m in S10)
    K = sum(M[m]['b8'][1] for m in ms) - sum(K10[m] for m in ms)
    return 365.25 * S / K


def resample(ms, rng):
    blocks = [ms[i:i + BLOCK] for i in range(0, len(ms), BLOCK)]
    return [m for _ in blocks for m in rng.choice(blocks)]


def ci(xs):
    xs = sorted(x for x in xs if not math.isnan(x)); return [xs[int(0.025 * len(xs))], xs[int(0.975 * len(xs)) - 1]]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--coins', required=True); ap.add_argument('--chain', required=True)
    ap.add_argument('--out', required=True); a = ap.parse_args()
    M = load_coins(a.coins); X = load_10k(a.chain); rng = random.Random(SEED)
    P = {p: months(*v) for p, v in PERIODS.items()}
    res = {'protocol': 'P009c', 'unit': 'coins (UTXOs), not people', 'bootstrap': f'{B} resamples, {BLOCK}-month blocks within period, seed {SEED}'}
    res['turnover'] = {p: {b: turnover(M, ms, b) for b in BANDS} for p, ms in P.items()}
    res['mean_age_days'] = {p: {b: age_days(M, ms, b) for b in BANDS} for p, ms in P.items()}
    # H1: size gradient over 2014-2025
    full = P['full_2014_2025']; t = res['turnover']['full_2014_2025']
    bs = []
    for _ in range(B):
        mm = resample(full, rng); tb = {b: turnover(M, mm, b) for b in BANDS}
        bs.append((tb['b8'] / tb['b1'], spearman([tb[b] for b in BANDS])))
    r81 = t['b8'] / t['b1']; rho = spearman([t[b] for b in BANDS])
    res['H1'] = {'ratio_b8_b1': r81, 'ratio_ci': ci([x[0] for x in bs]), 'spearman': rho, 'spearman_ci': ci([x[1] for x in bs])}
    res['H1']['supported'] = res['H1']['ratio_ci'][0] >= 2.0 and rho >= 0.7
    # H2: era dependence of the gradient
    Q = {e: slope_ratio(res['turnover'][e]) for e in ERAS}
    D = max(Q.values()) / min(Q.values()); bd = []
    for _ in range(B):
        qb = {e: slope_ratio({b: turnover(M, mm, b) for b in BANDS}) for e in ERAS for mm in [resample(P[e], rng)]}
        bd.append(max(qb.values()) / min(qb.values()))
    res['H2'] = {'implied_b8_b1_by_era': Q, 'max_over_min': D, 'max_over_min_ci': ci(bd),
                 'adjacent_inversions_by_era': {e: sum(1 for i in range(7) if res['turnover'][e][BANDS[i + 1]] < res['turnover'][e][BANDS[i]]) for e in ERAS}}
    res['H2']['supported'] = res['H2']['max_over_min_ci'][0] >= 2.0
    # H3: 2020-22 100+ BTC turnover without coins of 10,000+ BTC (stock bounds; spending exact)
    ex = {p: {'conservative_KU': ex10k(M, X, ms, 'KU'), 'other_bound_KL': ex10k(M, X, ms, 'KL')} for p, ms in P.items()}
    e2 = P['era2_2020_2022']; T8 = res['turnover']['era2_2020_2022']['b8']
    rmin = 1 - ex['era2_2020_2022']['conservative_KU'] / T8; rmax = 1 - ex['era2_2020_2022']['other_bound_KL'] / T8
    S10 = X[0]
    res['H3'] = {'b8_turnover_all': T8, 'b8_turnover_ex10k_bounds': ex, 'reduction_min': rmin, 'reduction_max': rmax,
                 'share_of_b8_spending_from_10k_by_period': {p: sum(S10[m][0] for m in ms if m in S10) / sum(M[m]['b8'][0] for m in ms) for p, ms in P.items()},
                 'ex10k_era2_over_era1_conservative': ex['era2_2020_2022']['conservative_KU'] / ex['era1_2014_2019']['conservative_KU'],
                 'ex10k_era3_over_era1_conservative': ex['era3_2023_2025']['conservative_KU'] / ex['era1_2014_2019']['conservative_KU'],
                 'mean_age_days_10k': {p: (sum(S10[m][2] for m in ms if m in S10) / max(sum(S10[m][1] for m in ms if m in S10), 1) / 144) for p, ms in P.items()}}
    res['H3']['era2_no_longer_exceptional'] = res['H3']['ex10k_era2_over_era1_conservative'] <= 1.25
    res['H3']['outcome'] = 'supported' if rmin >= 0.5 else ('not supported' if rmax < 0.5 else 'unresolved by bounds')
    # H4 (held-out 2026): has the 2020-22 episode returned?
    h = res['turnover']['heldout_2026']['b8']; res['H4'] = {'b8_2026': h, 'b8_era2': T8, 'b8_era3': res['turnover']['era3_2023_2025']['b8'], 'ratio_2026_over_era2': h / T8}
    res['H4']['supported'] = h / T8 <= 0.5
    json.dump(res, open(a.out, 'w'), indent=1, sort_keys=True)


if __name__ == '__main__':
    main()

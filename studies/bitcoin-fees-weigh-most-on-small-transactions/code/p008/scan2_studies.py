#!/usr/bin/env python3
"""
scan2_studies.py: frozen confirmatory analysis for studies #3, #5, #8 and #9 on scan 2's tables.
The Economic Node. Aggregates only. Pure Python 3 standard library (no numpy/pandas needed).

Protocols: research/protocols/scan2/P03-payday.md, P05-clock.md, P08-fees.md, P09-coins.md.
This file is frozen together with them (see MANIFEST); any change after freezing is a new, dated amendment.

Usage:
  python3 -I scan2_studies.py --dir /path/to/econ --study all --out results.json [--end-day 2026-12-08]
Inputs (written by econ_scan.py sha256 3d5fcd97...ba0a5e): econ_shape.csv, econ_hourly.csv, econ_fees.csv, econ_coins.csv
Output: one JSON file with every number the protocols name, plus the outcome class of each primary test.
"""
import argparse, bisect, csv, datetime as dt, json, math, os, random, statistics, sys

SEED = 20261209
BOOT = 10000
D = dt.date


def day(s):
    return D.fromisoformat(s)


def read_csv(path):
    with open(path, newline='') as f:
        r = csv.DictReader(f)
        for row in r:
            yield row


def num(row, k):
    v = row.get(k)
    return float(v) if v not in (None, '') else 0.0


def pct(xs, q):
    xs = sorted(xs)
    if not xs:
        return float('nan')
    i = (len(xs) - 1) * q
    lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def boot_mean(groups, rng, reps=BOOT):
    """bootstrap the mean of per-group values, resampling groups (each group = list of values)"""
    groups = [g for g in groups if g]
    flat = lambda gs: [x for g in gs for x in g]
    est = statistics.fmean(flat(groups))
    draws = []
    for _ in range(reps):
        s = [groups[rng.randrange(len(groups))] for _ in groups]
        draws.append(statistics.fmean(flat(s)))
    return est, pct(draws, 0.025), pct(draws, 0.05), pct(draws, 0.95), pct(draws, 0.975)


def spearman(xs, ys):
    def ranks(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    rx, ry = ranks(xs), ranks(ys)
    mx, my = statistics.fmean(rx), statistics.fmean(ry)
    num_ = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num_ / den if den else float('nan')


# ---------------------------------------------------------------- #3 payday
def study3(dirp, end_day, rng):
    per = {}
    for row in read_csv(os.path.join(dirp, 'econ_shape.csv')):
        if row['size'] != 'small':
            continue
        d = day(row['day'])
        a = per.setdefault(d, [0.0, 0.0, 0.0])
        a[0] += num(row, 'n'); a[1] += num(row, 'usd_near'); a[2] += num(row, 'usd_bg')
    first, last = D(2014, 1, 1), min(end_day, D(2026, 11, 30))
    S = {d: (v[1] - v[2] / 2) / v[0] for d, v in per.items() if first <= d <= last and v[0] >= 200}

    def adj(d):  # weekend payday -> previous Friday
        wd = d.weekday()
        return d - dt.timedelta(days=1) if wd == 5 else (d - dt.timedelta(days=2) if wd == 6 else d)

    months = sorted({(d.year, d.month) for d in S})
    paydays, nominal_weekend, events = set(), set(), []
    for (y, m) in months:
        for dd in (1, 15):
            nd = D(y, m, dd)
            pd = adj(nd)
            paydays.add(pd)
            if nd != pd:
                nominal_weekend.add(nd)
                mon = nd + dt.timedelta(days=(7 - nd.weekday()) % 7 or 7)   # following Monday
                events.append((pd, mon))
    after_pay = {p + dt.timedelta(days=1) for p in paydays}
    # residual: S minus mean of same month, same weekday, non-payday, non-day-after days
    cell = {}
    for d, s in S.items():
        if d in paydays or d in after_pay or d in nominal_weekend:
            continue
        cell.setdefault((d.year, d.month, d.weekday()), []).append(s)
    cm = {k: statistics.fmean(v) for k, v in cell.items() if v}

    def resid(d):
        k = (d.year, d.month, d.weekday())
        return S[d] - cm[k] if d in S and k in cm else None

    t1_groups = {}
    for p in paydays:
        r = resid(p)
        if r is not None:
            t1_groups.setdefault((p.year, p.month), []).append(r)
    t1 = boot_mean(list(t1_groups.values()), rng)
    ev = []
    for f, mo in events:
        rf, rm = resid(f), resid(mo)
        if rf is not None and rm is not None:
            ev.append([rf - rm])
    t2 = boot_mean(ev, rng) if len(ev) >= 2 else (float('nan'),) * 5
    meanS = statistics.fmean(S.values())
    t1_pass, t2_pass = t1[2] > 0, (len(ev) >= 40 and t2[2] > 0)
    if len(ev) < 40:
        outcome = 'not identifiable (fewer than 40 weekend-shift events)'
    elif t1_pass and t2_pass:
        outcome = 'supported: pay-cycle effect that moves with the payday'
    elif t1_pass:
        outcome = 'calendar-driven: payday-date excess that does not move with the payday'
    else:
        outcome = 'null: no payday excess'
    return {'days_used': len(S), 'mean_share': meanS,
            'T1_beta': t1[0], 'T1_beta_rel': t1[0] / meanS if meanS else None, 'T1_ci90_lower': t1[2], 'T1_ci95': [t1[1], t1[4]],
            'T2_events': len(ev), 'T2_gamma': t2[0], 'T2_ci90_lower': t2[2], 'T2_ci95': [t2[1], t2[4]],
            'outcome': outcome}


# ---------------------------------------------------------------- #5 clock
def nth_sunday(y, m, n):
    d = D(y, m, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def last_sunday(y, m):
    d = D(y, m + 1, 1) - dt.timedelta(days=1) if m < 12 else D(y, 12, 31)
    return d - dt.timedelta(days=(d.weekday() - 6) % 7)


def study5(dirp, end_day, rng, size='small'):
    H = {}
    for row in read_csv(os.path.join(dirp, 'econ_hourly.csv')):
        if size != 'all' and row['size'] != size:
            continue
        d = day(row['day'])
        H.setdefault(d, [0.0] * 24)[int(row['hour'])] += num(row, 'n')

    def curve(days):
        v = [0.0] * 24
        for d in days:
            if d in H:
                v = [a + b for a, b in zip(v, H[d])]
        t = sum(v)
        return [x / t for x in v] if t else None

    def est(sunday, direction, before_days=None):
        b = before_days or [sunday - dt.timedelta(days=k) for k in range(1, 7)]
        a = [sunday + dt.timedelta(days=k) for k in range(1, 7)]
        pb, pa = curve(b), curve(a)
        if not pb or not pa:
            return None
        if direction == 'spring':   # local-clock activity moves one hour earlier in UTC
            g = [pb[(h + 1) % 24] - pb[h] for h in range(24)]
        else:
            g = [pb[(h - 1) % 24] - pb[h] for h in range(24)]
        delta = [x - y for x, y in zip(pa, pb)]
        gg = sum(x * x for x in g)
        return sum(x * y for x, y in zip(delta, g)) / gg if gg else None

    real = {'US': {}, 'EU': {}}
    placebo = {'US': [], 'EU': []}
    for y in range(2014, 2026):
        us_sp, us_fa = nth_sunday(y, 3, 2), nth_sunday(y, 11, 1)
        eu_sp, eu_fa = last_sunday(y, 3), last_sunday(y, 10)
        us_fa_before = [eu_fa + dt.timedelta(days=k) for k in range(1, 7)]   # after EU switch, before US switch
        vals = {'US': [est(us_sp, 'spring'), est(us_fa, 'fall', us_fa_before)],
                'EU': [est(eu_sp, 'spring'), est(eu_fa, 'fall')]}
        for reg in vals:
            v = [x for x in vals[reg] if x is not None]
            if v:
                real[reg][y] = statistics.fmean(v)
        for reg, evs in (('US', [(us_sp, 'spring'), (us_fa, 'fall')]), ('EU', [(eu_sp, 'spring'), (eu_fa, 'fall')])):
            for s, dirn in evs:
                for off in (-28, -35):
                    x = est(s + dt.timedelta(days=off), dirn)
                    if x is not None:
                        placebo[reg].append(x)
    out = {'size': size}
    for reg in ('US', 'EU'):
        yrs = sorted(real[reg])
        abar = statistics.fmean(real[reg][y] for y in yrs) if yrs else float('nan')
        k = 2 * len(yrs)   # events behind the mean
        pool = placebo[reg]
        null = [statistics.fmean(rng.choice(pool) for _ in range(k)) / 1 for _ in range(BOOT)] if pool else []
        p = sum(1 for x in null if x >= abar) / len(null) if null else float('nan')
        out[reg] = {'a_bar': abar, 'p_placebo': p, 'placebo_mean_p95': pct(null, 0.95), 'by_year': {str(y): real[reg][y] for y in yrs}}
    det = {r: out[r]['p_placebo'] < 0.025 for r in ('US', 'EU')}
    uninf = all(out[r]['placebo_mean_p95'] > 0.10 for r in ('US', 'EU'))
    if uninf:
        out['outcome'] = 'not sufficiently informative (placebo spread too wide)'
    elif det['US'] and det['EU']:
        out['outcome'] = 'detected for both US and EU clocks'
    elif det['US'] or det['EU']:
        out['outcome'] = 'detected for ' + ('US' if det['US'] else 'EU') + ' clock only'
    else:
        out['outcome'] = 'not detected'
    # H2: EU share of the clock-following activity, 2022-25 vs 2014-17
    def share(years):
        v = [(real['EU'][y], real['US'][y]) for y in years if y in real['EU'] and y in real['US']]
        return [[e / (e + u)] for e, u in v if e + u > 0]
    early, late = share(range(2014, 2018)), share(range(2022, 2026))
    if early and late:
        diffs = []
        for _ in range(BOOT):
            e = statistics.fmean(rng.choice(early)[0] for _ in early)
            l = statistics.fmean(rng.choice(late)[0] for _ in late)
            diffs.append(l - e)
        out['H2_eu_share_change'] = statistics.fmean(x[0] for x in late) - statistics.fmean(x[0] for x in early)
        out['H2_ci95'] = [pct(diffs, 0.025), pct(diffs, 0.975)]
    return out


# ---------------------------------------------------------------- #8 fees
def study8(dirp, end_day, rng):
    rows = []
    for row in read_csv(os.path.join(dirp, 'econ_fees.csv')):
        d = day(row['day'])
        if d > end_day:
            continue
        rows.append((d, row['size'], num(row, 'n_tx'), num(row, 'fee_usd_milli') / 1000, num(row, 'value_usd'),
                     num(row, 'f3') + num(row, 'f4')))
    agg = {}
    for d, sc, n, fee, val, hi in rows:
        a = agg.setdefault((d.year, sc), [0, 0, 0, 0]); a[0] += n; a[1] += fee; a[2] += val; a[3] += hi
    years = list(range(2012, 2026))
    table, regressive = {}, 0
    for y in years:
        r = {sc: (agg[(y, sc)][1] / agg[(y, sc)][2] if (y, sc) in agg and agg[(y, sc)][2] else None) for sc in ('small', 'mid', 'large')}
        h = {sc: (agg[(y, sc)][3] / agg[(y, sc)][0] if (y, sc) in agg and agg[(y, sc)][0] else None) for sc in ('small', 'mid', 'large')}
        table[str(y)] = {'fee_rate': r, 'share_fee_ge_1pct': h}
        if None not in r.values() and r['small'] > r['mid'] > r['large']:
            regressive += 1
    byday = {}
    for d, sc, n, fee, val, hi in rows:
        byday.setdefault(d, {})[sc] = (n, hi, fee)

    def gap(days):
        ns = sum(byday[d].get('small', (0, 0, 0))[0] for d in days if d in byday)
        hs = sum(byday[d].get('small', (0, 0, 0))[1] for d in days if d in byday)
        nl = sum(byday[d].get('large', (0, 0, 0))[0] for d in days if d in byday)
        hl = sum(byday[d].get('large', (0, 0, 0))[1] for d in days if d in byday)
        return (hs / ns if ns else 0) - (hl / nl if nl else 0)

    def window(a, b):
        return [a + dt.timedelta(days=i) for i in range((b - a).days)]

    def compare(before, after):
        g = gap(after) - gap(before)
        draws = []
        for _ in range(2000):
            bb = [rng.choice(before) for _ in before]; aa = [rng.choice(after) for _ in after]
            draws.append(gap(aa) - gap(bb))
        return {'gap_before': gap(before), 'gap_after': gap(after), 'change': g, 'ci95': [pct(draws, 0.025), pct(draws, 0.975)]}

    sw, tr = D(2017, 8, 24), D(2021, 11, 14)
    events = {'segwit': compare(window(sw - dt.timedelta(days=365), sw), window(sw, sw + dt.timedelta(days=365))),
              'taproot': compare(window(tr - dt.timedelta(days=365), tr), window(tr, tr + dt.timedelta(days=365)))}
    # three largest fee spikes: calendar months by mean fee per transaction (USD), at least 6 months apart
    mon = {}
    for d, sc, n, fee, val, hi in rows:
        m = mon.setdefault((d.year, d.month), [0, 0]); m[0] += n; m[1] += fee
    ranked = sorted((v[1] / v[0], k) for k, v in mon.items() if v[0] and D(2012, 1, 1) <= D(*k, 1) <= end_day)[::-1]
    spikes = []
    for _, k in ranked:
        if all(abs((k[0] - s[0]) * 12 + k[1] - s[1]) >= 6 for s in spikes):
            spikes.append(k)
        if len(spikes) == 3:
            break
    sp = {}
    for (y, m) in spikes:
        start = D(y, m, 1); end = D(y + (m == 12), m % 12 + 1, 1)
        pre0 = D(y - (m <= 3), (m - 4) % 12 + 1, 1)
        sp[f'{y}-{m:02d}'] = compare(window(pre0, start), window(start, end))
    up = sum(1 for v in sp.values() if v['change'] > 0)
    return {'years_regressive': regressive, 'years_checked': len(years), 'by_year': table, 'events': events,
            'spikes': sp, 'spikes_gap_up': up,
            'outcome': ('regressive in every year' if regressive == len(years) else f'regressive in {regressive} of {len(years)} years')}


# ---------------------------------------------------------------- #9 coins
def issued_sats(height):
    tot, h, sub = 0, 0, 50 * 10 ** 8
    while h <= height:
        n = min(210000 - h % 210000, height - h + 1)
        tot += n * sub; h += n; sub //= 2
    return tot


def study9(dirp, end_day, rng, end_height=979414):
    rows = {}
    for row in read_csv(os.path.join(dirp, 'econ_coins.csv')):
        d = day(row['day'])
        rows.setdefault(d, {})[row['band']] = [num(row, k) for k in ('created_n', 'created_sats', 'spent_n', 'spent_sats', 'spent_age_blocks')]
    bands = [f'b{i}' for i in range(9)]
    stock = {b: [0.0, 0.0] for b in bands}
    neg_count = 0
    ystock = {}      # (year, band) -> list of daily stock sats
    yflow = {}       # (year, band) -> [spent_sats, spent_n, age_sum]
    for d in sorted(rows):
        for b in bands:
            v = rows[d].get(b)
            if v:
                stock[b][0] += v[0] - v[2]; stock[b][1] += v[1] - v[3]
                f = yflow.setdefault((d.year, b), [0, 0, 0]); f[0] += v[3]; f[1] += v[2]; f[2] += v[4]
            if b != 'b0' and stock[b][0] < 0:
                neg_count += 1
            ystock.setdefault((d.year, b), []).append(stock[b][1])
    total = sum(stock[b][1] for b in bands)
    iss = issued_sats(end_height)
    t0_ratio = total / iss
    t0_pass = (0.999 <= t0_ratio <= 1.0) and neg_count == 0
    years = range(2014, 2026)
    V, A = {}, {}
    for b in bands[1:]:
        vs = sum(yflow.get((y, b), [0])[0] for y in years)
        ms = statistics.fmean([statistics.fmean(ystock[(y, b)]) for y in years if (y, b) in ystock] or [0])
        V[b] = (vs / len(years)) / ms if ms else None
        n_ = sum(yflow.get((y, b), [0, 0, 0])[1] for y in years); a_ = sum(yflow.get((y, b), [0, 0, 0])[2] for y in years)
        A[b] = a_ / n_ / 144 if n_ else None
    idx = [i for i, b in enumerate(bands[1:], 1) if V[b] is not None and A[b] is not None]
    rho_v = spearman(idx, [V[bands[i]] for i in idx])
    rho_a = spearman(idx, [A[bands[i]] for i in idx])
    cls = lambda r, sign: ('supported' if sign * r >= 0.8 else ('partial' if sign * r > 0.4 else 'not supported'))
    by_year = {}
    for y in years:
        by_year[str(y)] = {b: {'velocity': (yflow.get((y, b), [0])[0] / statistics.fmean(ystock[(y, b)])) if (y, b) in ystock and statistics.fmean(ystock[(y, b)]) else None,
                               'mean_age_days': (yflow[(y, b)][2] / yflow[(y, b)][1] / 144) if (y, b) in yflow and yflow[(y, b)][1] else None}
                           for b in bands[1:]}
    return {'T0_stock_over_issued': t0_ratio, 'T0_negative_band_days': neg_count, 'T0_pass': t0_pass,
            'velocity_2014_2025': V, 'mean_age_days_2014_2025': A, 'H1_spearman_velocity': rho_v, 'H2_spearman_age': rho_a,
            'H1_outcome': cls(rho_v, -1) if t0_pass else 'not run: stock reconstruction failed T0',
            'H2_outcome': cls(rho_a, +1) if t0_pass else 'not run: stock reconstruction failed T0',
            'by_year': by_year}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', required=True)
    ap.add_argument('--study', default='all', choices=['all', '3', '5', '8', '9'])
    ap.add_argument('--end-day', default='2026-12-08')
    ap.add_argument('--end-height', type=int, default=979414)
    ap.add_argument('--out', required=True)
    o = ap.parse_args()
    end = day(o.end_day)
    res = {'script': 'scan2_studies.py', 'seed': SEED, 'boot': BOOT, 'end_day': o.end_day,
           'run_utc': dt.datetime.now(dt.timezone.utc).isoformat()}
    if o.study in ('all', '3'):
        res['study3'] = study3(o.dir, end, random.Random(SEED + 3))
    if o.study in ('all', '5'):
        res['study5'] = {s: study5(o.dir, end, random.Random(SEED + 5), s) for s in ('small', 'all')}
    if o.study in ('all', '8'):
        res['study8'] = study8(o.dir, end, random.Random(SEED + 8))
    if o.study in ('all', '9'):
        res['study9'] = study9(o.dir, end, random.Random(SEED + 9), o.end_height)
    with open(o.out, 'w') as f:
        json.dump(res, f, indent=1, default=str)
    print('written', o.out)


if __name__ == '__main__':
    main()

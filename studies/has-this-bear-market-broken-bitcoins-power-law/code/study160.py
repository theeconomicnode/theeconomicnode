#!/usr/bin/env python3
"""
study160.py: frozen point-in-time score of the 2019 published bitcoin power-law model (#160, claim check).
The Economic Node. Pure Python 3 standard library. Protocol: P160-power-law.md (frozen with this file).

Usage: python3 -I study160.py --price price_close.json --out results160.json [--score-start 2020-01-01] [--end-day 2026-12-08]
price_close.json: {"start": <days after 2009-01-01>, "data": [daily close USD, ...]} (same file scan 2 used).
"""
import argparse, datetime as dt, json, math, random, statistics

A, B = -17.01593313, 5.84509376          # Burger (2019): log10 P = A + B log10(days)
GENESIS = dt.date(2009, 1, 3)
SEED, BOOT = 20261209, 10000


def load(path):
    j = json.load(open(path))
    st = j.get('start', 0) or 0
    d0 = dt.date(2009, 1, 1)
    return {d0 + dt.timedelta(days=st + i): v for i, v in enumerate(j['data']) if v}


def model(d, origin=GENESIS):
    return A + B * math.log10((d - origin).days)


def pct(xs, q):
    xs = sorted(xs); i = (len(xs) - 1) * q; lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def month_ends(a, b, px):
    out, d = [], a
    while d <= b:
        nxt = dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1)
        e = nxt - dt.timedelta(days=1)
        while e not in px and e > d:
            e -= dt.timedelta(days=1)
        if e in px and e <= b:
            out.append(e)
        d = nxt
    return out


def add_months(d, m):
    y, mo = d.year + (d.month - 1 + m) // 12, (d.month - 1 + m) % 12 + 1
    nxt = dt.date(y + (mo == 12), mo % 12 + 1, 1)
    e = nxt - dt.timedelta(days=1)
    return e


def run(px, score_start, end_day, origin=GENESIS):
    rng = random.Random(SEED)
    pre = sorted(d for d in px if d < score_start)
    lp = {d: math.log10(px[d]) for d in px}
    # B3: exponential (log-linear in time) trend fitted on pre-score data
    xs = [(d - GENESIS).days for d in pre]; ys = [lp[d] for d in pre]
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    icpt = my - slope * mx
    # band: 5th-95th percentile of the model's pre-score residuals
    res = [lp[d] - model(d, origin) for d in pre]
    lo_b, hi_b = pct(res, 0.05), pct(res, 0.95)
    score_days = [d for d in px if score_start <= d <= end_day]
    inside = sum(1 for d in score_days if lo_b <= lp[d] - model(d, origin) <= hi_b) / len(score_days)
    out = {'score_start': str(score_start), 'end_day': str(end_day), 'origin': str(origin),
           'band_log10': [lo_b, hi_b], 'share_days_inside_band': inside, 'n_score_days': len(score_days),
           'horizons': {}}
    for h in (12, 24):
        origins = [o for o in month_ends(score_start, end_day, px) if add_months(o, h) <= end_day]
        rows = []
        for o in origins:
            t = add_months(o, h)
            while t not in px:
                t -= dt.timedelta(days=1)
            past = [d for d in px if o - dt.timedelta(days=4 * 365) <= d <= o]
            drift = (lp[o] - lp[min(past)]) / ((o - min(past)).days) if past and o != min(past) else 0.0
            f = {'power_law': model(t, origin), 'naive': lp[o], 'drift': lp[o] + drift * (t - o).days,
                 'exp_trend': icpt + slope * (t - GENESIS).days}
            rows.append({k: abs(v - lp[t]) for k, v in f.items()})
        hres = {'n_origins': len(rows)}
        if rows:
            mae = {k: statistics.fmean(r[k] for r in rows) for k in rows[0]}
            hres['mae_log10'] = mae
            blk = max(1, h)
            for bm in ('naive', 'drift', 'exp_trend'):
                diff = [r['power_law'] - r[bm] for r in rows]
                draws = []
                for _ in range(BOOT):
                    s = []
                    while len(s) < len(diff):
                        i = rng.randrange(len(diff)); s.extend(diff[i:i + blk])
                    draws.append(statistics.fmean(s[:len(diff)]))
                hres[f'vs_{bm}'] = {'mean_diff': statistics.fmean(diff), 'ci95': [pct(draws, 0.025), pct(draws, 0.975)]}
        out['horizons'][str(h)] = hres
    H = out['horizons']
    ok = all(H[h].get('n_origins', 0) >= 24 for h in ('12', '24'))
    better_all = ok and all(H[h]['mae_log10']['power_law'] <= min(H[h]['mae_log10'][b] for b in ('naive', 'drift', 'exp_trend')) for h in ('12', '24'))
    worse_naive = ok and all(H[h]['vs_naive']['ci95'][0] > 0 for h in ('12', '24'))
    if not ok:
        out['outcome'] = 'not sufficiently informative (fewer than 24 forecast origins)'
    elif worse_naive or inside < 0.5:
        out['outcome'] = 'inconsistent with the published model'
    elif better_all and inside >= 0.8:
        out['outcome'] = 'consistent with the published model'
    else:
        out['outcome'] = 'not sufficiently informative'
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--price', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--score-start', default='2020-01-01'); ap.add_argument('--end-day', default='2026-12-08')
    o = ap.parse_args()
    px = load(o.price)
    ss, ed = dt.date.fromisoformat(o.score_start), dt.date.fromisoformat(o.end_day)
    res = {'primary': run(px, ss, ed), 'sensitivity_origin_2009_01_01': run(px, ss, ed, dt.date(2009, 1, 1))}
    json.dump(res, open(o.out, 'w'), indent=1)
    print('written', o.out, res['primary']['outcome'])


if __name__ == '__main__':
    main()

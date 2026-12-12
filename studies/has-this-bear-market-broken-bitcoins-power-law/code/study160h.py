#!/usr/bin/env python3
"""
study160h.py: frozen horizon-profile follow-up for #160 (P160h). The Economic Node. Python 3 standard library only.
POST-EXPLORATION FOLLOW-UP, NOT INDEPENDENT CONFIRMATION: session 1 (Dec 12, 2026) already looked at these horizons on the
same data. Freezing fixes the reporting and the strength rules; it cannot make the pattern out of sample. Protocol: P160h-protocol.md.

Usage: python3 -I study160h.py --price price_close.json --out results160h.json [--end-day 2026-12-08]
"""
import argparse, datetime as dt, json, math, random, statistics

A, B = -17.01593313, 5.84509376          # Burger (2019), as published; never refitted in the main table
GENESIS = dt.date(2009, 1, 3)
SCORE_START = dt.date(2020, 1, 1)
PRE_START, PRE_END = dt.date(2014, 1, 1), dt.date(2019, 12, 31)
HORIZONS = (6, 12, 24, 36, 48)
SEED, BOOT = 20261212, 10000


def load(path):
    j = json.load(open(path)); st = j.get('start', 0) or 0; d0 = dt.date(2009, 1, 1)
    return {d0 + dt.timedelta(days=st + i): v for i, v in enumerate(j['data']) if v}


def pct(xs, q):
    xs = sorted(xs); i = (len(xs) - 1) * q; lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def month_ends(a, b, px):
    out, d = [], dt.date(a.year, a.month, 1)
    while d <= b:
        nxt = dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1); e = nxt - dt.timedelta(days=1)
        while e not in px and e > d: e -= dt.timedelta(days=1)
        if e in px and e <= b: out.append(e)
        d = nxt
    return out


def add_months(d, m):
    y, mo = d.year + (d.month - 1 + m) // 12, (d.month - 1 + m) % 12 + 1
    return dt.date(y + (mo == 12), mo % 12 + 1, 1) - dt.timedelta(days=1)


def months_between(a, b):
    return (b.year - a.year) * 12 + (b.month - a.month)


def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for k in range(i, j + 1): r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    rx, ry = rk(x), rk(y); mx, my = statistics.fmean(rx), statistics.fmean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else float('nan')


def run(px, end_day):
    rng = random.Random(SEED)
    lp = {d: math.log10(v) for d, v in px.items()}; days = sorted(px)
    pl = lambda d: A + B * math.log10((d - GENESIS).days)
    fits = {}

    def refit(o):     # exploratory only: refit on all data to the origin
        if o not in fits:
            xs = [math.log10((d - GENESIS).days) for d in days if d <= o and (d - GENESIS).days > 0]
            ys = [lp[d] for d in days if d <= o and (d - GENESIS).days > 0]
            mx, my = statistics.fmean(xs), statistics.fmean(ys)
            b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
            fits[o] = (my - b * mx, b)
        return fits[o]

    def rows_for(a, b, h, last_target, with_refit):
        out = []
        for o in month_ends(a, b, px):
            t = add_months(o, h)
            if t > last_target: continue
            while t not in px: t -= dt.timedelta(days=1)
            past = [d for d in days if o - dt.timedelta(days=4 * 365) <= d <= o]
            drift = (lp[o] - lp[past[0]]) / (o - past[0]).days if o != past[0] else 0.0
            f = {'power_law_2019': pl(t), 'naive': lp[o], 'drift': lp[o] + drift * (t - o).days}
            if with_refit:
                ra, rb = refit(o); f['refit_exploratory'] = ra + rb * math.log10((t - GENESIS).days)
            out.append({'origin': str(o), **{k: abs(v - lp[t]) for k, v in f.items()}})
        return out

    res = {'end_day': str(end_day), 'score_start': str(SCORE_START), 'label': 'post-exploration follow-up, not independent confirmation', 'horizons': {}}
    for h in HORIZONS:
        rows = rows_for(SCORE_START, end_day, h, end_day, True)
        n = len(rows); H = {'n_origins': n}
        if n < 3: res['horizons'][str(h)] = H; continue
        H['mae_log10'] = {k: statistics.fmean(r[k] for r in rows) for k in ('power_law_2019', 'naive', 'drift', 'refit_exploratory')}
        first_o, last_t = dt.date.fromisoformat(rows[0]['origin']), add_months(dt.date.fromisoformat(rows[-1]['origin']), h)
        span = months_between(first_o, last_t)
        H['span_months'] = span; H['effective_independent_periods'] = span // h
        for bm in ('naive', 'drift'):
            diff = [r['power_law_2019'] - r[bm] for r in rows]
            draws = []
            for _ in range(BOOT):
                s = []
                while len(s) < n:
                    i = rng.randrange(n); s.extend(diff[i:i + h])
                draws.append(statistics.fmean(s[:n]))
            subs = []
            for k in range(min(h, n)):
                idx = list(range(k, n, h)); sd = [diff[i] for i in idx]
                subs.append({'offset': k, 'n': len(idx), 'pl_better': statistics.fmean(sd) < 0})
            md = statistics.fmean(diff); ci = [pct(draws, 0.025), pct(draws, 0.975)]
            share_sub = sum(s['pl_better'] == (md < 0) for s in subs) / len(subs)
            neff = H['effective_independent_periods']
            if ci[1] < 0 or ci[0] > 0:
                strength = 'clear' if neff >= 3 else 'suggestive (interval excludes zero, but at most two independent periods)'
            elif share_sub >= 0.8:
                strength = 'suggestive (interval includes zero; direction holds in at least 80% of non-overlapping subsets)'
            else:
                strength = 'not clear'
            H[f'vs_{bm}'] = {'mean_diff': md, 'ci95_block_bootstrap': ci,
                             'share_origins_power_law_better': sum(d < 0 for d in diff) / n,
                             'direction': 'power law lower error' if md < 0 else 'benchmark lower or equal error',
                             'non_overlapping_subsets': {'count': len(subs), 'sizes': sorted({s['n'] for s in subs}),
                                                         'share_same_direction_as_full': share_sub},
                             'strength': strength}
        H['refit_vs_2019_exploratory'] = {'mean_diff_refit_minus_2019': H['mae_log10']['refit_exploratory'] - H['mae_log10']['power_law_2019'],
                                          'slope_at_last_origin': refit(dt.date.fromisoformat(rows[-1]['origin']))[1]}
        res['horizons'][str(h)] = H
    # horizon profile: does the 2019 line's advantage over the naive forecast rise with horizon?
    hs = [h for h in HORIZONS if 'vs_naive' in res['horizons'][str(h)]]
    adv = [-res['horizons'][str(h)]['vs_naive']['mean_diff'] for h in hs]
    rho = spearman(hs, adv)
    res['profile'] = {'horizons': hs, 'advantage_over_naive_log10': adv, 'spearman_horizon_vs_advantage': rho,
                      'rises_with_horizon': rho >= 0.9,
                      'note': 'Observed pattern on data already seen in session 1; strength per horizon is in each vs_naive.strength.'}
    # descriptive: did the benchmark get better, or the line worse? 2014-19 origins with targets <= 2019-12-31 (in sample for the 2019 line)
    comp = {}
    for h in HORIZONS:
        pre = rows_for(PRE_START, PRE_END, h, PRE_END, False)
        post = res['horizons'][str(h)].get('mae_log10')
        if len(pre) < 3 or not post: continue
        pm = {k: statistics.fmean(r[k] for r in pre) for k in ('power_law_2019', 'naive')}
        comp[str(h)] = {'n_pre': len(pre), 'pre_2014_19': pm,
                        'post_2020': {k: post[k] for k in ('power_law_2019', 'naive')},
                        'ratio_post_to_pre': {k: post[k] / pm[k] for k in pm}}
    res['before_after_descriptive'] = comp
    return res


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--price', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--end-day', default='2026-12-08'); o = ap.parse_args()
    r = run(load(o.price), dt.date.fromisoformat(o.end_day))
    json.dump(r, open(o.out, 'w'), indent=1); open(o.out, 'a').write('\n')


if __name__ == '__main__':
    main()

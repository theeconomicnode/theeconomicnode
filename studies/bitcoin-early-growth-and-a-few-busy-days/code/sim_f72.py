#!/usr/bin/env python3
"""F72 rehearsal simulations: how often the burst rule and the two labels go wrong on made-up series. No test, no result.
  python3 -I tools/pF72/sim_f72.py --blocks blocks.csv.gz --out sim.json [--draws 1000]
Series: payments per day = Poisson(path x noise). path = smooth line through the observed monthly means of days that are not burst days.
noise = lognormal, day-to-day correlated (AR1); its size and correlation are measured on 2010-04-01..12-31 days that are not burst
days, against a 15-day running median. Because the rule already removed the highest days, noise 1.5x and 2x as large is run too."""
import argparse, importlib.util, json, math, multiprocessing as mp, os, statistics
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('s', os.path.join(HERE, 'study_f72.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
import datetime as dt
DAYS = S.calendar(); I = {d: i for i, d in enumerate(DAYS)}
W2, W3, N = I[S.W2_START], I[S.W3_START], len(DAYS)


def calibrate(pay):
    head = S.flag(pay, S.trailing(pay), 3)
    months = {}
    for i, d in enumerate(DAYS):
        if not head[i]: months.setdefault((d.year, d.month), []).append(i)
    xs = [statistics.mean(v) for v in months.values()]
    ys = [math.log(max(statistics.mean(pay[i] for i in v), .1)) for v in months.values()]
    path = np.exp(np.interp(np.arange(N), xs, ys))
    a = I[dt.date(2010, 4, 1)]
    ok = [i for i in range(a, N) if not head[i]]
    res = {}
    for i in ok:
        near = [pay[j] for j in range(max(a, i - 7), min(N, i + 8)) if not head[j]]
        res[i] = math.log(max(pay[i], 1) / max(statistics.median(near), 1))
    sd = statistics.pstdev(res.values())
    pairs = [(res[i], res[i + 1]) for i in res if i + 1 in res]
    rho = float(np.corrcoef(*zip(*pairs))[0, 1])
    return path, sd, rho


def series(rng, path, sd, rho):
    e = rng.normal(size=N) * sd * math.sqrt(1 - rho ** 2)
    z = np.empty(N); z[0] = rng.normal() * sd
    for i in range(1, N): z[i] = rho * z[i - 1] + e[i]
    return rng.poisson(path * np.exp(z - sd ** 2 / 2)).astype(int).tolist()


def variants(p):
    med = S.trailing(p)
    return {'3x': S.flag(p, med, 3), '2x': S.flag(p, med, 2), '5x': S.flag(p, med, 5), 'clean': S.clean_flags(p)[0], 'two_sided': S.flag(p, S.two_sided(p), 3)}


def job(a):
    name, kind, arg, path, sd, rho, draws, seed = a
    if kind == 'level': arg, k = arg; path = np.where(np.arange(N) < W3, 60., 60. * k)   # W2 at 60 a day, W3's other days at k times that
    rng = np.random.default_rng(seed); acc = {}
    for _ in range(draws):
        base = path if kind != 'flat' else np.where(np.arange(N) < W2, path, 60.)
        p = series(rng, base, sd, rho); hit = []
        if kind == 'day':                                       # one burst day, arg times the day's path
            i = int(rng.integers(W3, N)); p[i] = int(rng.poisson(arg * path[i])); hit = [i]
        elif kind in ('run', 'step'):                           # ten days, or a lasting rise, at arg times
            i = int(rng.integers(W3, N - 60)); hit = list(range(i, i + 10 if kind == 'run' else N))
            for j in hit: p[j] = int(p[j] * arg)
        elif kind in ('mix', 'flat', 'level'):                           # 20 burst days that hold a share arg of all W3 payments (flat: no rise)
            hit = rng.choice(np.arange(W3, N), 20, replace=False).tolist()
            rest = sum(p[W3:]) - sum(p[j] for j in hit)
            w = rng.dirichlet(np.full(20, 2.)) * rest * arg / (1 - arg)
            for j, x in zip(hit, w): p[j] = max(int(x), 0)
        for k, f in variants(p).items():
            r = acc.setdefault(k, {'flagged': 0, 'any': 0, 'hit': 0, 'nhit': 0, 'conc': 0, 'rose': 0, 'C': [], 'R': [], 'O': {}})
            nf = sum(f[W3:]); r['flagged'] += nf; r['any'] += nf > 0
            r['hit'] += sum(f[j] for j in hit); r['nhit'] += len(hit)
            q = S.primary(DAYS, p, f); r['O'][q['outcome']] = r['O'].get(q['outcome'], 0) + 1
            if 'R' in q: r['conc'] += q['C'] > S.BAR_C; r['rose'] += q['R'] >= S.BAR_R; r['C'].append(q['C']); r['R'].append(q['R'])
    out = {}
    for k, r in acc.items():
        out[k] = {'burst_days_flagged_mean': round(r['flagged'] / draws, 2), 'draws_with_any_flag': round(r['any'] / draws, 3),
                  'labelled_concentrated': round(r['conc'] / draws, 3), 'labelled_rose': round(r['rose'] / draws, 3), 'outcomes': r['O']}
        if r['C']: out[k] |= {'C_median': round(statistics.median(r['C']), 3), 'C_p95': round(float(np.quantile(r['C'], .95)), 3), 'R_median': round(statistics.median(r['R']), 1)}
        if r['nhit']: out[k]['planted_days_flagged'] = round(r['hit'] / r['nhit'], 3)
        if kind == 'step': out[k]['days_of_the_step_flagged_mean'] = round(r['hit'] / draws, 1)
    return name, out


def main():
    a = argparse.ArgumentParser(); a.add_argument('--blocks', required=True); a.add_argument('--out', required=True); a.add_argument('--draws', type=int, default=1000)
    a = a.parse_args()
    pay = S.daily(S.load_blocks(a.blocks), DAYS)[1]
    path, sd, rho = calibrate(pay)
    sc = [(f'no bursts, noise x{m:g}', 'null', 0, m) for m in (1, 1.5, 2)] + [(f'one day at {k}x', 'day', k, 1) for k in (3, 5, 10, 30)] + \
         [(f'ten days at {k}x', 'run', k, 1) for k in (3, 5)] + [(f'lasting rise {k}x', 'step', k, 1) for k in (3, 5)] + \
         [(f'20 burst days hold {round(100 * s)}% of W3', 'mix', s, 1) for s in (.3, .4, .45, .55, .6, .7)] + [('flat level, 20 burst days hold 60%', 'flat', .6, 1)]
    sc += [(f'other days at {k}x W2, 20 burst days hold 60%', 'level', (.6, k), 1) for k in (1.5, 1.8, 1.9, 2.1, 2.2, 2.5)]
    jobs = [(n, k, g, path, sd * m, rho, a.draws, 72000 + i) for i, (n, k, g, m) in enumerate(sc)]
    jobs += [(f'no bursts, noise x{m:g}, day-to-day correlation {c}', 'null', 0, path, sd * m, c, a.draws, 72100 + i)
             for i, (m, c) in enumerate(((1, .6), (1, .9), (2, .6), (2, .9)))]
    with mp.get_context('fork').Pool(min(4, os.cpu_count())) as pool: res = dict(pool.map(job, jobs, chunksize=1))
    with open(a.out, 'w') as f:
        json.dump({'draws': a.draws, 'noise_sd_log': round(sd, 3), 'noise_day_to_day_correlation': round(rho, 3), 'seed': '72000 + scenario number (72100 + for the correlated ones)', 'mc_note': 'a rate of 0 in 1,000 draws is compatible with up to 0.37% (95% interval); other rates carry up to about 3 points either way', 'scenarios': res}, f, indent=1); f.write('\n')
    print(sd, rho)
    for n, r in res.items():
        for k, v in r.items(): print(f'{n:38s} {k:9s}', {x: y for x, y in v.items()})


if __name__ == '__main__':
    main()

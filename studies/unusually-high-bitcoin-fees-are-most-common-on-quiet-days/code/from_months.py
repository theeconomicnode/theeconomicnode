#!/usr/bin/env python3
"""Recompute every test result of this study from the published month table, to the last digit.

    python3 -I code/from_months.py [data/months068.json] [<out.json>]       default out: outputs/results068_rebuilt.json

The frozen analysis (code/study068.py) reads every block, sorts each day's transactions into fee-rate bins, labels the
day quiet, rising or spike, and adds each bin into per-month counters. All four tests, their 95% intervals (bootstrap
over calendar months, seed 68, 1,000 resamples), the yearly cost table and the construction table use only those
counters. data/months068.json holds them exactly as the run held them, so this script reproduces data/results068.json
with the same numbers, intervals and outcome labels. Standard library only.
"""
import collections, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 68; NBOOT = 1000


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'data', 'months068.json')
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, '..', 'outputs', 'results068_rebuilt.json')
    J = json.load(open(src))
    M = {excl: {m: collections.Counter(c) for m, c in J['months']['without_top20' if excl else 'primary'].items()}
         for excl in (False, True)}
    months = sorted(M[False])
    # from here on: the frozen code's own lines
    def ratio(c, a, b):
        try: return (c[a[0]] / c[a[1]]) / (c[b[0]] / c[b[1]])
        except ZeroDivisionError: return None
    def summ(excl, ms):
        c = collections.Counter()
        for m in ms: c.update(M[excl][m])
        return c
    def stats_of(c):
        out = {}
        out['H1'] = ratio(c, ('calm_d2', 'calm_n'), ('spike_d2', 'spike_n'))
        out['H2_calm'] = ratio(c, ('calm_s1pk_ofa', 'calm_s1pk_n'), ('calm_s1wpk_ofa', 'calm_s1wpk_n'))
        out['H2_rising'] = ratio(c, ('rising_s1pk_ofa', 'rising_s1pk_n'), ('rising_s1wpk_ofa', 'rising_s1wpk_n'))
        out['H2_diff'] = None if None in (out['H2_calm'], out['H2_rising']) else out['H2_calm'] - out['H2_rising']
        out['H3'] = (c['ex_r'] + c['ex_i']) / c['ex_all'] if c['ex_all'] else None
        out['H4'] = c['ex_top'] / c['ex_all'] if c['ex_all'] else None
        return out
    rnd = random.Random(SEED)
    res = {}
    for excl in (False, True):
        point = stats_of(summ(excl, months)); boots = collections.defaultdict(list)
        for _ in range(NBOOT):
            s = stats_of(summ(excl, [rnd.choice(months) for _ in months]))
            for k, v in s.items():
                if v is not None: boots[k].append(v)
        ci = {k: [sorted(v)[int(0.025 * len(v))], sorted(v)[min(len(v) - 1, int(0.975 * len(v)))]] if v else None for k, v in boots.items()}
        res['without_top20' if excl else 'primary'] = {'point': point, 'ci95': ci}
    yr = {}
    for y in sorted({m[:4] for m in months}):
        yr[y] = stats_of(summ(False, [m for m in months if m.startswith(y)]))['H2_calm']
    P = res['primary']; pt, ci = P['point'], P['ci95']
    def lab(cond_pt, cond_ci):
        return 'supported' if cond_pt and cond_ci else ('not supported' if not cond_pt and not cond_ci else 'inconclusive')
    h1 = lab(pt['H1'] is not None and pt['H1'] >= 2, ci.get('H1') is not None and ci['H1'][0] > 1)
    h2pt = pt['H2_calm'] is not None and pt['H2_calm'] >= 1.5 and sum(1 for v in yr.values() if v and v > 1) >= 4
    h2ci = ci.get('H2_calm') is not None and ci['H2_calm'][0] > 1 and ci.get('H2_diff') is not None and ci['H2_diff'][0] > 0
    h2 = lab(h2pt, h2ci)
    year = J['year']; sec = J['construction']
    out = {'window': J['window'], 'days': J['days'], 'months': len(months), 'seen': J['seen'],
           'regime_days': J['regime_days'],
           'H1': {'rule': 'point >= 2 AND lower 95% bound > 1', 'outcome': h1},
           'H2': {'rule': 'pooled calm P2PKH/P2WPKH >= 1.5, lower bound > 1, yearly > 1 in >= 4 of 5 years, (calm - rising) interval excludes 0',
                  'outcome': h2, 'yearly_calm_ratio': yr},
           'H3': {'rule': 'round_sat + int_rate share of calm-day excess >= 0.25', 'outcome': 'threshold met' if pt['H3'] is not None and pt['H3'] >= 0.25 else 'threshold not met'},
           'H4': {'rule': 'frozen top-20 pairs share of calm-day excess < 0.10', 'outcome': 'threshold met' if pt['H4'] is not None and pt['H4'] < 0.10 else 'threshold not met'},
           'estimates': res,
           'descriptive_by_year': {y: {'excess_usd': round(v.get('excess_usd', 0)), 'fees_usd': round(v.get('fees_usd', 0)),
                                       'excess_share_of_fees': round(v.get('excess_usd', 0) / v['fees_usd'], 4) if v.get('fees_usd') else None,
                                       'n_ofa': v.get('n_ofa', 0), 'mean_excess_usd': round(v.get('excess_usd', 0) / v['n_ofa'], 2) if v.get('n_ofa') else None}
                                   for y, v in sorted(year.items())},
           'secondary_H2_by_construction': dict(sorted(sec.items())),
           'bootstrap': {'unit': 'calendar month', 'resamples': NBOOT, 'seed': SEED}}
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    json.dump(out, open(dst, 'w'), indent=1, default=float)
    print(json.dumps({k: out[k]['outcome'] for k in ('H1', 'H2', 'H3', 'H4')}))


if __name__ == '__main__':
    main()

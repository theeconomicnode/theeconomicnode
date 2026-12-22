#!/usr/bin/env python3
"""#22 labelled compliance count (founder decision card Dec 15, 2026 14:07Z: "Count them, change nothing").

The methods review (reviews/results/study-22-r1, finding 1) noted that the FROZEN analysis (protocols/p022/study022.py,
load(): `if b == 'z': continue`) drops transactions whose smallest output has zero value from every specification,
which the P022 protocol text does not mention. This query COUNTS those excluded transactions; it does not change,
replace or rerun the published result (gates/study-22/p022-run stays the only result).

Reads the same confirmation scan parts the frozen run read ({PARTS}), through the frozen load()
for the included counts, so both numbers use exactly the frozen conventions. A zero-value output is always under $20,
so if counted it would join the under-$20 group of whatever specification its flags allow.

Output (aggregates only, no txids/addresses):
1. zero_windows.csv  episode,window,weeks,spec,included_under20,zero_value,zero_share_pct
   windows per tested surge: pretrend (104 weeks before start), ref (13 weeks before start), post (weeks 49-56 after
   end) for 2020-07 and 2023-24; spec = opx (primary) and broad.
2. zero_yearly.csv  year,spec,zero_value  (whole chain window by calendar year, for context)
3. bound.json  for each tested surge and comparison: the gap recomputed by adding the zero-value counts as a BOUND
   (point estimate only, same log-linear trend / log-ratio arithmetic, no bootstrap), labelled "not a result".
4. weekly_under20.csv  week,under20_opx,large,ratio  every week from 2015-01-05 (Monday) to the end: the weekly
   under-$20 (primary) and $1,000+ counts and their ratio, exactly as the frozen load() builds them. P022 asked for
   these to be published; the frozen run did not write them (founder review 4, Dec 15 14:11Z: recover output gaps
   from existing records without reopening the analysis).
5. cv_benchmark.json  the large series' coefficient of variation over all 13-week windows (median, which P022
   promised and the run omitted, and 90th percentile, which must reproduce the run's 0.2481), same code as the frozen
   large_diagnostic().
Counts below 10 are left blank.
"""
# runner-args: --frozen {REPO}/protocols/p022/study022.py --parts {PARTS} --kraken {REPO}/data/external/kraken_xbtusd_daily.csv --cpi {REPO}/data/external/cpi_u_monthly.csv --end 2026-12-13 --out {OUT}
import argparse, collections, csv, datetime as dt, glob, gzip, importlib.util, json, math, os

ap = argparse.ArgumentParser()
for k in ('--frozen', '--parts', '--kraken', '--cpi', '--end', '--out'): ap.add_argument(k, required=True)
o = ap.parse_args()
spec = importlib.util.spec_from_file_location('study022', o.frozen); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
CPI = {r['month']: float(r['value']) for r in csv.DictReader(open(o.cpi))}
W, *_ = S.load(o.parts, S.prices(o.kraken), CPI, o.end)

Z = collections.defaultdict(collections.Counter)      # week -> spec -> zero-value count
for f in sorted(glob.glob(os.path.join(o.parts, 'part_*.json.gz'))):
    p = json.load(gzip.open(f, 'rt'))
    for k, bins in p['p022'].items():
        day, shape, fl = k.split('|')
        if day > o.end or 'z' not in bins: continue
        op = fl[0] == '1'; wk = S.monday(dt.date.fromisoformat(day)); n = bins['z']
        Z[wk]['broad'] += n
        if not op: Z[wk]['opx'] += n

blank = lambda n: '' if 0 < n < 10 else n
D = dt.date.fromisoformat
rows = []; bound = {}
for name in ('2020-07', '2023-24'):
    s, e, _ = S.EPISODES[name]; s, e = D(s), D(e)
    wins = {'pretrend': [s - dt.timedelta(weeks=i) for i in range(104, 0, -1)],
            'ref': [s - dt.timedelta(weeks=i) for i in range(13, 0, -1)],
            'post': [e + dt.timedelta(weeks=i) for i in range(49, 57)]}
    for wn, ws in wins.items():
        for sp in ('opx', 'broad'):
            inc = sum(W[w][f'{sp}_r20'] for w in ws); z = sum(Z[w][sp] for w in ws)
            rows.append([name, wn, len(ws), sp, blank(inc), blank(z), f'{100 * z / inc:.4f}' if inc else ''])
    # bound: point estimates with and without zero-value counts, primary spec, frozen arithmetic (no bootstrap)
    def gaps(add):
        y = lambda w: W[w]['opx_r20'] + (Z[w]['opx'] if add else 0)
        pre = [(i, math.log(y(w))) for i, w in enumerate(wins['pretrend']) if y(w) > 0]
        n = len(pre); mx = sum(i for i, _ in pre) / n; my = sum(v for _, v in pre) / n
        b = sum((i - mx) * (v - my) for i, v in pre) / sum((i - mx) ** 2 for i, _ in pre); a = my - b * mx
        off = {w: (w - wins['pretrend'][0]).days // 7 for w in wins['post']}
        own = sum(math.log(y(w)) - (a + b * off[w]) for w in wins['post'] if y(w) > 0) / len(wins['post'])
        lr = lambda ws: sum(math.log(y(w) / W[w]['large']) for w in ws if y(w) > 0 and W[w]['large'] > 0) / len(ws)
        rel = lr(wins['post']) - lr(wins['ref'])
        return {'own_trend_pct': 100 * (math.exp(own) - 1), 'vs_large_pct': 100 * (math.exp(rel) - 1)}
    bound[name] = {'note': 'NOT A RESULT: point-estimate bound only, simple OLS trend on the 104 pre-trend weeks, no bootstrap; '
                           'compare the two lines with each other, never with the published intervals',
                   'excluding_zero_value_as_frozen': gaps(False), 'adding_zero_value': gaps(True)}

os.makedirs(o.out, exist_ok=True)
with open(os.path.join(o.out, 'zero_windows.csv'), 'w', newline='') as fh:
    fh.write('# count-columns: included_under20,zero_value\n'); w = csv.writer(fh)
    w.writerow(['episode', 'window', 'weeks', 'spec', 'included_under20', 'zero_value', 'zero_share_pct']); w.writerows(rows)
Y = collections.defaultdict(collections.Counter)
for wk, c in Z.items():
    for sp, n in c.items(): Y[wk.year][sp] += n
with open(os.path.join(o.out, 'zero_yearly.csv'), 'w', newline='') as fh:
    fh.write('# count-columns: zero_value\n'); w = csv.writer(fh); w.writerow(['year', 'spec', 'zero_value'])
    for y in sorted(Y):
        for sp in ('opx', 'broad'): w.writerow([y, sp, blank(Y[y][sp])])
json.dump(bound, open(os.path.join(o.out, 'bound.json'), 'w'), indent=1)
weeks = sorted(w for w in W if w >= dt.date(2015, 1, 5))
with open(os.path.join(o.out, 'weekly_under20.csv'), 'w', newline='') as fh:
    fh.write('# count-columns: under20_opx,large\n'); w = csv.writer(fh); w.writerow(['week', 'under20_opx', 'large', 'ratio'])
    for wk in weeks:
        a, b = W[wk]['opx_r20'], W[wk]['large']
        w.writerow([wk.isoformat(), blank(a), blank(b), f'{a / b:.6f}' if a >= 10 and b >= 10 else ''])
allw = [wk for wk in weeks if W[wk]['large'] > 0]
cv = lambda xs: float((sum((x - sum(xs) / len(xs)) ** 2 for x in xs) / len(xs)) ** 0.5 / (sum(xs) / len(xs))) if sum(xs) else 0.0
cvs = sorted(cv([W[wk]['large'] for wk in allw[i:i + 13]]) for i in range(0, len(allw) - 12))
import numpy as np
json.dump({'windows': len(cvs), 'median': float(np.median(cvs)), 'p90': float(np.percentile(cvs, 90)),
           'note': 'same windows and formula as the frozen large_diagnostic(); p90 should equal the run output cv_p90'},
          open(os.path.join(o.out, 'cv_benchmark.json'), 'w'), indent=1)
print('done')

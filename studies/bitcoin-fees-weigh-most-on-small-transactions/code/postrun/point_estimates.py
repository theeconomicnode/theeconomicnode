"""Recompute the point estimates of every episode's two dollar comparisons from the published weekly series
(data/postrun/weekly_under20.csv), with the frozen code's windows: a log-linear trend on the 104 weeks before the
episode start, the mean log deviation in weeks 49 to 56 after its end, and the change in log(under-$20 / $1,000+)
from the 13 weeks before the start to the same weeks. Intervals are not recomputed (they need the frozen bootstrap).
Run from the package folder: python3 -I code/postrun/point_estimates.py"""
import csv, datetime as dt, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(l for l in open(os.path.join(HERE, '..', '..', 'data', 'postrun', 'weekly_under20.csv')) if not l.startswith('#')))
W = {dt.date.fromisoformat(x['week']): (int(x['under20_opx']), int(x['large'])) for x in rows}
wk = sorted(W)
EPS = {'2017-18': ('2017-03-06', '2018-02-12'), '2020-07': ('2020-07-20', '2021-06-07'),
       '2022-07': ('2022-07-11', '2022-07-25'), '2023-24': ('2023-11-06', '2024-02-19')}
for k, (s, e) in EPS.items():
    s, e = dt.date.fromisoformat(s), dt.date.fromisoformat(e)
    pre = [w for w in wk if s - dt.timedelta(weeks=104) <= w < s]
    po = [w for w in wk if e + dt.timedelta(weeks=48) < w <= e + dt.timedelta(weeks=56)]
    b = np.polyfit([(w - s).days / 7 for w in pre], np.log([W[w][0] for w in pre]), 1)
    own = np.mean(np.log([W[w][0] for w in po])) - np.polyval(b, [(w - s).days / 7 for w in po]).mean()
    ref = np.mean([math.log(W[w][0] / W[w][1]) for w in wk if s - dt.timedelta(weeks=13) <= w < s])
    post = np.mean([math.log(W[w][0] / W[w][1]) for w in po])
    print(f'{k}: weeks used {len(pre)} + {len(po)}; own trend {100 * (math.exp(own) - 1):+.3f}%; '
          f'count ratio vs $1,000+ {100 * (math.exp(post - ref) - 1):+.3f}%')

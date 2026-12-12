#!/usr/bin/env python3
"""Power of the ADF test, with the simulated 5% critical value for residuals from a fitted log-log line (weekly, full record).
Alternative: stationary AR(1) with the weekly residual's own coefficient and innovation s.d. Usage: adf_power_mc.py <price_close.json> <cv5> [--sims 500] [--end 2026-12-08]"""
import sys, json, argparse, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from statsmodels.tsa.stattools import adfuller
ap = argparse.ArgumentParser(); ap.add_argument('price'); ap.add_argument('cv5', type=float); ap.add_argument('--sims', type=int, default=500); ap.add_argument('--end', default='2026-12-08')
o = ap.parse_args()
j = json.load(open(o.price)); p = pd.Series(j['data'], index=pd.date_range('2009-01-01', periods=len(j['data'])), dtype=float)
s = p[p > 0]['2010-08-16':o.end].resample('W').last().dropna()
t = np.asarray((s.index - pd.Timestamp('2009-01-03')).days, float); X = np.column_stack([np.ones(len(t)), np.log10(t)])
res = lambda y: y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
e = res(np.log10(s.values)); phi = np.corrcoef(e[1:], e[:-1])[0, 1]; sd = np.std(e[1:] - phi * e[:-1]); n = len(e)
rng = np.random.default_rng(0); rej = 0
for _ in range(o.sims):
    x = np.zeros(n + 200); z = rng.normal(0, sd, n + 200)
    for i in range(1, n + 200): x[i] = phi * x[i - 1] + z[i]
    rej += adfuller(res(x[200:]), regression='c', autolag='AIC')[0] < o.cv5
print(json.dumps({'n_weeks': n, 'phi': round(phi, 4), 'half_life_years': round(np.log(.5) / np.log(phi) / 52, 2), 'cv5': o.cv5, 'sims': o.sims, 'power': round(rej / o.sims, 3)}))

#!/usr/bin/env python3
"""Monte Carlo p-values for unit-root / stationarity tests on residuals from an ESTIMATED log-log line.

The residuals e_t = log10 P_t - (a + b log10 d_t) come from a fitted regression, so the standard ADF, Phillips-Perron
and KPSS reference distributions (built for a series with only a constant removed) do not apply. For each start date
and frequency we rebuild the null distribution of each statistic by simulation, applying the identical procedure
(fit a + b log10 d on the same days, then the same test with the same options) to:
  ADF, PP (null: unit root): Gaussian random walks;
  KPSS (null: stationary): Gaussian white noise (KPSS with automatic bandwidth is asymptotically pivotal to short-run
  dependence, so white noise gives its null distribution).
p = share of simulated statistics at least as extreme as the observed one (+1 smoothing).
Usage: python3 -I stationarity_mc.py <price_close.json> <out.csv> [--end 2026-12-08] [--sims-w 1000] [--sims-d 250]
"""
import sys, json, argparse, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss
from arch.unitroot import PhillipsPerron
ap = argparse.ArgumentParser(); ap.add_argument('price'); ap.add_argument('out')
ap.add_argument('--end', default='2026-12-08'); ap.add_argument('--sims-w', type=int, default=1000); ap.add_argument('--sims-d', type=int, default=250)
o = ap.parse_args()
j = json.load(open(o.price)); st = j.get('start', 0) or 0
p = pd.Series(j['data'], index=pd.date_range('2009-01-01', periods=st + len(j['data']))[st:], dtype=float)
p = p[p > 0]['2010-08-16':o.end]
GEN = pd.Timestamp('2009-01-03')
def resid(y, X):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None); return y - X @ beta
def stats(e):
    return (adfuller(e, regression='c', autolag='AIC')[0], PhillipsPerron(e, trend='c').stat, kpss(e, regression='c', nlags='auto')[0])
rows = []
rng = np.random.default_rng(20261211)
for start in ('2010-08-16', '2012-01-01', '2014-01-01', '2016-01-01'):
    for f in ('W', 'D'):
        s = p[start:]
        if f == 'W': s = s.resample('W').last().dropna()
        t = np.asarray((s.index - GEN).days, float); X = np.column_stack([np.ones(len(t)), np.log10(t)])
        obs = stats(resid(np.log10(s.values), X)); n = len(t); sims = o.sims_w if f == 'W' else o.sims_d
        adf, pp, kp = [], [], []
        for _ in range(sims):
            rw = resid(np.cumsum(rng.normal(size=n)), X)
            adf.append(adfuller(rw, regression='c', autolag='AIC')[0]); pp.append(PhillipsPerron(rw, trend='c').stat)
            kp.append(kpss(resid(rng.normal(size=n), X), regression='c', nlags='auto')[0])
        adf, pp, kp = map(np.array, (adf, pp, kp))
        rows.append({'start': start, 'freq': f, 'n': n, 'sims': sims,
                     'adf_stat': round(obs[0], 3), 'adf_p_mc': round((1 + (adf <= obs[0]).sum()) / (sims + 1), 4), 'adf_cv5_mc': round(np.quantile(adf, .05), 3),
                     'pp_stat': round(obs[1], 3), 'pp_p_mc': round((1 + (pp <= obs[1]).sum()) / (sims + 1), 4), 'pp_cv5_mc': round(np.quantile(pp, .05), 3),
                     'kpss_stat': round(obs[2], 3), 'kpss_p_mc': round((1 + (kp >= obs[2]).sum()) / (sims + 1), 4), 'kpss_cv5_mc': round(np.quantile(kp, .95), 3)})
        print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv(o.out, index=False)

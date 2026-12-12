#!/usr/bin/env python3
"""
additions.py: checks added after the main run of "Has this bear market broken Bitcoin's power law?"
Input: Bitview daily close, price_close.json (https://bitview.space/api/series/price_close/day1?start=0), CC BY 4.0.
Usage: python3 -I additions.py <price_close.json> <out_dir> [--end 2026-12-08] [--sims 500]
Needs numpy, pandas, scipy, statsmodels, arch. Writes CSV tables and results.json to out_dir.
Line: log10 P = -17.01593313 + 5.84509376 * log10(days since 2009-01-03)  (Burger 2019, as published).
"""
import sys, os, json, argparse
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from scipy.stats import spearmanr

ap = argparse.ArgumentParser()
ap.add_argument('price'); ap.add_argument('out')
ap.add_argument('--end', default='2026-12-08'); ap.add_argument('--sims', type=int, default=500)
o = ap.parse_args()
os.makedirs(o.out, exist_ok=True)
GEN = pd.Timestamp('2009-01-03')
A, B = -17.01593313, 5.84509376

j = json.load(open(o.price)); st = j.get('start', 0) or 0
p = pd.Series(j['data'], index=pd.date_range('2009-01-01', periods=st + len(j['data']))[st:], dtype=float)
p = p[(p > 0)]['2010-08-16':o.end]
days = lambda idx: np.asarray((pd.DatetimeIndex(idx) - GEN).days, float)
line = lambda idx: 10 ** (A + B * np.log10(days(idx)))
r = np.log10(p / line(p.index))
R = {}

# ---------------------------------------------------------------- 1. deviation signal, scored 2020+ only
m = p.resample('ME').last(); m = m[m.index <= pd.Timestamp(o.end)]
rm = np.log10(m / line(m.index))
rows = []
for h in (12, 24):
    fwd = np.log10(m.shift(-h) / m)
    s = pd.DataFrame({'resid': rm, 'fwd': fwd}).loc['2020-01':].dropna()
    rho = spearmanr(s.resid, s.fwd).correlation
    # moving-block bootstrap (block = horizon) for the rank correlation
    rng = np.random.default_rng(160); n = len(s); bs = []
    for _ in range(10000):
        idx = np.concatenate([np.arange(k, min(k + h, n)) for k in rng.integers(0, n, size=int(np.ceil(n / h)))])[:n]
        bs.append(spearmanr(s.resid.values[idx], s.fwd.values[idx]).correlation)
    lo_ci, hi_ci = np.nanpercentile(bs, [2.5, 97.5])
    below = s[s.resid < np.log10(0.6)]; above = s[s.resid >= np.log10(0.6)]
    rows.append({'horizon_months': h, 'origins': n, 'rank_corr': round(rho, 3), 'ci95_low': round(lo_ci, 3), 'ci95_high': round(hi_ci, 3),
                 'median_fwd_multiple_below_0.6x': round(10 ** below.fwd.median(), 2), 'n_below': len(below),
                 'median_fwd_multiple_at_or_above_0.6x': round(10 ** above.fwd.median(), 2), 'n_above': len(above),
                 'share_up_below_0.6x': round(float((below.fwd > 0).mean()), 2), 'share_up_above_0.6x': round(float((above.fwd > 0).mean()), 2)})
    s.assign(multiple=10 ** s.resid, fwd_multiple=10 ** s.fwd).round(4).to_csv(os.path.join(o.out, f'1_deviation_signal_origins_{h}m.csv'))
pd.DataFrame(rows).to_csv(os.path.join(o.out, '1_deviation_signal_summary.csv'), index=False)
R['deviation_signal'] = rows

# ---------------------------------------------------------------- 2. slope artifact: epoch extremes, published vs refitted line
t = days(p.index)
b_ref, a_ref = np.polyfit(np.log10(t), np.log10(p.values), 1)
r_ref = pd.Series(np.log10(p.values) - (a_ref + b_ref * np.log10(t)), index=p.index)
ep = []
for a_, b_ in (('2010', '2015'), ('2016', '2020'), ('2021', o.end[:4])):
    ep.append({'epoch': f'{a_}-{b_}', 'pub_max': round(r[a_:b_].max(), 3), 'pub_min': round(r[a_:b_].min(), 3),
               'refit_max': round(r_ref[a_:b_].max(), 3), 'refit_min': round(r_ref[a_:b_].min(), 3)})
pd.DataFrame(ep).to_csv(os.path.join(o.out, '2_epoch_extremes_published_vs_refit.csv'), index=False)
prev_pub = r[:'2026-06-01'].min(); prev_ref = r_ref[:'2026-06-01'].min()
R['slope'] = {'refit_slope_through_end': round(b_ref, 3), 'refit_intercept': round(a_ref, 4), 'published_slope': B,
              'record_low_published': {'date': str(r.idxmin().date()), 'resid': round(r.min(), 3), 'previous': round(prev_pub, 3), 'margin': round(r.min() - prev_pub, 3)},
              'record_low_refit': {'date': str(r_ref.idxmin().date()), 'resid': round(r_ref.min(), 3), 'previous': round(prev_ref, 3), 'margin': round(r_ref.min() - prev_ref, 3)},
              'epochs': ep}

# ---------------------------------------------------------------- 3. unit-root tests by start date + power
from statsmodels.tsa.stattools import adfuller, kpss
from arch.unitroot import PhillipsPerron
ur = []
for start in ('2010-08-16', '2012-01-01', '2014-01-01', '2016-01-01'):
    for f in ('D', 'W'):
        s = p[start:]
        if f == 'W': s = s.resample('W').last()
        tt = days(s.index); bb, aa = np.polyfit(np.log10(tt), np.log10(s.values), 1)
        e = np.log10(s.values) - (aa + bb * np.log10(tt))
        ur.append({'start': start, 'freq': f, 'n': len(e), 'slope': round(bb, 3), 'adf_p': round(adfuller(e, regression='c', autolag='AIC')[1], 4),
                   'pp_p': round(PhillipsPerron(e, trend='c').pvalue, 4), 'kpss_p': round(kpss(e, regression='c', nlags='auto')[1], 3)})
pd.DataFrame(ur).to_csv(os.path.join(o.out, '3_unit_root_by_start.csv'), index=False)
s = p.resample('W').last(); tt = days(s.index); bb, aa = np.polyfit(np.log10(tt), np.log10(s.values), 1)
e = np.log10(s.values) - (aa + bb * np.log10(tt))
phi = np.corrcoef(e[1:], e[:-1])[0, 1]; sd = np.std(e[1:] - phi * e[:-1]); n = len(e)
rng = np.random.default_rng(0); rej = 0
for _ in range(o.sims):
    x = np.zeros(n + 200); z = rng.normal(0, sd, n + 200)
    for i in range(1, n + 200): x[i] = phi * x[i - 1] + z[i]
    rej += adfuller(x[200:], regression='c', autolag='AIC')[1] < 0.05
R['unit_root'] = {'tests': ur, 'weekly_ar1_phi': round(phi, 4), 'half_life_years': round(np.log(0.5) / np.log(phi) / 52, 2),
                  'adf_power_at_5pct': round(rej / o.sims, 3), 'sims': o.sims, 'n_weeks': n}

# ---------------------------------------------------------------- 4. history after deep discounts (descriptive, includes in-sample years)
lo_band = -0.372
below = (r < lo_band).astype(int)
runs, cur = [], None
for d, v in below.items():
    if v and cur is None: cur = d
    if not v and cur is not None: runs.append((cur, prev)); cur = None
    prev = d
if cur is not None: runs.append((cur, prev))
rr = [{'start': str(a.date()), 'end': str(b.date()), 'days': (b - a).days + 1, 'min_multiple': round(10 ** r[a:b].min(), 3)} for a, b in runs if (b - a).days >= 6]
pd.DataFrame(rr).to_csv(os.path.join(o.out, '4_runs_below_band_7plus_days.csv'), index=False)
fw = np.log10(p.shift(-730, freq='D').reindex(p.index) / p)
d = pd.DataFrame({'r': r, 'f': fw}).dropna()
cond = []
for thr in (0.6, 0.5, 0.42, 0.4):
    q = d[d.r < np.log10(thr)]
    q17 = q['2015':]
    cond.append({'below_multiple': thr, 'days_all': len(q), 'two_year_min_x_all': round(10 ** q.f.min(), 2), 'two_year_median_x_all': round(10 ** q.f.median(), 2),
                 'share_up_all': round(float((q.f > 0).mean()), 3), 'days_since_2015': len(q17),
                 'two_year_min_x_since_2015': round(10 ** q17.f.min(), 2) if len(q17) else None,
                 'two_year_median_x_since_2015': round(10 ** q17.f.median(), 2) if len(q17) else None})
pd.DataFrame(cond).to_csv(os.path.join(o.out, '4_two_year_after_discount.csv'), index=False)
R['after_discount'] = {'runs_below_band': rr, 'two_year_forward': cond, 'note': 'Descriptive; start days to end-2024 only (two-year outcomes must exist); pre-2020 days are in-sample for the 2019 line.'}

# phase quadrant persistence (weekly, log-age grid 0.005, horizon 0.02) on the published line
w = p.resample('W-FRI').last().dropna(); lt = np.log(days(w.index)); rw = np.log10(w.values) - (A + B * np.log10(days(w.index)))
grid = np.arange(lt[0] + 0.03, lt[-1] + 1e-9, 0.005)
at = lambda g: rw[np.searchsorted(lt, g, side='right') - 1]
G = np.array([at(g) for g in grid]); H = 4
r0 = G[H:-H]; v0 = (G[H:] - G[:-H])[:-H] / 0.02; fwdg = G[2 * H:] - G[H:-H]
q = np.where(r0 < 0, np.where(v0 > 0, 'Recovery', 'Bear'), np.where(v0 > 0, 'Bull', 'Decline')); ok = fwdg != 0
ph = [{'quadrant': k, 'n': int(((q == k) & ok).sum()), 'share_next_move_toward_line': round(float(np.mean(np.sign(-r0[(q == k) & ok]) == np.sign(fwdg[(q == k) & ok]))), 3)}
      for k in ('Bear', 'Recovery', 'Bull', 'Decline')]
pd.DataFrame(ph).to_csv(os.path.join(o.out, '4_phase_quadrant_persistence.csv'), index=False)
R['phase'] = ph

# ---------------------------------------------------------------- 5. volatility decay vs a fixed pre-2020 band
lr = np.log(p).diff().dropna()
vy = lr.groupby(lr.index.year).std() * np.sqrt(365)
vt = pd.DataFrame({'year': vy.index, 'annualised_vol': vy.round(3).values})
vt.to_csv(os.path.join(o.out, '5_volatility_by_year.csv'), index=False)
yrs = vy.loc[2011:].index.values; tt = (yrs + 0.5) - 2009.0
fits = {}
for lab, msk in (('2011_on', yrs >= 2011), ('2015_on', yrs >= 2015)):
    b2, a2 = np.polyfit(tt[msk], np.log(vy.loc[2011:].values[msk]), 1)
    fits[lab] = {'halving_years': round(np.log(2) / -b2, 1), 'year_reaching_15pct': round(2009.0 + (np.log(0.15) - a2) / b2)}
pre = r[:'2019-12-31']
R['volatility'] = {'by_year': vt.to_dict('records'), 'exponential_fits': fits,
                   'pre2020_resid_sd': round(pre.std(), 3), 'post2020_resid_sd': round(r['2020':].std(), 3),
                   'band_log10': [-0.372, 0.702]}
json.dump(R, open(os.path.join(o.out, 'results.json'), 'w'), indent=1, default=str)
print(json.dumps({k: R[k] for k in ('deviation_signal', 'slope')}, indent=1, default=str)[:3000])
print('unit root power', R['unit_root']['adf_power_at_5pct'], 'phi', R['unit_root']['weekly_ar1_phi'])
print('phase', ph); print('cond', cond); print('vol fits', fits, 'resid sd pre/post', R['volatility']['pre2020_resid_sd'], R['volatility']['post2020_resid_sd'])

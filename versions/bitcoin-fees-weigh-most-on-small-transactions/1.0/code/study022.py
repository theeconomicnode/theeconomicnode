#!/usr/bin/env python3
"""study022.py: #22 confirmatory analysis (protocol P022-protocol.md). Runs ONCE on scan_dec14.py parts.
Weekly under-$20 (2024 dollars) payment-shaped counts per specification; two co-primary comparisons per episode
(own 104-week trend; versus $1,000+ clean payments), moving-block bootstrap 95% intervals (1,000 resamples, seed 22),
four-class decision rule on the percentage-gap scale with strict endpoints. Nothing is tuned here.
Usage: python3 -I study022.py --parts DIR --kraken kraken_xbtusd_daily.csv --cpi cpi_u_monthly.csv --end YYYY-MM-DD --out results022.json
CPI file: month,value (BLS CUUR0000SA0, monthly, not seasonally adjusted).
"""
import argparse, collections, csv, datetime as dt, glob, gzip, json, math, os
import numpy as np

FALSE_ALARM = {'2020-07': 0.03, '2023-24': 0.07}   # paired power simulation (protocol), fixed before the run
EPISODES = {'2020-07': ('2020-07-20', '2021-06-07', 'primary'), '2023-24': ('2023-11-06', '2024-02-19', 'secondary'),
            '2017-18': ('2017-03-06', '2018-02-12', 'reported'), '2022-07': ('2022-07-11', '2022-07-25', 'reported'),
            '2019 onset': ('2019-03-25', '2019-10-07', 'sensitivity'), '2020-05': ('2020-05-04', '2020-06-08', 'sensitivity'),
            'combined 2019-21': ('2019-03-25', '2021-06-07', 'sensitivity')}
SPECS = {'broad': lambda op, du, tp: True, 'opx': lambda op, du, tp: not op, 'strict': lambda op, du, tp: not op and not du,
         'tapx': lambda op, du, tp: not op and not tp}
B = 1000
pct = lambda x: 100 * (math.exp(x) - 1)
BANDS = (('under_1', 1), ('1_5', 5), ('5_20', 20), ('20_100', 100), ('100_1000', 1000), ('1000_plus', float('inf')))   # 2024 $

def median_rate(h):   # day median fee rate (sat/vB) of non-inscription transactions, from the scan's log10 histogram
    n = sum(h.values())
    if not n: return None
    keys = sorted(h, key=lambda k: -1e9 if k == 'z' else int(k)); cum = 0
    for k in keys:
        cum += h[k]
        if cum >= n / 2: return 0.0 if k == 'z' else 10 ** ((int(k) + 0.5) / 200)

def fee_rule(FEE, end):
    """The protocol's episode rule re-applied to full-chain weekly fee medians (median of day medians), exactly as
    explore/p022/code/a022.py: trailing 52-week median (at least 26 weeks) of earlier weeks; start when a week and the
    next exceed 3x the start week's trailing value; end at the first week back at or below 1.5x it. Reported only."""
    byw = collections.defaultdict(list)
    for d, h in FEE.items():
        m = median_rate(h)
        if m is not None and d <= end: byw[monday(dt.date.fromisoformat(d))].append(m)
    wk = sorted(byw); fee = [float(np.median(byw[w])) for w in wk]
    tr = [float(np.median(fee[max(0, i - 52):i])) if i >= 26 else None for i in range(len(wk))]
    eps = []; i = 0
    while i < len(wk) - 1:
        if tr[i] and fee[i] > 3 * tr[i] and fee[i + 1] > 3 * tr[i]:
            base = tr[i]; j = i
            while j < len(wk) and fee[j] > 1.5 * base: j += 1
            eps.append({'start': wk[i].isoformat(), 'end': wk[min(j, len(wk) - 1)].isoformat(), 'base': base, 'peak': max(fee[i:j + 1])}); i = j + 1
        else: i += 1
    return eps

def dear_cheap(FEE, DAY):
    """Descriptive: per year, mean within-month difference in log daily under-$20 OP_RETURN-excluded counts between
    the dearest and the cheapest third of days by day median fee (positive = more small payments on dear days)."""
    rows = []
    for d, c in DAY.items():
        m = median_rate(FEE.get(d, {})); n = sum(v for k, v in c.items() if k in ('under_1', '1_5', '5_20'))
        if m is not None and n > 0: rows.append((d, m, math.log(n)))
    by = collections.defaultdict(list)
    for d, m, y in rows: by[d[:7]].append((m, y))
    out = collections.defaultdict(list)
    for mo, v in by.items():
        if len(v) < 9: continue
        v.sort(); k = len(v) // 3
        out[mo[:4]].append(np.mean([y for _, y in v[-k:]]) - np.mean([y for _, y in v[:k]]))
    return {y: {'mean_log_diff_dear_minus_cheap': float(np.mean(x)), 'months': len(x)} for y, x in sorted(out.items())}

def cpi_at(CPI, month):   # latest published month at or before `month` (the newest months are not yet published)
    return CPI[max(m for m in CPI if m <= month)]

def monday(d): return d - dt.timedelta(days=d.weekday())

def prices(path):
    P = {}
    for x in csv.DictReader(open(path)):
        h, l = float(x['high']), float(x['low'])
        if h > 0 and l > 0: P[x['date']] = math.sqrt(h * l)
    return P

def load(parts, P, CPI, end):
    cpi24 = sum(CPI[f'2024-{m:02d}'] for m in range(1, 13)) / 12
    W = collections.defaultdict(collections.Counter); days = sorted(P); last = None; price = {}
    FEE = collections.defaultdict(collections.Counter); DAY = collections.defaultdict(collections.Counter)
    TYP = collections.defaultdict(collections.Counter)
    d = dt.date.fromisoformat(days[0])
    while d <= dt.date.fromisoformat(end):
        k = d.isoformat(); last = P.get(k, last); price[k] = last; d += dt.timedelta(days=1)
    seen = collections.Counter(); files = sorted(glob.glob(os.path.join(parts, 'part_*.json.gz')))
    for f in files:
        p = json.load(gzip.open(f, 'rt')); seen.update(p.get('seen', {}))
        for day, c in p['p154']['tot'].items():
            if day <= end: W[monday(dt.date.fromisoformat(day))]['blocks'] += c.get('n_blk', 0)
        for day, h in p['p154']['fee'].items():
            if day <= end: FEE[day].update(h)
        for k, bins in p.get('p022t', {}).items():   # descriptive: smallest output's script type, OP_RETURN-excluded
            day, ot = k.split('|')
            if day > end or not price.get(day): continue
            defl = cpi24 / cpi_at(CPI, day[:7])
            for b, n in bins.items():
                if b != 'z' and 10 ** ((int(b) + 0.5) / 100) / 1e8 * price[day] * defl < 20: TYP[day][ot] += n
        for k, bins in p['p022'].items():
            day, shape, fl = k.split('|')
            if day > end or not price.get(day): continue
            op, du, tp = (fl[0] == '1', fl[1] == '1', fl[2] == '1'); wk = monday(dt.date.fromisoformat(day))
            defl = cpi24 / cpi_at(CPI, day[:7])
            for b, n in bins.items():
                if b == 'z': continue
                sats = 10 ** ((int(b) + 0.5) / 100); real = sats / 1e8 * price[day] * defl
                for sp, ok in SPECS.items():
                    if ok(op, du, tp):
                        if real < 20: W[wk][f'{sp}_r20'] += n
                        if real < 100: W[wk][f'{sp}_r100'] += n
                if not op:   # descriptive: real-dollar band of the OP_RETURN-excluded specification, per day
                    DAY[day][next(lab for lab, top in BANDS if real < top)] += n
                if not op and not du:
                    if real >= 1000: W[wk]['large'] += n
                    if 10_000 <= sats < 100_000: W[wk]['fx_small'] += n
                    if sats >= 10_000_000: W[wk]['fx_large'] += n
                if real < 20 and not op: W[wk][f'shape_{shape}'] += n
    return W, seen, len(files), FEE, DAY, TYP

def mbb(rng, x, L, n_out=None, reps=B):
    n = len(x); n_out = n_out or n; k = int(np.ceil(n_out / L)); st = rng.integers(0, n, (reps, k))
    return x[((st[:, :, None] + np.arange(L)) % n).reshape(reps, -1)[:, :n_out]]

def episode(W, weeks, col, s, e, rng, pre_w=104, ref_w=13, post=(48, 56), logprice=None, denom=None, ref='large'):
    s, e = dt.date.fromisoformat(s), dt.date.fromisoformat(e)
    val = lambda w: W[w][col] / (W[w][denom] if denom else 1)
    pre = [w for w in weeks if s - dt.timedelta(weeks=pre_w) <= w < s and val(w) > 0]
    po = [w for w in weeks if e + dt.timedelta(weeks=post[0]) < w <= e + dt.timedelta(weeks=post[1]) and val(w) > 0]
    if len(pre) < pre_w // 2 or not po: return None
    tt = np.array([(w - s).days / 7 for w in pre]); tp = np.array([(w - s).days / 7 for w in po])
    cols = [np.ones_like(tt), tt] + ([np.array([logprice[w] for w in pre])] if logprice else [])
    X = np.column_stack(cols); y = np.log([val(w) for w in pre]); b = np.linalg.lstsq(X, y, rcond=None)[0]; r = y - X @ b
    Xp = np.column_stack([np.ones_like(tp), tp] + ([np.array([logprice[w] for w in po])] if logprice else []))
    gap = np.mean(np.log([val(w) for w in po])) - (Xp @ b).mean()
    bs = np.linalg.lstsq(X, (X @ b)[:, None] + mbb(rng, r, 8).T, rcond=None)[0]
    pn = mbb(rng, r, len(tp), len(tp)).mean(1)
    gb = gap - ((Xp @ bs).mean(0) - (Xp @ b).mean()) - pn
    own = {'gap': pct(gap), 'lo': pct(np.percentile(gb, 2.5)), 'hi': pct(np.percentile(gb, 97.5))}
    ratio = lambda w: math.log(W[w][col] / W[w][ref]) if W[w][col] > 0 and W[w][ref] > 0 else None
    a = np.array([v for v in (ratio(w) for w in weeks if s - dt.timedelta(weeks=ref_w) <= w < s) if v is not None])
    c = np.array([v for v in (ratio(w) for w in po) if v is not None])
    vs = None
    if len(a) >= 4 and len(c) >= 4:
        dd = c.mean() - a.mean(); db = mbb(rng, c, 4).mean(1) - mbb(rng, a, 4).mean(1)
        vs = {'gap': pct(dd), 'lo': pct(np.percentile(db, 2.5)), 'hi': pct(np.percentile(db, 97.5))}
    return {'own_trend': own, 'vs_large': vs}

def classify(r):
    if not r or not r['vs_large']: return 'NOT ESTIMABLE'
    o, v = r['own_trend'], r['vs_large']
    if o['hi'] < -10.0 and v['hi'] < -10.0: return 'MATERIAL SHORTFALL'
    if o['hi'] < 0.0 and v['hi'] < 0.0: return 'SHORTFALL'
    if (o['hi'] < 0.0 and v['lo'] > 0.0) or (v['hi'] < 0.0 and o['lo'] > 0.0): return 'DISCORDANT'
    if (o['hi'] < 0.0 and v['lo'] <= 0.0 <= v['hi']) or (v['hi'] < 0.0 and o['lo'] <= 0.0 <= o['hi']): return 'MIXED'
    return 'NO SHORTFALL DETECTED'

def large_diagnostic(W, weeks, s, e, rng):
    s, e = dt.date.fromisoformat(s), dt.date.fromisoformat(e)
    win = [w for w in weeks if s - dt.timedelta(weeks=13) <= w <= e + dt.timedelta(weeks=56) and W[w]['large'] > 0]
    if len(win) < 20 or sum(1 for w in weeks if W[w]['large'] > 0) < 26: return {'not_estimable': 'too few weeks with $1,000+ payments'}
    y = np.log([W[w]['large'] for w in win]); n = len(y); lo, hi = int(0.15 * n), int(0.85 * n)
    rss0 = ((y - y.mean()) ** 2).sum(); best = (0, None)
    for k in range(lo, hi):
        rss = ((y[:k] - y[:k].mean()) ** 2).sum() + ((y[k:] - y[k:].mean()) ** 2).sum(); F = (rss0 - rss) / (rss / (n - 2))
        if F > best[0]: best = (F, k)
    bw_ci = None
    if best[1] is not None:   # 95% interval of the break week: 8-week moving-block bootstrap of the two-mean residuals
        fit = np.r_[np.full(best[1], y[:best[1]].mean()), np.full(n - best[1], y[best[1]:].mean())]; res = y - fit; ks = []
        for yb in fit + mbb(rng, res, 8, n, 1000):
            ks.append(max(range(lo, hi), key=lambda k: -(((yb[:k] - yb[:k].mean()) ** 2).sum() + ((yb[k:] - yb[k:].mean()) ** 2).sum())))
        bw_ci = [win[int(np.percentile(ks, 2.5))].isoformat(), win[int(np.percentile(ks, 97.5))].isoformat()]
    allw = [w for w in weeks if W[w]['large'] > 0]; cv = lambda xs: float(np.std(xs) / np.mean(xs)) if np.mean(xs) else 0.0
    cvs = [cv([W[w]['large'] for w in allw[i:i + 13]]) for i in range(0, len(allw) - 12)]
    ref = [W[w]['large'] for w in allw if s - dt.timedelta(weeks=13) <= w < s]
    bw = win[best[1]] if best[1] is not None else None
    in_ref_or_post = bool(bw and (s - dt.timedelta(weeks=13) <= bw < s or e + dt.timedelta(weeks=48) < bw <= e + dt.timedelta(weeks=56)))
    return {'weekly_large': {w.isoformat(): W[w]['large'] for w in win},
            'own_trend_gap_large': (episode(W, weeks, 'large', s.isoformat(), e.isoformat(), rng) or {}).get('own_trend'),
            'break_week': bw.isoformat() if bw else None, 'break_week_95': bw_ci, 'sup_F': best[0], 'break_flag': bool(best[0] > 8.85 and in_ref_or_post),
            'ref_cv': cv(ref), 'cv_p90': float(np.percentile(cvs, 90)), 'volatility_flag': cv(ref) > float(np.percentile(cvs, 90))}

def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--kraken', '--cpi', '--end', '--out'): ap.add_argument(k, required=True)
    o = ap.parse_args(); rng = np.random.default_rng(22)
    CPI = {r['month']: float(r['value']) for r in csv.DictReader(open(o.cpi))}
    W, seen, nparts, FEE, DAY, TYP = load(o.parts, prices(o.kraken), CPI, o.end); weeks = sorted(w for w in W if w >= dt.date(2015, 1, 5))
    P = prices(o.kraken); lp = {w: math.log(np.mean([P[(w + dt.timedelta(days=i)).isoformat()] for i in range(7) if (w + dt.timedelta(days=i)).isoformat() in P] or [1])) for w in weeks}
    res = {'protocol': 'P022', 'end': o.end, 'parts': nparts, 'seen': dict(seen), 'episodes': {}}
    for name, (s, e, role) in EPISODES.items():
        main_ = episode(W, weeks, 'opx_r20', s, e, rng)
        fl = None
        if main_ and main_['vs_large']:
            o_, v_ = main_['own_trend'], main_['vs_large']
            fl = {'material_shortfall_excluded': o_['lo'] > -10.0 and v_['lo'] > -10.0, 'above_expected_path': o_['lo'] > 0.0 and v_['lo'] > 0.0}
        ep = {'role': role, 'primary_spec': main_, 'class': classify(main_) if role in ('primary', 'secondary') else 'reported only', 'flags': fl,
              'large_reference_diagnostic': large_diagnostic(W, weeks, s, e, rng),
              'sensitivities': {
                  'broad': episode(W, weeks, 'broad_r20', s, e, rng), 'strict': episode(W, weeks, 'strict_r20', s, e, rng),
                  'taproot_key_excluded': episode(W, weeks, 'tapx_r20', s, e, rng), 'under_100': episode(W, weeks, 'opx_r100', s, e, rng),
                  'pre_78': episode(W, weeks, 'opx_r20', s, e, rng, pre_w=78), 'pre_156': episode(W, weeks, 'opx_r20', s, e, rng, pre_w=156),
                  'ref_26': episode(W, weeks, 'opx_r20', s, e, rng, ref_w=26), 'post_45_60': episode(W, weeks, 'opx_r20', s, e, rng, post=(44, 60)),
                  'log_price': episode(W, weeks, 'opx_r20', s, e, rng, logprice=lp), 'per_block': episode(W, weeks, 'opx_r20', s, e, rng, denom='blocks'),
                  'price_neutral_fixed_sats': episode(W, weeks, 'fx_small', s, e, rng, ref='fx_large')}}
        for k, v in ep['sensitivities'].items():
            if v: v['class_if_primary'] = classify(v)
        if name in FALSE_ALARM: ep['false_shortfall_rate_at_true_zero'] = FALSE_ALARM[name]   # power022 rev 4, printed with the class
        res['episodes'][name] = ep
    ann = collections.defaultdict(collections.Counter)
    for w in weeks:
        if w.month < 12:
            for sp in SPECS: ann[w.year][sp] += W[w][f'{sp}_r20']
    res['annual_jan_nov_r20'] = {str(y): dict(c) for y, c in sorted(ann.items())}
    bands, shp, typ = (collections.defaultdict(collections.Counter) for _ in range(3))
    for w in weeks:
        if w.month < 12:
            for i in range(7):
                d = (w + dt.timedelta(days=i)).isoformat()
                if d in DAY: bands[w.year].update(DAY[d])
                if d in TYP: typ[w.year].update(TYP[d])
            for sh in ('1x1', '1x2', '2x1', '2x2'): shp[w.year][sh] += W[w][f'shape_{sh}']
    res['descriptive'] = {
        'note': 'reported, not tested; equal span = weeks whose Monday falls in January-November; OP_RETURN-excluded',
        'annual_by_real_band': {str(y): dict(c) for y, c in sorted(bands.items())},
        'annual_under20_by_shape': {str(y): dict(c) for y, c in sorted(shp.items())},
        'annual_under20_by_smallest_output_type': {str(y): dict(c) for y, c in sorted(typ.items())},
        'dear_vs_cheap_days': dear_cheap(FEE, DAY),
        'latest_year_calendar_partial': str(max(weeks).year)}
    res['fee_rule_full_chain'] = {'episodes': fee_rule(FEE, o.end),
                                  'note': 'dates are FIXED by the protocol; any difference from these full-chain dates is reported, never used'}
    lastw = max(weeks)   # weeks whose Monday falls in Jan-Nov; a year whose data stop before its last November week is partial
    res['annual_partial_years'] = [str(lastw.year)] if lastw.month < 11 or (lastw.month == 11 and lastw.day < 24) else []
    json.dump(res, open(o.out, 'w'), indent=1, default=str)
    print(json.dumps({k: v['class'] for k, v in res['episodes'].items()}))

if __name__ == '__main__':
    main()

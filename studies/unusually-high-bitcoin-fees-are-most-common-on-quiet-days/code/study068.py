#!/usr/bin/env python3
"""
study068.py: the frozen analysis for #68 (protocol P068-protocol.md). Run ONCE on the parts written by p068_scan.py.
Inputs: --parts <dir> --price price_close.json --start 2022-01-01 --end <last day of the last complete UTC week>
Output: results068.json (H1-H4 with estimates, intervals, outcome labels; robustness without the top-20 pairs;
descriptive cost table; secondary H2 by construction class).
Day statistics come from the confirmation data: median, p10, p90 of the fee rate over all non-inscription transactions
of the day (bin midpoints, 0.005 log10 bins; zero-fee transactions count as rate 0). Regime: the day's median vs the mean
of the previous 30 days' medians: calm < 1.5x, rising 1.5-3x, spike >= 3x (needs 30 prior days; the scan starts earlier).
A bin counts as outlier (ofa) if its midpoint rate >= 10 x median and >= median + 10; as d2 if >= p90 + 3 x (p90 - p10).
Excess per bin = max(0, fee sum - median x vsize sum), dollars at the day's close.
"""
import argparse, collections, datetime as dt, glob, gzip, json, math, os, random

B = 200.0
SEED = 68; NBOOT = 1000

def mid(b):
    return 0.0 if b == 'z' else 10 ** ((int(b) + 0.5) / B)

def load_price(path):
    j = json.load(open(path)); st = j.get('start', 0) or 0; d0 = dt.date(2009, 1, 1)
    return {(d0 + dt.timedelta(days=st + i)).isoformat(): v for i, v in enumerate(j['data']) if v}

def quant(hist, p):
    items = sorted(hist.items(), key=lambda kv: mid(kv[0])); tot = sum(v for _, v in items); acc = 0
    for b, n in items:
        acc += n
        if acc >= p * tot: return mid(b)
    return mid(items[-1][0])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--parts', required=True); ap.add_argument('--price', required=True)
    ap.add_argument('--start', default='2022-01-01'); ap.add_argument('--end', required=True); ap.add_argument('--out', required=True)
    o = ap.parse_args()
    price = load_price(o.price)
    # Streaming, day by day (parts are 2,000-block batches in height order; a day can straddle two parts), so memory
    # holds only the days not yet complete.
    M = {False: collections.defaultdict(collections.Counter), True: collections.defaultdict(collections.Counter)}
    year = collections.defaultdict(collections.Counter); sec = collections.Counter(); seen = collections.Counter()
    regdays = collections.Counter(); meds = []; ndays = 0
    pending = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0])))
    insc = collections.defaultdict(lambda: [0, 0])

    def finish(d):
        nonlocal ndays
        keys = pending.pop(d); ins = insc.pop(d, [0, 0])
        h = collections.Counter()
        for bins in keys.values():
            for b, v in bins.items(): h[b] += v[0]
        med = quant(h, 0.5); p10 = quant(h, 0.10); p90 = quant(h, 0.90)
        ref = sum(meds[-30:]) / 30 if len(meds) >= 30 else None
        reg = None if ref is None else ('calm' if med < 1.5 * ref else ('rising' if med < 3 * ref else 'spike'))
        meds.append(med)
        if not reg or not (o.start <= d <= o.end): return
        ndays += 1; regdays[reg] += 1
        px = price.get(d) or 0; m = d[:7]; thr_d2 = p90 + 3 * (p90 - p10)
        for k, bins in keys.items():
            pat, top, cls, spk = k
            for b, (n, fs, vs) in bins.items():
                r = mid(b); ofa = r >= 10 * med and r >= med + 10; d2 = r >= thr_d2
                ex = max(0.0, fs - med * vs) / 1e8 * px if ofa else 0.0
                year[d[:4]]['fees_usd'] += fs / 1e8 * px
                for excl in (False, True):
                    if excl and top == '1': continue
                    c = M[excl][m]
                    c[f'{reg}_n'] += n
                    if d2: c[f'{reg}_d2'] += n
                    if cls == 'simple1' and spk in ('pk', 'wpk'):
                        c[f'{reg}_s1{spk}_n'] += n
                        if ofa: c[f'{reg}_s1{spk}_ofa'] += n
                    if reg == 'calm' and ofa:
                        c[f'ex_{pat}'] += ex; c['ex_all'] += ex; c['n_ofa'] += n
                        if top == '1': c['ex_top'] += ex
                if reg == 'calm':
                    if spk in ('pk', 'wpk'):
                        sec[f'{cls}|{spk}|n'] += n
                        if ofa: sec[f'{cls}|{spk}|ofa'] += n
                    if ofa: year[d[:4]]['excess_usd'] += ex; year[d[:4]]['n_ofa'] += n
        year[d[:4]]['fees_usd'] += ins[1] / 1e8 * px

    for f in sorted(glob.glob(os.path.join(o.parts, 'part_*.json.gz'))):
        p = json.load(gzip.open(f, 'rt'))
        for k, bins in p['cells'].items():
            d, pat, top, cls, spk = k.split('|'); tgt = pending[d][(pat, top, cls, spk)]
            for b, v in bins.items():
                c = tgt[b]; c[0] += v[0]; c[1] += v[1]; c[2] += v[2]
        for d, v in p['insc'].items(): insc[d][0] += v[0]; insc[d][1] += v[1]
        seen.update(p['seen'])
        if pending:
            last = max(pending)
            for d in sorted(x for x in pending if x < last): finish(d)
    for d in sorted(pending): finish(d)
    months = sorted(M[False])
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
    # yearly H2 calm ratios (primary)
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
    out = {'window': [o.start, o.end], 'days': ndays, 'months': len(months), 'seen': dict(seen),
           'regime_days': dict(regdays),
           'H1': {'rule': 'point >= 2 AND lower 95% bound > 1', 'outcome': h1},
           'H2': {'rule': 'pooled calm P2PKH/P2WPKH >= 1.5, lower bound > 1, yearly > 1 in >= 4 of 5 years, (calm - rising) interval excludes 0',
                  'outcome': h2, 'yearly_calm_ratio': yr},
           'H3': {'rule': 'round_sat + int_rate share of calm-day excess >= 0.25', 'outcome': 'threshold met' if pt['H3'] is not None and pt['H3'] >= 0.25 else 'threshold not met'},
           'H4': {'rule': 'frozen top-20 pairs share of calm-day excess < 0.10', 'outcome': 'threshold met' if pt['H4'] is not None and pt['H4'] < 0.10 else 'threshold not met'},
           'estimates': res,
           'descriptive_by_year': {y: {'excess_usd': round(v['excess_usd']), 'fees_usd': round(v['fees_usd']),
                                       'excess_share_of_fees': round(v['excess_usd'] / v['fees_usd'], 4) if v['fees_usd'] else None,
                                       'n_ofa': v['n_ofa'], 'mean_excess_usd': round(v['excess_usd'] / v['n_ofa'], 2) if v['n_ofa'] else None}
                                   for y, v in sorted(year.items())},
           'secondary_H2_by_construction': {k: v for k, v in sorted(sec.items())},
           'bootstrap': {'unit': 'calendar month', 'resamples': NBOOT, 'seed': SEED}}
    json.dump(out, open(o.out, 'w'), indent=1, default=float)
    print(json.dumps({k: out[k]['outcome'] for k in ('H1', 'H2', 'H3', 'H4')}))

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""study154.py: #154 confirmatory analysis (protocol P154-protocol.md). Runs ONCE on scan_dec14.py parts.
Daily regressions per era of log(y) (or the under-10k share in percentage points) on log(day median fee rate) with
controls log n_tx, inscription share, block fullness, day of week, calendar-month fixed effects; calendar-quarter block
bootstrap (1,000 resamples, seed 154, percentile 95%). Decision rules exactly as the protocol; nothing is tuned here.
Usage: python3 -I study154.py --parts DIR --start 2015-01-01 --end YYYY-MM-DD --out results154.json [--boot N]
"""
import argparse, collections, datetime as dt, glob, gzip, json, math, os
import numpy as np

ERAS = (('2015_19', '2015-01-01', '2019-12-31'), ('2020_22', '2020-01-01', '2022-12-31'), ('2023_end', '2023-01-01', '9999-12-31'))
L_H1 = 0.08          # small-effect line for the count elasticity (founder review 14:52Z: 0.08; 0.05 reported beside it)
L_H1_REPORTED = 0.05
POOL = ('2020_end', '2020-01-01', '9999-12-31'); SPLIT = '2023-01-01'   # H3 decided on 2020-end pooled (founder 14:52Z)
H2_LINE = -0.05      # inputs-per-merge elasticity must be at or below this
H3_LINE = -0.7       # under-10k share, pp per log-fee unit (about -0.5 pp per doubling)
SMALL = ('lt1k', '1k_10k'); SMALL100 = SMALL + ('10k_100k',)
CLS = ('strict', 'probable', 'ambiguous', 'multi')


def load(parts, start, end):
    D = collections.defaultdict(collections.Counter); FEE = collections.defaultdict(collections.Counter)
    SV = collections.defaultdict(collections.Counter); RB = collections.defaultdict(collections.Counter)
    seen = collections.Counter(); files = sorted(glob.glob(os.path.join(parts, 'part_*.json.gz')))
    for f in files:
        p = json.load(gzip.open(f, 'rt')); seen.update(p.get('seen', {})); q = p['p154']
        for day, c in q['tot'].items():
            if start <= day <= end: D[day].update(c)
        for day, h in q['fee'].items():
            if start <= day <= end: FEE[day].update(h)
        for k, c in q['cls'].items():
            day, cl = k.split('|')
            if start <= day <= end: D[day].update({f'{cl}_{x}': v for x, v in c.items()})
        for k, c in q['sbin'].items():
            day, b = k.split('|')
            if start <= day <= end: D[day].update({f'sb{b}_{x}': v for x, v in c.items()})
        for k, c in q['sval'].items():
            day, b, it = k.split('|')
            if start <= day <= end:
                for vb, n in c.items(): SV[day][(b, it, vb)] += n
        for k, c in q['srb'].items():
            day, it = k.split('|')
            if start <= day <= end:
                for rb, n in c.items(): RB[day][(it, rb)] += n
    return D, FEE, SV, RB, seen, len(files)


def median_rate(h):
    n = sum(h.values())
    if not n: return None
    keys = sorted(h, key=lambda k: -1e9 if k == 'z' else int(k)); half = n / 2; cum = 0
    for k in keys:
        cum += h[k]
        if cum >= half: return 0.0 if k == 'z' else 10 ** ((int(k) + 0.5) / 200)


def frame(D, FEE, SV):
    rows = []
    for day in sorted(D):
        c = D[day]; med = median_rate(FEE[day])
        if not med or c['n_tx'] <= 0 or c['n_blk'] <= 0: continue
        ins = sum(v for (b, it, vb), v in SV[day].items())
        r = {'day': day, 'med': med, 'n_tx': c['n_tx'], 'insc': c['n_insc'] / c['n_tx'], 'full': c['blk_w'] / c['n_blk'] / 4e6}
        for cl in CLS:
            r[f'n_{cl}'] = c[f'{cl}_n']; r[f'in_{cl}'] = c[f'{cl}_inputs']; r[f'vb_{cl}'] = c[f'{cl}_vb']; r[f'sat_{cl}'] = c[f'{cl}_sat']; r[f'val_{cl}'] = c[f'{cl}_val']
        r['vb_all'] = c['vb']; r['sat_all'] = c['sat']
        r['n_500p'] = c['sb500p_n']; r['in_500p'] = c['sb500p_inputs']
        r['sin'] = ins
        r['s10k'] = sum(v for (b, it, vb), v in SV[day].items() if vb in SMALL)
        r['s100k'] = sum(v for (b, it, vb), v in SV[day].items() if vb in SMALL100)
        r['sin_nt'] = sum(v for (b, it, vb), v in SV[day].items() if it != 'taproot')
        r['s10k_nt'] = sum(v for (b, it, vb), v in SV[day].items() if vb in SMALL and it != 'taproot')
        rows.append(r)
    return rows


def ols(Y, X):
    return np.linalg.lstsq(X, Y, rcond=None)[0][1]


def design(rows, x, split=None):
    d = [dt.date.fromisoformat(r['day']) for r in rows]
    months = sorted({(t.year, t.month) for t in d}); mi = {m: i for i, m in enumerate(months)}
    cols = [np.ones(len(rows)), np.asarray(x, float), np.log([r['n_tx'] for r in rows]), np.array([r['insc'] for r in rows]),
            np.array([r['full'] for r in rows])]
    for w in range(1, 7): cols.append(np.array([1.0 if t.weekday() == w else 0.0 for t in d]))
    for m in months[1:]: cols.append(np.array([1.0 if (t.year, t.month) == m else 0.0 for t in d]))
    if split:   # pooled: era intercepts nested in the month effects; controls and day of week get era-specific slopes
        late = np.array([1.0 if r['day'] >= split else 0.0 for r in rows])
        for c in (cols[2], cols[3], cols[4]) + tuple(cols[5:11]): cols.append(late * c)
    q = np.array([f'{t.year}Q{(t.month - 1) // 3 + 1}' for t in d])
    return np.column_stack(cols), q


def est(rows, yfun, xkind='lf', extra=None, boot=1000, seed=154, split=None, draws=False):
    rows = [r for r in rows if yfun(r) is not None]
    if len(rows) < 30: return None
    if xkind == 'lf': x = [math.log(r['med']) for r in rows]
    else:   # within-month fee percentile 0..1
        by = collections.defaultdict(list)
        for r in rows: by[r['day'][:7]].append(r['med'])
        x = []
        for r in rows:
            v = sorted(by[r['day'][:7]]); x.append((v.index(r['med']) + 0.5 * (v.count(r['med']) - 1)) / max(1, len(v) - 1) if len(v) > 1 else 0.5)
    X, q = design(rows, x, split)
    if extra:
        ex = np.array([extra(r) for r in rows]); X = np.column_stack([X, ex])
        if split: X = np.column_stack([X, ex * np.array([1.0 if r['day'] >= split else 0.0 for r in rows])])
    Y = np.array([yfun(r) for r in rows]); b = ols(Y, X)
    uq = np.unique(q); idx = {k: np.where(q == k)[0] for k in uq}; rng = np.random.default_rng(seed); bs = []
    for _ in range(boot):
        ii = np.concatenate([idx[k] for k in rng.choice(uq, len(uq))]); bs.append(ols(Y[ii], X[ii]))
    out = {'est': float(b), 'lo': float(np.percentile(bs, 2.5)), 'hi': float(np.percentile(bs, 97.5)), 'days': len(rows)}
    if draws: out['_draws'] = np.array(bs)
    return out


def lg(v): return math.log(v) if v and v > 0 else None


def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--start', '--end', '--out'): ap.add_argument(k, required=True)
    ap.add_argument('--boot', type=int, default=1000)
    o = ap.parse_args()
    D, FEE, SV, RB, seen, nparts = load(o.parts, o.start, o.end)
    rows = frame(D, FEE, SV)
    era = {e: [r for r in rows if a <= r['day'] <= b] for e, a, b in ERAS}
    B = o.boot
    cnt = lambda r: lg(r['n_strict'])
    ipm = lambda r: lg(r['in_strict'] / r['n_strict']) if r['n_strict'] else None
    s10 = lambda r: 100 * r['s10k'] / r['sin'] if r['sin'] else None
    lipm = lambda r: math.log(r['in_strict'] / r['n_strict'])
    res = {'protocol': 'P154', 'window': [o.start, o.end], 'parts': nparts, 'seen': dict(seen), 'days': len(rows), 'boot': B,
           'excluded_zero_merge_days': sum(1 for r in rows if not r['n_strict'])}
    E = {e: {'count': est(era[e], cnt, boot=B), 'inputs_per_merge': est(era[e], ipm, boot=B),
             'under10k_share_pp': est([r for r in era[e] if r['n_strict']], s10, extra=lipm, boot=B, seed=154 + k, draws=True)}
         for k, (e, _, _) in enumerate(ERAS)}   # seeds 154/155/156: independent era resamples for the disagreement check
    pool = [r for r in rows if POOL[1] <= r['day'] <= POOL[2] and r['n_strict']]
    H3P = est(pool, s10, extra=lipm, boot=B, split=SPLIT)
    # era disagreement check for H3 (founder 14:52Z): WARNING if the two era points differ in sign while at least one
    # era's interval excludes 0, or the 95% interval of their difference (independent quarter resamples; the eras share
    # no quarter) excludes 0
    a, b_ = E['2020_22']['under10k_share_pp'], E['2023_end']['under10k_share_pp']
    het = None
    if a and b_:
        dd = b_['_draws'] - a['_draws']; lo, hi = float(np.percentile(dd, 2.5)), float(np.percentile(dd, 97.5))
        het = {'difference_2023end_minus_2020_22': b_['est'] - a['est'], 'lo': lo, 'hi': hi,
               'warning': bool(((a['est'] > 0) != (b_['est'] > 0) and (a['hi'] < 0 or a['lo'] > 0 or b_['hi'] < 0 or b_['lo'] > 0))
                               or lo > 0 or hi < 0)}
    for e, _, _ in ERAS:
        x = E[e]['under10k_share_pp']
        if x: x.pop('_draws', None)
    res['estimates'] = E
    # H1: all three eras inside +-L
    c = [E[e]['count'] for e, _, _ in ERAS]
    def h1rule(L):
        if all(x and -L < x['lo'] and x['hi'] < L for x in c): return 'SUPPORTED'
        if any(x and (x['lo'] >= L or x['hi'] <= -L) for x in (E['2020_22']['count'], E['2023_end']['count'])): return 'CONTRADICTED'
        return 'INCONCLUSIVE'
    h1 = h1rule(L_H1)
    def two_era(key, line):
        z = [E[e][key] for e in ('2020_22', '2023_end')]
        ok = [x is not None and x['est'] <= line and x['hi'] < 0 for x in z]
        no = [x is None or x['lo'] <= 0 <= x['hi'] or x['est'] > line for x in z]
        return 'SUPPORTED' if all(ok) else 'NOT SUPPORTED' if all(no) else 'INCONCLUSIVE'
    res['H1'] = {'outcome': h1, 'line': L_H1, 'rule': 'all three eras 95% interval inside +-L',
                 'reported_at_0.05': h1rule(L_H1_REPORTED)}
    res['H2'] = {'outcome': two_era('inputs_per_merge', H2_LINE), 'line': H2_LINE}
    h3 = 'SUPPORTED' if H3P and H3P['est'] <= H3_LINE and H3P['hi'] < 0 else 'NOT SUPPORTED'
    res['H3'] = {'outcome': h3, 'line_pp_per_log_fee': H3_LINE, 'decided_on': 'pooled 2020-end, era-specific control slopes',
                 'pooled': H3P, 'per_era_reported': two_era('under10k_share_pp', H3_LINE), 'era_disagreement': het}
    # robustness (reported only)
    rob = {}
    for e, _, _ in ERAS:
        R_ = era[e]
        rob[e] = {'count_pctl': est(R_, cnt, 'pct', boot=B), 'ipm_pctl': est(R_, ipm, 'pct', boot=B),
                  'count_probable': est(R_, lambda r: lg(r['n_probable']), boot=B),
                  'count_central': est(R_, lambda r: lg(r['n_strict'] + r['n_probable']), boot=B),
                  'ipm_central': est(R_, lambda r: lg((r['in_strict'] + r['in_probable']) / (r['n_strict'] + r['n_probable'])) if r['n_strict'] + r['n_probable'] else None, boot=B),
                  'ipm_excl_500p': est(R_, lambda r: lg((r['in_strict'] - r['in_500p']) / (r['n_strict'] - r['n_500p'])) if r['n_strict'] > r['n_500p'] else None, boot=B),
                  'under100k_share_pp': est([r for r in R_ if r['n_strict']], lambda r: 100 * r['s100k'] / r['sin'] if r['sin'] else None, extra=lipm, boot=B),
                  'under10k_share_pp_no_taproot': est([r for r in R_ if r['n_strict']], lambda r: 100 * r['s10k_nt'] / r['sin_nt'] if r['sin_nt'] else None, extra=lipm, boot=B)}
    rob['2020_end_pooled'] = {   # the H3 robustness checks on the pooled H3 model (rev 4)
        'under100k_share_pp': est(pool, lambda r: 100 * r['s100k'] / r['sin'] if r['sin'] else None, extra=lipm, boot=B, split=SPLIT),
        'under10k_share_pp_no_taproot': est(pool, lambda r: 100 * r['s10k_nt'] / r['sin_nt'] if r['sin_nt'] else None, extra=lipm, boot=B, split=SPLIT),
        'under10k_share_pp_pctl': est(pool, s10, 'pct', extra=lipm, boot=B, split=SPLIT)}
    res['robustness'] = rob
    # descriptive (not tested)
    desc = {}
    for e, _, _ in ERAS:
        R_ = era[e]; vb = sum(r['vb_all'] for r in R_) or 1; sat = sum(r['sat_all'] for r in R_) or 1
        lo = sum(r['vb_strict'] for r in R_); ce = lo + sum(r['vb_probable'] for r in R_); up = ce + sum(r['vb_ambiguous'] + r['vb_multi'] for r in R_)
        lf = sum(r['sat_strict'] for r in R_); cf = lf + sum(r['sat_probable'] for r in R_); uf = cf + sum(r['sat_ambiguous'] + r['sat_multi'] for r in R_)
        ns = sum(r['n_strict'] for r in R_) or 1; ins = sum(r['in_strict'] for r in R_) or 1
        desc[e] = {'space_share_lower_central_upper': [lo / vb, ce / vb, up / vb], 'fee_share_lower_central_upper': [lf / sat, cf / sat, uf / sat],
                   'vbytes_per_coin_strict': lo / ins, 'btc_per_strict_merge': sum(r['val_strict'] for r in R_) / ns / 1e8}
    # break-even R bands of included coins, cheap vs dear terciles within month
    by = collections.defaultdict(list)
    for r in rows: by[r['day'][:7]].append((r['med'], r['day']))
    ter = {}
    for m, v in by.items():
        v.sort()
        for i, (_, d) in enumerate(v): ter[d] = 'cheap' if i < len(v) / 3 else 'dear' if i >= 2 * len(v) / 3 else 'mid'
    rb = collections.defaultdict(collections.Counter)
    for d, c in RB.items():
        if d not in ter: continue
        yr = d[:4]
        for (it, band), n in c.items(): rb[f'{yr}|{ter[d]}|{it}'][band] += n
    desc['breakeven_bands'] = {k: dict(v) for k, v in sorted(rb.items())}
    res['descriptive'] = desc
    json.dump(res, open(o.out, 'w'), indent=1)
    print(json.dumps({k: res[k]['outcome'] for k in ('H1', 'H2', 'H3')}))


if __name__ == '__main__':
    main()

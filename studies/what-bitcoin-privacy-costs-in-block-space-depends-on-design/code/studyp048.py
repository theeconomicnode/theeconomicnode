#!/usr/bin/env python3
"""studyp048.py: #48 confirmatory analysis (protocol P048-protocol.md). Reads the scan parts of scan_p048.py, computes
H1, H3 and H4 with their decision rules, the classification-sensitivity report and the descriptive tables, and writes
one JSON file. Runs once, after the manifest's Bitcoin timestamp is attested (tools/stamp/run_gate.py). Standard
library and numpy only. Usage: python3 -I studyp048.py --parts DIR --out results.json
"""
import argparse, collections, glob, gzip, json, os
import numpy as np

SEED = 48048
REPS = 2000
ACTIVE = {'T1w': range(2019, 2025), 'T1j': range(2019, 2027), 'T1b': range(2022, 2027)}
H3_YEARS = (2022, 2024)
H4_YEAR = 2024
T1J_SERIES = {'floor10k': ('T1j_10',), 'token': ('T1j_1', 'T1j_5', 'T1j_10'), 'original': ('T1j_0', 'T1j_1', 'T1j_5', 'T1j_10')}
TIERS = ['T1w', 'T1a', 'T1b', 'T1j_0', 'T1j_1', 'T1j_5', 'T1j_10', 'T2']
SMALL = 10   # published counts below 10 are blanked

def load(parts_dir):
    M = collections.defaultdict(lambda: np.zeros(7)); K = collections.defaultdict(lambda: np.zeros(5)); H = collections.defaultdict(lambda: np.zeros(5))
    for f in sorted(glob.glob(os.path.join(parts_dir, 'part_*.json.gz'))):
        p = json.load(gzip.open(f, 'rt'))
        for k, v in p['M'].items(): M[k] += v
        for k, v in p['K'].items(): K[k] += v
        for k, v in p['H'].items(): H[k] += v
    return M, K, H

# ---------- variants: which M rows count, per class family ----------
def keep(variant, cls, r100, mt, tap, insc='0'):
    """variant 'main' keeps all; 'a' drops tier rows with an equal value that is a multiple of 100,000 sats; 'b' keeps
    tier rows only when the inputs carry at least two script types. Base rows are never filtered."""
    if cls.startswith('base'): return True
    if variant == 'a': return r100 == '0'
    if variant == 'b': return mt == '1'
    return True

def monthly(M, variant='main'):
    """month -> group -> [n, eq_outs, ins, outs, vb, fee, eq_sats]; groups: each class, plus T1j series ('T1j:<series>'),
    their non-inscription parts ('T1j:<series>:ni', passing the q048_03 non-inscription rule) and Taproot splits of both
    ('...:tap_plur', '...:tap_maj', '...:tap_val')."""
    out = collections.defaultdict(lambda: collections.defaultdict(lambda: np.zeros(7)))
    for key, v in M.items():
        month, cls, r100, mt, tap, insc = key.split('|')
        if not keep(variant, cls, r100, mt, tap, insc): continue
        g = out[month]; g[cls] += v
        for s, members in T1J_SERIES.items():
            if cls in members:
                for name in (['T1j:' + s] + ([f'T1j:{s}:ni'] if insc == '0' else [])):
                    g[name] += v
                    for j, rule in enumerate(('plur', 'maj', 'val')):
                        if tap[j] == '1': g[f'{name}:tap_{rule}'] += v
    return out

def years_months(mon):
    ym = collections.defaultdict(list)
    for m in sorted(mon): ym[int(m[:4])].append(m)
    return ym

def year_sum(mon, months, group):
    s = np.zeros(7)
    for m in months: s += mon[m].get(group, 0)
    return s

# ---------- statistics on one set of months per year ----------
def ratio_A(mon, sel, group, years):
    """H1 pooled cost ratio, allocation A: R = sum_y n_y * (vbpe_y / vbpp_y) / sum_y n_y, with vbpe_y = sum vB / sum equal
    outputs of the group in year y and vbpp_y = sum vB / number of base_simple transactions in year y (a category
    average). Years with no group transaction carry no weight."""
    num = den = 0.0
    for y in years:
        if y not in sel: continue
        g = year_sum(mon, sel[y], group); b = year_sum(mon, sel[y], 'base_simple')
        if g[0] == 0 or g[1] == 0 or b[0] == 0 or b[4] == 0: continue
        num += g[0] * (g[4] / g[1]) / (b[4] / b[0]); den += g[0]
    return num / den if den else float('nan')

def share_ratio(mon, H, sel, group, didx):
    """H3: share (group count / denominator) in 2024 over share in 2022. Denominator index into H: 3 = N (primary:
    non-coinbase transactions passing the non-inscription rule), 4 = N33, 1 = D, 2 = D33 (inclusive B), 0 = all (C)."""
    sh = []
    for y in H3_YEARS:
        n = year_sum(mon, sel[y], group)[0]; d = sum(H[m][didx] for m in sel[y])
        sh.append(n / d if d else float('nan'))
    return sh[1] / sh[0] if sh[0] else float('nan')

def tap_share(mon, sel, name, rule):
    """H4: Taproot-dominant share of the 2024 group `name` (e.g. 'T1j:floor10k:ni') under rule plur / maj / val."""
    n = year_sum(mon, sel[H4_YEAR], name)[0]; t = year_sum(mon, sel[H4_YEAR], f'{name}:tap_{rule}')[0]
    return t / n if n else float('nan')

def statistics(mon, H, sel, series='floor10k'):
    return {'A_T1w': ratio_A(mon, sel, 'T1w', ACTIVE['T1w']), 'A_T1j': ratio_A(mon, sel, 'T1j:' + series, ACTIVE['T1j']),
            'A_T1b': ratio_A(mon, sel, 'T1b', ACTIVE['T1b']),
            'H3_N': share_ratio(mon, H, sel, f'T1j:{series}:ni', 3), 'H3_N33': share_ratio(mon, H, sel, f'T1j:{series}:ni', 4),
            'H3_B_D': share_ratio(mon, H, sel, 'T1j:' + series, 1), 'H3_B_D33': share_ratio(mon, H, sel, 'T1j:' + series, 2),
            'H3_C_all': share_ratio(mon, H, sel, 'T1j:' + series, 0),
            'H4_plur': tap_share(mon, sel, f'T1j:{series}:ni', 'plur'), 'H4_maj': tap_share(mon, sel, f'T1j:{series}:ni', 'maj'),
            'H4_val': tap_share(mon, sel, f'T1j:{series}:ni', 'val'), 'H4_incl_plur': tap_share(mon, sel, 'T1j:' + series, 'plur')}

def bootstrap(mon, H, ym, series, rng_seed=SEED):
    """month-block bootstrap: in each replicate, every calendar year's months are drawn with replacement (as many as the
    year has); the same draw serves every statistic of the replicate. 95% percentile intervals."""
    rng = np.random.default_rng(rng_seed); draws = collections.defaultdict(list)
    for _ in range(REPS):
        sel = {y: [ms[i] for i in rng.integers(0, len(ms), len(ms))] for y, ms in ym.items()}
        for k, v in statistics(mon, H, sel, series).items(): draws[k].append(v)
    return {k: [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))] for k, v in draws.items()}

# ---------- decision rules ----------
def decide_h1(iv):
    (lw, uw), (lj, uj), (lb, ub) = iv['A_T1w'], iv['A_T1j'], iv['A_T1b']
    if uw < 1.0 and lb > 3.0 and uw < lj and uj < lb: return 'supported'
    if lw > uj or lj > ub or lw > ub: return 'contradicted'
    return 'inconclusive'

def decide_h3(iv):
    lo, hi = iv['H3_N']
    return 'supported' if lo >= 2.0 else 'contradicted' if hi < 1.5 else 'inconclusive'

def decide_h4(iv):
    lo, hi = iv['H4_plur']
    return 'supported' if lo >= 0.5 else 'contradicted' if hi < 0.3 else 'inconclusive'

def run_variant(M, H, variant, series):
    mon = monthly(M, variant); ym = years_months(mon)
    full = {y: ms for y, ms in ym.items()}
    pt = statistics(mon, H, full, series); iv = bootstrap(mon, H, ym, series)
    return {'point': pt, 'interval95': iv, 'H1': decide_h1(iv), 'H3': decide_h3(iv), 'H4': decide_h4(iv)}

# ---------- descriptive tables ----------
def blank(n): return int(n) if n >= SMALL else None

def descriptive(M, K):
    mon = monthly(M); ym = years_months(mon); rows = []
    groups = TIERS + ['T1j:' + s for s in T1J_SERIES] + ['T1j:floor10k:ni']
    for y, ms in sorted(ym.items()):
        b = year_sum(mon, ms, 'base_simple'); w = year_sum(mon, ms, 'base_wide')
        if b[0] == 0: continue
        simple = b[4] / b[0]; simple_io = b[4] / (b[2] + b[3]); wide_rate = w[5] / w[4] if w[4] else None
        for g in groups:
            t = year_sum(mon, ms, g)
            if t[0] < SMALL: continue
            rows.append({'year': y, 'group': g, 'n': int(t[0]), 'A': t[4] / t[1] / simple, 'B': (t[4] / (t[2] + t[3])) / simple_io,
                         'fee_bp_of_equal_value': 1e4 * t[5] / t[6] if t[6] else None, 'fee_rate_sat_vb': t[5] / t[4] if t[4] else None,
                         'fee_rate_vs_base_wide': (t[5] / t[4]) / wide_rate if (t[4] and wide_rate) else None})
    # allocation C: incremental vB over ordinary transactions in the same year x input band x output band x input type
    ordv = {}
    for key, v in K.items():
        y, cls, ib, ob, it = key.split('|')
        if cls == 'ordinary' and v[0] > 0: ordv[(y, ib, ob, it)] = v[4] / v[0]
    inc = collections.defaultdict(lambda: np.zeros(4))   # incremental vB, matched equal outputs, matched n, all n
    for key, v in K.items():
        y, cls, ib, ob, it = key.split('|')
        if cls == 'ordinary': continue
        fams = [cls] + ['T1j:' + s for s, mem in T1J_SERIES.items() if cls in mem]
        for f in fams:
            inc[(int(y), f)][3] += v[0]
            if (y, ib, ob, it) in ordv:
                inc[(int(y), f)] += [v[4] - ordv[(y, ib, ob, it)] * v[0], v[3], v[0], 0]
    simple_by_year = {y: year_sum(mon, ms, 'base_simple') for y, ms in ym.items()}
    for r in rows:
        c = inc.get((r['year'], r['group'])); b = simple_by_year[r['year']]
        r['C'] = (c[0] / c[1]) / (b[4] / b[0]) if (c is not None and c[1]) else None
        r['C_matched_share'] = c[2] / c[3] if (c is not None and c[3]) else None
    # monthly chronology: T1j above 10,000 sats, Taproot-dominant (plurality) vs other, 2022 onward
    chron = []
    for m in sorted(mon):
        if int(m[:4]) < 2022: continue
        n = mon[m].get('T1j:floor10k', np.zeros(7))[0]; t = mon[m].get('T1j:floor10k:tap_plur', np.zeros(7))[0]
        ni = mon[m].get('T1j:floor10k:ni', np.zeros(7))[0]; tni = mon[m].get('T1j:floor10k:ni:tap_plur', np.zeros(7))[0]
        chron.append({'month': m, 'taproot_dominant': blank(t), 'other': blank(n - t),
                      'noninscription_taproot_dominant': blank(tni), 'noninscription_other': blank(ni - tni)})
    counts = [{'year': y, **{s: blank(year_sum(mon, ms, 'T1j:' + s)[0]) for s in T1J_SERIES}} for y, ms in sorted(ym.items())]
    return {'by_tier_year': rows, 't1j_monthly_taproot_split': chron, 't1j_series_counts_by_year': counts}

def h3_counts(M, H):
    mon = monthly(M); ym = years_months(mon); out = []
    for y in H3_YEARS:
        ms = ym.get(y, [])
        out.append({'year': y, 'T1j_floor10k_noninscription': blank(year_sum(mon, ms, 'T1j:floor10k:ni')[0]),
                    'T1j_floor10k_all': blank(year_sum(mon, ms, 'T1j:floor10k')[0]),
                    'N': blank(sum(H[m][3] for m in ms)), 'N33': blank(sum(H[m][4] for m in ms)), 'D': blank(sum(H[m][1] for m in ms)),
                    'D33': blank(sum(H[m][2] for m in ms)), 'all_non_coinbase': blank(sum(H[m][0] for m in ms)),
                    'base_simple': blank(year_sum(mon, ms, 'base_simple')[0])})
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--parts', required=True); ap.add_argument('--out', required=True); o = ap.parse_args()
    M, K, H = load(o.parts)
    main_res = run_variant(M, H, 'main', 'floor10k')
    sens = {'a_drop_100k_round': run_variant(M, H, 'a', 'floor10k'), 'b_two_input_types': run_variant(M, H, 'b', 'floor10k'),
            'c_original_T1j': run_variant(M, H, 'main', 'original'), 'c_token_sensitive_T1j': run_variant(M, H, 'main', 'token')}
    for v in sens.values():
        v['class_changes'] = {h: v[h] != main_res[h] for h in ('H1', 'H3', 'H4')}
    res = {'protocol': 'P048-protocol.md', 'seed': SEED, 'replicates': REPS,
           'H1': {'outcome': main_res['H1'], 'point': {k: main_res['point'][k] for k in ('A_T1w', 'A_T1j', 'A_T1b')},
                  'interval95': {k: main_res['interval95'][k] for k in ('A_T1w', 'A_T1j', 'A_T1b')}},
           'H3': {'outcome': main_res['H3'], 'population': 'non-inscription T1j above 10,000 sats / non-inscription non-coinbase transactions',
                  'point': main_res['point']['H3_N'], 'interval95': main_res['interval95']['H3_N'],
                  'sensitivities_no_decision': {k: {'population': lab, 'point': main_res['point'][k], 'interval95': main_res['interval95'][k]}
                      for k, lab in (('H3_N33', 'primary population, denominator >= 3 inputs and >= 3 outputs'),
                                     ('H3_B_D', 'DIFFERENT POPULATION (B): all T1j above 10k / non-inscription transactions plus all T1j above 10k'),
                                     ('H3_B_D33', 'DIFFERENT POPULATION (B), denominator >= 3 inputs and >= 3 outputs'),
                                     ('H3_C_all', 'DIFFERENT POPULATION (C): all T1j above 10k / all non-coinbase transactions'))},
                  'counts': h3_counts(M, H)},
           'H4': {'outcome': main_res['H4'], 'population': 'non-inscription T1j above 10,000 sats, 2024',
                  'point': main_res['point']['H4_plur'], 'interval95': main_res['interval95']['H4_plur'],
                  'sensitivity_inclusive_population': {'point': main_res['point']['H4_incl_plur'], 'interval95': main_res['interval95']['H4_incl_plur']},
                  'sensitivity_majority_count': {'point': main_res['point']['H4_maj'], 'interval95': main_res['interval95']['H4_maj']},
                  'sensitivity_majority_value': {'point': main_res['point']['H4_val'], 'interval95': main_res['interval95']['H4_val']}},
           'classification_sensitivity': sens, 'descriptive': descriptive(M, K)}
    json.dump(res, open(o.out, 'w'), indent=1, default=float)
    print(json.dumps({h: res[h]['outcome'] for h in ('H1', 'H3', 'H4')}))

if __name__ == '__main__':
    main()

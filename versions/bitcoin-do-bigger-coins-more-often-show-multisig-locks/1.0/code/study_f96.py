#!/usr/bin/env python3
"""study_f96.py: frozen analysis of F96 multisig-by-stake (protocols/pf96/PF96-protocol.md). Reads the day parts of
scan_f95_f96.py, HELD-OUT set only, block time 2013-01-01..2025-12-17. Run ONCE, through the run gate.

Primary: single-input spends (nic 1), BTC bands, count-weighted revealed multisig share = (2-of-2 + 2-of-3 + other m-of-n)
/ all inputs of the band. Eras 2013-16 (reported), 2017-19, 2020-22, 2023-25 (decisive). Moving-block bootstrap of
days within each era (28-day overlapping blocks, the same drawn days for every band), 2,000 draws, seed 20261219.
H1: ratio share(0.1-1)/share(<0.01) point >= 2 AND pp difference 95% interval above 0 AND ratio 95% interval above 1.
    contradicted: ratio interval wholly at or below 1 (upper <= 1).
H2: share(b)/share(0.1-1) for b in 1-10, 10-100, 100+: holds if every simultaneous (Bonferroni, 99.17th percentile)
    upper bound < 1.5; contradicted if any simultaneous lower bound (0.83rd percentile) > 1.5.
A ratio is undefined in a draw whose denominator is 0; > 1% undefined draws -> "unstable" (label insufficient evidence).
Study level per hypothesis: consistent across eras (holds in all three decisive), era-specific (holds in some), not
supported (holds in none).
Sensitivities (decide nothing): 2-of-2 arrangements excluded; maximum possible (revealed + all taproot key-path spends);
value-weighted; dollar bands (same rules by band POSITION: H1 = 3rd band 1k-10k vs 1st <100; H2 = bands 4-6 vs 3rd);
pooled spends (2-9 and 10+ inputs, each); P2WSH only (spends of witness_v0_scripthash outputs).
Also: Taproot key-path share, maximum possible share, sample sizes per band and era, era-to-era description.
Usage: python3 -I study_f96.py --parts DIR --out results_f96.json
"""
import argparse, collections, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_days, block_bootstrap_days

D0, D1 = '2013-01-01', '2025-12-17'
ERAS = {'2013-16': ('2013-01-01', '2016-12-31'), '2017-19': ('2017-01-01', '2019-12-31'),
        '2020-22': ('2020-01-01', '2022-12-31'), '2023-25': ('2023-01-01', '2025-12-17')}
DECISIVE = ('2017-19', '2020-22', '2023-25')
BTC_BANDS = ['<0.01', '0.01-0.1', '0.1-1', '1-10', '10-100', '100+']
USD_BANDS = ['<100', '100-1k', '1k-10k', '10k-100k', '100k-1M', '1M+']
MS_ALL = ('multisig_2of2', 'multisig_2of3', 'multisig_other')
DRAWS, SEED, ALPHA = 2000, 20261219, 0.05
SIM_Q = ALPHA / 3 / 2            # Bonferroni over 3 ratios, two-sided -> 0.83rd and 99.17th percentiles

def cube(D, days, basis, nics, num_arrs, value=False, ptypes=None, bands=BTC_BANDS):
    """per day x band: numerator (inputs with arr in num_arrs) and denominator (all inputs), counts or sats."""
    bi = {b: j for j, b in enumerate(bands)}
    num = np.zeros((len(days), len(bands))); den = np.zeros((len(days), len(bands)))
    for t, x in enumerate(days):
        r = D.get(x)
        if not r: continue
        for k, (n, s) in r['F96'].items():
            st, nic, bs, band, typ, arr = k.split('|')
            if st != 'held' or bs != basis or nic not in nics or band not in bi: continue
            if ptypes is not None and typ not in ptypes: continue
            v = s if value else n; j = bi[band]
            den[t, j] += v
            if arr in num_arrs: num[t, j] += v
    return num, den

def ratio_stats(num, den, rng_seed, pairs):
    """pairs: list of (name, band_a, band_b, kind) with kind 'h1' or 'h2'. Returns point estimates and bootstrap draws."""
    def shares(nu, de):
        with np.errstate(divide='ignore', invalid='ignore'):
            return np.where(de > 0, nu / np.where(de > 0, de, 1), np.nan)
    pt = shares(num.sum(0), den.sum(0))
    rng = np.random.default_rng(rng_seed); n = num.shape[0]
    S = np.empty((DRAWS, num.shape[1]))
    for b in range(DRAWS):
        idx = block_bootstrap_days(n, rng)
        S[b] = shares(num[idx].sum(0), den[idx].sum(0))
    return pt, S

def pct(a, q):
    a = a[np.isfinite(a)]
    return float(np.percentile(a, q * 100)) if a.size else None

def era_tests(num, den, seed, bands):
    """H1 and H2 on one era's day x band arrays. bands: band names in order (positions 0..5)."""
    pt, S = ratio_stats(num, den, seed, None)
    lo, mid = 0, 2                                              # <0.01 (or <$100) and 0.1-1 (or $1k-10k)
    res = {'share': {bands[j]: (None if not np.isfinite(pt[j]) else float(pt[j])) for j in range(len(bands))},
           'n_inputs': {bands[j]: int(den[:, j].sum()) for j in range(len(bands))},
           'n_numerator': {bands[j]: int(num[:, j].sum()) for j in range(len(bands))}}
    # H1
    with np.errstate(divide='ignore', invalid='ignore'):
        r_pt = pt[mid] / pt[lo] if pt[lo] and np.isfinite(pt[lo]) and np.isfinite(pt[mid]) else None
        diff = (S[:, mid] - S[:, lo]) * 100
        rat = np.where(S[:, lo] > 0, S[:, mid] / np.where(S[:, lo] > 0, S[:, lo], 1), np.nan)
    und = float(np.mean(~np.isfinite(rat)))
    h1 = {'pp_difference': None if r_pt is None else float((pt[mid] - pt[lo]) * 100),
          'pp_ci95': [pct(diff, 0.025), pct(diff, 0.975)], 'ratio': r_pt, 'ratio_ci95': [pct(rat, 0.025), pct(rat, 0.975)],
          'undefined_draw_share': und, 'unstable': und > 0.01}
    if h1['unstable'] or r_pt is None or None in h1['ratio_ci95'] or None in h1['pp_ci95']: h1['label'] = 'insufficient evidence'
    elif r_pt >= 2 and h1['pp_ci95'][0] > 0 and h1['ratio_ci95'][0] > 1: h1['label'] = 'holds'
    elif h1['ratio_ci95'][1] <= 1: h1['label'] = 'contradicted'
    else: h1['label'] = 'insufficient evidence'
    res['H1'] = h1
    # H2
    h2 = {'ratios': {}}; holds = True; contra = False; unstable = False
    for j in (3, 4, 5):
        with np.errstate(divide='ignore', invalid='ignore'):
            rr = np.where(S[:, mid] > 0, S[:, j] / np.where(S[:, mid] > 0, S[:, mid], 1), np.nan)
            p = float(pt[j] / pt[mid]) if pt[mid] and np.isfinite(pt[mid]) and np.isfinite(pt[j]) else None
        u = float(np.mean(~np.isfinite(rr)))
        lo_s, hi_s = pct(rr, SIM_Q), pct(rr, 1 - SIM_Q)
        h2['ratios'][bands[j]] = {'ratio': p, 'simultaneous_ci': [lo_s, hi_s], 'undefined_draw_share': u}
        if u > 0.01 or hi_s is None: unstable = True; holds = False; continue
        if not hi_s < 1.5: holds = False
        if lo_s > 1.5: contra = True
    h2['unstable'] = unstable
    h2['label'] = 'contradicted' if contra else ('holds' if holds else 'insufficient evidence')
    if holds:
        h2['direction'] = 'decline' if all((v['ratio'] or 0) < 1 for v in h2['ratios'].values()) else 'no substantial further increase'
    res['H2'] = h2
    return res

def study_level(per_era, hyp):
    labs = [per_era[e][hyp]['label'] for e in DECISIVE]
    if all(l == 'holds' for l in labs): return 'consistent across eras'
    if any(l == 'holds' for l in labs): return 'era-specific'
    return 'not supported'

def run_family(D, name, basis, nics, arrs, value=False, ptypes=None, bands=BTC_BANDS, extra_share_arrs=None):
    out = {'eras': {}}
    for k, (e, (a, b)) in enumerate(ERAS.items()):
        from common import day_range
        days = day_range(a, b)
        num, den = cube(D, days, basis, nics, arrs, value, ptypes, bands)
        out['eras'][e] = era_tests(num, den, SEED + k, bands)
        out['eras'][e]['days'] = len(days)
        if extra_share_arrs:
            for lab, sa in extra_share_arrs.items():
                nu, de = cube(D, days, basis, nics, sa, value, ptypes, bands)
                tot = de.sum(0)
                out['eras'][e][lab] = {bands[j]: (float(nu[:, j].sum() / tot[j]) if tot[j] else None) for j in range(len(bands))}
    out['study_level'] = {h: study_level(out['eras'], h) for h in ('H1', 'H2')}
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--parts', required=True); ap.add_argument('--out', required=True); o = ap.parse_args()
    D = load_days(o.parts, D0, D1, keep=('F96',), held_only=True)
    res = {'study': 'F96 multisig-by-stake', 'protocol': 'protocols/pf96/PF96-protocol.md', 'set': 'held-out', 'range': [D0, D1],
           'draws': DRAWS, 'seed': SEED, 'block_days': 28}
    res['primary'] = run_family(D, 'primary', 'btc', {'1'}, MS_ALL,
                                extra_share_arrs={'taproot_key_path_share': ('tr_key',),
                                                  'maximum_possible_share': MS_ALL + ('tr_key',),
                                                  'share_2of2': ('multisig_2of2',), 'share_2of3': ('multisig_2of3',),
                                                  'share_other_m_of_n': ('multisig_other',)})
    S = {}
    S['2of2_arrangements_excluded'] = run_family(D, 's', 'btc', {'1'}, ('multisig_2of3', 'multisig_other'))
    S['maximum_possible'] = run_family(D, 's', 'btc', {'1'}, MS_ALL + ('tr_key',))
    S['value_weighted'] = run_family(D, 's', 'btc', {'1'}, MS_ALL, value=True)
    S['dollar_bands'] = run_family(D, 's', 'usd', {'1'}, MS_ALL, bands=USD_BANDS)
    S['pooled_2_9_inputs'] = run_family(D, 's', 'btc', {'2-9'}, MS_ALL)
    S['pooled_10plus_inputs'] = run_family(D, 's', 'btc', {'10+'}, MS_ALL)
    S['p2wsh_only'] = run_family(D, 's', 'btc', {'1'}, MS_ALL, ptypes={'witness_v0_scripthash'})
    res['sensitivities'] = S
    res['notes'] = ['Sensitivities and 2013-16 decide nothing.', 'Hidden multisig is never imputed; maximum possible assumes '
                    'every key-path spend could hide a multi-party arrangement.', 'Intervals measure variation over time only '
                    '(not the hash partition, not classification or observability).']
    json.dump(res, open(o.out, 'w'), indent=1)
    p = res['primary']['study_level']; print('F96 primary:', p)

if __name__ == '__main__':
    main()

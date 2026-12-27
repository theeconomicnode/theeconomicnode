#!/usr/bin/env python3
# study: 78
"""Reference implementation of the #78 validation claims (design note v4). Numpy only. Pure functions on arrays; no data files read.
Inputs per year: fee (sats), vsize, kind (class label), day (integer day index) arrays for the transactions of that year."""
import math
import numpy as np

def top_group(values, frac):
    """Ranking rule: the ceil(frac*N) highest values; ties at the boundary all included. Returns (boolean mask, realised group size)."""
    n = len(values)
    k = int(math.ceil(frac * n - 1e-12))
    if n == 0 or k == 0:
        return np.zeros(n, bool), 0
    cut = np.sort(values)[::-1][k - 1]
    m = values >= cut
    return m, int(m.sum())

def share_top(fee, frac, rank_by=None):
    """Share of all fees (all transactions in the denominator) held by the top group ranked by rank_by (default fee)."""
    r = fee if rank_by is None else rank_by
    m, k = top_group(r, frac)
    tot = fee.sum()
    return (float(fee[m].sum() / tot) if tot > 0 else float('nan')), k

def rate_share_top(fee, vsize, frac):
    """C2b: transactions with zero fee or zero vsize are kept in the fee total, excluded from the rate ranking (their count is returned)."""
    ok = (fee > 0) & (vsize > 0)
    rate = np.where(ok, fee / np.where(vsize > 0, vsize, 1), np.nan)
    rr = rate[ok]
    m, k = top_group(rr, frac)
    return float(fee[ok][m].sum() / fee.sum()), k, int((~ok).sum())

def size_ratio(fee, vsize, frac=0.001):
    """C2a: median vsize of the top-frac fee group, median vsize of all transactions; numerator, denominator and ratio all returned."""
    m, k = top_group(fee, frac)
    num, den = float(np.median(vsize[m])), float(np.median(vsize))
    return num, den, num / den, k

def day_share(fee, day, frac=0.10):
    """C4a: share of the year's fees earned on its top-frac days (by day fee total), plus days used and the share of fees on included days."""
    d = np.asarray(day); ok = ~np.isnan(d.astype(float))
    days, inv = np.unique(d[ok].astype(int), return_inverse=True)
    tot_by_day = np.bincount(inv, weights=fee[ok])
    m, k = top_group(tot_by_day, frac)
    incl = float(fee[ok].sum() / fee.sum())
    return float(tot_by_day[m].sum() / tot_by_day.sum()), len(days), incl

def weighted_top_share(fee, w, frac=0.10):
    """Weighted top-frac share: sort by fee descending (equal fees are interchangeable, so ties need no order), take weight until frac of total weight, the crossing transaction counts fractionally. Deterministic."""
    o = np.argsort(-fee, kind='stable'); f, ww = fee[o], w[o]
    W = ww.sum(); target = frac * W
    cw = np.cumsum(ww)
    j = int(np.searchsorted(cw, target - 1e-12 * W, side='left'))
    j = min(j, len(f) - 1)
    prev = cw[j - 1] if j > 0 else 0.0
    take = ww[:j].copy()
    taken_fee = float((f[:j] * take).sum()) + float(f[j] * (target - prev))
    total = float((f * ww).sum())
    return taken_fee / total

def fractional_share_top(fee, frac=0.10):
    """C3 base-year share: the SAME fractional-cut rule as the counterfactual and the bootstrap (unit weights, the crossing transaction counted fractionally, so a tie block at the boundary is split, never extended). Differs from share_top (ties included, used by C1) only when a tie block sits at the boundary."""
    return weighted_top_share(fee, np.ones(len(fee)), frac)

def reweighted_share(fee_src, kind_src, mix_target, classes, frac=0.10):
    """C3 counterfactual: transactions of the source year with weight mix_target[c] / n_src[c], so the class shares by count equal the target year's. None when a class with positive target share has no source transactions (pair not computable in this direction)."""
    n = {c: int((kind_src == c).sum()) for c in classes}
    for c in classes:
        if mix_target.get(c, 0) > 0 and n[c] == 0:
            return None
    w = np.array([mix_target.get(c, 0) / n[c] if n[c] else 0.0 for c in kind_src.tolist()]) if False else None
    per = {c: (mix_target.get(c, 0) / n[c] if n[c] else 0.0) for c in classes}
    w = np.array([per[c] for c in kind_src])
    return weighted_top_share(fee_src, w, frac)

def composition_effects(feeA, kindA, feeB, kindB, classes, frac=0.10):
    """Both directions, all four shares on ONE tie rule (fractional cut). comp_fwd = S(A fees, B mix) - S_A ; comp_bwd = S_B - S(B fees, A mix). None for a direction that is not computable."""
    mixA = {c: float((kindA == c).mean()) for c in classes}; mixB = {c: float((kindB == c).mean()) for c in classes}
    SA = fractional_share_top(feeA, frac); SB = fractional_share_top(feeB, frac)      # same fractional-cut rule as the counterfactual (not the C1 ties-included share)
    ab = reweighted_share(feeA, kindA, mixB, classes, frac); ba = reweighted_share(feeB, kindB, mixA, classes, frac)
    return {'S_A': SA, 'S_B': SB, 'comp_fwd': None if ab is None else ab - SA, 'comp_bwd': None if ba is None else SB - ba,
            'computable_both': ab is not None and ba is not None}

def c1_record(year, measure, held, ref, margin, ref_lo=None, ref_hi=None):
    dev = held - ref
    return {'claim': 'C1', 'year': year, 'measure': measure, 'estimate': held, 'reference': ref, 'deviation': dev, 'margin': margin,
            'pass': abs(dev) <= margin + 1e-12, 'discovery_interval': [ref_lo, ref_hi]}

C1_MARGIN = {'top10': 0.03, 'top1': 0.015}
C1_BIAS_LIMIT = {k: v / 3 for k, v in C1_MARGIN.items()}      # 0.01 and 0.005 (1 and 0.5 points)

def c1_overall(records, measure):
    rs = [r for r in records if r['measure'] == measure]
    bias = float(np.mean([r['deviation'] for r in rs]))
    return {'claim': 'C1', 'measure': measure, 'mean_signed_deviation': bias, 'bias_limit': C1_BIAS_LIMIT[measure],
            'pass': all(r['pass'] for r in rs) and abs(bias) <= C1_BIAS_LIMIT[measure] + 1e-12}

def c2a_record(year, num, den, ratio, ref_ratio):
    return {'claim': 'C2a', 'year': year, 'numerator_median_vsize_top001': num, 'denominator_median_vsize_all': den, 'ratio': ratio,
            'reference': ref_ratio, 'pass': ratio >= 30 and ref_ratio / 2 <= ratio <= ref_ratio * 2}

def c2b_record(year, share, ref_share):
    return {'claim': 'C2b', 'year': year, 'estimate': share, 'reference': ref_share, 'pass': share <= 0.25 and abs(share - ref_share) <= 0.05}

def c4a_record(year, share, group):
    ok = share >= 0.40 if group == 'burst' else share <= 0.30
    return {'claim': 'C4a', 'year': year, 'group': group, 'estimate': share, 'pass': ok}

def c3_record(pair, comp_fwd, comp_bwd, computable, lo_fwd=None, hi_fwd=None, lo_bwd=None, hi_bwd=None):
    """C3 is DESCRIPTIVE ONLY (founder decision Dec 23): no pass/fail. 5 points is a reading guide, not a criterion."""
    return {'claim': 'C3', 'status': 'descriptive', 'pair': pair, 'comp_fwd': comp_fwd, 'comp_bwd': comp_bwd, 'computable_both': computable,
            'reading_guide_points': 5, 'interval_fwd': [lo_fwd, hi_fwd], 'interval_bwd': [lo_bwd, hi_bwd]}

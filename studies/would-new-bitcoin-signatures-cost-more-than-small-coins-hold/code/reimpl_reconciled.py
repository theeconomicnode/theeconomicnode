#!/usr/bin/env python3
"""RECONCILIATION VARIANT (Dec 22, 2026) of the independent reimplementation: reimpl.py with three switches (env RECON=edges,types,zero) that adopt the frozen code's choices one at a time. reimpl.py itself is untouched.
Original docstring: Independent reimplementation of P159 from the protocol text and histograms only.
Run from repo root: python3 -I gates/study-159/p159-reimpl/reimpl.py"""
import csv, json, math, os, sys
import numpy as np
RECON = set(filter(None, os.environ.get('RECON', '').split(',')))

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
OUT = os.path.dirname(os.path.abspath(__file__))

SCHEMES = {'taproot': 57.5, 'shrincs_stateful': 193.0, 'shrincs_stateless': 1499.75,
           'falcon512': 435.25, 'mldsa44': 977.5, 'slhdsa128s': 2015.5, 'slhdsa128f': 4323.5}
FEES = [1, 5, 20, 100]
PAY_OVERHEAD = 10.5 + 2 * 43.0   # + one input of the scheme
PRICE = 46866.6
USD100_SATS = 100 / PRICE * 1e8
# Today's input size by the coin's own output type (NOT given in the protocol; assumption, see NOTES.md)
TODAY_VB = {'p2pk': 114.0, 'p2pkh': 148.0, 'p2sh': 91.0, 'p2wpkh': 68.0, 'p2wsh': 104.5,
            'p2tr': 57.5, 'p2a': 41.0, 'other': None}
if 'types' in RECON: TODAY_VB['p2a'] = 148.0; TODAY_VB['other'] = 148.0   # frozen: CURRENT_VB.get(type, OTHER_VB=148)


def load(path):
    rows = []
    with open(path) as f:
        for r in csv.DictReader(f):
            lo = float(r['band_lo_sats'])
            if lo == 0:
                k = -1; lo_e = hi_e = 0.0
            else:
                k = int(round(math.log10(lo) * 20)); lo_e = 10 ** (k / 20); hi_e = 10 ** ((k + 1) / 20)
                if 'edges' in RECON: lo_e = lo; hi_e = float(r['band_hi_sats'])
            rows.append((r.get('type') or r.get('shape'), k, lo_e, hi_e, int(r['n']), int(r['sats'])))
    return rows


def frac_below(rows, T):
    """coin fraction and value fraction of each row with value <= T (log-uniform within band)."""
    fc = np.zeros(len(rows)); fv = np.zeros(len(rows))
    for i, (_, k, lo, hi, n, s) in enumerate(rows):
        if k < 0:
            fc[i] = fv[i] = 1.0 if T >= 0 else 0.0; continue
        if T <= lo: continue
        if T >= hi: fc[i] = fv[i] = 1.0; continue
        fc[i] = (math.log(T) - math.log(lo)) / (math.log(hi) - math.log(lo))
        fv[i] = (T - lo) / (hi - lo)          # value share of a 1/v density
    return fc, fv


def shares(rows, T):
    n = np.array([r[4] for r in rows], float); s = np.array([r[5] for r in rows], float)
    fc, fv = frac_below(rows, T)
    return float((fc * n).sum() / n.sum()), float((fv * s).sum() / s.sum())


def stranding(rows):
    tab = {}
    for f in FEES:
        for sch, vb in SCHEMES.items():
            cost = vb * f
            d = shares(rows, cost); c = shares(rows, 10 * cost)
            tab[f'{sch}@{f}'] = {'cost_sats': cost, 'dust_coins': d[0], 'dust_supply': d[1],
                                 'costly_coins': c[0], 'costly_supply': c[1]}
        tr = tab[f'taproot@{f}']
        for sch in SCHEMES:
            e = tab[f'{sch}@{f}']
            for m in ('dust_coins', 'dust_supply', 'costly_coins', 'costly_supply'):
                e['new_' + m] = e[m] - tr[m]
    return tab


def today_dust(rows):
    out = {}
    n_tot = sum(r[4] for r in rows); s_tot = sum(r[5] for r in rows)
    for f in FEES:
        dn = ds = un = us = 0.0
        for r in rows:
            vb = TODAY_VB.get(r[0])
            if vb is None:
                un += r[4]; us += r[5]; continue
            fc, fv = frac_below([r], vb * f)
            dn += fc[0] * r[4]; ds += fv[0] * r[5]
        out[str(f)] = {'dust_coins': dn / n_tot, 'dust_supply': ds / s_tot,
                       'unsized_type_coins': un / n_tot, 'unsized_type_supply': us / s_tot}
    return out


def summary(rows):
    return {'coins': sum(r[4] for r in rows), 'sats': sum(r[5] for r in rows)}


def quantile_value(rows, q, vmax=None):
    """value at coin-quantile q (log-uniform within band), optionally among coins with value < vmax."""
    rr = sorted([r for r in rows if r[1] >= 0], key=lambda r: r[1])
    w = []
    for r in rr:
        if vmax is None or r[3] <= vmax: w.append((r[2], r[3], r[4]))
        elif r[2] < vmax:
            p = (math.log(vmax) - math.log(r[2])) / (math.log(r[3]) - math.log(r[2]))
            w.append((r[2], vmax, r[4] * p))
    tot = sum(x[2] for x in w); target = q * tot; acc = 0.0
    for lo, hi, n in w:
        if acc + n >= target:
            p = (target - acc) / n
            return math.exp(math.log(lo) + p * (math.log(hi) - math.log(lo))), tot
        acc += n


def payments(rows):
    simple = [r for r in rows if r[0] == 'simple' and not ('zero' in RECON and r[1] < 0)]
    med_u100, n_u100 = quantile_value(simple, 0.5, USD100_SATS)
    res = {'usd100_sats': USD100_SATS, 'median_simple_output_under_usd100_sats': med_u100,
           'simple_outputs_under_usd100': n_u100, 'by_scheme': {}}
    decs = sorted({r[1] // 20 for r in rows if r[1] >= 0})
    for sch, vb in SCHEMES.items():
        pvb = PAY_OVERHEAD + vb
        for f in FEES:
            fee = pvb * f
            c1, _ = shares(simple, 100 * fee)     # fee/value >= 1%  <=> value <= 100*fee
            bydec = {}
            for d in decs:
                lo, hi = 10.0 ** d, 10.0 ** (d + 1)
                sub = [r for r in rows if r[1] >= 0 and r[1] // 20 == d]
                ssub = [r for r in sub if r[0] == 'simple']
                e = {'fee_share_at_lo': fee / lo, 'fee_share_at_hi': fee / hi,
                     'n_all': sum(r[4] for r in sub), 'n_simple': sum(r[4] for r in ssub)}
                if ssub:
                    mv, _ = quantile_value(ssub, 0.5); e['median_fee_share_simple'] = fee / mv
                bydec[f'1e{d}-1e{d+1}'] = e
            res['by_scheme'][f'{sch}@{f}'] = {'payment_vB': pvb, 'fee_sats': fee,
                'share_simple_outputs_fee_ge_1pct': c1,
                'median_fee_share_simple_under_usd100': fee / med_u100, 'by_decade': bydec}
    return res


def main():
    A = load(os.path.join(ROOT, 'data/p159/A/utxo_hist.csv'))
    B = load(os.path.join(ROOT, 'data/p159/B/utxo_hist.csv'))
    P = load(os.path.join(ROOT, 'data/p159/pay/pay_hist.csv'))
    A_x = [r for r in A if r[1] >= 0 and r[2] >= 1000 - 1e-6]   # drop coins <= 1000 sats (bands below 1000; zero-value)
    A_x_alt = [r for r in A_x if r[1] != 60]                      # sensitivity: also drop the [1000,1122) band
    res = {'inputs': {'A': summary(A), 'B': summary(B), 'A_excl_le1000': summary(A_x),
                      'pay_outputs': summary(P), 'price_usd': PRICE},
           'schemes_vB': SCHEMES, 'fee_rates': FEES,
           'equiv_taproot_fee_rate': {s: {str(f): vb * f / SCHEMES['taproot'] for f in FEES} for s, vb in SCHEMES.items()},
           'stranding': {'A': stranding(A), 'A_excl_le1000': stranding(A_x),
                         'A_excl_le1000_and_band_1000_1122': stranding(A_x_alt), 'B': stranding(B)},
           'today_dust_own_type': {'A': today_dust(A), 'B': today_dust(B), 'today_vB_assumed': TODAY_VB},
           'payments': payments(P)}
    # A-B tolerance
    bad = []
    for key, a in res['stranding']['A'].items():
        b = res['stranding']['B'][key]
        for m, va in a.items():
            if m == 'cost_sats': continue
            vb_ = b[m]
            if not (abs(vb_ - va) <= 0.0005 or (va != 0 and abs(vb_ - va) / abs(va) <= 0.10)):
                bad.append([key, m, va, vb_])
    res['A_vs_B'] = {'cells_outside_tolerance': bad, 'n_outside': len(bad)}
    S = res['stranding']['A']; pay = res['payments']['by_scheme']
    e1 = S['shrincs_stateful@5']
    nc, ns = e1['new_dust_coins'], e1['new_dust_supply']
    lab = 'small effect' if (nc < 0.01 and ns < 0.01) else ('supply named' if ns >= 0.001 else 'count, not value')
    e2r = {str(f): S[f'mldsa44@{f}']['new_costly_coins'] / S[f'shrincs_stateful@{f}']['new_costly_coins']
           if S[f'shrincs_stateful@{f}']['new_costly_coins'] > 0 else None for f in FEES}
    e3 = {str(f): {'stateless_dust_coins': S[f'shrincs_stateless@{f}']['dust_coins'],
                   'falcon_dust_coins': S[f'falcon512@{f}']['dust_coins'],
                   'stateless_costly_coins': S[f'shrincs_stateless@{f}']['costly_coins'],
                   'falcon_costly_coins': S[f'falcon512@{f}']['costly_coins']} for f in FEES}
    m_ml = pay['mldsa44@5']['median_fee_share_simple_under_usd100']
    m_sh = pay['shrincs_stateful@5']['median_fee_share_simple_under_usd100']
    res['expectations'] = {
        'E1': {'new_dust_coins': nc, 'new_dust_supply': ns, 'headline': lab,
               'true': nc < 0.01 and ns < 0.01,
               'note': 'true = small-effect branch (both < 1%)'},
        'E2': {'ratio_by_fee': e2r, 'true': all(v is not None and v >= 5 for v in e2r.values())},
        'E3': {'by_fee': e3, 'true': all(v['stateless_dust_coins'] >= v['falcon_dust_coins'] for v in e3.values()),
               'true_costly_too': all(v['stateless_costly_coins'] >= v['falcon_costly_coins'] for v in e3.values())},
        'E4': {'mldsa_median_fee_share': m_ml, 'shrincs_stateful_median_fee_share': m_sh,
               'true': m_ml >= 0.01 and m_sh < 0.01}}
    with open(os.path.join(OUT, 'reimpl_results_' + ('_'.join(sorted(RECON)) or 'none') + '.json'), 'w') as f:
        json.dump(res, f, indent=1)
    print(json.dumps({'inputs': res['inputs'], 'expectations': res['expectations'],
                      'median_u100': res['payments']['median_simple_output_under_usd100_sats'],
                      'A_vs_B_n_outside': len(bad)}, indent=1))


if __name__ == '__main__':
    main()

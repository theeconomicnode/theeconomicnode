#!/usr/bin/env python3
"""
study159_amended.py: Amendment 1 to P159 (input-size framing); a copy of the frozen study159.py with ONLY the six post-quantum SCHEMES sizes changed. Original frozen analysis:
study159.py: frozen analysis for #159 "Who would post-quantum signatures price out?" (research note).
The Economic Node. Pure Python 3 standard library. Protocol: P159-pq-cost-map.md (frozen with this file).

Usage:
  python3 -I study159.py --utxo A/utxo_hist.csv --utxo2 B/utxo_hist.csv --pay pay_hist/pay_hist.csv --usd <BTC price at snapshot A> --out results159.json
Inputs come from utxo_hist.py (two dumptxoutset snapshots >= 1,000 blocks apart) and pay_hist.py (12 months before snapshot A).
"""
import argparse, csv, json, math

TAPROOT_VB = 57.5
# vB per single-key input, computed in the dossier (section 5.1): 41 non-witness bytes + witness at quarter weight
SCHEMES = {
    'taproot': 57.5,
    'shrincs_stateful_548B': 192.25,
    'shrincs_stateless_5777B': 1499.5,
    'falcon512': 435.0,
    'mldsa44': 977.25,
    'slhdsa128s': 2015.25,
    'slhdsa128f': 4323.25,
}
# today's spending cost by output type (stated assumptions; p2sh as nested single-key segwit, p2wsh as 2-of-3 multisig)
CURRENT_VB = {'p2tr': 57.5, 'p2wpkh': 68.0, 'p2sh': 91.0, 'p2wsh': 104.5, 'p2pk': 114.0, 'p2pkh': 148.0}
OTHER_VB = 148.0
FEES = (1, 5, 20, 100)
OUT_VB = 43.0          # a 32-byte witness-program output (P2TR-like, as BIP-360 P2MR)
OVERHEAD_VB = 10.5


def load(path, key):
    rows = []
    with open(path, newline='') as f:
        for r in csv.DictReader(f):
            rows.append((r[key], float(r['band_lo_sats']), float(r['band_hi_sats']), int(r['n']), int(r['sats'])))
    return rows


def frac_below(lo, hi, t):
    """share of a band [lo, hi) below threshold t, coins log-uniform within the band"""
    if hi <= 0: return 1.0 if t > 0 else 0.0      # zero-value row
    if t <= lo: return 0.0
    if t >= hi: return 1.0
    return (math.log(t) - math.log(lo)) / (math.log(hi) - math.log(lo))


def value_below(lo, hi, n, sats, t):
    f = frac_below(lo, hi, t)
    if f in (0.0, 1.0): return f * sats
    # log-uniform density: value share below t
    return sats * (t - lo) / (hi - lo) if hi > lo else 0.0


def stranding(rows, min_sats=0):
    rows = [r for r in rows if r[2] > min_sats or (r[2] == 0 and min_sats == 0)]
    N = sum(r[3] for r in rows); V = sum(r[4] for r in rows)
    out = {}
    for s, vb in SCHEMES.items():
        for fee in FEES:
            for label, mult in (('dust', 1), ('costly', 10)):
                t = vb * fee * mult; tb = TAPROOT_VB * fee * mult
                n = sum(r[3] * frac_below(r[1], r[2], t) for r in rows)
                v = sum(value_below(r[1], r[2], r[3], r[4], t) for r in rows)
                nb = sum(r[3] * frac_below(r[1], r[2], tb) for r in rows)
                vbv = sum(value_below(r[1], r[2], r[3], r[4], tb) for r in rows)
                out[f'{s}|{fee}|{label}'] = {'share_coins': n / N, 'share_supply': v / V,
                                            'newly_share_coins': (n - nb) / N, 'newly_share_supply': (v - vbv) / V,
                                            'equivalent_taproot_feerate': fee * vb / TAPROOT_VB}
    # today's baseline at each coin's own type
    base = {}
    for fee in FEES:
        n = sum(r[3] * frac_below(r[1], r[2], CURRENT_VB.get(r[0], OTHER_VB) * fee) for r in rows)
        v = sum(value_below(r[1], r[2], r[3], r[4], CURRENT_VB.get(r[0], OTHER_VB) * fee) for r in rows)
        base[str(fee)] = {'dust_share_coins': n / N, 'dust_share_supply': v / V}
    return {'coins': N, 'sats': V, 'table': out, 'today_by_type': base}


def payments(rows, usd):
    simple = [r for r in rows if r[0] == 'simple' and r[2] > 0]
    res = {}
    lim = 100 / usd * 1e8          # $100 in sats at snapshot price
    sub = [r for r in simple if r[1] < lim]
    # median value of simple outputs under $100 (log-uniform within bands)
    tot = sum(r[3] * frac_below(r[1], r[2], lim) for r in sub); half, acc, med = tot / 2, 0.0, None
    for r in sorted(sub, key=lambda x: x[1]):
        k = r[3] * frac_below(r[1], r[2], lim)
        if acc + k >= half:
            hi = min(r[2], lim); q = (half - acc) / k if k else 0
            med = math.exp(math.log(r[1]) + q * (math.log(hi) - math.log(r[1]))); break
        acc += k
    for s, vb in SCHEMES.items():
        tx_vb = OVERHEAD_VB + vb + 2 * OUT_VB
        for fee in FEES:
            fsats = tx_vb * fee
            bands = {}
            for k in range(3, 10):     # decades of payment size
                lo, hi = 10 ** k, 10 ** (k + 1)
                bands[f'1e{k}'] = fsats / math.sqrt(lo * hi)   # fee share at the band's geometric midpoint
            share_ge1 = sum(r[3] * frac_below(r[1], r[2], 100 * fsats) for r in simple) / sum(r[3] for r in simple)
            res[f'{s}|{fee}'] = {'fee_sats': fsats, 'fee_share_by_decade_midpoint': bands,
                                 'share_simple_outputs_paying_ge_1pct': share_ge1,
                                 'median_fee_share_under_100usd': (fsats / med) if med else None}
    return {'median_simple_output_under_100usd_sats': med, 'table': res}


def expectations(st, pay):
    t = st['table']; p = pay['table']
    e1_supply = t['shrincs_stateful_548B|5|dust']['newly_share_supply']; e1_coins = t['shrincs_stateful_548B|5|dust']['newly_share_coins']
    E1 = {'newly_dust_supply': e1_supply, 'newly_dust_coins': e1_coins,
          'headline': ('small effect' if e1_supply < 0.01 and e1_coins < 0.01 else ('supply effect named' if e1_supply >= 0.001 else 'count, not value'))}
    ratios = {f: (t[f'mldsa44|{f}|costly']['newly_share_coins'] / t[f'shrincs_stateful_548B|{f}|costly']['newly_share_coins']
                  if t[f'shrincs_stateful_548B|{f}|costly']['newly_share_coins'] > 0 else None) for f in FEES}
    E2 = {'mldsa_over_shrincs_newly_costly_coins': ratios, 'holds': all(r is not None and r >= 5 for r in ratios.values())}
    E3 = {'holds': all(t[f'shrincs_stateless_5777B|{f}|dust']['share_coins'] >= t[f'falcon512|{f}|dust']['share_coins'] for f in FEES)}
    m_ml = p['mldsa44|5']['median_fee_share_under_100usd']; m_sh = p['shrincs_stateful_548B|5']['median_fee_share_under_100usd']
    E4 = {'mldsa_median_share': m_ml, 'shrincs_median_share': m_sh,
          'holds': (m_ml is not None and m_sh is not None and m_ml >= 0.01 and m_sh < 0.01)}
    return {'E1': E1, 'E2': E2, 'E3': E3, 'E4': E4}


def confirm(a, b):
    """second snapshot: every headline within +-10% relative or +-0.05 percentage points"""
    bad = []
    for k, va in a['table'].items():
        vb_ = b['table'][k]
        for m in ('share_coins', 'share_supply', 'newly_share_coins', 'newly_share_supply'):
            x, y = va[m], vb_[m]
            if abs(x - y) > 0.0005 and abs(x - y) > 0.10 * max(abs(x), 1e-12):
                bad.append([k, m, x, y])
    return {'n_cells_outside_tolerance': len(bad), 'examples': bad[:20], 'snapshot_sensitive': bool(bad)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--utxo', required=True); ap.add_argument('--utxo2', required=True)
    ap.add_argument('--pay', required=True); ap.add_argument('--usd', type=float, required=True)
    ap.add_argument('--out', required=True)
    o = ap.parse_args()
    ua, ub, pr = load(o.utxo, 'type'), load(o.utxo2, 'type'), load(o.pay, 'shape')
    A, B = stranding(ua), stranding(ub)
    P = payments(pr, o.usd)
    res = {'snapshot_A': A, 'snapshot_A_excl_le_1000_sats': stranding(ua, 1000), 'snapshot_B': B,
           'payments': P, 'expectations': expectations(A, P), 'confirmation': confirm(A, B),
           'schemes_vb': SCHEMES, 'fee_rates': FEES, 'usd_price': o.usd}
    json.dump(res, open(o.out, 'w'), indent=1)
    print('written', o.out, json.dumps(res['expectations']))


if __name__ == '__main__':
    main()

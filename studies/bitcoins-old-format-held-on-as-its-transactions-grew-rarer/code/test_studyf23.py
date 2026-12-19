#!/usr/bin/env python3
"""Tests for studyf23.py and scan_f23.py on synthetic data (no chain data). Usage: python3 -I test_studyf23.py"""
import collections, datetime as dt, gzip, json, os, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import studyf23 as A, scan_f23 as S

def synth(step, late_scale, seed=1):
    rng = np.random.default_rng(seed); W = collections.Counter(); D = {}; C = collections.Counter()
    for k, (a, b) in A.WIN.items():
        for w in A.weeks(a, b):
            n = 10000 if k != 'W-C' else int(10000 * late_scale)
            base = {'W-A': 0.999, 'W-B': 0.96, 'W-C': 0.93}[k]
            if k == 'W-B' and A.monday(w) >= A.monday(A.H2_EVENT): base -= step
            leg = rng.binomial(n, base); W[f'{w}|r_legacy'] = int(leg); W[f'{w}|r_wpkh'] = int(n - leg)
            W[f'{w}|r10_legacy'] = int(leg); W[f'{w}|r10_wpkh'] = int(n - leg); W[f'{w}|leg2'] = 3 * n; W[f'{w}|legacy_any'] = 5 * n; W[f'{w}|seg2'] = 4 * n
            day = A.monday(w).isoformat(); D[day] = [3 * n, 3 * n * 5000, 3 * n * 2000.0, 3 * n * 300]
            y = str(A.monday(w).isocalendar()[0])
            for g in ('leg', 'seg'):
                C[f'{y}|{g}|val|{int(rng.integers(100, 160))}'] += n; C[f'{y}|{g}|nin|1'] += n; C[f'{y}|{g}|age|60'] += n
                C[f'{y}|{g}|fee|20'] += n; C[f'{y}|{g}|round|1'] += n // 3; C[f'{y}|{g}|round|0'] += n - n // 3
    S_ = {'2019-05|leg': {f'{i:012x}': 5 for i in range(30)}}
    return {'W': dict(W), 'D': D, 'C': dict(C), 'S': S_, 'seen': {'tx': 1, 'sample_tx': 0}}

def run(part):
    T = tempfile.mkdtemp(); os.makedirs(T + '/parts')
    json.dump(part, gzip.open(T + '/parts/part_0000000.json.gz', 'wt'))
    with open(T + '/k.csv', 'w') as f:
        f.write('date,high,low\n'); d = dt.date(2015, 1, 1)
        while d < dt.date(2027, 1, 1): f.write(f'{d},100,100\n'); d += dt.timedelta(days=1)
    subprocess.run([sys.executable, '-I', os.path.join(HERE, 'studyf23.py'), '--parts', T + '/parts', '--kraken', T + '/k.csv', '--out', T + '/r.json'], check=True, capture_output=True)
    return json.load(open(T + '/r.json'))

# 1. planted +5 pt step at 0.20.0, W-C at 20% of W-B: H1 supported, H2 supported, H3 supported
r = run(synth(0.05, 0.2))
assert r['H1']['outcome'] == 'SUPPORTED', r['H1']
assert r['H2']['outcome'] == 'SUPPORTED', r['H2']
assert r['H3']['outcome'] == 'SUPPORTED' and abs(r['H3']['ratio_R_identified'] - 0.2) < 0.01
assert r['H2']['placebos_W-B_weekly']['n'] >= 40 and r['H2']['reported_W-B_nonoverlapping']['n'] >= 3
assert r['H4']['W-B']['largest_rise_contribution'] is not None
assert abs(r['fees']['2019']['difference_share_of_fees'] - 0.4) < 1e-9
assert r['composition']['2019']['band_max_abs_diff_points']['nin'] == 0
assert r['concentration']['leg']['median_top10_share'] == 10 / 30
# 2. no step, W-C at 60%: H2 not supported, H3 not supported
r = run(synth(0.0, 0.6, seed=2))
assert r['H2']['outcome'] in ('CONTRADICTED', 'MIXED'), r['H2']
assert r['H3']['outcome'] == 'NOT SUPPORTED'
# 3. legacy share ~0.65 everywhere after support: H1 contradicted
p = synth(0.0, 0.5, seed=3)
for k in list(p['W']):
    w, m = k.split('|')
    if m == 'r_legacy' and A.monday(w) >= A.monday('2019-W02'):
        n = p['W'][k] + p['W'][f'{w}|r_wpkh']; p['W'][k] = int(0.65 * n); p['W'][f'{w}|r_wpkh'] = n - int(0.65 * n)
assert run(p)['H1']['outcome'] == 'CONTRADICTED'
# 4. placebo tiling: non-overlapping, none overlapping the excluded spans
pw = A.placebo_weeks('W-B'); ex = set().union(*[set(A.weeks(a, b)) for a, b in A.EXCLUDED])
assert all(not (set(A.shift(t, k) for k in range(-8, 4)) & ex) for t in pw) and A.H2_EVENT not in pw
spans = [set(A.shift(t, k) for k in range(-8, 4)) for t in A.nonoverlapping(pw)]
assert all(not (a & b) for i, a in enumerate(spans) for b in spans[i + 1:])
# 5. scan: one legacy 2-output tx with a round payment and native-SegWit change; one sample tx skipped
def tx(txid, itypes, outs, fee=0.0001, vsize=226):
    return {'txid': txid, 'vin': [{'txid': 'a' * 64, 'vout': 0, 'prevout': {'height': 99, 'value': 1.0, 'scriptPubKey': {'type': t, 'hex': '76a9'}}} for t in itypes],
            'vout': [{'value': v, 'scriptPubKey': {'type': t}} for v, t in outs], 'fee': fee, 'vsize': vsize}
blk = {'height': 100, 'time': 1590969600, 'tx': [{'txid': 'c' * 64, 'vin': [{'coinbase': '00'}], 'vout': []},
       tx('0' * 56 + '00000001', ['pubkeyhash'], [(0.01, 'pubkeyhash'), (0.01234567, 'witness_v0_keyhash')]),
       tx('0' * 56 + '00000064', ['pubkeyhash'], [(0.01, 'pubkeyhash'), (0.02, 'pubkeyhash')])]}
Ag = S.new_agg(); S.add_block(blk, Ag); d = S.dump(Ag)
assert d['seen'] == {'blocks': 1, 'block_tx': 3, 'tx': 1, 'sample_tx': 1}, d['seen']
assert d['W']['2020-W23|r_wpkh'] == 1 and d['W']['2020-W23|leg2'] == 1 and '2020-W23|r_legacy' not in d['W']
assert abs(d['D']['2020-06-01'][2] - 10000 * 79 / 226) < 1e-6
print('studyf23 synthetic tests: OK')

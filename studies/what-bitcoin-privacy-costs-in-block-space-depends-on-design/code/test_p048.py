#!/usr/bin/env python3
"""Synthetic tests for the #48 frozen classification, scan aggregation, analysis and validator (protocol P048-protocol.md,
section 6). No chain data. Must pass before the scan is installed. Usage: python3 -I test_p048.py"""
import datetime as dt, gzip, json, os, subprocess, sys, tempfile, warnings
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scan_p048 as S, studyp048 as A

FAILS = []
def check(name, got, want):
    if got != want: FAILS.append(f'{name}: got {got!r}, want {want!r}')

def rec(ins, outs, t=None, vs=200, fee=1000):
    """ins: list of (sats, age, type[, spend_kind]); outs: list of (sats, type)."""
    return {'t': t or int(dt.datetime(2024, 6, 15, tzinfo=dt.timezone.utc).timestamp()), 'vs': vs, 'fee': fee,
            'in': [[i[0], i[1], i[2], 0xffffffff, 1, i[3] if len(i) > 3 else None, False] for i in ins], 'out': [list(o) for o in outs]}

def ins_n(n, distinct=True, typ='witness_v0_keyhash'):
    return [(100_000, (j + 1) if distinct else 7, typ) for j in range(n)]
def eq(val, k, typ='witness_v0_keyhash'): return [(val, typ)] * k
def distinct_outs(n, start=7777): return [(start + 13 * j, 'witness_v0_keyhash') for j in range(n)]
DENV = sorted(v for v in S.DEN if v < 10 ** 9)

def tier_cases():
    T = S.tier
    for p in sorted(S.POOLS):
        check(f'T1w 5x5 at {p}', T(rec(ins_n(5), eq(p, 5))), 'T1w')
        check(f'5x5 at {p}+1 (not a pool)', T(rec(ins_n(5), eq(p + 1, 5))), 'T1j')
        check(f'5x5 at {p}-1 (not a pool)', T(rec(ins_n(5), eq(p - 1, 5))), 'T1j')
    check('4 inputs x 5 at 100k', T(rec(ins_n(4), eq(100_000, 5))), None)
    check('5 inputs x 6 outputs (5 at 100k + change)', T(rec(ins_n(5), eq(100_000, 5) + [(123_456, 'witness_v0_keyhash')])), 'T2')
    # T1a
    check('T1a k=10 at 8,000,000', T(rec(ins_n(10), eq(8_000_000, 10))), 'T1a')
    check('k=9 at 8,000,000', T(rec(ins_n(9), eq(8_000_000, 9))), 'T2')
    check('k=10 at 7,999,999', T(rec(ins_n(10), eq(7_999_999, 10))), 'T1j')
    check('T1a k=10 at 12,000,000', T(rec(ins_n(10), eq(12_000_000, 10))), 'T1a')
    check('k=10 at 12,000,001', T(rec(ins_n(10), eq(12_000_001, 10))), 'T1j')
    check('T1a with inputs < k', T(rec(ins_n(9), eq(8_000_000, 10))), None)
    # T1b
    def t1b(ni, no, nden):
        outs = [(DENV[j % len(DENV)], 'witness_v0_keyhash') for j in range(nden)] + distinct_outs(no - nden)
        return T(rec(ins_n(ni), outs))
    check('T1b 50x50, 25 denominated', t1b(50, 50, 25), 'T1b')
    check('50x50, 24 denominated', t1b(50, 50, 24), None)
    check('49 inputs x 50, 25 denominated', t1b(49, 50, 25), None)
    check('50 inputs x 49, 25 denominated (outputs < 50)', t1b(50, 49, 25), None)
        # T1j
    check('T1j k=3 at 50,123', T(rec(ins_n(3), eq(50_123, 3))), 'T1j')
    check('k=2 at 50,123', T(rec(ins_n(3), eq(50_123, 2) + distinct_outs(1))), None)
    check('T1j k=20', T(rec(ins_n(20), eq(50_123, 20))), 'T1j')
    check('k=21 (not T1j, T2)', T(rec(ins_n(21), eq(50_123, 21))), 'T2')
    check('value 10,000 (a multiple of 10,000)', T(rec(ins_n(3), eq(10_000, 3))), None)
    check('value 10,001', T(rec(ins_n(3), eq(10_001, 3))), 'T1j')
    check('value 250,000 (multiple of 10,000)', T(rec(ins_n(3), eq(250_000, 3))), None)
    check('outputs k (no change)', T(rec(ins_n(3), eq(50_123, 3))), 'T1j')
    check('outputs 2k+1', T(rec(ins_n(3), eq(50_123, 3) + distinct_outs(4))), 'T1j')
    check('outputs 2k+2', T(rec(ins_n(3), eq(50_123, 3) + distinct_outs(5))), None)
    check('inputs < k', T(rec(ins_n(2), eq(50_123, 3))), None)
    check('one input age only', T(rec(ins_n(3, distinct=False), eq(50_123, 3))), None)
    check('OP_RETURN ignored in output count', T(rec(ins_n(3), eq(50_123, 3) + [(0, 'nulldata')])), 'T1j')
    # T1j value classes and the 10k floor
    check('class 10,001 -> floor series', S.t1j_cls(10_001), 'T1j_10')
    check('class 10,000 -> below floor', S.t1j_cls(10_000), 'T1j_5')
    check('class 5,001', S.t1j_cls(5_001), 'T1j_5'); check('class 5,000', S.t1j_cls(5_000), 'T1j_1')
    check('class 1,001', S.t1j_cls(1_001), 'T1j_1'); check('class 1,000', S.t1j_cls(1_000), 'T1j_0')
    # T2 boundary and exclusions
    check('round 50,000 k=4', T(rec(ins_n(4), eq(50_000, 4))), None)
    check('round 50,000 k=5', T(rec(ins_n(5), eq(50_000, 5))), 'T2')
    check('x_postage at 1,000 (one input age)', T(rec(ins_n(5, False), eq(1_000, 5))), 'x_postage')
    check('1,001 (one input age) -> T2', T(rec(ins_n(5, False), eq(1_001, 5))), 'T2')
    check('x_postage 330-sat Taproot', T(rec(ins_n(5, False), eq(330, 5, 'witness_v1_taproot'))), 'x_postage')
    check('x_postage 546-sat Taproot', T(rec(ins_n(5, False), eq(546, 5, 'witness_v1_taproot'))), 'x_postage')
    check('x_onecoin round value, one input age and type', T(rec(ins_n(10, False), eq(50_000, 10))), 'x_onecoin')
    # ordinary look-alikes (section 6)
    check('look-alike: batch of 10 equal round amounts from one input', T(rec(ins_n(1), eq(50_000, 10) + distinct_outs(1))), None)
    check('look-alike: same batch from two inputs of two types', T(rec([(10**6, 3, 'pubkeyhash'), (10**6, 9, 'witness_v0_keyhash')], eq(50_000, 10))), None)
    check('look-alike: 3 equal non-round amounts from 3 inputs of 2 types (what T1j catches)',
          T(rec([(10**6, 3, 'pubkeyhash'), (10**6, 9, 'witness_v0_keyhash'), (10**6, 4, 'witness_v0_keyhash')], eq(25_123, 3))), 'T1j')
    check('look-alike: consolidation 30 inputs, 1 output', T(rec(ins_n(30), distinct_outs(1))), None)
    check('look-alike: consolidation 30 inputs, 2 outputs', T(rec(ins_n(30), distinct_outs(2))), None)
    check('look-alike: inscription mint 5 x 330 Taproot, one input age', T(rec(ins_n(5, False), eq(330, 5, 'witness_v1_taproot'))), 'x_postage')
    r = rec(ins_n(5), eq(330, 5, 'witness_v1_taproot'))
    check('look-alike: token mint 5 x 330 Taproot, distinct ages -> T1j (original series only)', (S.tier(r), S.t1j_cls(330)), ('T1j', 'T1j_0'))
    check('look-alike: airdrop 20 x 600 sats from 20 inputs of distinct age', (T(rec(ins_n(20), eq(600, 20))), S.t1j_cls(600)), ('T1j', 'T1j_0'))
    check('look-alike: airdrop 20 x 600 sats from 1 input', T(rec(ins_n(1), eq(600, 20))), None)
    check('look-alike: batch with all-distinct amounts', T(rec(ins_n(5), distinct_outs(12))), None)
    # Taproot-dominance flags: plurality (ties -> first input's type), strict count majority, value majority
    tr, wp = 'witness_v1_taproot', 'witness_v0_keyhash'
    check('tap tie, Taproot first', S.tap_flags(rec([(1, 1, tr), (5, 2, wp)], [])['in']), '100')
    check('tap tie, Taproot second', S.tap_flags(rec([(5, 1, wp), (1, 2, tr)], [])['in']), '000')
    check('tap tie, Taproot first, more value', S.tap_flags(rec([(9, 1, tr), (5, 2, wp)], [])['in']), '101')
    check('tap 2 of 3', S.tap_flags(rec([(1, 1, tr), (1, 2, tr), (9, 3, wp)], [])['in']), '110')
    check('tap plurality without majority', S.tap_flags(rec([(1, 1, tr), (1, 2, tr), (1, 3, wp), (1, 4, 'pubkeyhash')], [])['in']), '100')
    # non-inscription rule
    check('script-path input is inscription-like', S.inscish(rec([(1, 1, tr, 'tr_script:other')], [])['in'], []), True)
    check('key-path input is not', S.inscish(rec([(1, 1, tr, 'tr_key')], [])['in'], []), False)
    check('546-sat Taproot output is inscription-like', S.inscish([], [(546, tr)]), True)
    check('546-sat key-hash output is not', S.inscish([], [(546, wp)]), False)

def aggregation_cases():
    Ag = S.new_agg()
    S.add_record(rec(ins_n(3), eq(50_123, 3), vs=900), Ag)                                   # T1j floor, D, D33
    S.add_record(rec(ins_n(1), distinct_outs(2), vs=200), Ag)                                 # base_simple, D
    S.add_record(rec([(1, 1, 'witness_v1_taproot', 'tr_script:other')], distinct_outs(1)), Ag)  # inscription-like: n_all only
    r = rec([(1, 1, 'witness_v1_taproot', 'tr_script:other'), (1, 2, 'witness_v1_taproot'), (1, 3, 'witness_v1_taproot')], eq(50_123, 3, 'witness_v1_taproot'))
    S.add_record(r, Ag)                                                                       # T1j floor that fails the rule: kept in D
    S.add_record(rec(ins_n(3), eq(700, 3)), Ag)                                               # T1j below 1,000 that passes the rule: D
    check('H3 denominators [all, D, D33, N, N33]', Ag['H']['2024-06'], [5, 4, 3, 3, 2])
    M = dict(Ag['M'])
    check('T1j floor rows', sorted(k for k in M if 'T1j_10' in k), ['2024-06|T1j_10|0|0|000|0', '2024-06|T1j_10|0|0|111|1'])
    check('base_simple row', M['2024-06|base_simple|0|0|-|0'][:5], [1, 0, 1, 2, 200])
    check('T1j row values', M['2024-06|T1j_10|0|0|000|0'], [1, 3, 3, 3, 900, 1000, 3 * 50_123])
    check('ordinary cell', Ag['K']['2024|ordinary|1|2|witness_v0_keyhash'], [1, 1, 2, 0, 200])

def synth_parts(d):
    """one part with monthly synthetic records 2019-2026: A(T1w) = 0.5, A(T1j floor) = 1.5, A(T1b) = 7.0; T1j floor
    count 2 a month in 2022 and 8 a month in 2024 against equal denominators (H3 = 4); 2024 T1j all Taproot (H4 = 1)."""
    Ag = S.new_agg()
    for y in range(2019, 2027):
        for m in range(1, 13):
            t = int(dt.datetime(y, m, 10, tzinfo=dt.timezone.utc).timestamp())
            for _ in range(10): S.add_record(rec(ins_n(1), distinct_outs(2), t=t, vs=200), Ag)
            if y <= 2024:
                for _ in range(2): S.add_record(rec(ins_n(5), eq(1_000_000, 5), t=t, vs=500), Ag)
            nj = 8 if y == 2024 else 2
            typ = 'witness_v1_taproot' if y == 2024 else 'witness_v0_keyhash'
            for _ in range(nj): S.add_record(rec(ins_n(3, typ=typ), eq(50_123, 3), t=t, vs=900), Ag)
            for _ in range(10 - nj): S.add_record(rec(ins_n(3), distinct_outs(3), t=t, vs=600), Ag)   # ordinary 3x3: keeps N equal across years
            if y == 2024:   # 4 inscription-like T1j a month: outside the primary H3/H4 population, inside B and C
                for _ in range(4):
                    S.add_record(rec([(10**6, 1, 'witness_v1_taproot', 'tr_script:other'), (10**6, 2, 'witness_v0_keyhash'), (10**6, 3, 'witness_v0_keyhash')],
                                     eq(60_123, 3), t=t, vs=900), Ag)
            if y >= 2022: S.add_record(rec(ins_n(50), eq(8192, 50), t=t, vs=70_000), Ag)
    out = S.dump(Ag); out['seen'] = {'tx': 9900, 'sample_tx': 100, 'blocks': 2, 'block_tx': 10002}; out['b0'] = 0; out['h1'] = 1
    os.makedirs(os.path.join(d, 'parts'), exist_ok=True)
    with gzip.open(os.path.join(d, 'parts', 'part_0000000.json.gz'), 'wt') as f: json.dump(out, f)

def analysis_cases():
    d = tempfile.mkdtemp(); synth_parts(d)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        subprocess.run([sys.executable, '-I', os.path.join(HERE, 'studyp048.py'), '--parts', d + '/parts', '--out', d + '/r.json'], check=True, capture_output=True)
    R = json.load(open(d + '/r.json'))
    check('H1 point T1w', round(R['H1']['point']['A_T1w'], 6), 0.5)
    check('H1 point T1j', round(R['H1']['point']['A_T1j'], 6), 1.5)
    check('H1 point T1b', round(R['H1']['point']['A_T1b'], 6), 7.0)
    check('H1 outcome', R['H1']['outcome'], 'supported')
    check('H3 point', round(R['H3']['point'], 6), 4.0)
    check('H3 outcome', R['H3']['outcome'], 'supported')
    check('H4 point', round(R['H4']['point'], 6), 1.0)
    check('H4 outcome', R['H4']['outcome'], 'supported')
    sv = R['H3']['sensitivities_no_decision']
    # 2024 month: N = 10 + 2 + 8 + 2 + 1 = 23 (inscription-like excluded); D = N + 4 = 27; all = 27. 2022: 23 everywhere.
    check('H3 B (all T1j / D) = 12/27 over 2/23', round(sv['H3_B_D']['point'], 6), round((12 / 27) / (2 / 23), 6))
    check('H3 C (all T1j / all) = 12/27 over 2/23', round(sv['H3_C_all']['point'], 6), round((12 / 27) / (2 / 23), 6))
    check('H4 inclusive population = 8/12', round(R['H4']['sensitivity_inclusive_population']['point'], 6), round(8 / 12, 6))
    check('sensitivity (a) drops round T1w -> H1 not supported', R['classification_sensitivity']['a_drop_100k_round']['H1'] != 'supported', True)
    check('sensitivity (c) original series same classes', R['classification_sensitivity']['c_original_T1j']['class_changes'], {'H1': False, 'H3': False, 'H4': False})
    check('descriptive C present', any(r['C'] is not None for r in R['descriptive']['by_tier_year']), True)
    # decision rules at their edges
    iv = lambda w, j, b: {'A_T1w': w, 'A_T1j': j, 'A_T1b': b}
    check('H1 overlap T1w/T1j -> inconclusive', A.decide_h1(iv([0.5, 0.9], [0.8, 1.6], [6, 8])), 'inconclusive')
    check('H1 Uw = 1.0 -> inconclusive', A.decide_h1(iv([0.5, 1.0], [1.2, 1.6], [6, 8])), 'inconclusive')
    check('H1 Lb = 3.0 -> inconclusive', A.decide_h1(iv([0.5, 0.9], [1.2, 1.6], [3.0, 8])), 'inconclusive')
    check('H1 reversed separated -> contradicted', A.decide_h1(iv([2.0, 2.5], [1.2, 1.6], [6, 8])), 'contradicted')
    check('H3 lower 2.0 -> supported', A.decide_h3({'H3_N': [2.0, 5]}), 'supported')
    check('H3 upper 1.5 -> inconclusive', A.decide_h3({'H3_N': [1.0, 1.5]}), 'inconclusive')
    check('H3 upper 1.49 -> contradicted', A.decide_h3({'H3_N': [1.0, 1.49]}), 'contradicted')
    check('H4 lower 0.5 -> supported', A.decide_h4({'H4_plur': [0.5, 0.8]}), 'supported')
    check('H4 upper 0.29 -> contradicted', A.decide_h4({'H4_plur': [0.1, 0.29]}), 'contradicted')
    # validator on the same part (no node): identities pass, yearly-count check fails on synthetic counts
    p = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'validate_p048.py'), '--parts', d + '/parts', '--ranges', '0-1',
                        '--cookie', '/dev/null', '--no-node', '--out', d + '/v.json'], capture_output=True, text=True)
    V = {c['check']: c['pass'] for c in json.load(open(d + '/v.json'))['checks']}
    check('validator identities', [V['all parts present'], V['blocks per part = heights'], V['tx + sample + coinbase = block transactions'],
                                   V['excluded discovery-sample share 0.9-1.1%']], [True, True, True, True])
    check('validator yearly-count check fails on synthetic counts', V['held-out yearly counts within 0.5x-2x of 99 x sample counts'], False)

if __name__ == '__main__':
    tier_cases(); aggregation_cases(); analysis_cases()
    if FAILS: print('FAIL\n' + '\n'.join(FAILS)); sys.exit(1)
    print('all tests pass')

#!/usr/bin/env python3
"""Synthetic checks of scan_dec14.py on hand-made blocks (no node needed): sample exclusion, merge classes, break-even
bands, payment-shape flags, spend-age histogram. Run: python3 -I test_scan_dec14.py"""
import importlib.util, os
spec = importlib.util.spec_from_file_location('s', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scan_dec14.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

def vin(sats, h, typ='witness_v0_keyhash', wit=None):
    return {'prevout': {'value': sats / 1e8, 'height': h, 'scriptPubKey': {'type': typ}}, 'txinwitness': wit or ['30', '02'], 'sequence': 0}
def vout(sats, typ='witness_v0_keyhash'): return {'value': sats / 1e8, 'scriptPubKey': {'type': typ}}
def tx(txid, ins, outs, fee, vs): return {'txid': txid, 'vin': ins, 'vout': outs, 'fee': fee / 1e8, 'vsize': vs}

T0 = 1704067200  # 2024-01-01 00:00 UTC
cb = {'txid': '0' * 63 + '1', 'vin': [{}], 'vout': []}
blk = {'height': 900_000, 'time': T0, 'weight': 3_990_000, 'tx': [
    cb,
    tx('a' * 56 + '00000064', [vin(5000, 899_994)], [vout(1000)], 100, 110),                       # in sample (0x64 = 100)
    tx('a' * 56 + '00000001', [vin(5000, 899_994), vin(8000, 899_990), vin(200_000, 899_000)], [vout(210_000)], 2_000, 200),  # strict
    tx('a' * 56 + '00000002', [vin(50_000, 899_999), vin(60_000, 899_999), vin(70_000, 899_999)], [vout(100_000), vout(77_000)], 500, 250),  # ambiguous (one round)
    tx('a' * 56 + '00000003', [vin(50_000, 899_999)], [vout(20_000), vout(29_000), {'value': 0, 'scriptPubKey': {'type': 'nulldata'}}], 1000, 150),  # payment, op
    tx('a' * 56 + '00000004', [vin(9_000, 899_980, 'witness_v1_taproot', ['aa' * 32])], [vout(800, 'witness_v1_taproot')], 200, 111),  # payment dust+tapkey
    tx('a' * 56 + '00000005', [vin(9_000, 899_980, 'witness_v1_taproot', ['aa', '20ab', 'c0' + 'bb' * 32])], [vout(330, 'witness_v1_taproot')], 200, 111),  # inscription
]}
A = S.new_agg(); S.add_block(blk, A); D = S.dump(A)
day = '2024-01-01'
assert D['seen'] == {'sample_tx': 1, 'tx': 5}, D['seen']
assert D['p154']['tot'][day] == {'n_blk': 1, 'blk_w': 3_990_000, 'n_tx': 5, 'vb': 822, 'sat': 3900, 'n_insc': 1}, D['p154']['tot'][day]
assert D['p154']['cls'][f'{day}|strict']['inputs'] == 3 and D['p154']['cls'][f'{day}|ambiguous']['n'] == 1
assert D['p154']['sval'][f'{day}|3_9|wpkh'] == {'1k_10k': 2, '100k_1m': 1}
# strict merge fee rate 10 sat/vB, wpkh 68 vB: R = 680/5000 = 13.6% -> 5_20; 680/8000 = 8.5% -> 5_20; 680/200000 -> lt0.5
assert D['p154']['srb'][f'{day}|wpkh'] == {'5_20': 2, 'lt0.5': 1}, D['p154']['srb']
assert D['p022'][f'{day}|1x2|100'] == {'430': 1}, D['p022']        # min output 20,000 -> floor(430.1)
assert D['p022'][f'{day}|1x1|011'] == {'290': 1}                    # 800 sats -> floor(290.3)
assert D['p022t'] == {f'{day}|taproot': {'290': 1}}, D['p022t']   # only the OP_RETURN-free shape enters the type table
assert sum(D['pf17'].values()) == 8 and D['pf17']['2024-01|lt100k|6'] == 1 and D['pf17']['2024-01|lt100k|1'] == 4 and D['pf17']['2024-01|lt100k|20'] == 2
print('scan_dec14 synthetic checks: OK')

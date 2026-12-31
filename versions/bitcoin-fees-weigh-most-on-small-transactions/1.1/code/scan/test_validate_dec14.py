#!/usr/bin/env python3
"""Synthetic check of validate_dec14.py: ten days of hand-made blocks through scan_dec14.add_block, one part; the
validator must PASS all three studies, then FAIL p022 when a Kraken day is missing and FAIL all when the block range needs a second part.
Run: python3 -I test_validate_dec14.py"""
import datetime as dt, gzip, importlib.util, json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('s', os.path.join(HERE, 'scan_dec14.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

def vin(sats, h): return {'prevout': {'value': sats / 1e8, 'height': h, 'scriptPubKey': {'type': 'witness_v0_keyhash'}}, 'txinwitness': ['30', '02'], 'sequence': 0}
def vout(sats): return {'value': sats / 1e8, 'scriptPubKey': {'type': 'witness_v0_keyhash'}}
T = tempfile.mkdtemp(); os.makedirs(f'{T}/parts')
A = S.new_agg(); T0 = 1420070400   # 2015-01-01
for d in range(10):
    txs = [{'txid': '0' * 64, 'vin': [{}], 'vout': []}]
    for i in range(100):
        tail = '00000064' if i == 0 else f'{i:08x}'
        ins = [vin(50_000 + i, 1000 * d + 994)] if i % 3 else [vin(5_000, 1000 * d + 990), vin(6_000, 1000 * d + 990), vin(300_000, 1000 * d)]
        txs.append({'txid': 'b' * 56 + tail, 'vin': ins, 'vout': [vout(20_000), vout(25_000)], 'fee': 1e-5, 'vsize': 200})
    S.add_block({'height': 1000 * d + 1000, 'time': T0 + 86400 * d, 'weight': 3_000_000, 'tx': txs}, A)
out = S.dump(A); out['b0'] = 0; out['h1'] = 1999
with gzip.open(f'{T}/parts/part_0000000.json.gz', 'wt') as f: json.dump(out, f)
with open(f'{T}/k.csv', 'w') as f: f.write('date,high,low\n' + ''.join(f'2015-01-{d:02d},300,290\n' for d in range(1, 11)))
with open(f'{T}/c.csv', 'w') as f: f.write('month,value\n2014-12,234.8\n2015-01,233.7\n')
END = '1999'
def run(kr):
    subprocess.run([sys.executable, '-I', os.path.join(HERE, 'validate_dec14.py'), '--parts', f'{T}/parts', '--start', '0', '--end', END,
                    '--end-day', '2015-01-10', '--end-month', '2015-01', '--kraken', kr, '--cpi', f'{T}/c.csv', '--out', f'{T}/v.json', '--no-rpc'], check=True, capture_output=True)
    return json.load(open(f'{T}/v.json'))
v = run(f'{T}/k.csv')
fails = {s: [c for c in v[s]['checks'] if not c['pass']] for s in ('common', 'p154', 'p022', 'pf17')}
assert all(v[s]['pass'] for s in ('p154', 'p022', 'pf17')), fails
with open(f'{T}/k2.csv', 'w') as f: f.write('date,high,low\n' + ''.join(f'2015-01-{d:02d},300,290\n' for d in range(1, 10)))
v = run(f'{T}/k2.csv'); assert v['p154']['pass'] and not v['p022']['pass'] and v['pf17']['pass']
END = '3999'   # two parts expected, one present
v = run(f'{T}/k.csv'); assert not any(v[s]['pass'] for s in ('p154', 'p022', 'pf17'))
print('validate_dec14 synthetic checks: OK')

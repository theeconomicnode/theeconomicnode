#!/usr/bin/env python3
"""Replay the frozen F17 analysis (code/studyf17.py, unchanged) on the published input table and compare with the
published run output. It replaces only the frozen load(), which reads the scan output, with a reader of
data/postrun/monthly_age_band.csv; every measure, interval (same seed, same order) and outcome is then computed by the
frozen main() itself.
    python3 -I code/postrun/replayf17.py [--out replayf17.json]
Exit status 0 when every compared field matches resultsf17.json (up to floating-point rounding). Cells holding counts of
1 to 9 are blank in the published table (publication rule); the replay lists how many it met, and any field they change."""
import argparse, collections, csv, importlib.util, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.join(HERE, '..', '..')
ap = argparse.ArgumentParser(); ap.add_argument('--out', default=os.path.join(PKG, 'replayf17.json'))
ap.add_argument('--frozen', default=os.path.join(PKG, 'code', 'studyf17.py')); ap.add_argument('--data', default=os.path.join(PKG, 'data'))
a = ap.parse_args()
spec = importlib.util.spec_from_file_location('studyf17', a.frozen); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
RUN = json.load(open(os.path.join(a.data, 'resultsf17.json')))
blank = []

def load(parts, end_month):
    H = collections.defaultdict(lambda: np.zeros(25))
    for r in csv.DictReader(l for l in open(os.path.join(a.data, 'postrun', 'monthly_age_band.csv')) if not l.startswith('#')):
        m, b = r['month'], r['band']
        if not ('2015-01' <= m <= end_month): continue
        for i in range(25):
            v = r[f'a{i}']
            if v == '': blank.append((m, b, i)); continue
            H[(m, b)][i] += int(v)
    return H, collections.Counter(RUN['seen']), RUN['parts']

S.load = load
sys.argv = ['studyf17.py', '--parts', '-', '--end-month', RUN.get('end_month', '2026-11'), '--out', a.out]
S.main()
NEW = json.load(open(a.out))
TOL = 1e-9
def diff(x, y, p=''):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)): yield from diff(x.get(k), y.get(k), f'{p}/{k}')
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for i, (u, v) in enumerate(zip(x, y)): yield from diff(u, v, f'{p}[{i}]')
    elif x != y: yield p, x, y
rounding, bad = 0, []
for p, x, y in diff(RUN, NEW):
    if isinstance(x, float) and isinstance(y, float) and abs(x - y) <= TOL * max(1.0, abs(x)): rounding += 1
    else: bad.append((p, x, y))
print(f'blanked input cells met: {len(blank)}')
print(f'fields equal only up to floating-point rounding (relative {TOL:g}): {rounding}')
print(f'fields that differ otherwise: {len(bad)}')
for p, x, y in bad[:40]: print('  ', p, x, y)
sys.exit(1 if bad else 0)

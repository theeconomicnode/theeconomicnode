#!/usr/bin/env python3
"""Replay the frozen #22 analysis (code/study022.py, unchanged) on the published input tables and compare with the
published run output. It replaces only the frozen load(), which reads the scan output, with a reader of
data/postrun/weekly_input.csv and daily_input.csv; every estimate, interval (same seed, same order), sensitivity,
diagnostic and class is then computed by the frozen main() itself.
Needs the exchange price file the run used (Kraken XBT/USD daily high and low; SHA-256 in data/RUN.json), because
the log-price sensitivity uses weekly prices:
    python3 -I code/postrun/replay022.py --kraken kraken_xbtusd_daily.csv [--out replay.json]
Exit status 0 when every estimate, interval and class matches results022.json (up to floating-point rounding).
What is replayed and what is not:
  * replayed by the frozen main(): every estimate, interval, sensitivity, diagnostic, class and descriptive table
    except the one below;
  * not replayed: the descriptive by-smallest-output-type yearly table. Its daily input is not published, because
    the type columns sum to the published daily under-$20 count, so blanking small cells could be undone by
    subtraction; those fields are listed, not compared;
  * taken from the run output, not recomputed: 'seen' (sample and non-sample transaction counts read by the scan)
    and 'parts' (the scan files read), which the frozen load() returns alongside the tables;
  * the frozen median_rate() is replaced by a pass-through, because the daily table already holds each day's
    frozen median fee rate (computed by the frozen median_rate() in the export query);
  * the price and CPI files are checked against the SHA-256 recorded in data/RUN.json before anything runs.
Numerical environment of the published replay: Python 3 standard library only (the frozen code imports nothing else)."""
import argparse, collections, csv, datetime as dt, hashlib, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.join(HERE, '..', '..')
ap = argparse.ArgumentParser(); ap.add_argument('--kraken', required=True); ap.add_argument('--out', default=os.path.join(PKG, 'replay022.json'))
ap.add_argument('--frozen', default=os.path.join(PKG, 'code', 'study022.py')); ap.add_argument('--data', default=os.path.join(PKG, 'data'))
a = ap.parse_args()
spec = importlib.util.spec_from_file_location('study022', a.frozen); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
RUN = json.load(open(os.path.join(a.data, 'results022.json')))
WANT = json.load(open(os.path.join(a.data, 'RUN.json')))['inputs_sha256']
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
for f, name in ((a.kraken, 'data/external/kraken_xbtusd_daily.csv'), (os.path.join(a.data, 'cpi_u_monthly.csv'), 'data/external/cpi_u_monthly.csv')):
    if sha(f) != WANT[name]: sys.exit(f'{f}: SHA-256 {sha(f)} is not the run input {name} ({WANT[name]})')
print('price and CPI files match the run inputs (SHA-256)')
print('frozen analysis code SHA-256:', sha(a.frozen))
rows = lambda f: list(csv.DictReader(l for l in open(os.path.join(a.data, 'postrun', f)) if not l.startswith('#')))
num = lambda v: int(v) if v != '' else None
blank = []

def load(parts, P, CPI, end):
    W = collections.defaultdict(collections.Counter)
    for r in rows('weekly_input.csv'):
        wk = dt.date.fromisoformat(r.pop('week'))
        for k, v in r.items():
            if v == '': blank.append(('weekly', wk.isoformat(), k))
            elif int(v): W[wk][k] = int(v)
    FEE, DAY, TYP = {}, collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for r in rows('daily_input.csv'):
        d = r.pop('day'); m = r.pop('fee_median_satvb')
        if m != '': FEE[d] = float(m)
        for k, v in r.items():
            if v == '': blank.append(('daily', d, k)); continue
            if not int(v): continue
            if k.startswith('type_'): TYP[d][k[5:]] = int(v)
            else: DAY[d][k] = int(v)
    return W, collections.Counter(RUN['seen']), RUN['parts'], FEE, DAY, TYP

S.load = load
S.median_rate = lambda h: h if isinstance(h, float) else None   # the daily table already holds the frozen day medians
cpi = os.path.join(a.data, 'cpi_u_monthly.csv')
sys.argv = ['study022.py', '--parts', '-', '--kraken', a.kraken, '--cpi', cpi, '--end', RUN['end'], '--out', a.out]
S.main()
NEW = json.load(open(a.out))
TOL = 1e-9   # relative; the replay sums the same counts in a different order, so floats can differ in the last digits
def diff(x, y, p=''):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)): yield from diff(x.get(k), y.get(k), f'{p}/{k}')
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for i, (u, v) in enumerate(zip(x, y)): yield from diff(u, v, f'{p}[{i}]')
    elif x != y: yield p, x, y
exact = rounding = 0; blanked_desc, bad = [], []
for p, x, y in diff(RUN, NEW):
    if p.startswith('/descriptive/annual_under20_by_smallest_output_type/'): blanked_desc.append(p)   # input not published (see docstring)
    elif isinstance(x, float) and isinstance(y, float) and abs(x - y) <= TOL * max(1.0, abs(x)): rounding += 1
    else: bad.append((p, x, y))
print(f'blanked input cells: {len(blank)}')
print(f'fields equal only up to floating-point rounding (relative {TOL:g}): {rounding}')
print(f'descriptive by-output-type fields not replayed (daily input not published): {len(blanked_desc)}')
print("taken from the run output, not recomputed: 'seen', 'parts'")
print(f'fields that differ otherwise: {len(bad)}')
for p, x, y in bad[:40]: print('  ', p, x, y)
sys.exit(1 if bad else 0)

#!/usr/bin/env python3
"""rebuild.py: reproduces the frozen P020 result from the published period table, then writes the charts.

    python3 code/rebuild.py <output folder>

1. Runs the frozen script study020.py, unchanged, with its period builder fed from data/periods020.csv (one row per
   difficulty period; built by the frozen periods() function from the block file, which is not published because it
   carries coinbase tags), and checks that the output equals data/results020.json.
2. Writes the chart series and charts (charts20.py) into the folder.
Needs numpy (the frozen script uses it)."""
import csv, json, math, os, sys, tempfile, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
sys.path.insert(0, HERE)
import study020 as S


def load_periods(path=os.path.join(DATA, 'periods020.csv')):
    rows = []
    for r in csv.DictReader(open(path)):
        rows.append({k: (int(v) if k in ('e', 'y') else (None if v == '' else float(v))) for k, v in r.items()})
    return rows


def same(a, b):
    if isinstance(a, dict): return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return (isinstance(a, float) and math.isnan(a) and math.isnan(b)) or abs(a - b) <= 1e-9 * max(1, abs(b))
    return a == b


def run_frozen(out):
    rows = load_periods()
    S.periods = lambda blocks, price, M: rows
    S.PM.load_map = lambda p: {}
    tmp = tempfile.mkdtemp(); pj = os.path.join(tmp, 'p.json'); json.dump({'data': []}, open(pj, 'w'))
    S.run('(published period table)', pj, '(not needed)', out)
    return json.load(open(out))


if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
    r = run_frozen(os.path.join(tempfile.mkdtemp(), 'results020.json'))
    ref = json.load(open(os.path.join(DATA, 'results020.json')))
    ok = same(json.loads(json.dumps(r)), ref)
    print('results020.json', 'matches the published output' if ok else 'DIFFERS from the published output')
    print(json.dumps(r['primary']['decisions']))
    if os.path.exists(os.path.join(HERE, 'charts20.py')):
        subprocess.run([sys.executable, os.path.join(HERE, 'charts20.py'), out], check=True)
        import standalone   # the charts say what they show inside the image (December 19, 2026)
        standalone.apply(out)
    sys.exit(0 if ok else 1)

#!/usr/bin/env python3
"""rebuild.py: rebuilds every published table and chart of "Why Bitcoin fees weigh more on small transactions" (#8),
version 2, into a folder.

    python3 code/rebuild.py <output folder>

1. Version 1 (unchanged): code/rebuild_v1.py reruns the frozen scan-2 analysis on data/econ_fees.csv and writes
   tests.json, yearly.csv, months.csv, events.csv, burden.svg, feerate.svg and spikes.svg.
2. Version 2: runs the frozen P008b analysis, code/study008b.py, unchanged, on data/p008b_daily.csv (one row per UTC
   day, 2017-01-01 to 2026-12-06: the per-day aggregate vector its load() builds from the collection, written exactly)
   and data/p008b_seen.json (the collection counters), writes the result as results008b.json and checks that it
   equals data/results008b.json, the output of the single run on December 14, 2026.
3. Draws the three version 2 charts (code/charts08v2.py): elasticity.svg, mechanism.svg, composition.svg.

Standard library only. Deterministic: fixed bootstrap seed, sorted output, no timestamps."""
import csv, json, math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data', 'p008')
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)


def load_published(parts, start, end):
    """Stands in for study008b.load(): same return values, read from the published per-day table."""
    import collections
    day = {}
    with open(os.path.join(DATA, 'p008b_daily.csv'), newline='') as fh:
        for r in csv.DictReader(fh):
            if start <= r['day'] <= end:
                day[r['day']] = [float(r[f'v{i}']) for i in range(len(r) - 1)]
    s = json.load(open(os.path.join(DATA, 'p008b_seen.json')))
    return day, collections.Counter(s['seen']), s['parts']


def same(a, b):
    if isinstance(a, dict): return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, (int, float)): return abs(a - b) <= 1e-9 * max(1, abs(b))
    return a == b


def run_p008b(out):
    import study008b as S
    S.load = load_published
    target = os.path.join(out, 'results008b.json')
    argv = sys.argv
    sys.argv = ['study008b.py', '--parts', '(published per-day table)', '--start', '2017-01-01', '--end', '2026-12-06',
                '--out', target]
    try:
        S.main()
    finally:
        sys.argv = argv
    return same(json.load(open(target)), json.load(open(os.path.join(DATA, 'results008b.json'))))


if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'outputs'))
    os.makedirs(out, exist_ok=True)
    subprocess.run([sys.executable, '-B', os.path.join(HERE, 'rebuild_v1.py'), out], check=True)
    ok = run_p008b(out)
    print('results008b.json', 'matches the published output' if ok else 'DIFFERS from the published output')
    subprocess.run([sys.executable, '-B', os.path.join(HERE, 'charts08v2.py'), out], check=True)
    sys.exit(0 if ok else 1)

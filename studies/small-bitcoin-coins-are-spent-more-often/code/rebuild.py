#!/usr/bin/env python3
"""rebuild.py: rebuilds every published table and chart of this study from data/ into the folder given.

    python3 code/rebuild.py <output folder>

1. Runs the frozen test script study016c.py, unchanged, on the published quarter-level aggregates
   (data/quarter_age_size.csv, read through agg16.load_agg) and checks that its output equals
   data/results016c-q.json. It does the same for the loader-corrected companion (version 2.1: spends made in 2009
   deducted; data/quarter_age_size_loader_corrected.csv -> results016c-q-loader-corrected.json) and for the first run's
   data (data/v1-proxy/) against its frozen output.
   (The test output itself is written to a temporary folder and compared, since data/ already publishes it.)
2. Writes the series, the yearly table and the charts (charts16.py) into the folder.
Standard library only.
"""
import importlib.util, json, math, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
sys.path.insert(0, HERE)
import agg16  # noqa: E402


def frozen():
    spec = importlib.util.spec_from_file_location('s16', os.path.join(HERE, 'study016c.py'))
    S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S); return S


def same(a, b):
    if isinstance(a, dict): return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float):
        return (math.isnan(a) and math.isnan(b)) or abs(a - b) <= 1e-9 * max(1, abs(b))
    return a == b


def run(agg, out):
    S = frozen(); S.load = lambda chain: agg16.load_agg(agg)
    argv = sys.argv; sys.argv = ['study016c.py', '--chain', '(published aggregates)', '--out', out]
    try: S.main()
    finally: sys.argv = argv
    return json.load(open(out))


def main():
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True); ok = True
    tmp = tempfile.mkdtemp()  # the test's own output is compared, not published twice
    for agg, ref, name in ((os.path.join(DATA, 'quarter_age_size.csv'), os.path.join(DATA, 'results016c-q.json'), 'results016c-q.json'),
                           (os.path.join(DATA, 'quarter_age_size_loader_corrected.csv'), os.path.join(DATA, 'results016c-q-loader-corrected.json'), 'results016c-q-loader-corrected.json'),
                           (os.path.join(DATA, 'v1-proxy', 'quarter_age_size.csv'), os.path.join(DATA, 'v1-proxy', 'results016c.json'), 'results016c-v1-proxy.json')):
        r = run(agg, os.path.join(tmp, name)); m = same(r, json.load(open(ref)))
        print(name, 'matches the published output' if m else 'DIFFERS from the published output'); ok &= m
    subprocess.run([sys.executable, os.path.join(HERE, 'charts16.py'), out], check=True)
    import standalone   # the charts say what they show inside the image (December 19, 2026)
    standalone.apply(out)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()

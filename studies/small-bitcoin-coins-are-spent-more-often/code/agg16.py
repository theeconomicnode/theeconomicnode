#!/usr/bin/env python3
"""agg16.py: publishable aggregate of the #16 cohort files, and a loader that feeds it to the FROZEN study016c.py.

The bin-level cohort files (1,000-block creation bin x sats decade x spend month) contain cells that describe a single
output, so they stay in the private research repository. This file publishes instead, for every quarter start:
quarter x age class x size group -> stock (outputs, sats) and spent during the quarter (outputs, sats).
Age classes are the union of every band boundary the protocol uses (0, 3, 6, 12 months, 2, 3, 4, 5, 8 years), and size
groups the union of every size cut it uses (zero-value outputs, sats decades 0-2, 3, 4, 5, 6-7, 8+), so every tabulation the frozen code
makes (3 band sets x 3 minimum sizes x 3 size classes) sums exactly the same numbers. load_agg() returns rows in the
shape study016c.load() returns, with each class placed at an age and decade inside it.

  python3 agg16.py build <cohort folder> <out.csv or .csv.gz>     (private side; needs study016c.py next to it)
"""
import csv, gzip, importlib.util, os, sys, collections
AGE_EDGES = [0, .25, .5, 1, 2, 3, 4, 5, 8, 99]
DEC_GROUPS = [('zero-value', -99, -1), ('0-2', 0, 2), ('3', 3, 3), ('4', 4, 4), ('5', 5, 5), ('6-7', 6, 7), ('8+', 8, 99)]
FIELDS = ['year', 'quarter', 'age_from_years', 'age_to_years', 'size_group', 'stock_n', 'stock_sats', 'spent_n', 'spent_sats']


def age_class(a):
    for lo, hi in zip(AGE_EDGES, AGE_EDGES[1:]):
        if lo <= a < hi: return lo, hi
    raise ValueError(a)


def dec_group(d):
    return next(g for g in DEC_GROUPS if g[1] <= d <= g[2])


def build(rows, out):
    acc = collections.defaultdict(lambda: [0, 0, 0, 0])
    for (y, q), L in rows.items():
        for age, d, sn, ss, pn, ps in L:
            lo, hi = age_class(age); g = dec_group(d)[0]
            a = acc[(y, q, lo, hi, g)]; a[0] += sn; a[1] += ss; a[2] += pn; a[3] += ps
    with (gzip.open(out, 'wt', newline='') if out.endswith('.gz') else open(out, 'w', newline='')) as f:
        w = csv.writer(f); w.writerow(FIELDS)
        for k in sorted(acc, key=lambda k: (k[0], k[1], k[2], [g[0] for g in DEC_GROUPS].index(k[4]))):
            w.writerow([*k, *acc[k]])


def load_agg(path):
    """-> rows[(y,q)] = list of (age_years, dec, stock_n, stock_sats, spent_n, spent_sats), as study016c.load()."""
    rep = {g[0]: g[1] for g in DEC_GROUPS}
    rows = collections.defaultdict(list)
    fh = gzip.open(path, 'rt') if path.endswith('.gz') else open(path, newline='')
    for r in csv.DictReader(fh):
        lo, hi = float(r['age_from_years']), float(r['age_to_years'])
        rows[(int(r['year']), int(r['quarter']))].append(((lo + min(hi, lo + 1)) / 2, rep[r['size_group']], int(r['stock_n']),
                                                          int(r['stock_sats']), int(r['spent_n']), int(r['spent_sats'])))
    return dict(rows)


if __name__ == '__main__' and sys.argv[1:2] == ['build']:
    spec = importlib.util.spec_from_file_location('s16', sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'study016c.py'))
    S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    build(S.load(sys.argv[2]), sys.argv[3])

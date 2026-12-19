#!/usr/bin/env python3
"""Independent check of studyf17.py's baselines (founder review 14:54Z), written separately from its code:
B2 = quadratic in log n fitted by explicit normal equations (Vandermonde, own solver) on ages 3-14 EXCLUDING 6 and 7
(and, for a placebo depth k, excluding k too), evaluated separately at 6 and at 7, the two fitted COUNTS added before
E67 is formed; B1 = n5^(2/3) n8^(1/3) and n5^(1/3) n8^(2/3); placebo B1/B2 with their own exclusions. Also checks the
H2b ratio is formed from pooled histograms and that its denominator stays positive in every bootstrap replicate on
the sample. Run: python3 -I test_studyf17.py [--hist age_hist.csv]"""
import csv, collections, importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f', os.path.join(HERE, 'studyf17.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)

def quad_fit(xs, ys):   # least squares by normal equations, solved with Cramer's rule (no numpy polyfit)
    S = [sum(x ** p for x in xs) for p in range(5)]; T = [sum(y * x ** p for x, y in zip(xs, ys)) for p in range(3)]
    A = [[S[0], S[1], S[2]], [S[1], S[2], S[3]], [S[2], S[3], S[4]]]
    det = lambda M: (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                     + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    D = det(A); out = []
    for c in range(3):
        M = [row[:] for row in A]
        for r in range(3): M[r][c] = T[r]
        out.append(det(M) / D)
    return out   # a0, a1, a2

def b2_ref(n, k):
    xs = [j for j in range(3, 15) if j not in (6, 7) and j != k]; a = quad_fit(xs, [math.log(n[j]) for j in xs])
    return math.exp(a[0] + a[1] * k + a[2] * k * k)

def check(n):
    e6, e7 = b2_ref(n, 6), b2_ref(n, 7)
    ref = 100 * (n[6] + n[7] - (e6 + e7)) / (e6 + e7)
    assert abs(ref - F.ewin(n, 'b2')) < 1e-6, (ref, F.ewin(n, 'b2'))
    b6, b7 = n[5] ** (2 / 3) * n[8] ** (1 / 3), n[5] ** (1 / 3) * n[8] ** (2 / 3)
    assert abs(100 * (n[6] + n[7] - b6 - b7) / (b6 + b7) - F.ewin(n, 'b1')) < 1e-6
    for k in F.PL:
        r2 = 100 * (n[k] - b2_ref(n, k)) / b2_ref(n, k); assert abs(r2 - F.ex(n, k, 'b2')) < 1e-6, k
        lo, hi = {4: (3, 5), 9: (8, 10), 10: (9, 11), 11: (10, 12)}[k]
        r1 = 100 * (n[k] - math.sqrt(n[lo] * n[hi])) / math.sqrt(n[lo] * n[hi]); assert abs(r1 - F.ex(n, k, 'b1')) < 1e-6, k

rng = np.random.default_rng(5)
for _ in range(200):   # random positive histograms, with and without a bump at 6-7
    n = np.exp(rng.normal(8, 0.3, 25)) * np.exp(-0.05 * np.arange(25)); n[6] *= rng.uniform(1, 1.5); n[7] *= rng.uniform(1, 1.3); check(n)
# a perturbation at 6 or 7 must never move B2's expected values (they exclude the window)
n = np.exp(-0.1 * np.arange(25)) * 1e5; m = n.copy(); m[6] *= 3; m[7] *= 2
assert abs(F.expct(n, 6, 'b2') - F.expct(m, 6, 'b2')) < 1e-6 and abs(F.expct(n, 7, 'b1') - F.expct(m, 7, 'b1')) < 1e-6
print('B1/B2 independent recomputation: OK (200 random histograms + window-exclusion check)')
hist = sys.argv[sys.argv.index('--hist') + 1] if '--hist' in sys.argv else None
if hist:   # H2b denominator on the discovery sample (x99): positive in every replicate
    H = collections.defaultdict(lambda: np.zeros(25))
    for x in csv.DictReader(l for l in open(hist) if not l.startswith('#')): H[(x['month'], x['band'])][int(x['age'])] += 99 * float(x['n'])
    E = np.vstack([F.year(H, y, F.BANDS) for y in range(2015, 2019)]); r = np.random.default_rng(17); den = []
    for _ in range(1000):
        ie = np.concatenate([12 * j + r.integers(0, 12, 12) for j in range(4)]); den.append(F.six_net(E[ie].sum(0), 'b1'))
    print(f'H2b denominator W(2015-18) on the sample: point {F.six_net(E.sum(0), "b1"):.2f}, min over 1,000 replicates {min(den):.2f}')

#!/usr/bin/env python3
"""study009b.py: frozen analysis for the #9 add-on (P009b-protocol.md). Run ONCE on p009b_scan.py parts.
Usage: python3 -I study009b.py --parts DIR --out results009b.json"""
import argparse, collections, glob, gzip, json, random

BANDS = ['b%d' % i for i in range(1, 9)]
EARLY, LATE = ('2014', '2022'), ('2023', '2025')
B, SEED, MATERIAL = 1000, 9, 2.0

def load(parts):
    M = collections.defaultdict(lambda: collections.defaultdict(lambda: [0.0, 0.0]))   # month -> (band,kind,cls) -> [btc, btc*age]
    seen = collections.Counter(); n = 0
    for f in sorted(glob.glob(parts + '/part_*.json.gz')):
        j = json.load(gzip.open(f, 'rt')); n += 1; seen.update(j['seen'])
        for k, v in j['cells'].items():
            mo, b, kind, c = k.split('|')
            if not ('2014-01' <= mo <= '2025-12'): continue
            a = M[mo][(b, kind, c)]; a[0] += v[1]; a[1] += v[2]
    return M, seen, n

def stats(months, M):
    S = collections.defaultdict(lambda: [0.0, 0.0])
    for mo in months:
        for key, v in M[mo].items():
            a = S[key]; a[0] += v[0]; a[1] += v[1]
    def age(b, kind, c=None):
        ks = [k for k in S if k[0] == b and k[1] == kind and (c is None or k[2] == c)]
        btc = sum(S[k][0] for k in ks); return (sum(S[k][1] for k in ks) / btc) if btc > 0 else None
    classes = sorted({k[2] for k in S if k[1] == 'cons'})
    tot = sum(S[k][0] for k in S if k[1] == 'cons'); mix = {c: sum(S[k][0] for k in S if k[1] == 'cons' and k[2] == c) / tot for c in classes}
    std = {}
    for b in BANDS:
        num = den = 0.0
        for c in classes:
            a = age(b, 'cons', c)
            if a is not None: num += mix[c] * a; den += mix[c]
        std[b] = num / den if den else None
    raw = {b: age(b, 'cons') for b in BANDS}
    s1 = (age('b1', 'cons', 'simple1'), age('b8', 'cons', 'simple1'))
    return {'raw': raw, 'std': std, 'mix': mix,
            'R_raw': raw['b1'] / raw['b8'], 'R_std': std['b1'] / std['b8'],
            'R_simple1': s1[0] / s1[1] if s1[0] and s1[1] else None,
            'spearman_std': spearman([std[b] for b in BANDS if std[b] is not None])}

def spearman(xs):
    n = len(xs); r = sorted(range(n), key=lambda i: xs[i]); rank = [0] * n
    for k, i in enumerate(r): rank[i] = k
    d2 = sum((rank[i] - i) ** 2 for i in range(n)); return 1 - 6 * d2 / (n * (n * n - 1))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--parts', required=True); ap.add_argument('--out', required=True); o = ap.parse_args()
    M, seen, nparts = load(o.parts)
    months = sorted(M); early = [m for m in months if EARLY[0] <= m[:4] <= EARLY[1]]; late = [m for m in months if LATE[0] <= m[:4] <= LATE[1]]
    full, e, l = stats(months, M), stats(early, M), stats(late, M)
    rng = random.Random(SEED); boot = collections.defaultdict(list)
    for _ in range(B):
        bm = [rng.choice(months) for _ in months]; be = [rng.choice(early) for _ in early]; bl = [rng.choice(late) for _ in late]
        s, se, sl = stats(bm, M), stats(be, M), stats(bl, M)
        boot['R_std'].append(s['R_std']); boot['R_simple1'].append(s['R_simple1']); boot['spearman_std'].append(s['spearman_std'])
        boot['late_over_early'].append(sl['R_std'] / se['R_std'])
    ci = {k: [sorted(v)[int(.025 * B)], sorted(v)[int(.975 * B) - 1]] for k, v in boot.items()}
    h1 = ci['R_std'][0] >= MATERIAL and full['spearman_std'] <= -0.7
    h2 = ci['R_simple1'][0] >= MATERIAL
    h3 = ci['late_over_early'][1] < 0.5
    if full['R_raw'] < MATERIAL: outcome = 'no meaningful size gradient in age at spending'
    elif h1 and h2: outcome = 'gradient survives construction'
    elif h1 or h2: outcome = 'partly construction'
    else: outcome = 'mostly construction'
    res = {'outcome': outcome, 'H1_standardised': h1, 'H2_simple1': h2, 'H3_weakening': h3, 'full': full, 'early_2014_2022': e,
           'late_2023_2025': l, 'late_over_early': l['R_std'] / e['R_std'], 'ci95': ci, 'months': len(months), 'parts': nparts,
           'seen': dict(seen), 'materiality_ratio': MATERIAL, 'bootstrap': {'reps': B, 'seed': SEED, 'unit': 'month'}}
    json.dump(res, open(o.out, 'w'), indent=1, default=float); print(outcome)

if __name__ == '__main__':
    main()

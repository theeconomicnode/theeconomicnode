#!/usr/bin/env python3
"""studyf19.py: frozen analysis for F19 "Do miners work around the difficulty clock?" (protocol PF19-protocol.md).

    python3 -I studyf19.py --blocks blocks.csv.gz --half even --out resultsf19.json

Reads the block table (height, header time) and uses only complete difficulty periods e = height // 2016 with
16 <= e <= 485 in the chosen half (even = confirmation, odd = exploration). Period 0-15: difficulty stuck at its floor.
H1 (slowing near the reset): per period, 14 windows of 144 block intervals; T_k = time taken by window k (k = 0..13,
  window 13 ends at the first block of the next period). End excess = ln T_13 minus the value at k = 13 of a straight
  line fitted to ln T_8..ln T_12; placebo = ln T_6 minus the line through ln T_1..ln T_5 at k = 6. D1 = end excess -
  placebo. Estimate = mean D1 over periods; 95% interval = percentile bootstrap over periods (10,000, seed 19).
H2 (pushing the period's last timestamp forward): h = last block of the period, ratio = new/old difficulty from the
  retarget rule (1,209,600 s / (t[h] - t[first]), clamped to [1/4, 4]); S = ((t[h] - t[h-1]) - (t[h+1] - t[h]) / ratio)/2,
  the forward shift of t[h] in seconds. Placebo = mean of ((t[j]-t[j-1]) - (t[j+1]-t[j]))/2 over j = first+1 .. h-2.
  D2 = S - placebo. Estimate = mean D2; interval as H1.
Outcomes (smallest economically meaningful effects set in advance): H1 threshold ln(1.05) (last day 5% slower than
trend, ~0.36% lower next difficulty); H2 threshold 600 s. 'supported' if estimate >= threshold and lower bound > 0;
'ruled out' if upper bound < threshold; otherwise 'inconclusive'. Era table, the last-12-block check and the phase profile (each window's distance from a line through all 14
windows, averaged over periods) are descriptive.
Standard library only.
"""
import argparse, csv, gzip, json, math, random

P = 2016; W = 144; FIRST = 16; LAST = 485; NBOOT = 10000; SEED = 19
H1_MIN = math.log(1.05); H2_MIN = 600.0
ERAS = ((0, 'Before 2013 (CPU/GPU)'), (225000, '2013-2017'), (500000, '2018-2021'), (700000, '2022-2026'))


def era(e):
    lab = ERAS[0][1]
    for h, l in ERAS:
        if e * P >= h: lab = l
    return lab


def line_at(ks, ys, k):
    mx = sum(ks) / len(ks); my = sum(ys) / len(ys)
    b = sum((a - mx) * (c - my) for a, c in zip(ks, ys)) / sum((a - mx) ** 2 for a in ks)
    return my + b * (k - mx)


def period_stats(t):
    """t: header times of the period's 2,016 blocks plus the next period's first block (2,017 values)."""
    win = [max(t[min(P, (k + 1) * W)] - t[k * W], 1) for k in range(14)]
    ln = [math.log(x) for x in win]
    end = ln[13] - line_at([8, 9, 10, 11, 12], ln[8:13], 13)
    mid = ln[6] - line_at([1, 2, 3, 4, 5], ln[1:6], 6)
    h = P - 1
    span = t[h] - t[0]
    ratio = min(4.0, max(0.25, 1209600.0 / span)) if span > 0 else 4.0
    s = ((t[h] - t[h - 1]) - (t[h + 1] - t[h]) / ratio) / 2
    plc = [((t[j] - t[j - 1]) - (t[j + 1] - t[j])) / 2 for j in range(1, h - 1)]
    last12 = math.log(max(t[P] - t[P - 12], 1) / 12) - math.log(max(t[P - 12] - t[P - W], 1) / (W - 12))
    mid12 = math.log(max(t[7 * W] - t[7 * W - 12], 1) / 12) - math.log(max(t[7 * W - 12] - t[6 * W], 1) / (W - 12))
    ks = list(range(14)); fit = [line_at(ks, ln, k) for k in ks]
    prof = [ln[k] - fit[k] for k in ks]
    return {'prof': prof, 'D1': end - mid, 'end': end, 'mid': mid, 'D2': s - sum(plc) / len(plc), 'S': s, 'ratio': ratio,
            'D12': last12 - mid12}


def boot(vals, rnd):
    n = len(vals); m = []
    for _ in range(NBOOT):
        m.append(sum(vals[rnd.randrange(n)] for _ in range(n)) / n)
    m.sort()
    return [m[int(0.025 * NBOOT)], m[int(0.975 * NBOOT) - 1]]


def label(est, ci, thr):
    if est >= thr and ci[0] > 0: return 'supported'
    if ci[1] < thr: return 'ruled out'
    return 'inconclusive'


def run(times, half):
    par = 0 if half == 'even' else 1
    per = {}
    for e in range(FIRST, LAST + 1):
        if e % 2 != par: continue
        per[e] = period_stats([times[h] for h in range(e * P, e * P + P + 1)])
    rnd = random.Random(SEED)
    out = {'half': half, 'periods': len(per), 'first_period': min(per), 'last_period': max(per)}
    for key, thr in (('D1', H1_MIN), ('D2', H2_MIN)):
        v = [per[e][key] for e in sorted(per)]
        est = sum(v) / len(v); ci = boot(v, rnd)
        sd = math.sqrt(sum((x - est) ** 2 for x in v) / (len(v) - 1))
        out['H1' if key == 'D1' else 'H2'] = {'estimate': est, 'ci95': ci, 'threshold': thr, 'outcome': label(est, ci, thr),
                                             'sd_per_period': sd, 'mde80': 2.8 * sd / math.sqrt(len(v))}
    out['H1']['estimate_pct_time'] = 100 * (math.exp(out['H1']['estimate']) - 1)
    out['H1']['end_mean'] = sum(p['end'] for p in per.values()) / len(per)
    out['H1']['placebo_mean'] = sum(p['mid'] for p in per.values()) / len(per)
    eras = {}
    for e, p in per.items():
        eras.setdefault(era(e), []).append(p)
    out['by_era'] = {k: {'periods': len(v), 'H1_mean': sum(p['D1'] for p in v) / len(v),
                         'H2_mean_s': sum(p['D2'] for p in v) / len(v), 'last12_mean': sum(p['D12'] for p in v) / len(v)}
                     for k, v in eras.items()}
    out['last12_descriptive'] = {'mean': sum(p['D12'] for p in per.values()) / len(per),
                                 'ci95': boot([per[e]['D12'] for e in sorted(per)], rnd)}
    out['phase_profile_descriptive'] = [sum(p['prof'][k] for p in per.values()) / len(per) for k in range(14)]
    out['bootstrap'] = {'unit': 'difficulty period', 'resamples': NBOOT, 'seed': SEED}
    out['per_period'] = {str(e): {k: round(v, 6) for k, v in p.items() if k != 'prof'} for e, p in sorted(per.items())}
    return out


def load(path):
    times = {}
    with gzip.open(path, 'rt') as f:
        for x in csv.DictReader(f):
            times[int(x['height'])] = int(x['time'])
    times[0] = 1231006505  # genesis (the block table starts at height 1); period 0 is unused anyway
    return times


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--blocks', required=True); ap.add_argument('--half', choices=('even', 'odd'), required=True)
    ap.add_argument('--out', required=True)
    o = ap.parse_args()
    res = run(load(o.blocks), o.half)
    json.dump(res, open(o.out, 'w'), indent=1)
    print(json.dumps({k: res[k]['outcome'] for k in ('H1', 'H2')}))

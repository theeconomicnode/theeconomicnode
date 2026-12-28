#!/usr/bin/env python3
"""F17 analysis-input table for publication (founder review of preview v1.0, Dec 15, 2026 16:41Z, priority 1: "Publish
the monthly age-by-value-band aggregate data"). Replaces the withdrawn qf17_z01 (no post-hoc 2015 interval).

Writes, through the FROZEN load() (protocols/pf17/studyf17.py) from the same confirmation scan parts the run read, the
exact table the frozen main() consumes: monthly_age_band.csv = month (2015-01 to 2026-11), spent-coin value band
(lt100k, 100k_1m, 1m_10m, 10m_100m, 100m_plus), and inputs spent at age 0..24 blocks (columns a0..a24).
No analysis is run here; nothing is estimated. Aggregates only, no txids/addresses. Counts 1 to 9 are left blank
(publication rule); summary.json gives how many and where (by band and age), so a replay can say what it cannot cover.
"""
# runner-args: --frozen {REPO}/protocols/pf17/studyf17.py --parts {PARTS} --end-month 2026-11 --out {OUT}
import argparse, collections, csv, importlib.util, json, os

ap = argparse.ArgumentParser()
for k in ('--frozen', '--parts', '--end-month', '--out'): ap.add_argument(k, required=True)
o = ap.parse_args()
spec = importlib.util.spec_from_file_location('studyf17', o.frozen); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
H, seen, nparts = S.load(o.parts, o.end_month)
os.makedirs(o.out, exist_ok=True)
BANDS = ['lt100k', '100k_1m', '1m_10m', '10m_100m', '100m_plus']
cols = [f'a{i}' for i in range(25)]
blank = collections.Counter(); rows = 0
with open(os.path.join(o.out, 'monthly_age_band.csv'), 'w', newline='') as f:
    f.write('# count-columns: ' + ','.join(cols) + '\n')
    w = csv.writer(f); w.writerow(['month', 'band'] + cols)
    for (m, b) in sorted(H, key=lambda k: (k[0], BANDS.index(k[1]) if k[1] in BANDS else 99)):
        cells = []
        for i, v in enumerate(H[(m, b)]):
            n = int(v)
            if 0 < n < 10: blank[f'{b}|a{i}'] += 1; cells.append('')
            else: cells.append(n)
        w.writerow([m, b] + cells); rows += 1
json.dump({'parts': nparts, 'rows': rows, 'months': len({m for m, _ in H}), 'bands_seen': sorted({b for _, b in H}),
           'blanked_cells': sum(blank.values()), 'blanked_by_band_age': dict(blank), 'seen': dict(seen),
           'note': 'inputs to the frozen main(); replay with code/replayf17.py in the study package'},
          open(os.path.join(o.out, 'summary.json'), 'w'), indent=1)

#!/usr/bin/env python3
"""#22 analysis-input tables for publication (founder review of preview 7, Dec 15, 2026 16:20Z: "publish the daily
aggregate counts needed to reproduce the estimates and intervals"; "do not reopen the frozen analysis").

Writes, through the FROZEN load() (protocols/p022/study022.py) from the same confirmation scan parts the run read,
the exact tables the frozen main() consumes, so that anyone can replay main() and reproduce results022.json:
1. weekly_input.csv  week + every weekly counter the frozen code builds (blocks; {broad,opx,strict,tapx}_r20 and
   _r100; large; fx_small; fx_large; shape_1x1..2x2), all weeks present in W.
2. daily_input.csv   day, fee_median_satvb (the frozen median_rate() of that day's non-inscription fee histogram, a
   derived value, written with full float precision), the six real-dollar band counts (OP_RETURN-excluded) and the
   under-$20 counts by smallest-output script type, every day the frozen code loaded.
No analysis is run here; nothing is estimated. Aggregates only, no txids/addresses. Transaction counts 1 to 9 are left
blank (publication rule); the CSV header lists which cells, if any, were blanked.
"""
# runner-args: --frozen {REPO}/protocols/p022/study022.py --parts {PARTS} --kraken {REPO}/data/external/kraken_xbtusd_daily.csv --cpi {REPO}/data/external/cpi_u_monthly.csv --end 2026-12-13 --out {OUT}
import argparse, csv, importlib.util, json, os

ap = argparse.ArgumentParser()
for k in ('--frozen', '--parts', '--kraken', '--cpi', '--end', '--out'): ap.add_argument(k, required=True)
o = ap.parse_args()
spec = importlib.util.spec_from_file_location('study022', o.frozen); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
CPI = {r['month']: float(r['value']) for r in csv.DictReader(open(o.cpi))}
W, seen, nparts, FEE, DAY, TYP = S.load(o.parts, S.prices(o.kraken), CPI, o.end)
os.makedirs(o.out, exist_ok=True)
blanked = {'weekly': 0, 'daily': 0}
def bl(n, which):
    if 0 < n < 10: blanked[which] += 1; return ''
    return n

wcols = sorted({k for c in W.values() for k in c})
cnt_w = [c for c in wcols if c != 'blocks']
with open(os.path.join(o.out, 'weekly_input.csv'), 'w', newline='') as fh:
    fh.write('# count-columns: ' + ','.join(cnt_w) + '\n'); w = csv.writer(fh, lineterminator='\n'); w.writerow(['week'] + wcols)
    for wk in sorted(W):
        w.writerow([wk.isoformat()] + [W[wk].get(c, 0) if c == 'blocks' else bl(W[wk].get(c, 0), 'weekly') for c in wcols])

bands = [b for b, _ in S.BANDS]; types = sorted({k for c in TYP.values() for k in c})
days = sorted(set(FEE) | set(DAY) | set(TYP))
cnt_d = bands + [f'type_{t}' for t in types]
with open(os.path.join(o.out, 'daily_input.csv'), 'w', newline='') as fh:
    fh.write('# count-columns: ' + ','.join(cnt_d) + '\n'); w = csv.writer(fh, lineterminator='\n')
    w.writerow(['day', 'fee_median_satvb'] + cnt_d)
    for d in days:
        m = S.median_rate(FEE[d]) if d in FEE else None
        w.writerow([d, '' if m is None else repr(m)] + [bl(DAY[d].get(b, 0), 'daily') for b in bands] + [bl(TYP[d].get(t, 0), 'daily') for t in types])

json.dump({'parts': nparts, 'weeks': len(W), 'days': len(days), 'blanked_cells': blanked,
           'note': 'inputs to the frozen main(); replay with code/replay022.py in the study package'},
          open(os.path.join(o.out, 'summary.json'), 'w'), indent=1)
print(json.dumps(blanked))

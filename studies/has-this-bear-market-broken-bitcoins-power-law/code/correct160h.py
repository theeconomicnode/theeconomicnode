#!/usr/bin/env python3
"""Correction record for P160h's bootstrap (outside review study-160-v1-r2, finding 12). NOT a rerun of the test and NOT a
replacement confirmatory result. The frozen code drew block starts from range(n), so starts near the end produced shortened
blocks, and at 48 months (h=48 > n=35 origins) no full block existed. The protocol specifies a moving-block bootstrap with
block = h origins. This script loads the frozen study160h.py text, changes ONLY the block-start line so that starts are
drawn from the admissible full-block starts range(n - h + 1), marks the interval unavailable when n < h, and otherwise runs
the frozen code unchanged (same seed, draws, data, decision rubric). The frozen output stays untouched.
Usage: python3 -I gates/study-160/p160h-correction/correct160h.py"""
import json, os, types
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
src = open(os.path.join(R, 'protocols/p160h/study160h.py')).read()
old = "                    i = rng.randrange(n); s.extend(diff[i:i + h])"
assert src.count(old) == 1
new = ("                    if n < h: s = [float('nan')] * n; break\n"
       "                    i = rng.randrange(n - h + 1); s.extend(diff[i:i + h])")
src = src.replace(old, new)
src = src.replace("md = statistics.fmean(diff); ci = [pct(draws, 0.025), pct(draws, 0.975)]",
                  "md = statistics.fmean(diff); ci = [pct(draws, 0.025), pct(draws, 0.975)] if n >= h else None")
src = src.replace("            if ci[1] < 0 or ci[0] > 0:", "            if ci is None:\n                strength = 'interval unavailable under the frozen method (fewer origins than one block)'\n            elif ci[1] < 0 or ci[0] > 0:")
m = types.ModuleType('s160h_corr'); exec(compile(src, 'study160h_corrected', 'exec'), m.__dict__)
import datetime as dt
r = m.run(m.load(os.path.join(R, 'data/prices/price_close.json')), dt.date(2026, 12, 8))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p160h_correction.json')
r['correction_note'] = ('Correction record (outside review finding 12): block starts restricted to admissible full blocks; '
                        '48-month interval unavailable. Not a rerun of the test; the frozen output results160h.json is unchanged.')
json.dump(r, open(out, 'w'), indent=1, default=str)
f = json.load(open(os.path.join(R, 'gates/study-160/p160h-run/results160h.json')))
for h in ('6', '12', '24', '36', '48'):
    for bm in ('naive', 'drift'):
        a, b = f['horizons'][h][f'vs_{bm}'], r['horizons'][h][f'vs_{bm}']
        print(h, bm, [round(x, 3) for x in a['ci95_block_bootstrap']], a['strength'][:40], '->', b['ci95_block_bootstrap'] and [round(x, 3) for x in b['ci95_block_bootstrap']], b['strength'][:50])

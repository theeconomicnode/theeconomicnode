#!/usr/bin/env python3
"""Correction record for P160's bootstrap (outside review study-160-v1-r2, finding 12 also asked to check P160). NOT a
rerun of the test and NOT a replacement result. The frozen study160.py drew block starts from range(len(diff)), so starts
near the end gave blocks shorter than the horizon. This script changes ONLY that line to admissible full-block starts
range(len(diff) - blk + 1) and otherwise runs the frozen code unchanged (same seed, draws, data, outcome rule) on the
main run's inputs. The frozen output results160.json stays untouched.
Usage: python3 -I gates/study-160/p160h-correction/correct160.py"""
import datetime as dt, json, os, types
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
src = open(os.path.join(R, 'protocols/p160/study160.py')).read()
old = "                        i = rng.randrange(len(diff)); s.extend(diff[i:i + blk])"
assert src.count(old) == 1
src = src.replace(old, "                        i = rng.randrange(len(diff) - blk + 1); s.extend(diff[i:i + blk])")
m = types.ModuleType('s160_corr'); exec(compile(src, 'study160_corrected', 'exec'), m.__dict__)
px = m.load(os.path.join(R, 'data/prices/price_close.json'))
r = {'primary': m.run(px, dt.date(2020, 1, 1), dt.date(2026, 12, 8)),
     'correction_note': 'Correction record (outside review): full-block starts only. Not a rerun of the test; results160.json is unchanged.'}
json.dump(r, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p160_correction.json'), 'w'), indent=1, default=str)
f = json.load(open(os.path.join(R, 'gates/study-160/results160.json')))['primary']
print('outcome frozen:', f['outcome'], '| corrected:', r['primary']['outcome'])
for h in ('12', '24'):
    for bm in ('naive', 'drift', 'exp_trend'):
        print(h, bm, [round(x, 3) for x in f['horizons'][h][f'vs_{bm}']['ci95']], '->', [round(x, 3) for x in r['primary']['horizons'][h][f'vs_{bm}']['ci95']])

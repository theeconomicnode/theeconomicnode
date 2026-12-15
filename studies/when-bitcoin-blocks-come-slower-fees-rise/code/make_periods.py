#!/usr/bin/env python3
"""make_periods.py (private step, needs the block file with coinbase tags): writes data/periods020.csv, one row per
difficulty period, using the frozen P020 functions unchanged (study020.periods). Pool names never leave this step: the
file keeps only the two concentration bounds (hl, hu).
    python3 code/make_periods.py BLOCKS_CSV_GZ PRICE_JSON POOLS_CSV OUT_CSV"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import study020 as S, pools020 as PM
blocks, prices, pools, out = sys.argv[1:5]
rows = S.periods(blocks, S.price_fn(json.load(open(prices))), PM.load_map(pools))
cols = ['e', 'y', 'bpd', 'full', 'full_alt', 'hl', 'hu', 'ret', 'fr10', 'fr50', 'fr90']
with open(out, 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(cols)
    for r in rows: w.writerow(['' if r[c] is None else repr(r[c]) for c in cols])
print(len(rows), 'periods')

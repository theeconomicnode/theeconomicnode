#!/usr/bin/env python3
"""fee_floor.py: the fee-floor context figure on the #8 v2 page (descriptive, not part of P008b).
Per block, fr50 = the 50th percentile of fee rates in the block, weighted by size, as Bitcoin Core's getblockstats
feerate_percentiles reports it (coinbase excluded), from the #20 per-block statistics (data/p020/blockstats-979892).
Denominator: blocks with at least one non-coinbase transaction, by UTC calendar year; 2026 cut at 2026-12-06 (the P008b
window end). Prints the share of blocks with fr50 <= 1 sat/vB."""
import sys, pandas as pd
b = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else '../../../data/p020/blockstats-979892/blocks.csv.gz', usecols=['time', 'fr50', 'ntx'])
b['d'] = pd.to_datetime(b.time, unit='s'); b = b[(b.ntx > 1) & (b.d < '2026-12-07')]
for y in (2024, 2025, 2026):
    x = b[b.d.dt.year == y]; print(y, len(x), f'{100 * (x.fr50 <= 1).mean():.1f}%')

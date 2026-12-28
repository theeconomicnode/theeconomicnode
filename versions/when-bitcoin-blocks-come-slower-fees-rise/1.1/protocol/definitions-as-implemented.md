# Study 20: definitions as implemented

This note records how the frozen analysis code defines each measure. The protocol and the code are unchanged and the findings are unchanged. It was written after publication to help anyone recomputing the numbers (December 23, 2026).

## Pairs and periods
- Periods are height // 2016. They are dropped if under 2016 blocks, span <= 0, or under 100 blocks with ntx >= 2 (code/study020.py, periods).
- Fee rate = median over blocks with ntx >= 2 of the block's fr10, fr50 or fr90 (periods).
- Fullness = mean of weight >= 3,998,000 over all blocks; alternative 3,990,000 (periods).
- Return = log(p1/p0) from UTC-day prices of the first and last block; missing if a price is absent or 0 (price_fn).
- HHI shares use denominator 2016. Lower bound: each untagged or unmatched block is its own miner. Upper bound: all of them are one miner (periods).
- Window: lo <= y <= hi, y = UTC year of the period's first block. Pair = (a, b) with b.e == a.e + 1. Year, return, fullness and HHI all come from b. A pair is dropped if b's return is missing or any of fr10, fr50, fr90 is <= 0 in either period, for every hypothesis (pairs).

## Resampling and intervals
- Circular block bootstrap over retained pairs in period order: BLOCK_LEN = 8, B_REPS = 2000, SEED = 20020. Generator: np.random.default_rng(seed), fresh per call. Starts are rng.integers(0, n, nb), nb = ceil(n / L), indices modulo n, cut to n (boot).
- Intervals: np.nanpercentile at 2.5 and 97.5; NaN draws ignored (boot).
- Fixed on the observed window: median fullness, HHI mean, HHI interquartile range (np.percentile, default), mean pair year (Fixed). Drop-one-year runs reuse them (run).
- HC1 intervals: point ± 1.96 × SE (run).

## Denominators and empty groups
- Fullness difference share = interaction coefficient / abs(slope_fr50) of the base model on the same pairs; NaN if 0 (stats).
- HHI share = HHI×supply coefficient × fixed IQR / abs(that HHI model's own supply coefficient); NaN if 0 (stats).
- Fuller = fullness strictly above the fixed median (stats).
- One common return coefficient per model; the HHI model has no fullness term (stats).
- Era adjustment adds only supply × (y − mean year) (stats).

## Descriptive results
- Cheap-minus-dear = slope_fr10 − slope_fr90 (stats).
- 2025–26: pairs(rows, 2025, 2026), own fixed constants, computed only if at least 10 pairs. It reports point estimates and HC1 SEs, with no bootstrap (run).

## Decision rule
- BAR_SLOPE = -0.5, BAR_REL = 0.25 (classify).
- H1: hi < -0.5 supported; lo > -0.5 not supported; else unresolved.
- H1b: hi < 0 supported; lo > 0 contradicted; else unresolved.
- H2 in order: hi <= -0.25; hi < 0; lo > 0; lo > -0.25; else unresolved.
- H3 per bound in order: hi < -0.25; hi < 0; lo > 0; lo > -0.25 and hi < 0.25; else unresolved. Overall: all class 1 consistent; all opposite or no-interaction not supported; else unresolved.

## Differences between protocol text and code
- Protocol: "Any bootstrap statistic undefined in more than 2.5% of resamples: that hypothesis is reported as unresolved." Code: boot drops NaN draws via nanpercentile and has no check on their share.
- Protocol: "Fewer than 150 pairs in 2016–2024 (session 3 had 241): stop and report; no classification." Code: run has no such check; its only pair-count check is len(P2) >= 10.

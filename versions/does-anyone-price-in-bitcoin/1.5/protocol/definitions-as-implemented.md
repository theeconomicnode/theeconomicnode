# Study #1: definitions as implemented

This note records how the frozen analysis code defines each measure. The protocol and the code are unchanged and the findings are unchanged. It was written after publication to help anyone recomputing the numbers (December 23, 2026).

## Measures and shapes
- Main bitcoin measure: sum of `LEVELS_MAIN` (`btc_round_100000000` to `btc_round_10000`); extended adds `btc_round_1000` (`total()`, study01_tests.py).
- Dollar share: `(usd_near - usd_bg / 2) / n`.
- T1 pools all four shapes. T2, T3, T5, T6 use `{'simple'}`; T4 uses `batch` and `simple`. T5 uses extended.
- Y_frozen (`main()`, study01_a2.py): simple, small, all days, main measure; the first year from which D > B (point estimates) in every later year in the file (`persistent_start`).
- A2 primary: simple, small, main.
- A1 uses T5's group and measure.

## Resampling and intervals
- `boot()`: `DRAWS = 10000` samples of a year's calm days with replacement, each the size of the calm set; interval from `np.percentile` at 2.5 and 97.5 of (D − B) per draw.
- `analyse()` creates `np.random.default_rng(rng_seed)`, `SEED = 20261209`, once per call.
- "Dollars ahead": lower end above 0; "bitcoin ahead": upper end below 0; else "tied".
- Calm: `r <= threshold` (`CALM = 0.03`, `VERY_CALM = 0.02`), r = `math.log(hi / lo)` (`kraken()`).
- Strata: `lo < r <= hi`, with r = 0 added to the first.

## Denominators and empty groups
- Shares are summed counts over summed `n` (`shares()`, `pooled()`).
- Empty cells read as 0 (`load()`).
- `shares()` returns `None` when `n == 0`; such a year counts as not ahead in Y_frozen.
- A2 uses a day only if it has a scan row and a Kraken range. Identifiable: `MIN_DAYS = 20` calm days.
- T2–T6 and A1 years end at `min(December 31, last day in file)` (`year_span()`). T1 uses 2025 and 2026-01-01 to 2026-12-07.

## Descriptive results
- `yearly.csv`: rows with `n` > 0 only.
- T5 and A1 means are unweighted: sum of yearly shares / 5 (/ 4 for 2016–2019).
- A1b(i): 1 July–30 September 2015 totals are subtracted from 2015 before its share is computed.
- Composition ratio: B calm / B all days with a Kraken range, same year.

## Decision rule and classification
- T2, T3, T6 use strict `>` in every listed year; T5 uses `m_late < m_early`. No rounding.
- Outcome: `if/elif` chain over T2, T3, T5 only.
- A1: allowed if `m_late < e_i` and `m_late < e_ii`.
- `classify()`: C4 if fewer than 3 identifiable years are ≥ 2020; C1 if Y_calm equals Y_frozen; C2 if earlier; otherwise C3.
- Composition flag: ratio outside 0.8 to 1.25 in `len(flagged) > len(ident) / 3` years.

## Differences between protocol text and code
- A2 §5: "Y_frozen: the crossover year that T1 to T6 report, exactly as frozen." Code docstring: "Y_frozen is computed from the same group and measures on all days".
- T1: "Both files' SHA-256 values are compared before T1". study01_tests.py does not read or compare price files.

# Protocol P160h: horizon profile of the 2019 power-law line (#160 follow-up)

Frozen by git commit with study160h.py on December 12, 2026, before it was run. The Bitcoin timestamp will follow from the founder's PC, because stamping is blocked from the agent container. Written by Claude (research lead). Founder decision December 12, 2026, 22:16Z: "the horizon profile should be frozen as a post-exploration follow-up, not presented as an independent confirmatory result."

**Status: post-exploration follow-up, not independent confirmation.** Exploration session 1 (explore/p160/01-session-01-horizons.md) already computed these horizons on the same prices. Freezing now fixes what is reported and how strength is judged. It cannot make the horizon pattern out of sample, and the page must say so. The frozen P160 verdict (12 and 24 months, "consistent") is unchanged and not re-decided here.

**Model.** The model is someone else's published model: H. Burger (2019), log10 P = −17.01593313 + 5.84509376 · log10(days since January 3, 2009). Its parameters are used exactly as published.

**Data.** data/prices/price_close.json, sha256 95c8d6aa…ca75. This is the same file as the P160 confirmatory run. Scoring runs from month-end origins starting January 2020; targets fall on or before December 8, 2026.

**Horizons.** All five horizons examined in session 1 are reported: 6, 12, 24, 36 and 48 months. None is dropped.

**Benchmarks.** Both benchmarks are fixed at each origin:
- the no-change forecast (naive);
- a random walk with the drift of the prior four years.

Loss is the absolute log10 error.

**Reported for each horizon:**
1. Mean error for each model.
2. Share of origins where the 2019 line beat each benchmark.
3. Mean loss difference, with a 95% moving-block bootstrap interval (block = h origins, 10,000 draws, seed 20261212).
4. Effective independent periods: floor(months from the first origin to the last target ÷ h).
5. Non-overlapping subsets: origins spaced h months apart, for every offset, and the share of subsets that agree in direction with the full result.
6. A strength label, fixed now:
   - **clear:** the interval excludes zero and there are at least 3 effective periods;
   - **suggestive:** the interval excludes zero but there are 2 or fewer effective periods, OR the interval includes zero but at least 80% of the non-overlapping subsets agree;
   - **not clear:** anything else.

**Profile.** This step describes the pattern; it is not a test. The advantage over the naive forecast (naive error minus line error) is computed at each horizon. "Rises with horizon" is reported if the Spearman ρ across the five horizons is ≥ 0.9, which allows one adjacent swap.

**Benchmark interpretation (descriptive, not causal).** Mean error of the line and of the naive forecast is computed for:
- 2014–19 origins with targets through 2019 (in sample for the 2019 line, so they flatter it);
- 2020+ origins.

The ratio after/before is reported for each. The page may say that the line's error stayed broadly similar while the benchmark's error fell. It may not say why.

**Refitted line (exploratory only).** A line refitted on all data up to each origin is reported in a separate column. It is never part of a verdict. It overlaps with existing work on power-law deceleration.

**Wording rules.**
- Win shares at 36 and 48 months (overlapping windows, 2 or fewer effective periods) are never described as strong statistical confirmation.
- The 6-month result is reported plainly as part of the answer.
- TEN evaluates historical forecast performance and issues no forecast or price target.
- Any projection appears only as "if the fitted trend continued", with uncertainty.

**Validated before freezing** on synthetic prices:
- prices on the line: the line wins, "rises with horizon" is true, and the long horizons are labelled "suggestive" only;
- a random walk away from the line: the benchmark wins.

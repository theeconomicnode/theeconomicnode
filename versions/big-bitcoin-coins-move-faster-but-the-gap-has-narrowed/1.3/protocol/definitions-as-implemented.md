# Definitions as implemented: study 9

This note records how the frozen analysis code defines each measure. The protocol and the code are unchanged and the findings are unchanged. It was written after publication to help anyone recomputing the numbers (December 23, 2026).

`S` = scan2_studies.py `study9`; `C` = study009c.py.

## Measures and bands
1. `S`: b1–b8 indexed 1–8; b0 excluded.
2. `S` V = (spent_sats summed over 2014–2025 ÷ 12) ÷ mean of the twelve yearly mean stocks. Yearly mean stock = mean end-of-day stock over days with a table row. No 365.25.
3. `S` A = Σ spent_age_blocks ÷ Σ spent_n, pooled over 2014–2025, ÷ 144 (count weighted).
4. `C` turnover = 365.25 × Σ spent_sats ÷ Σ end-of-day stock over every calendar day of the period's months (`turnover`); day loop stops at 2026-12-08.
5. `C` `age_days` = Σ age blocks ÷ Σ spent_n ÷ 144.

## Resampling and intervals
6. `C`: `random.Random(SEED)`, `B, SEED, BLOCK = 1000, 9, 3`.
7. `resample`: consecutive 3-month chunks from the period's first month (last may be shorter), drawn with replacement via `rng.choice`.
8. Monthly stock-day sums stay fixed; not recomputed from resampled flows.
9. Draw order: H1 full period; then H2 eras 1, 2, 3 per iteration. 2026 not resampled.
10. `ci` drops NaN, sorts, returns `xs[int(0.025*n)]` and `xs[int(0.975*n)-1]`; no interpolation.
11. `S` draws no random numbers.

## Denominators and empty groups
12. `S` visits only days with rows; missing cells are 0.
13. `S`: V or A is None for zero stock or no spent coins.
14. `S` negative check: per row-day, bands b1–b8, cumulative created_n − spent_n < 0.
15. `S` T0 = final b0–b8 stock ÷ `issued_sats(979414)` (heights 0 to 979,414 inclusive); pass if 0.999 ≤ ratio ≤ 1.0 and no negative days.
16. `C`: NaN if stock sum ≤ 0 or no coins spent.

## Descriptive results
17. `S` Spearman averages tied ranks; `C` ranks by sort order, no tie averaging.
18. `C` `slope_ratio` = exp(7 × OLS slope of ln turnover on 1–8).
19. `C` `ex10k`: (b8 spent − 10,000+ spent) ÷ (b8 stock-days − K10); "KU" removes the largest stock, "KL" the other. No positivity check on the remainder.
20. `C` H4 ratio = 2026 b8 ÷ era 2 b8 turnover, both including 10,000+ coins.

## Decision rule
21. `S` `cls` (H1 sign −1, H2 +1): "supported" if sign×ρ ≥ 0.8, "partial" if > 0.4, else "not supported"; "not run" if T0 fails.
22. `C` H1: lower `ci` bound of b8/b1 ≥ 2.0 AND point ρ ≥ 0.7.
23. `C` H2: max÷min of era ratios taken within each resample; supported if `ci` lower bound ≥ 2.0.
24. `C` H3: "supported" if rmin ≥ 0.5, else "not supported" if rmax < 0.5, else "unresolved by bounds"; rmin from KU, rmax from KL.
25. `C` H4 supported if ratio ≤ 0.5.

## Differences between protocol text and code
- COMMON.md: "with the seed in the script (20261209)". Code: `random.Random(SEED + 9)`, unused.
- protocol.md: "in dollar-equivalent bands". Code: no such bands; `by_year` only.
- P009c-protocol.md: "If even the other bound gives < 50%: not supported." Code: `'supported' if rmin >= 0.5 else ('not supported' if rmax < 0.5 ...`. README: "a labelling error in the frozen code".

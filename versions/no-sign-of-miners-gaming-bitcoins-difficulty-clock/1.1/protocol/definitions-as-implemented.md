# F19 definitions as implemented (all citations: code/studyf19.py)

This note records how the frozen analysis code defines each measure. The protocol and the code are unchanged and the findings are unchanged. It was written after publication to help anyone recomputing the numbers (December 23, 2026).

## Windows and periods
1. Period e = height // 2016. The confirmation run uses even e from 16 to 484; the exploration run uses odd e (`run`, FIRST = 16, LAST = 485).
2. Each period uses 2,017 raw header times (heights e*2016 to e*2016+2016), not median time past (`run`, `load`).
3. Window k (k = 0 to 13, zero-based) is `t[(k+1)*144] - t[k*144]`, floored at 1 second, then natural log (`period_stats`). The first interval is `t[1]-t[0]`. Window 13 ends at the next period's first block.
4. End excess = ln window 13 minus an ordinary least squares line through ln windows 8 to 12, evaluated at k = 13. Placebo = ln window 6 minus the line through windows 1 to 5, evaluated at k = 6 (`period_stats`, `line_at`). D1 = end excess minus placebo, in log units.

## Resampling and intervals
5. Bootstrap resamples periods with replacement: `NBOOT = 10000`, `random.Random(SEED)`, `SEED = 19` (`boot`, `run`).
6. The interval is the sorted means at index `int(0.025*NBOOT)` and `int(0.975*NBOOT) - 1` (250 and 9749, from zero).
7. One random stream is shared, used in order for D1, D2, then the last-12 interval.
8. H2: h = 2015. `span = t[h] - t[0]`; `ratio = min(4.0, max(0.25, 1209600.0/span))`, or 4.0 if span <= 0. S = ((t[h]-t[h-1]) - (t[h+1]-t[h])/ratio)/2. Placebo = mean of ((t[j]-t[j-1]) - (t[j+1]-t[j]))/2 for j = 1 to 2013, unscaled. D2 = S minus placebo (`period_stats`).

## Denominators and empty groups
9. Estimates are plain means over all periods in the half; the H2 placebo divides by the count of j values in item 8.
10. `sd_per_period` uses n−1 (`run`).
11. Era means divide by the periods in that era; an era appears only if a period falls in it (`run`).

## Descriptive results
12. Era uses the period's first height, `e*2016`, against cutoffs 0, 225000, 500000, 700000 (`era`). Eras get means only, no bootstrap interval.
13. Last-12 measure D12 = [ln(mean of last 12 intervals) − ln(mean of the 132 intervals before them in window 13)] minus the same for window 6, each difference floored at 1 second (`period_stats`). Only the overall mean gets a bootstrap interval.
14. Phase profile: line fitted to ln windows 0 to 13; residuals averaged over periods (`period_stats`, `run`).
15. `estimate_pct_time` = 100 × (exp(H1 estimate) − 1); `per_period` values are rounded to 6 decimals (`run`).

## Decision rule
16. `H1_MIN = math.log(1.05)`, `H2_MIN = 600.0`. 'supported' if estimate >= threshold and lower > 0; else 'ruled out' if upper < threshold; else 'inconclusive' (`label`).

## Differences between protocol text and code
- Protocol section 4: "minus the same quantity averaged over the period's other blocks." Code (`period_stats`): `range(1, h - 1)`, which omits blocks 0, 2014 and 2015.

# Protocol P160: #160 "The power law, tested" (claim check, research note)

Frozen with study160.py (hashes in MANIFEST.txt). Written December 9, 2026, by Claude (research lead). Model reviews follow the Methods tab: out of sample, point in time, against simple benchmarks, power stated, no price targets.

**Claim scored.** The power law as published in 2019 (H. Burger, "Bitcoin's natural long-term power-law corridor of growth"): log10(price) = −17.01593313 + 5.84509376 · log10(days), days since 3 January 2009 (genesis; 1 January 2009 as sensitivity). Parameters are taken as published and never refitted.

**Data.** price_close.json (daily close, sha256 95c8d6aa…ca75 for the confirmatory run). Scoring period: 2020-01-01 to 2026-12-08, the first full year after publication. Everything before 2020 is used only to set the benchmarks and the band, as an investor could have done on 31 December 2019.

**Benchmarks (all frozen at 2019-12-31 or at each forecast origin).** Naive (last price); random walk with drift (mean log return of the prior four years); exponential trend (log price linear in time, fitted on pre-2020 data).

**Forecasts.** From every month-end origin in the scoring period, horizons 12 and 24 months; loss = absolute log10 error.

**Band.** The 5th–95th percentile of the model's pre-2020 residuals. Share of scoring days inside it (90% expected if the model held as before).

**Inference.** Mean loss difference (power law minus each benchmark) with a moving-block bootstrap (block = horizon in months, 10,000 draws). Overlapping forecasts make the effective sample small; the page states the number of origins and the interval widths.

**Outcome classes.**
| Class | Condition | The page may say |
|---|---|---|
| Consistent | Power law has the lowest mean loss at both horizons and ≥ 80% of days inside the band | Since publication, the model as published has tracked prices better than simple benchmarks |
| Inconsistent | Power law loses to the naive forecast at both horizons with intervals excluding zero, or < 50% of days inside the band | Since publication, the model as published has not held up |
| Not sufficiently informative | Anything else, or fewer than 24 origins per horizon | Seven years is too short to tell |

**Validated before freezing** on synthetic prices that follow the model (→ consistent) and that do not (→ inconsistent).

**Cited, not redone.** Walk-forward tests from many cutoffs: Baquero and Menezes (arXiv 2605.21316, 2026); one headline number of theirs reproduced in a replication box (exploratory).

**Wording.** No targets or projections beyond "if the fitted trend continued"; not financial advice.

**Freshness update.** At publishing, rerun with --end-day at the last complete week; outcome class reported from the confirmatory run; the update adds the extra months.

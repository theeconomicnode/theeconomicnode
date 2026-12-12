# Study #160: technical-artefact review (after the frozen run)

Date 2026-12-11. Reviewer: Claude (research lead). Frozen run: gates/study-160/results160.json (TEST-LOG.md), code study160.py 3685e958…fd31, price file 95c8d6aa…ca75. Outcome as produced: **consistent with the published model** (lowest MAE at 12 and 24 months; 92.3% of days in band, rule ≥80%). Checks below are exploratory, after the run; they cannot change the outcome class. No other protocol reads this price file in a way these looks could contaminate.

| # | Artefact or question | Check | Result | Page wording required |
|---|---|---|---|---|
| A1 | Package reproduces the frozen run | code/rebuild.py on the same file | tests.json identical to results160.json primary | none |
| A2 | Scoring-window dependence (the crash came in the last weeks) | Frozen code, --end-day 2024-12-31 and 2025-12-31 (gates/study-160/explore-end-*.json) | End 2025: 96.7% in band; 12-month PL−naive −0.124 [−0.196, −0.004], i.e. the edge over "no change" WAS statistically clear through 2025 and stopped being so once 2026 forecasts were scored. End 2024: −0.130 [−0.221, +0.016] (not clear). 24-month edge over naive never clear; over drift clear in all three windows | Say the result depends on the window; say the edge over "no change" was clearer before the 2026 fall. Do NOT report the 2025 window as a result: it was not the frozen window |
| A3 | Dependence of overlapping forecasts | Frozen moving-block bootstrap, block = horizon | 71 and 59 origins carry roughly 6–7 and 3 independent years | Limitation: far less independent evidence than the origin counts suggest |
| A4 | Band is one-sided in practice | By year (outputs/by_year.csv) | All 7.7% of out-of-band days are below; none above. 78% of scored days below the line | State "below" explicitly; a symmetric reading of "92% in band" would hide it |
| A5 | "Lowest in the record" | Daily residuals from 2010-08-16 | −0.657 on 2026-12-05; previous low −0.612 on 2010-10-06 | Always "in our price record, which starts in August 2010"; never "ever" or "since 2010" unqualified. Burger's 2010 support-line breach falls in the record but his support intercept is unpublished, so no comparison with it |
| A6 | Forecasts from 2025 origins | by_origin_year.csv | PL 0.376 vs naive 0.153: the worst year for the formula | Report alongside its best years (2023–24) |
| A7 | Origin date (genesis vs 1 Jan 2009) | Frozen sensitivity | Within 0.001 | Technical summary only |
| A8 | Price source | Bitview vs exchange closes | Differences of a few percent on a log scale of ~0.6 do not change any class | Data README |
| A9 | "Law" wording | Page | The page explains the mathematical meaning and that the fit has no mechanism | Keep; no claim that it is "disproved" or "proved" |

## Conclusion

The class "consistent" stands as produced. The honest reading is narrow: better average forecasts than simple rules, by a margin indistinguishable from luck over the frozen window, a band that held overall but was left (below) at the end, and a December 2026 price at the furthest below the line in our record. Headline must follow that: "not broken by our test, but under the most strain in our price record". A2 must appear on the page as a window-dependence caveat.

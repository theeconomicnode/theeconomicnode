# Study #1: our response to every review finding

Each file below is reproduced from our research records. Fixed means the page or package changed; rejected gives the reason; limitation means it is stated on the page.

## Study #1: responses to the AI red team (06-red-team.md)

Date: 2026-12-10. No finding changes a frozen test result or the outcome ("Confirmed, narrower"). All page changes are in `preview/study-01-pre-review.html` (same day).

| # | Severity | Response |
|---|---|---|
| 1 | blocker | **Fixed.** "Increasingly / more and more in dollars" removed everywhere. The page now says dollars lead because bitcoin rounding fell, and the dollar share stayed roughly level (2–5%). Added as a second "surprising" point. |
| 2 | blocker | **Fixed as a limitation, with a design item.** New "relative against absolute" paragraph; size chart caption and FAQ caveated; novelty for the size pattern downgraded; counterargument section names the fixed sat step as untested. Third-scan design item: bitcoin rounding relative to amount (significant digits) and BTC-denominated size classes (noted in the ledger, Q-list). Not identifiable from scan 2. |
| 3 | major | **Fixed.** "Mostly round in bitcoin" replaced: "far more often round in bitcoin than in dollars … most are round in neither". |
| 4 | major | **Fixed.** Lede now reads "among outputs worth under $100 in simple transactions … (net of chance)". |
| 5 | major | **Fixed.** "Fewer, not none" wording in all three places. |
| 6 | major | **Fixed.** "Barely moved" replaced with the rise (1.9% to 2.8%); "confirms" changed to "consistent with", plus the mix-of-activity caveat. RUN-LOG Run 2 entry left as written (append-only log); this response supersedes its "barely moves" phrase. |
| 7 | major | **Fixed.** Both-directions bias list; "net direction is not known". |
| 8 | major | **Fixed as a limitation** ("An output can count in both units"). Exploratory price-distance check deferred to the third-scan design (output-level exclusion), not run on scan 2 to avoid post-hoc analysis on the confirmation data. |
| 9 | major | **Fixed.** "For good / lasting" removed; I4 sentence beside every crossover statement; 2020 difference and the 2023–24 tension stated; "may have led from 2020" sentence added. |
| 10 | major | **Fixed.** Pre-registered and exploratory checks labelled separately; 10,000-sat decline marked descriptive (16.24% vs 2.99%). |
| 11 | major | **Fixed.** "No result here shows that goods or services are priced in dollars" added in two places; batch wording neutral; FAQ and lede no longer claim intent. |
| 12 | major | **Fixed.** Token cause stated as unidentifiable; shading on 2023 only; 2024 explanations listed as hypotheses. |
| 13 | major | **Fixed.** Price row names the source: Bitview daily USD close (the file is in Bitview's API format and starts 2010-08-16 at $0.07, before Kraken existed), one per UTC day, file hash; calm days from Kraken (second source); thin early Kraken days disclosed. Bitview's underlying method to be documented in the materials. |
| 14 | major | **Fixed.** FAQ now says numbers come from one frozen run; weekly check only flags reassessment. |
| 15 | minor | Fixed. |
| 16 | minor | Fixed (T4 batch 2026 and T6 2026 added). |
| 17 | minor | Fixed (partial labels throughout; calm days to Dec 8). |
| 18 | minor | Fixed (coinbase exclusion, "not a consolidation", start date Aug 16 2010, citation range). |
| 19 | minor | Fixed. |
| 20 | minor | Fixed (assumption stated). |
| 21 | minor | Fixed ("How uncertain is this?" with the 1.93 ratio and the dollar-set asymmetry). |
| 22 | minor | Fixed (implementation-choices paragraph; very calm 2021/2023 noted). |
| 23 | minor | Fixed ("influential advocacy essay"; BitMEX "as reported in contemporaneous summaries"). |
| 24 | minor | **Checked: no problem.** Protocol ledger: block 979,441 at 2026-12-09 15:59 UTC, block 979,463 at 2026-12-09 19:38 UTC, both before Run 1 (2026-12-10 11:16 UTC). Page now cites block heights and times. |
| 25 | minor | Fixed (fee-deduction and CoinJoin named; pooled-shapes exploratory row added, recomputed from yearly.csv: 22.08% vs 6.78%; 2025 3.66% vs 2.34%; 2026 2.63% vs 1.65%). |

## Study #1: responses to outside AI review round 1

Review: reviews/results/study-01-r1/review.md (gpt-6.2-sol, request sha256 1b6a9c38…46fb, Dec 10 2026). AI review, not peer review. Verdict given: "only in narrower form". No finding changes a frozen test result. Page changes in `preview/study-01-pre-review.html`.

| # | Sev. | Response |
|---|---|---|
| 1 | major | **Fixed / documented.** The pre-T1 price-file check is recorded in RUN-LOG Run 1 (price_close.json sha256 95c8d6aa…ca75 equals the hash recorded in the decision log on Dec 9); the page now states it. Wording changed to "before the second scan's outputs were opened", and says that the first scan's results were already known and disclosed. Timestamp proofs: public protocol ledger (blocks 979,441 / 979,463). Gate satisfied, so no Stopped. |
| 2 | major | **Fixed (disclosed).** The amendment's population is all shapes (under $100). Our code used simple as primary (committed in 1de73b6 before the data was read; RUN-LOG interpretation 4) but this is not in the frozen text. The page now says so and reports both: all shapes except consolidations gives Y_frozen 2025, Y_calm 2025, no flag → C1, same as simple. The all-days dating rule (first year with D>B in every later year) is the code's reading of "the crossover year that T1–T6 report"; disclosed as such. |
| 3 | major | **Fixed.** Full calm table 2014–2026 on the page with days, 3-decimal shares, intervals, status and composition ratios; flag stated as "did not trigger"; the ten missing 2014 Kraken dates disclosed; very-calm and strata tables listed as release items. |
| 4 | minor | **Fixed.** Calm table now at 3 decimals (2025 B = 1.955%). Annual T5 values are in the chart's data table/CSV. |
| 5 | minor | **Fixed.** Exact log-width ratio 1.933 stated (3.82%); token row 8.67% with 343/365 pro-rating and exact 2022 count. Artefact review corrected. |
| 6 | major | **Fixed.** "Roughly level" removed. Page gives the long-window change (dollar mean 2.75%→3.50%; 10,000-sat 16.24%→2.99%) and the 2024→25 step (dollars +2.28, bitcoin −0.72). No causal claim. |
| 7 | major | **Fixed.** Lede describes measured rounding with both thresholds and "not what anything is priced in"; stage account framed as a hypothesis the study can't test; "pricing in neither currency" stated; large-output interpretation removed from key findings and FAQ. Title kept as the study question. |
| 8 | major | **Fixed.** A1 described as calendar exclusions; A2 as an association with daily range; the counterfactual "dollars may have led from 2020" removed; inscriptions/tokens kept as candidates. |
| 9 | major | **Fixed.** Shape described as a structural class, not a payment or entity label; payer FAQ reworded; CoinJoin statement qualified. |
| 10 | major | **Fixed.** Change can enter either numerator or the background; token row described as a conditional sensitivity, not a bound; service conventions listed. |
| 11 | major | **Accepted for release.** Materials list now includes the daily aggregate table, price and Kraken files, scan and test code, chart build, rerun manifest and log, all pinned. The listed code checks (shape precedence, UTC joins, bands, A1 dates, A2 bootstrap) are covered by the released code and replication manifest. |
| 12 | minor | **Fixed.** Cutoffs tied (Dec 7 T1, Dec 8 A2, Dec 9 main); "no off-chain price data" replaced by "no merchant price or invoice data". |
| 13 | major | **Fixed.** Raw near and background shares table added; net-estimate definition and $0.50 floor stated; protocol's uniform sat baseline reported (doesn't reverse T3; 2026 1,000-sat lead narrows to 0.03 points). Joint tags not in scan 2 → next-scan design. |
| 14 | major | **Fixed as limitation; sensitivities deferred.** The inference from mid/large decline removed. Share below the 10,000-sat grid and an amount-relative test on both sides are not computable from the frozen tables and must not be run on scan-2 data with new code; recorded as next-scan design items. Frozen results unchanged. |
| 15 | major | **Fixed.** "What the numbers generalize to" paragraph (outputs not independent, automated activity, day dependence, what the bootstrap covers, USD vs BTC only). Novelty stays provisional until the three sources are read. |

Could-not-verify items: proofs, rerun and inputs are released with the study (item 11).

## Study #1: responses to outside AI review round 2

Review: reviews/results/study-01-r2/review.md (gpt-6.2-sol). Verdict given: "Not ready". Round-1 fix check: 1 resolved, 14 partly resolved. No finding changes a frozen test result.

| # | Response |
|---|---|
| 1 T1 gate | **Fixed.** Full price-file hash now on the page (both scans used the same file), with the Dec 9 decision-log record and RUN-LOG; the page now says timestamps show when documents existed, not when results were viewed. Proofs: public protocol ledger. Gate satisfied, so no Stopped. |
| 2 A2 spec | **Fixed (labelled).** The status box now says 2025/C1 is the result "under our implementation", with the population and dating rule disclosed. The pooled population excludes consolidations (as all T2–T6 do); full pooled calm results are in run-a2/results.json and go in the release. 2014 coverage: 355 days; 2014 is bitcoin-ahead by about 28 points, so the first-full-year rule can't change the crossover year (stated on the page). No re-run (single-run rule). |
| 3 chart rounding | **Fixed.** Chart, table and CSV values now computed from integer counts (2025 mid 1,000-sat = 8.436%). |
| 4 sensitivity docs | **Fixed / release.** Unsupported A1 explanation removed; exact cap 60,020,166 and 343/365 stated; per-year inputs in the release. |
| 5 headline / crossover | **Partly fixed; title kept.** "Not because dollar rounding grew" removed; long-window vs 2024–25 step distinguished. **Title kept** as the study's registered question ("Does anyone price in bitcoin?"), a deliberate editorial choice (reader's-question rule, Dec 10). The lede, finding sentence and FAQ answer it strictly in terms of rounding and say that pricing is not shown. Founder decides. |
| 6 A1/A2 explanations | **Fixed.** Inscriptions "may" inflate; early-activity caveat on the chart; the 2024 volatility claim is now "explains at most part". |
| 7 terminology | **Fixed.** Chart title "among small outputs"; change described as an output; "eligible outputs"; Lightning reworded (funding and settlement transactions appear on chain). |
| 8 token "bound" | **Fixed.** Renamed "denominator sensitivity" everywhere; artefact review correction appended. |
| 9 code release | **At publication.** The study package (pinned code, daily aggregates, rerun manifest and log) ships in the publication PR, and release_check/rebuild_check must pass before merge. The reviewer saw summaries only, by design of the bundle. |
| 10 dates | **Fixed.** Partial-year flag in the CSV; dollar range dated "since 2014". |
| 11 comparability | **Fixed.** Overlap-cancellation claim removed; grid eligibility separated from the amount distribution; 10,000 sats given at an explicit $100,000 price; 1,000-sat measure noted as unaffected by the grid exclusion. Further sensitivities need a new scan (design items). |
| 12 uncertainty / novelty | **Fixed.** Bootstrap limitation and "tied ≠ equal" stated; priority claim removed ("no priority claim until the sources are read"). |

Reader-facing edit directions 1–10: applied where consistent with the above (2–9 applied; 1 declined as above; 10 applied by naming the 10,000-sat comparison).

## Release check warnings

- **Privacy and leaks, protocol/protocol.md, 64-hex string.** It is the SHA-256 of the first scan's daily baseline file (`uoa_daily.csv`), quoted in the frozen protocol so that test T1 could be checked. It is a file hash, not a transaction id, block hash or key. The protocol is timestamped and cannot be edited.
- **Freshness: no freshness block.** Version 1.0 publishes with data through December 9, 2026, within a week of publication. The weekly freshness block (rerun of the frozen tests on refreshed daily tables) is added in a follow-up pull request once the weekly refresh produces this table; it never changes published results, only flags the study for reassessment.

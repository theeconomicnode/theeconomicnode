# P016c: #16 confirmation of the age decomposition of value-weighted spending velocity (frozen Dec 12, 2026)

Design follows the founder's decisions of 22:47Z on session 5 (explore/p016/05-session-05-fullchain-agestd.md). Founder approved 22:53Z in principle with two clarifications (H3 outcome rules; H1 ratio under resampling), both added below; hypotheses, windows and thresholds unchanged; 2026 stays descriptive; the 2027 H1 prospective check stays separate. Coins (UTXOs), not people. Nothing here identifies an address or an operator.

## Claim under test (founder's wording)
"For the existing stock, the fall in value-weighted spending velocity is largely accounted for by its changing age composition; at a fixed age mix, the measured value velocity has not fallen [materially]." It is NOT a claim that Bitcoin's overall economic circulation is unchanged: same-quarter create-and-spend is outside the measure, and on-chain coin movement is not economic transfer (internal wallet moves and change included). The count result (small coins of a given age move more than in 2013–16) is a co-equal part of the result, not a footnote.

## What is and is not new to us
Every coin is in the full-chain files, so there is no untouched slice of history.
- **Seen in exploration (session 5):** yearly actual, ageing-only, fixed-mix and residual values for 2012–2026 under the primary specification, by count and value and by size class. So H1–H3 are not blind. This test fixes definitions, windows, decision rules and the sensitivity grid in advance, adds intervals, and computes the 26 alternative specifications nobody has computed.
- **2026 is NOT held out:** session 5 tabulated it. It is recomputed and reported descriptively. A genuinely held-out check needs data after block 979,718 (see "Prospective check").

## Data
data/p016/fullchain-979718 (validated in explore/p016/04): cohort_created.csv.gz sha256 8918e7c3…16cc, cohort_spent.csv.gz f67be8df…be2, bin_times.csv 9433a03e…c4. Creation dated to the start of its 1,000-block bin (data trap T8), spending to its month.

## Measure (unchanged from session 5)
Each quarter Q: velocity = 4 × (amount spent during Q from coins existing at Q start) ÷ (that stock), by age band. Last quarter scaled to the days observed. Decomposition with base-period hazards H and base age mix: actual A; ageing-only M (this quarter's age mix × H); fixed-mix F (base mix × this quarter's hazards); residual R = A − M. Window figure = mean of its quarters. Value-weighted (sats) is primary; count-weighted is H3.

## Primary specification
Coins ≥ 1,000 sats; age bands <1q, 2–3q, 1–2y, 2–4y, 4–8y, 8y+; base 2013–16; early window 2016–17; late window 2023–25 (complete years). A band holding under 0.5% of base stock borrows the next younger band's hazard (8y+ in the primary base).

## Hypotheses and decision rules (fixed now)
- **H1 (value, primary):** share of the early→late fall in actual value velocity that ageing alone predicts = (M_early − M_late) ÷ (A_early − A_late). Supported ("largely accounted for") if the lower 95% bound ≥ 0.5; not supported if the upper bound < 0.5; otherwise unresolved. Robust if the point share ≥ 0.5 in at least 18 of 27 grid specifications.
- **H2 (value, fixed mix):** F_late ÷ F_early. "No material fall" supported if the lower 95% bound ≥ 0.75; "material fall" if the upper bound < 0.75; otherwise unresolved. Also reported: F_late ÷ F(2020–22). Robust if the ratio ≥ 0.75 in at least 18 of 27 specifications.
- **H3 (count, co-equal):** two conditions. (a) Count residual R_late ≥ 0.05. (b) Concentration: the small-coin (<0.01 BTC) residual minus the larger of the 0.01–1 BTC and 1+ BTC residuals ≥ 0.05; this gap is bootstrapped directly, on resamples aligned across size classes (same quarters). **Supported:** both lower 95% bounds ≥ 0.05. **Not supported:** either condition affirmatively contradicted (its upper 95% bound < 0.05). **Unresolved:** otherwise (failure to establish concentration is not evidence against it). Each condition's status (pass / contradicted / not established) is reported.

## Sensitivity grid (27 specifications, value, point estimates)
Age bands {primary 6; coarse <1y,1–2,2–4,4–8,8+; alternative <6m,6–12m,1–3y,3–5y,5–8y,8+} × minimum size {≥1,000 sats; ≥10,000 sats; all coins} × base {2013–16; 2012–15; 2014–17}. Also reported: H1 with early window 2015–17.

## Intervals
Circular moving-block bootstrap of quarters (blocks of 2) within base, early and late windows separately; 2,000 resamples; seed 16. All intervals are percentile intervals (2.5th and 97.5th of the 2,000 draws).
**H1 ratio under resampling:** a resample in which the actual early→late fall is zero or negative has no defined share. It is kept (not dropped) and ranked below every defined value, so it can only lower the bound; the number of such resamples is reported. If more than 2.5% of resamples have no fall, the lower bound is undefined (−∞) and H1 cannot be supported. Very large shares from a small positive fall stay in the percentile ranking as they are. They show how much a figure depends on particular quarters. They are not population sampling uncertainty: the data are every coin, and windows are historical periods.

## Materiality bar and detection capability (rule of Dec 11)
- **H1:** "largely" means at least half of the fall. Below half, behaviour at a given age would be at least as important as ageing, and the reading would change.
- **H2:** a 25% fall in fixed-mix velocity is the smallest that would change the reading: a fall that large would mean spending at a given age had changed enough to matter alongside ageing.
- **H3:** 0.05 a year is about 8% of 2023–25 count velocity.
- **Detection:** these are population figures. Interval width comes from quarter-to-quarter variation alone; the synthetic test gives H1 intervals of about ±0.3 around the point. A bar sitting inside a wide interval is a pre-stated "unresolved", not a failure.
- **Disclosure:** the bars were set after the session 5 point estimates were seen (value share about 0.7, fixed-mix ratio about 0.85, count residual about +0.18). They follow from what would change the reading, but the page will say they were not set blind.

## Prospective check (not part of this run; founder decision later)
The same code, unchanged, on an extension of the cohort files past block 979,718, with the late window replaced by 2027 H1. This would be the only genuinely held-out test. It needs an incremental full-chain extension run on the PC (not yet written).

## Outside the test
- Retention curves (count and value, by creation-year cohort and size band, 1/2/4/8 years, right-censored): supporting description, not a condition.
- Small-coin transaction structure and fee regime: a separate track (founder 22:47Z).
- #21 test 2 and #54 rates against stock: exploratory, with an overlap review against #16.

## Caveats fixed in advance
- UTXO age is not holding time.
- Coin movement is not economic transfer.
- Same-quarter cycling is outside the measure.
- Ages are accurate to about a week (T8).
- The base period is a choice; the grid shows how much it matters.
- Transactions and coins, never people.

## Run
`study016c.py` (this folder) runs ONCE after the stamp on the research copy (no PC needed, a few seconds), writing `gates/study-16/p016c-run/results016c.json`. Tested on synthetic data only (constant hazards by age plus a small-coin rise from 2020: H1 and H2 supported, small-coin gap detected).

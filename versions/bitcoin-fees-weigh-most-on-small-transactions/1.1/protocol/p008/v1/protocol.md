# Protocol P08: #8 "Fees as a regressive tax" (research note, confirmation)

Common rules: COMMON.md. Code: `study8()` in scan2_studies.py.

**Question.** How large is the fee burden on small transactions relative to large ones, and how did it change around SegWit, Taproot and the largest fee spikes?

**Data.** econ_fees.csv by UTC day and size class (class from the transaction's outputs ≥ 1,000 sats at the daily close; change included). Fee rate R = Σ fee / Σ value; high-fee share H = (f3 + f4) / n_tx, transactions paying ≥ 1% of value.

**H1.** R_small > R_mid > R_large in each year 2012–2025. Reported as the count of years; "regressive in every year" only if 14 of 14.

**Pre-specified comparisons (descriptive, not causal).** Incidence gap G = H_small − H_large.
- SegWit: 365 days before vs after 2017-08-24.
- Taproot: 365 days before vs after 2021-11-14.
- The three calendar months with the highest mean fee per transaction (USD), at least six months apart: spike month vs the three months before.
Day-resampling bootstrap intervals (2,000 draws). Fee demand moved at the same time as each rule change, so no change is attributed to the rule.

**What the note may say.** The size of the gap and how it moved, with intervals; whether the gap widened in all three spikes. Never "SegWit reduced the burden" as a causal claim.

**Limitations stated on the page.** Change inflates value moved; three size classes only; consolidations pay fees with no payment; batched withdrawals share fees across recipients.

**Freshness tolerance.** Latest-year R ratios small/large within ±25%.

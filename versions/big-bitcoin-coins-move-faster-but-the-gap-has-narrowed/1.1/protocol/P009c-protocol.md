# P009c: #9 v1 frozen test: coin-size turnover by era, with and without 10,000+ BTC coins (frozen Dec 12, 2026)

Design: the founder's specification of 21:25Z (table, H1–H3, two safeguards), plus a held-out 2026 check (H4) proposed by Claude, and the stage B recheck (explore/p009/STAGE-B.md). Coins (UTXOs), not people. Nothing here identifies an address or an operator.

## Approval
Founder approved option A (H1–H4) at 21:40Z. His conditions: thresholds are never changed after results; if H3 is unresolved, nothing further is launched automatically; H4 is a descriptive out-of-exploration check on an incomplete year (to Dec 8), not independent confirmation. Each hypothesis is classified as supported, not supported or unresolved against the rules below. Two safeguards are kept in every output: bootstrap intervals describe sensitivity to particular months, not population sampling uncertainty; turnover measures coin movement, not economic transfers (internal wallet movements and change outputs included). Contribution: stock-normalised, size-specific turnover across historical eras; not the discovery that very large movements can include internal recycling.

## What is and is not new to us (safeguard 2)
Scan 2 covers every coin, so there is no untouched sample of Bitcoin's history to confirm on.
- **Already seen in exploration:** yearly turnover by band for 2014–2025 (session 3) and spending within 100+ BTC by sub-size (session 4). So H1 and H2 are not blind. The test fixes their definitions and decision rules in advance and recomputes them exactly.
- **Not yet computed by anyone:** turnover of 100+ BTC coins without the 10,000+ BTC coins (H3 needs their stock, which no session has calculated). Also any 2026 figure (H4): no session tabulated 2026.
- The page will say this plainly. The 10,000+ BTC episode was found in exploration; the test measures its size and robustness.

## Data
- Scan 2 `econ_coins.csv` (sha256 1983b3a2…bf81, identical to the published package copy). Every coin, daily, bands b1 (1,000–9,999 sats) to b8 (100+ BTC). Stock = cumulative created − spent from the genesis block.
- Full-chain cohort files `data/p016/fullchain-979718/` (validated, explore/p016/04). Used only for coins created at 10,000+ BTC: spending exact by month; stock known only within bounds (creation dated to its 1,000-block bin, spending to its month).
- Periods: 2014–2025 (full), era 1 2014–19, era 2 2020–22, era 3 2023–25, held-out 2026-01-01 to 2026-12-08.

## Measures
- **Primary:** annualised value turnover = 365.25 × BTC spent in the period ÷ (sum of the period's end-of-day stock) per band.
- **Secondary (descriptive):** coin-weighted mean age at spending, days, per band and period, and for 10,000+ BTC coins.
- Intervals: month-block bootstrap (3-month blocks within each period, 1,000 resamples, seed 9). They show how much a figure depends on particular months. They are not sampling from a population (safeguard 1): eras are historical periods, reported as observed differences.

## Hypotheses and decision rules (fixed now)
- **H1 size gradient, 2014–2025:** lower 95% bound of turnover(b8) ÷ turnover(b1) ≥ 2 AND Spearman rank correlation of turnover across b1..b8 ≥ 0.7.
- **H2 era dependence:** the implied top-to-bottom ratio per era (exp of 7 × the slope of ln turnover across b1..b8) differs by a factor ≥ 2 between the highest and lowest era (lower 95% bound of max ÷ min ≥ 2). Adjacent-band inversions per era are reported.
- **H3 extreme-coin sensitivity, era 2:** removing coins created at 10,000+ BTC (their spending and their stock) cuts 100+ BTC turnover by ≥ 50%, using the conservative stock bound (largest possible stock removed).
  - If even the other bound gives < 50%: not supported. If the bounds straddle 50%: "unresolved by bounds". An exact daily scan would then be a separate founder decision, never automatic.
  - Also reported: ex-10,000 era 2 ÷ era 1 turnover. A value of ≤ 1.25 is read as "2020–22 no longer exceptional"; above it, the exception does not rest only on the largest coins.
- **H4 (proposed addition, held-out 2026):** 100+ BTC turnover in 2026 is at most half its era 2 level, i.e. the 2020–22 episode has not returned.

## Materiality bar and detection capability (rule of Dec 11)
- **Meaningful effects:** a factor of 2 for H1 and H2 (the bar of P09 and P009b), half of the turnover for H3, half the era 2 level for H4. Smaller differences would not change how a reader should describe coin-size behaviour.
- **Detection:** these are population counts, not samples. H1 and H2 effects visible in exploration (top-to-bottom ratios of roughly 8× to 100×+) far exceed a factor of 2, so a failure would be informative. H3 is decided by deterministic bounds: its detection limit is the bound width, and "unresolved by bounds" is a pre-stated outcome, not a failure. H4 rests on one partial year and is reported as an observation.

## Outside the test (supplementary only)
- Transaction kind is not in the primary test (founder 21:25Z). P009b's frozen construction result (14× → about 5×) is cited as is.
- Transaction structure of the 2020–22 episode (q009_02) stays untested. Owner explanations (exchange housekeeping, custody migration) stay hypotheses.

## Caveats fixed in advance
Turnover counts every movement of a coin, including an operator's internal transfers and change outputs. It is coin movement, not economic transfer (Coin Metrics, Narayanan et al.; see STAGE-B.md). UTXO age is not holding time. A few operators can dominate the largest bands. Transactions and coins, never people.

## Run
`study009c.py` (this folder) runs ONCE after the stamp on the research copy (no PC needed, ~2 s), writing `gates/study-09/p009c-run/results009c.json`. Tested on synthetic data only.

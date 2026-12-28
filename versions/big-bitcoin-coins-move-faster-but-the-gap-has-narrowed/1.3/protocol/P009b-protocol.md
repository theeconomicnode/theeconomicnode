# P009b: does #9's size gradient survive transaction construction? (frozen protocol, Dec 12, 2026)

Add-on to #9 "Bitcoin's big coins move, its small coins sit" (founder reopened #9 Dec 11 23:19Z for mechanism work). It does not change #9's frozen P09 result. Exploration (q009_01, discovery sample) showed: value-weighted mean age at spending b1 88 days vs b8 7 days (2014-2025); holding the construction mix fixed shrinks the ratio from about 13 to about 5; the gradient persists inside every class except batches; within simple one-input sends it reversed in 2024-2025.

## Data (confirmation, untouched)
Every non-coinbase transaction OUTSIDE the 1-in-100 discovery sample, blocks 276,000-931,000, months 2014-01 to 2025-12 (p009b_scan.py). Inputs >= 1,000 sats with known creation height. Nothing from these transactions has been looked at.

## Measures
Value-weighted mean age at spending (days = blocks/144) by size band b1 (1,000-9,999 sats) ... b8 (>= 100 BTC). Construction classes as q068_03/q009_01. Composition-standardised mean age per band = sum over classes of (pooled 2014-2025 value share of the class across all bands) x (band's mean age in that class), renormalised over classes present. R = b1 / b8.

## Hypotheses (fixed now)
- H1 survives construction: lower 95% bound of the standardised R >= 2.0 AND Spearman rank correlation of standardised mean age across b1..b8 <= -0.7.
- H2 survives within simple sends: lower 95% bound of R within simple1 (1 input, 1-2 outputs) >= 2.0.
- H3 weakening (descriptive-confirmatory): upper 95% bound of R_std(2023-2025) / R_std(2014-2022) < 0.5.
Uncertainty: month block bootstrap, 1,000 resamples, seed 9 (all quantities recomputed per resample, including the class mix).
Outcome: raw R < 2 -> "no meaningful size gradient in age at spending"; H1 and H2 -> "gradient survives construction"; one of them -> "partly construction"; neither -> "mostly construction". H3 reported separately.

## Materiality bar and detection capability (rule of Dec 11)
Meaningful: a factor of 2 in mean age at spending between the smallest and largest band, within comparable transactions. Below that, size would not be a useful description of how coins are used. Detection: the confirmation data are about 99 times the exploration sample, whose own estimates (standardised R about 5) already exceed the bar by a wide margin; month bootstrap intervals on 144 months will resolve a factor of 2 comfortably. A failure of H1/H2 will therefore be informative, not "could not tell".

## Caveats fixed in advance
Mean age at spending is the spent side only; turnover (flow / stock) is #9's published measure, and exact stock by size over time will come from #16's full-chain scan. Transactions, not people: a few operators (exchanges, custodians) can dominate the largest bands. UTXO age is not holding time. No address or entity is identified.

## Run
pc/p009b-run.sh: checks the frozen code against the manifest, collects (restartable), runs study009b.py ONCE, pushes gates/study-09/p009b-run/results009b.json + RUN.json.

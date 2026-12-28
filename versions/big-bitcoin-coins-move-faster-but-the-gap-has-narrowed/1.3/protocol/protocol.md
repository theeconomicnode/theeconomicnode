# Protocol P09: #9 "Bitcoin's banknotes" (confirmation)

Common rules: COMMON.md. Code: `study9()` in scan2_studies.py.

**Question.** Do small coins circulate and large coins sit, like small and large banknotes?

**Data.** econ_coins.csv by UTC day and sats band (b0 < 1,000 sats … b8 ≥ 100 BTC): created_n, created_sats, spent_n, spent_sats, spent_age_blocks (sum). A coin keeps its band for life, so the stock by band is cumulative created minus spent.

**T0 (reconstruction check, must pass first).** Total reconstructed stock at block 979,414 between 99.9% and 100% of the subsidy issued to that height (computed exactly in the code), and no day with a negative coin count in bands b1–b8. If T0 fails, H1 and H2 are not run and the study stops as "not sufficiently informative".

**Measures, 2014–2025, bands b1–b8.** Turnover V = average yearly spent sats / mean daily stock sats. Mean age at spending A = Σ age / Σ spent_n, in days (144 blocks per day).

**H1 (circulation falls with size).** Spearman ρ between band and V. Supported if ρ ≤ −0.8; partial if −0.8 < ρ < −0.4; not supported otherwise.
**H2 (older coins at larger sizes).** Spearman ρ between band and A. Supported if ρ ≥ 0.8; partial if 0.4 < ρ < 0.8; not supported otherwise.
Each is reported separately; with eight bands, ρ is descriptive and no p-value is claimed.

**What the page may say.** "Larger coins turn over more slowly" (coins, not people). The banknote comparison (ECB, Federal Reserve published circulation and hoarding by denomination) is an analogy, labelled as such.

**Main confound stated on the page.** Holder type: exchange cold storage and treasuries hold large coins; change churn inflates small-coin turnover; consolidations spend many small coins at once.

**Exploratory (labelled).** By year and era (2014–17, 2018–21, 2022–25); in dollar-equivalent bands.

**Freshness tolerance.** Outcome classes unchanged; V for b1 and b8 within ±25%.

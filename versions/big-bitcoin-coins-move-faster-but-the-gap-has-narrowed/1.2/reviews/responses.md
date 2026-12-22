# Study #9: responses to reviews

Every review in this folder is published unedited. Each finding gets accepted, partly accepted or declined, with a reason. Outside AI reviews are challenges, not peer review.

## Outside methods review, round 1 (verdict: only in narrower form)

| # | Finding | Response |
|---|---|---|
| 1 | Report H1 and H2 classifications separately; "opposite direction" is a description, not a test; exact partial bounds; say which rule makes this a research note | **Accepted.** Outcome line now reads "H1 not supported; H2 not supported", opposite signs labelled a description, open bounds stated, research-note status traced to the founder's December 9 narrowing before the freeze. |
| 2 | Freshness run, file names, freeze dates | **Accepted.** tests.json is named as the study9 part of the main run's results.json. Freeze: manifest a90ebe23… timestamped in block 979,472 (December 9, 2026, 21:51 UTC), prepared December 9 New York time. Freshness: the frozen window is 2014–2025, so new blocks cannot change V, A, H1 or H2 (the ±25% check on b1 and b8 holds trivially); the reconstruction check rerun with the weekly update to block 979,564 gives 99.9996% and no negative counts. Stated in layer 2. |
| 3 | Era splits, dollar bands, frozen vs added analyses | **Accepted.** Eras run and reported (ρ +0.98, +0.98, +0.88); dollar bands stated as not run; yearly values identified as frozen output, rank summaries and count measures as added afterwards. |
| 4 | Every-year ordering overstated | **Accepted.** All layers now say: b1 lowest and b8 above b1 every year; strictly increasing only in 2016, 2017, 2019; b8 not highest in 2014, 2015, 2018, 2025; b8 maximum in 2022, with 2016 above 2021. |
| 5 | Rounding and stock share | **Accepted.** Count turnover is now pooled like value turnover (ratio of means), so the b4 rounding question is moot (7.74); stock share stated as 57% of reconstructed stock at block 979,414. |
| 6 | Cash comparison, ECB scope, agent vs output prior work, novelty scope | **Accepted.** Cash labelled the comparison that suggests the question; ECB figure scoped to payments inside the euro area; Campajola et al. described as estimated entities; novelty limited to the reviewed literature and 2014–2025. |
| 7 | Mechanisms presented as measured; big-holder inference; inscriptions; early coinbase; dollar examples | **Accepted.** Mechanisms listed as possible only; big-holder rebuttal removed; inscription wording removed (only the b1 rise is stated); early-coinbase note removed; dollar examples computed at each year's average daily close (2014: $525, 2025: $101,575). |
| 8 | Turnover terminology; change in FAQ | **Accepted.** Turnover defined as bitcoin spent per year relative to average stock, not how often a coin moves; FAQ now says coins used up count as spent even when value returns as change. |
| 9 | Countervailing explanations; consolidation direction; b0 cutoff | **Accepted.** Counterargument names mechanisms that raise spending, stock or both and those that lower turnover (cold storage, lost coins); no net direction asserted; the consolidation direction claim is removed; b0 described only as a rule set in advance. |
| 10 | Code and reconstruction not supplied | **Accepted (materials).** The package publishes the frozen script (sha256 d1fc3790…), the input table and rebuild.py; T0's two populations are stated separately (total stock includes b0; negative-count check covers b1–b8). The stock is rebuilt from genesis; H1/H2 use 2014–2025 flows only. |
| 11 | Scopes and band bounds | **Accepted.** Rebuild window, test window and snapshot height stated separately; bands include the lower and exclude the upper bound; unspent outputs enter stock. |
| 12 | Ratio of means vs mean of annual ratios | **Accepted.** Formula published with both numbers for b1 and b8; count turnover recomputed with the same weighting (1.09 to 36.0). |
| 13 | Age and never-spent limits | **Accepted.** Age conditional on spending, count-weighted, 144 blocks a day, next to the chart; never-spent shares moved to layer 2 with the cohort caveat; removed from "The surprising part". |

## Outside editorial review, round 1

| # | Finding | Response |
|---|---|---|
| 1 | Year-by-year ordering | **Accepted** (as methods 4). |
| 2 | Coins vs holders at the takeaway | **Accepted.** "What this means for you" rewritten: big coins moving is not big holders spending. |
| 3 | Technical summary placement; define coin and sats early | **Partly accepted.** Coins, change and sats are now explained in the lede and first section. The collapsed technical summary stays at the top: it is our standard page structure (closed by default, required on every study page). |
| 4 | Causal weight of mechanisms | **Accepted** (as methods 7, 9). Added the supported implication: coin size alone can't tell working balances from savings. |
| 5 | Banknote comparison and ECB figure | **Accepted** (as methods 6). |
| 6 | Three populations | **Accepted.** Snapshot height next to the 11.5 million BTC figure; never-spent shares moved to layer 2. |
| 7 | Entities vs outputs; "whole history" | **Accepted.** |
| 8 | Band bounds; pooled vs annual | **Accepted.** |
| 9 | Layer 3 links and placeholders | **Accepted.** The rendered page links data, code, protocol and proof on the materials page; charts render inline (the review saw a text extract). Full hashes are in the protocol manifest and study.json. |

## Founder condition at approval (Dec 11, 2026): unspendable outputs

**Met.** The frozen scan code skips OP_RETURN data outputs (script type `nulldata`, any amount) and zero-value outputs in ordinary transactions; coinbase zero-value outputs (witness commitments) are skipped too. Included: the unspendable genesis output and the two duplicated 2010 coinbase outputs, 150 BTC in band b7, 0.003% of b7's mean stock; removing them moves b7 turnover by about 0.003%, no ranking or test changes. Non-`nulldata` unspendable scripts can't be separated in the aggregates; for b1 to lose its place as the quietest band, about 417 of its ~596 BTC mean stock would have to be dead coins of that kind, which is not plausible. Definition tightened to "spendable outputs of 1,000 sats or more" in layer 2 and the data README.

## Version 1: outside methods review, round 1 (December 12, 2026)

Review: reviews/openai-methods-v1-round1-2026-12-12.md (verdict: headline supported "only in narrower form"). Our responses:

1. Major, protocol sequence and blindness. **Accepted.** The periods FAQ now says the periods were chosen after a first look at yearly figures and fixed before the test; the audit trail states commit-then-run with the Bitcoin stamp pending; the 2016-to-2025 split is labelled simple accounting between two chosen years; both reading rules are in data/p009c_correction.json.
2. Critical, H3 machine-readable outcome. **Accepted.** The frozen output is kept; data/p009c_correction.json records H3 "not supported", the secondary check "unresolved", and the rule that a non-positive residual stock gives no finite turnover. The lower bound was rebuilt on the daily grid (finding 11): maximum cut 47.2%, verdict unchanged.
3. Minor, rounding. **Accepted in part.** All era figures are generated from the full-precision results under one rule (0.65 shows as 0.6; 27.5 days as 27 at whole days).
4. Major, annual rankings. **Accepted.** The page now says the 100+ BTC band led in 8 of 12 years and was never lower than third, distinguishes the busiest period (pooled) from the busiest single years (2022, 2016, 2021), and calls the age gradient broadly decreasing.
5. Major, "move faster / predicts". **Accepted in part.** The founder chose the title; the text now says turnover describes each band as a whole, not any single coin's chance of being spent, presents cash as the motivation only, and removes "predicts movement throughout".
6. Major, H3 narrative. **Accepted.** "Explains part, not most" is removed. The page reports the 54% share of spent value, the 0.7-day simple average age (not a within-a-day share) and the at-most-47% ceiling on the level, says the data put no floor under the cut, and keeps operator explanations untested.
7. Major, 2026. **Accepted.** The pre-set threshold is stated in the summary and chart note; the 2023–25 comparison is descriptive; "held for another year" and "did not return" are removed.
8. Major, construction check and decomposition. **Accepted.** The construction check is described as about age at spending, not turnover, with the 2023–25 one-coin-send reversal; the decomposition is labelled accounting between two chosen years.
9. Minor, terminology. **Accepted in part.** The 54% is labelled a share of spent value and the 0.7 days a simple average over coins. The definitions block is unchanged in this version.
10. Major, alternative explanations. **Accepted.** Coin selection and change defaults, batching and consolidation, and price moves across fixed bands are named as untested alternatives that can move spending, holdings or both; the dollar illustration cites yearly average closing prices.
11. Major, bound grid. **Accepted.** Post-run check on the end-of-day grid (gates/study-09/p009c-checks/): 47.2%; no new scan.
12. Major, 2026 cohort cutoff. **Accepted.** The 2026 share and age for 10,000+ BTC coins are removed from the page and chart.
13. Major, formulas and coverage. **Accepted.** Layer 2 states both turnover formulas (both give 44.70 and 1.14) and the block ranges and cutoffs of each source.
14. Major, fitted vs observed ratios. **Accepted.** Observed end-band ratios (65.8, 114.5, 8.6) are shown beside the fitted ones in layer 1 and layer 2; the interval is attached only to the fitted max/min.
15. Major, limitations. **Accepted.** Same-day recycling (raises turnover) and lost coins (lower it) are now in "What the blockchain can't tell us"; the bootstrap is described as month sensitivity.

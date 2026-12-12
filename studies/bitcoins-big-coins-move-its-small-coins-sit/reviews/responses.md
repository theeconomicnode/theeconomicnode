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

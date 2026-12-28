# P020: #20 same-history frozen analysis of the block-supply and fee-rate relationship (frozen Dec 13, 2026)

Design follows the founder's decisions of Dec 13, 2026 12:11Z on session 3 (explore/p020/03-session-03-fullness-concentration.md). This is a **same-history frozen analysis, not an independent confirmation or replication**: every block has already been looked at in sessions 1 to 3, and freezing the analysis does not make those observations independent. What it provides: a frozen specification; fixed definitions and decision thresholds; new bootstrap intervals; new sensitivity analyses; and a reproducible, one-time assessment of the existing historical evidence. The only genuinely out-of-sample test is the 2027 prospective check below. Founder review Dec 13, 2026 12:56Z: four amendments (this terminology; mutually exclusive H3 rules; blocks-per-day convention checked and documented; no multiplicity adjustment disclosed), then freeze and run once. All four are applied below. Blocks and coinbase tags, never people; pool tags are proxies and nothing here shows any miner's intent, withholding or collusion. Pool names stay private.

## Claims under test (kept apart)
1. **Relationship (primary):** when blocks arrive more slowly, fee rates rise; when they arrive faster, fee rates fall (2016 to 2024).
2. **Where it is strongest (secondary):** the response is larger at the cheap end of the fee distribution than at the dear end.
3. **Fullness (primary interaction):** the response is stronger when blocks are relatively full than when they are slack, as ordinary fee competition predicts.
4. **Concentration (secondary interaction):** capacity restriction predicts a stronger response when pool concentration is higher. Tested under both concentration bounds.
- **T3 (used weight as the supply measure) is excluded from confirmatory interpretation** (founder: uninformative, because used weight is driven by demand). It is not computed here.
- Founder's working conclusion (to be checked, not assumed): "Between 2016 and 2024, Bitcoin transaction fees exhibited a persistent inverse relationship with block supply. The relationship was strongest at the cheaper end of the fee distribution. Fees responded more strongly to supply changes when blocks were relatively full, while pool concentration did not produce the stronger fee response predicted by a capacity-restriction explanation. Taken together, these patterns are more consistent with ordinary fee competition than deliberate capacity restriction. The findings do not establish miners' intentions or exclude restriction by individual pools." Never "miners never restrict capacity".

## What is and is not new to us
- **Seen in exploration (session 3, same data):** median slope −2.89 (SE 0.34), p10 −5.53, p90 −1.44; fuller −3.43 vs slacker −1.94; HHI interaction +44% (lower bound) and +28% (upper bound) of the slope over the HHI interquartile range; 2025–26 median slope −0.01. So none of the hypotheses is blind.
- **New in this run:** the circular block bootstrap intervals for every estimand (exploration used HC1 errors), the bootstrap interval for the cheap-minus-dear gap and for the fullness difference as a share of the slope, the fixed fullness split at the window median, the drop-one-year and block-length sensitivities, and the 3,990,000-WU fullness definition.
- Prior work: explore/p020/PRIOR-RESEARCH.md (stage A, and stage B on capacity restriction, Lehar and Parlour, read Dec 12, 2026). Our addition is the direct test of the restriction prediction (concentration should strengthen the response) on every block, with both concentration bounds and the fee floor reported apart; not a first estimate of the supply-fee relationship.

## Data (collected by the PC, frozen code; nothing new to collect)
- data/p020/blockstats-979892 (every block 1 to 979,892; getblockstats fee-rate percentiles over all transactions, weight, tx count, coinbase tag): blocks.csv.gz sha256 b4ade5e8…bfebd, tags.csv 34a5bce1…260f; collect020.py 0aac518a…e6f1, combine020.py be8d2409…1441.
- Pool mapping explore/p020/code/pools020.csv sha256 0a570750…aa5c, committed (64ec4f7) before any fee result; first match wins, case-insensitive; empty tag = untagged, otherwise unmatched.
- Prices: data/prices/price_close.json sha256 95c8d6aa…ca75 (daily close; used only for the return control).

## Definitions (frozen; as session 3)
- **Period:** a complete difficulty period (2,016 blocks, height ÷ 2016). Periods with fewer than 2,016 blocks, a non-positive time span, or fewer than 100 blocks with at least 2 transactions are dropped.
- **Supply:** blocks per day = 2,015 ÷ span in days, where the span runs from the first to the last block's timestamp: 2,016 blocks have 2,015 intervals between them (amended from 2,016 after the founder's review; the draft code used 2,016). The model uses only the log change in blocks per day between consecutive periods, so a constant numerator cancels and the change has no effect on any estimate; it is fixed for correctness of the level. Block timestamps are set by miners and can be out of order by up to about two hours; over a period of about two weeks this is small.
- **Fee rate:** for each percentile q ∈ {p10, p50, p90}, the median over the period's blocks (with ≥ 2 transactions) of the block's q fee rate.
- **Full-block share:** share of the period's blocks with weight ≥ 3,998,000 WU (sensitivity 3,990,000).
- **Concentration (HHI):** over the period's 2,016 blocks by mapped pool. Lower bound: untagged and unmatched blocks each a separate miner; upper bound: all of them one miner.
- **Return:** log price change from the first to the last block's day.
- **Pair:** consecutive periods (e, e+1); the pair's year is the year of period e+1's first block. A pair is dropped if its return is missing or any fee percentile is zero in either period.
- **Window:** pairs with year 2016 to 2024 (primary). 2025–26 (fee floor) is reported separately and descriptively.

## Model
Change between consecutive periods: Δlog fee_q = a + b·Δlog(blocks/day) + c·return, ordinary least squares.
- **Fullness interaction:** adds an indicator for the pair's second period having a full-block share above the window median (fixed on the observed window, held constant in every resample) and its product with Δlog(blocks/day). Fullness difference = slope(fuller) − slope(slacker), also expressed as a share of |base median slope|.
- **Concentration interaction:** adds HHI (centred at the window mean) and its product with Δlog(blocks/day). Reported as the change in slope over the HHI interquartile range, as a share of |slope|, for each bound.

## Hypotheses and decision rules (fixed now)
- **H1 (relationship, primary):** median slope. Supported if the upper 95% bound < −0.5; not supported if the lower bound > −0.5; otherwise unresolved.
- **H1b (cheap end strongest, secondary):** slope(p10) − slope(p90). Supported if the upper bound < 0; contradicted if the lower bound > 0; otherwise unresolved.
- **H2 (fullness, primary interaction), rules applied in this order, first match wins:** fullness difference as a share of |median slope|. Supported if the upper bound ≤ −0.25 (fuller periods respond at least 25% more); "detected, below materiality bar" if the upper bound is between −0.25 and 0; contradicted (weaker when fuller) if the lower bound > 0; "no material difference" if the interval includes zero and its lower bound is above −0.25; otherwise unresolved.
- **H3 (concentration, secondary interaction), each concentration bound separately.** The estimate is the change in the slope over the HHI interquartile range, as a share of |slope|; negative = a stronger fee response at higher concentration, the restriction prediction. Statistical direction and economic materiality are separate questions. The founder's table, applied in this order, first match wins, so the classes are mutually exclusive:
  1. whole interval below −0.25: **material restriction-direction interaction**;
  2. whole interval below 0, but not wholly below −0.25: **restriction direction, not shown to be material**;
  3. whole interval above 0: **opposite direction**;
  4. whole interval strictly within −0.25 to +0.25: **no material interaction**;
  5. otherwise: **unresolved**.
  Founder's choice (Dec 13, 2026, 13:29Z): direction first. Direction and economic materiality are separate questions, and materiality must not erase an observed directional result. Examples: −0.10 to −0.05 is class 2 (restriction direction detected, not shown to be economically material); −0.20 to +0.10 is class 4 (no material interaction: the whole interval lies within ±25%); +0.05 to +0.20 is class 3 (opposite direction, not shown to be economically material).
  **Overall H3 decision rule, across both concentration bounds:**
  - both bounds class 1 (material restriction direction) → **consistent with the restriction prediction**;
  - both bounds class 3 or 4 (opposite direction or no material interaction) → **restriction prediction not supported**;
  - any other combination, including any bound in class 2 (direction detected but below materiality) → **unresolved**.
  A class-2 result must never be counted or reported as evidence against the restriction prediction.
- **Reading rule:** the founder's conclusion stands only if H1 is supported and H3 is "restriction prediction not supported". H2 and H1b then qualify it. If H2 is not supported, the sentence about fullness is dropped or narrowed to what H2 shows; if H3 is unresolved, the conclusion is narrowed to the relationship and fullness, and concentration is reported as unresolved.

## Intervals
Each hypothesis is judged on its own 95% interval. No family-wise multiplicity adjustment is applied, so the intervals are not a simultaneous 95% guarantee across all the findings together; the page will say so.
Circular moving-block bootstrap of pairs, blocks of 8 pairs (about 16 weeks), 2,000 resamples, seed 20020; percentile intervals (2.5th and 97.5th). The fullness median, HHI mean and interquartile range, and centring year are fixed on the observed window and held constant in every resample. These intervals show how much the figures depend on particular stretches of history; they are not population sampling uncertainty (every block is included).

## Sensitivities (reported, never used to change a class)
HC1 normal intervals; block lengths 4 and 16; fullness at 3,990,000 WU (H2 class reported); concentration interaction with an added supply × centred-year term (era adjustment, because HHI rises over time); drop each year 2016–2024 in turn (point estimates).

## Materiality bars and detection capability (rule of Dec 11)
- **H1, −0.5:** a 10% fall in blocks per day raising the median fee rate by at least about 5%. A smaller response would make block supply economically minor for fees, and the reading would change. Session 3 SE 0.34 gives an MDE of about 0.95 (2.8 × SE), far smaller than the distance from −2.89 to the bar.
- **H2, 25% of the slope:** the smallest fullness difference that would matter for how fees are set. Session 3 numbers (difference about −1.5, about 52% of the slope, SE about 0.8, so about 27% of the slope) give an MDE of about 75% of the slope. **Disclosed in advance: H2 may well come out "detected, below materiality bar" or unresolved rather than supported**, even if the point estimate stays near 50%.
- **H3, 25% of the slope:** session 3 MDEs about 71% (lower bound) and 27% (upper bound). The lower-bound result is likely unresolved or "no material interaction"; this is a pre-stated outcome, not a failure.
- **Disclosure:** all bars were set after session 1 to 3 estimates were seen. They follow from what would change the reading, but the page will say they were not set blind.

## Failure and reporting conditions
- Fewer than 150 pairs in 2016–2024 (session 3 had 241): stop and report; no classification.
- Any bootstrap statistic undefined in more than 2.5% of resamples: that hypothesis is reported as unresolved.
- Every class is reported as it comes out, including unresolved and contradicted; no specification changes after results.

## Prospective check (not part of this run; founder decision later)
The same code, unchanged, on a later block-stats collection, with the window set to the 2027 pairs only (`--window 2027 2027`, about 26 pairs). This is the only genuinely out-of-sample test. With so few pairs, H1 is the only hypothesis likely to be decidable; H2 and H3 will very probably be unresolved, and the page will say so in advance. If fees stay at the floor through 2027, the median slope may be near zero, as in 2025–26; that would be reported as a fee-floor result, not as a failed relationship.

## Caveats fixed in advance
- Fullness also tracks demand, so the fullness difference is not a pure supply effect.
- Concentration rises over time (HHI about 0.10 in 2020–21, 0.18 in 2023–24), so it is confounded with era and with the 2023–24 low-fee floor.
- Pool tags are self-reported proxies; untagged blocks are bounded, not assigned.
- This is about observed market behaviour, not miners' intentions; it does not rule out restriction by an individual pool. The concentration result can show only that the observed relationship does not strengthen as the specified concentration-based restriction explanation predicts; it does not establish that ordinary competition is the true mechanism. What the evidence can establish: whether block arrival rates are associated with fee-rate changes, and whether that varies with fullness and measured concentration. What it cannot: whether miners deliberately withheld capacity, whether pools coordinated, whether a particular pool acted strategically, or anyone's intentions. The article must never argue that mining pools do not restrict capacity.
- Fee rates are block percentiles over all transactions, not what any user paid.

## Run
`study020.py` (this folder) runs ONCE after the freeze, on the research copy (no PC needed; a few minutes for the bootstraps): `python3 protocols/p020/study020.py data/p020/blockstats-979892/blocks.csv.gz data/prices/price_close.json explore/p020/code/pools020.csv gates/study-20/p020-run/results020.json`. Code sha256: see the freeze manifest (gates/study-20/p020-freeze.md). Tested on synthetic data only (test_p020_synthetic.py: median slope −2.0 slacker / −3.5 fuller, no concentration interaction; H1, H1b and H2 supported, H3 "restriction prediction not supported"; rerun after the amendments, same result).

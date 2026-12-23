# PF12 protocol (F12 security-budget), FROZEN Dec 18, 2026 23:04Z by founder decision card. Text = confirmation plan v3 (explore/pF12/12-confirmation-plan-v3.md).

Label: F12 security-budget. v2 applied the founder's review of 22:38Z (09-founder-review-confirmation-plan.md); v3 adds his three technical
clarifications of 22:43Z (11-founder-review-v2.md). Nothing here has looked at held-out data. Changes are marked
**[v2]** and **[v3]**.

## What changed in v2 and v3 (read this first)
1. **[v2] Sample accounting fixed.** The primary measure is the complete historical measure: every transaction counted
   once, from the two disjoint sets (the 1-in-100 discovery sample and the 99-in-100 held-out set). A **held-out
   sampling validation** (held-out moved value × 100/99) checks it. **[v3]** It is an independent transaction sample
   from the same history and the same reward, not an independent replication; "independent replication" is kept for a
   separate implementation or dataset. Numerator and denominator now cover the same blocks.
2. **[v2] H1 now has three separate parts:** size (a doubling), uncertainty (the interval must show a real rise) and
   order (four eras in sequence). Four point estimates in order are no longer enough.
3. **[v2] H3 thresholds defined exactly** (subsidy plus fees, day-average reward per block).
4. **[v2] Disclosure:** every era, including the last 12 months, was seen at 1-in-100 in yearly and daily totals during
   exploration. The held-out transactions were never read. The page says both.
5. **[v3]** Bootstrap fully specified (overlapping 28-day blocks inside each era; E4/E1 and E4/E2 computed in every
   draw). H3 assigns each transaction to the UTC day of the block that confirmed it. All era medians and ratio
   intervals are published whatever the class.

## 1. Data
- Blocks: every block from January 1, 2013 (00:00 UTC) to December 17, 2025 (23:59:59 UTC), by block timestamp.
- Two disjoint transaction sets, split by the fixed rule: discovery = txids whose last 8 hex digits, read as a number,
  are divisible by 100; held-out = every other txid. No transaction is in both; none is dropped.
- H4 only: every block whose timestamp falls in the 28 UTC days starting the day after the freeze card (all
  transactions; these blocks did not exist during exploration).
- Prior exposure, stated on the page: exploration read every year 2013-2025 at 1-in-100 (yearly totals, daily medians,
  dollar levels: qf12_01, qf12_02, 07-dollar-view.md). The held-out transactions were never read.

## 2. Measures (fixed)
- Moved value per transaction (definition B): spendable outputs minus the largest; a one-output transaction counts its
  output. Coinbase transactions excluded. Unspendable outputs (OP_RETURN) excluded.
- Daily moved value V_full(d) = V_disc(d) + V_held(d), each transaction counted once **[v2]**.
- Daily reward W(d) = sum of coinbase outputs of the day's blocks (subsidy plus fees actually claimed).
- Daily ratio R(d) = V_full(d) / W(d), in BTC. Statistic: median daily R per period.
- **[v2] Held-out sampling validation [v3 name]** R_held(d) = (V_held(d) × 100/99) / W(d). Discovery estimator R_disc(d) = (V_disc(d) × 100)
  / W(d), recomputed on the same run.
- Eras: E1 2013-01-01 to 2016-07-08; E2 2016-07-09 to 2020-05-10; E3 2020-05-11 to 2024-04-19; E4 2024-04-20 to
  2025-12-17 (days by UTC; the halving day starts the new era).

## 3. Validation of the full-chain calculation [v2]
Before any hypothesis is read, the run must pass all of these; a failure stops the run and is reported:
1. Transactions read per block equal the block's transaction count (every block).
2. Per block, fees computed as inputs minus outputs equal the block's coinbase outputs minus the subsidy, except where
   a miner claimed less; every shortfall is listed, never an excess.
3. Split check: the discovery set's share of non-coinbase transactions is between 0.95% and 1.05% each year.
4. Agreement check: era medians of R_held and R_disc are reported side by side with R_full. R_held must be within 2%
   of R_full in every era (it is 99% of the same data; a bigger gap means a counting error). **[v3]** The 2% bound is
   a diagnostic for counting errors, not a statistical guarantee.
5. Re-run of the exploration figures: R_disc on this run must reproduce qf12_02's era medians within rounding (it is the
   same sample read by new code).

## 4. Hypotheses and decision rules
| Hypothesis | Role | Decides |
|---|---|---|
| H1 the ratio widens across subsidy eras | Primary | Yes |
| H2 the ratio steps around halvings | Secondary pattern, never causal | Narrow |
| H3 concentration above the 6- and 144-block horizons | Descriptive | No |
| H4 frozen prediction on post-freeze blocks | Narrow out-of-sample check | Narrow |

**H1 [v2, v3].** Uncertainty: moving-block bootstrap of days, 2,000 draws, seed 20261218. **[v3]** In each draw, every
era is resampled on its own: blocks of 28 consecutive days start at any day of the era (overlapping blocks), never
cross an era boundary, and are drawn with replacement until the era's day count is reached; the last block is cut to
fit. In each draw b the ratio is computed directly, Q_b = median(R, E4, draw b) / median(R, E1, draw b), and likewise
E4/E2; the 95% interval is the 2.5th to 97.5th percentile of Q_b (never built from separate era intervals). Three parts, each reported on its own:
- Size: the point estimate of E4/E1 is at least 2 (the smallest economically meaningful change, a doubling).
- Uncertainty: the 95% interval of E4/E1 lies wholly above 1 (a real rise, not noise).
- Order: E1 < E2 < E3 < E4 in point estimates; for each neighbouring pair the bootstrap share of resamples in that order
  is also reported.

Classification:
| Result | Rule |
|---|---|
| **Supported** | size AND uncertainty AND order |
| **Widened, not in steady steps** | size AND uncertainty, order fails |
| **Widened by less than the meaningful amount** | uncertainty holds, size fails |
| **Not supported** | the E4/E1 interval includes 1 |
| **Contradicted** | the 95% interval of E4/E2 lies wholly below 1 |
Classified on R_full. The same rules are run on R_held; if the class differs, both are reported and the weaker class
stands. **[v3]** Always published, whatever the class: the four era medians, E4/E1 and E4/E2 with their 95% intervals,
and the ordering shares. Orientation from the sample only: about 25 (2013-14) to about 140 (2025).

**H2 [v2].** For 2016, 2020 and 2024: change = log(median R, 180 days after) − log(median R, 180 days before). Placebo
dates: every 30th day from 2013-07-01 to 2025-06-20 that lies at least 180 days from every halving. Reported: each
halving's change, the number of placebo dates, the full placebo distribution, and each halving's percentile rank.
Screen: "steps up around halvings" only if all three exceed the placebo 90th percentile. The screen is not proof; the
placebo windows overlap, so the dates are not independent. Wording fixed: a pattern around halvings, not a halving
effect (activity, fees, difficulty and market cycles move too).

**H3 [v2].** Horizon reward for day d and horizon k blocks: T_k(d) = k × W(d) / (number of blocks mined on day d), i.e.
k times that day's average claimed reward per block, subsidy plus fees. **[v3]** Each transaction is assigned to the
UTC day of the header timestamp of the block that confirmed it (never a first-seen time). If a day has no block, the
previous day's value is used: a computational convention, stated as such. A transaction is "above horizon k" if its
moved value (definition B) exceeds T_k of that day.
Reported per era and per year: share of moved value and of transactions above T_6 (primary) and T_144 (secondary).
Decides nothing; neither horizon is a finality guarantee, and moved value is not value exposed to a double spend.

**H4 (unchanged).** Prediction frozen now: the median daily R over the 28 post-freeze days is at least 100. Reported
"confirmed" or "not confirmed" either way. A narrow out-of-sample check on 28 days, not a validation of the study.

## 5. Robustness (reported, decide nothing)
Definitions A (all outputs) and C (simple shapes only); transactions of 10,000+ BTC excluded; means instead of medians.

## 6. Dollar levels (secondary, reported)
Median daily miner reward and median daily moved value in dollars per year, at the day's Bitview close (external
label). No dollar ratio: at the same day's price it equals the BTC ratio.

## 7. Behaviour
Not tested. F17's published confirmation-depth evidence is cited, as decided.

## 8. Reproducibility
The freeze manifest lists sha256 hashes of this plan, the confirmation runner, and every exploration query and output
(qf12_01, qf12_02, the dollar view), which stay unchanged. The runner reads only the node; it does not import any
exploration code or the discovery sample file.

## 9. After the freeze
Timestamp, then the scan runner (validation on a short block range first, shown before the full run), then one
ready-to-paste command, then one run. Null and contradicting results are published the same way.

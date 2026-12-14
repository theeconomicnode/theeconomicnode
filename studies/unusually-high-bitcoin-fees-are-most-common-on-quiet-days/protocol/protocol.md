# P068: confirmation protocol for #68 "Why do some Bitcoin transactions keep paying unusually high fees when blockspace is plentiful?"

Status: DRAFT for freezing (founder approved the design and thresholds Dec 12, 2026 13:37Z and 13:40Z). Once frozen
(manifest + OpenTimestamps), this file and the code are never edited; amendments only, logged in gates/FREEZE-LOG.md.

## Question and claims under test
Working question (founder): why do some Bitcoin transactions continue to pay unusually high fees when blockspace is
plentiful, and what does this reveal about how wallet software and sender preferences translate market conditions
into fee decisions? Exploration (discovery sample, explore/p068/01-05) motivated four claims; this protocol tests them
on independent data. It does not test causes; the chain records transactions, not intentions or senders.

## Data (independent of the exploration)
Every non-coinbase transaction NOT in the 1-in-100 discovery sample (excluded: int(txid[-8:],16) % 100 == 0), blocks
711,000 to the node tip minus 6 at the start of the run (fixed once, stored), via getblock verbosity 3 on the founder's
node (read-only login). Inscriptions (any Taproot script-path input, or a 330/546-sat Taproot output) are excluded from
all tests and counted only in the all-fees denominator. Analysis window: 2022-01-01 to the last Sunday before the run.
Blocks before 2022 serve only the trailing 30-day regime reference. 2017-21 is not tested (exploratory context only).
Collector: p068_scan.py (aggregates only: per day, sparse log10 fee-rate histograms, bins 0.005 wide, with count, fee
sum, vsize sum by fee pattern, frozen top-20 membership, construction class, first-input script family).

## Definitions
- Day statistics from the confirmation data: median, p10, p90 of the fee rate over all non-inscription transactions
  (bin midpoints; zero-fee transactions count as 0). Regime: median vs mean of the previous 30 days' medians: calm
  < 1.5x, rising 1.5-3x, spike >= 3x.
- Outlier (ofa): rate >= 10x median AND >= median + 10 sat/vB. Spread-scaled outlier d2: rate >= p90 + 3 x (p90 - p10).
  Applied per histogram bin by its midpoint (bin width about 1.16%; a documented approximation of the exploration's
  per-transaction rule).
- Address type: the first input's script type; primary comparison P2PKH vs P2WPKH.
- Simple one-input send: 1 input, 1-2 outputs.
- Fee patterns (mutually exclusive, precedence r > i > o): r = fee an exact multiple of 1,000 sats; i = fee within 2 sats
  of a whole number x vsize; o = other.
- Top-20 pairs: the 20 most frequent exact (fee, vsize) pairs among calm-day outliers in the discovery sample 2022-26,
  frozen from q068_07 (listed in p068_scan.py and explore/p068/DESIGN-DRAFT-confirmation.md).
- Excess = max(0, fee sum - median x vsize sum) per outlier bin, dollars at the day's close (data/prices/price_close.json):
  "excess above the typical-rate benchmark". It is a transfer from senders to miners, not "waste", and does not show the
  transaction would have confirmed as fast at the median.

## Hypotheses and decision rules (thresholds decided by the founder before any confirmation data exist)
Uncertainty: calendar-month block bootstrap, 1,000 resamples, seed 68, percentile 95% intervals.
- H1 quiet-day effect: calm-day d2 rate / spike-day d2 rate, pooled over the window. SUPPORTED if point >= 2 AND lower
  bound > 1; NOT SUPPORTED if neither; INCONCLUSIVE otherwise.
- H2 address-type gradient, calm-day simple one-input sends: pooled P2PKH/P2WPKH outlier-rate ratio. SUPPORTED if point
  >= 1.5 AND yearly ratio > 1 in at least 4 of 5 calendar years AND lower bound > 1 AND the interval of (calm ratio minus
  rising ratio) excludes 0; NOT SUPPORTED if neither the point conditions nor the interval conditions hold;
  INCONCLUSIVE otherwise. Yearly ratios show temporal consistency, not independent replications.
  Secondary (reported, not decided): calm-day P2PKH/P2WPKH outlier rates by construction class, all eligible transactions.
- H3 "Recognisable fixed fee patterns account for at least 25% of calm-day excess fees": share of calm-day excess in
  patterns r + i. THRESHOLD MET if the point share >= 0.25 (interval reported).
- H4 the frozen top-20 pairs carry < 10% of calm-day excess: THRESHOLD MET if point share < 0.10 (interval reported).
  H4 concerns repeated (fee, size) pairs, not the number of senders, which the chain cannot show.
- Robustness (reported): H1-H3 recomputed without the top-20 pairs.
- Descriptive (not tested): per year, calm-day excess dollars, all fees (inscriptions included), excess share of fees,
  outlier count, mean excess per outlier. The median per outlier is not computable from histograms and is not reported
  from the confirmation data.
The four results are reported separately; the overall interpretation is written from their combination, never a
single verdict. Each result then faces the materiality bar's three separate judgements (statistical confidence,
economic significance, research contribution) at the final gate.

## Power and minimum detectable effects
Computed BEFORE any confirmation data were collected, by protocols/p068/power068.py (300 simulated histories,
seed 68) on the discovery sample's 2022-26 monthly counts (explore/results/q068_09_power_inputs/monthly.csv, 64
months; results in protocols/p068/power068.json).

Observed in the discovery sample (blanked cells set to 5): H1 calm/spike outlier-rate ratio 2.72; H2 pooled calm
P2PKH/P2WPKH ratio 2.03; calm minus rising ratio difference 0.91.

| | H1 | H2 |
|---|---|---|
| Power at the observed effect (blanks = 5) | 98% | 98% |
| Sensitivity: blanks = 0 | 98% | 100% |
| Sensitivity: blanks = 9 | 98% | 64% |
| MDE at 80% power (smallest true ratio, blanks = 5) | 2.31 (power 83%) | 1.83 (power 86%) |

H2's sensitivity to the blank value comes from the rising-regime P2WPKH outlier counts, which are below 10 in many
sample months and therefore blanked; with blanks = 9 the observed calm-minus-rising difference falls to 0.68 and power
for the full H2 rule falls to 64%. Under that assumption H2 is below 80% power, and the result must be read with that
in mind. The thresholds are not changed because of it (founder decision 13:40Z: thresholds frozen before the scan).

Assumptions (conditional; power is not guaranteed): (1) the true monthly pattern equals the 2022-26 discovery-sample
pattern; (2) a new 60-month history is simulated by resampling months within each calendar year (keeps the year mix
for the yearly rule); (3) each simulated history is judged by the frozen rule including its own month bootstrap (200
resamples here; the real run uses 1,000); (4) the sample's 1-in-100 counting noise is absent on the full chain, so
these figures understate power (conservative); (5) blanked counts set to 5, with 0 and 9 as sensitivity. The H1 MDE
is close to the H1 point threshold (2) because the rule requires the point estimate itself to reach 2; true ratios
below about 2.3 are likely to be judged not supported. Annual consistency in H2 is a within-dataset check, not an
independent replication.

## Run
pc/p068-run.sh, installed root-owned as /usr/local/sbin/econ-p068, started only after #9's P009b and #16's full-chain
scans have finished. The analysis runs ONCE (marker file); outputs gates/study-68/p068-run/{results068.json,RUN.json}.
Parts stay on the PC. No thresholds, definitions or windows change after the run starts.

# PF23 protocol: does an old change format persist, and does it change at a software default? (F23, "money habits")

Status: FROZEN (December 15, 2026; founder approval 16:58 UTC with two editorial amendments, both applied: W-A label, H2 event-week timing). Design: explore/pF23/10-confirmatory-design-rev1.md, revised after the
founder's reviews of 16:38 and 16:49 UTC. Code: scan_f23.py (scan), validate_f23.py (scan checks), studyf23.py
(analysis), test_studyf23.py (synthetic tests). Thresholds below are fixed at freeze; none changes after any held-out
result is seen.

## 1. Question and what is measured
In Bitcoin's legacy single-key transaction population, does the old change format persist (H1), does the population's
change format move distinguishably at a software-default change (H2), and does the identifiable population contract
(H3)? Secondary, descriptive: is adaptation episodic (H4)? Three observable processes: persistence of a convention,
adaptation within the surviving population, contraction of the population using the old convention. Habit, inertia,
custody and inattention are NOT observable here and are never inferred.

## 2. Data: a held-out confirmatory analysis, not an independent replication
Every non-coinbase transaction outside the 1-in-100 discovery sample (int(txid[-8:], 16) mod 100 = 0 is skipped and
counted), from our own node, in blocks whose header time (UTC) falls in these ISO-week windows:
- W-A 2016-W01 to 2017-W39 (January 4, 2016 to October 1, 2017): early adoption baseline, covering the pre-activation
  period and the immediate post-activation weeks. SegWit activated at block 481,824 (August 24, 2017), inside W-A, so
  about five and a half weeks of W-A follow activation. W-A enters NO persistence test; it describes how prevalent the
  legacy format was before and just after support became available.
- W-B 2019-W02 to 2020-W52 (January 7, 2019 to December 27, 2020).
- W-C 2023-W01 to 2026-W48 (January 2, 2023 to November 29, 2026).
Scan ranges with margins (blocks outside the windows are dropped by week): 391,300-488,200; 557,000-663,600;
769,600-978,450. The discovery sample saw the same weeks (1 transaction in 100); the confirmation reads the other 99
from the same chain, periods and economic environment, so it is held-out, never called a replication. Already-seen
windows (2017-W40 to 2018-W52 full chain; 2021-22 full chain) are exploratory and enter no test.

## 3. Eligibility and change rule (unchanged from the validation scan)
Unit leg2: all inputs legacy single-key (prevout type pubkeyhash), exactly two outputs. Change R: the single non-round
output when exactly one output is a multiple of 100,000 sats and at least 100,000 (type-blind). R10 (10,000 sats) is a
reported sensitivity. Change type: legacy (pubkeyhash), P2SH, native SegWit v0, Taproot, other. Outcome: share of
R-identified change that is legacy (H1) or not legacy (H2, H4).

## 4. Hypotheses and decision rules
| Hypothesis | Role | Decides |
|---|---|---|
| H1 Persistence | Primary descriptive finding | Yes |
| H2 Release-linked adaptation | Primary event hypothesis | Yes |
| H3 Population contraction | Supporting hypothesis | Yes, narrow reading |
| H4 Episodic adaptation | Secondary, descriptive | No |

H1 Persistence. Statistic: pooled legacy-change share over all R-identified leg2 transactions in W-B and W-C
together (transaction-weighted). Uncertainty: 95% interval from a week-block bootstrap (consecutive 4-week blocks tiled
from each window's first week, a final partial block kept; blocks resampled with replacement within each window; 2,000
resamples; seed 23). THE INTERVAL DECIDES: SUPPORTED if the whole interval is at or above 80%; CONTRADICTED if the whole
interval is below 70%; MIXED otherwise (including an interval that straddles 80% or 70%). The point estimate is reported
and never decides alone. Annual shares (2019, 2020, 2023, 2024, 2025, 2026 to November) are reported against the 80%
line and decide nothing, so one unusual year cannot overturn the pooled result; W-A years are reported as baseline.

H2 Release-linked adaptation. Event (verified against bitcoincore.org/en/releases/0.20.0, read December 15, 2026):
Bitcoin Core 0.20.0, published June 3, 2020: "The wallet now by default uses bech32 addresses when using RPC, and creates
native segwit change outputs." A release is not adoption: Core is one wallet among many and users upgrade over time; H2
asks whether the population's change format moved distinguishably at the release, not how many users upgraded.
- Statistic rise(t): non-legacy share over weeks t..t+3 minus non-legacy share over weeks t-8..t-1 (each
  transaction-weighted). Event week t0 = 2020-W23 (Monday June 1, 2020); event span 2020-W15 to 2020-W26. The release
  was published on Wednesday June 3, 2020, so the event window includes two days before publication. It is kept as
  specified. A supported H2 therefore reads only as a change coinciding with the release week: not evidence of an
  immediate post-release response, not proof that users upgraded, and not proof that the release caused the change.
- Placebo dates (fixed now, before any held-out result): every week t in W-B whose 12-week span t-8..t+3 lies wholly
  inside W-B and does not overlap the 0.20.0 span or the 0.19.0 span (Core 0.19.0, November 24, 2019; event week
  2019-W48; span 2019-W40 to 2019-W51). This gives 46 placebo weeks, from 2019-W10 to 2020-W49.
- OVERLAP: neighbouring placebo weeks share most of their 12 weeks, so their rises are strongly correlated. The decision
  therefore uses the placebo MAXIMUM and MEDIAN, which do not depend on treating placebos as independent, and the rank
  of the event among placebos is reported as a rank, never as a p-value. Reported alongside, deciding nothing: the
  non-overlapping subset (greedy in time order: 2019-W10, 2019-W22, 2019-W34, 2020-W08, 2020-W35, 2020-W47; six spans,
  about the number of independent comparisons W-B allows) and 17 non-overlapping W-C spans.
- SUPPORTED if rise(t0) >= +2 percentage points AND rise(t0) is larger than every W-B placebo rise. CONTRADICTED if
  rise(t0) < +0.5 points OR rise(t0) is at or below the placebo median. MIXED otherwise.
- Secondary, reported only: rise at 0.19.0 (2019-W48) and its rank among the W-B placebos. The 2018 step at Core 0.16.0
  (February 26, 2018) is the exploratory analogue that motivated H2 and is not re-tested.

H3 Population contraction. Statistic: mean weekly count of R-identified leg2 transactions in 2023-W01 to 2025-W52
divided by the mean in W-B. SUPPORTED if the ratio is below 0.25; NOT SUPPORTED otherwise. Fixed reading: "the
identifiable legacy-input transaction population contracted relative to its earlier level"; never proof of turnover or
replacement, because counts also move with transaction demand, batching, fee-market conditions, the composition of
activity and the use of legacy infrastructure. Context ratios reported, deciding nothing: all leg2, any-legacy-input,
and native-SegWit-input two-output (seg2) transactions.

H4 Episodic adaptation (reported, never decides). In W-B and W-C separately: consecutive non-overlapping 4-week blocks
from the window's first week (a final partial block dropped); Change_k = non-legacy share of block k minus block k-1;
largest-rise contribution = largest positive Change_k / sum of positive Change_k. "Episodic" if >= 1/3. Reported with the
number of positive changes and, separately, the net start-to-end change, which is never used as total adaptation.

## 5. Smallest meaningful effects and detection capability
- H1: 80% persistence is the economically meaningful line (four in five change outputs still in the old format years
  after support); 70% marks clear erosion. The bootstrap interval is expected to be narrow relative to the 10-point gap
  between the lines (counts are in the millions); week-to-week variation is the binding uncertainty, which the
  week-block bootstrap carries.
- H2: +2 points in four weeks is the smallest meaningful step (in the discovery sample, the 2018 step at 0.16.0 was about
  +5). Detection capability: in the already-seen full-chain 2018 series, the 95th percentile of weekly rises was +2.6
  points and the largest +4.4; in 2021-22 rises reached +6 to +13 points without any release. So a release step is
  supported only if it exceeds every ordinary movement in W-B; a step of +2 to +4 points can be real and still fail
  this test. That is accepted: the question is whether the release is distinguishable from ordinary variation.
- H3: 25% is a large contraction (three quarters of the identifiable population gone); smaller contractions are
  reported but not claimed.

## 6. Population composition (descriptive)
Per calendar year, leg2 vs seg2 transactions: total output value, input count, input coin age (blocks), fee rate, and
share with an R-identified change. Collected as fine histograms (bins of 1/20 of a decade; input count 1-20 and 21+).
Reported as bands (value: under 100,000 / 100,000-1M / 1M-10M / 10M-100M / 100M+ sats; input count 1 / 2 / 3-5 / 6+;
age about under a day / to a month / to a year / over a year; fee rate about under 5 / 5-20 / 20-100 / 100+ sat/vB;
bands from bins are bin-approximate) with the largest band difference in points ("similar in that band" = within 5
points), AND quartile bins for every continuous variable. Similarity in observed characteristics is never used to
claim the populations are economically identical.

## 7. Fee comparison (counterfactual, labelled)
Per calendar year over leg2 transactions in the windows, three quantities kept separate: (a) actual fee paid;
(b) hypothetical fee for the same transaction with each legacy input replaced by a native SegWit input, outputs
unchanged, at the transaction's own fee rate: fee x (vsize - 79 x inputs) / vsize; (c) the estimated difference (a - b)
under that assumed construction. Sats primary; share of fees; USD at the Kraken daily price (geometric mean of the daily
high and low; a frozen copy, protocols/pf23/kraken_xbtusd_daily.csv through December 13, 2026, listed in the manifest) secondary. Never called money lost, a loss, an avoidable cost or a saving
anyone could have made.

## 8. Competing explanations (separate from the hypotheses)
Software defaults (H2 supported: association at a default change, not proof of cause; H2 contradicted: the 2018 step
does not generalise to 2020). Population contraction (H3 with H1 supported: decline mainly through a smaller
identifiable population). Inertia, custody, inattention: unobserved whatever the result. Concentration: median monthly
top-10 share of R-identified leg2 transactions by first-input script (hashed in memory on the PC, never published);
script groups are not operators.

## 9. Mechanics
Scan scan_f23.py (restartable 2,000-block parts on the PC; only aggregates leave it). Before the analysis,
validate_f23.py (parts complete, identities, sample share 0.9-1.1%, node reconciliation for the first part of each
range, every window week populated); if validation fails, the analysis does not run and the cause is documented. The
protocol, scan, validation, analysis and tests are frozen in a manifest timestamped on Bitcoin; the analysis runs once
through the run gate after the timestamp is attested, imports only the standard library and numpy, and its output is
published unchanged. After the run, the only decision is whether the evidence supports publication; no exploratory
questions are added.

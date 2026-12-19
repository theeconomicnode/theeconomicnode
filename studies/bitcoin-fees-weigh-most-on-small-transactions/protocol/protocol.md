# P022: confirmation protocol for #22 "Do fee shocks permanently drive small payments away?"

Status: FROZEN revision 4 (founder reviews Dec 14, 2026 14:21Z, 14:39Z and 14:52Z: boundary convention, large-payment
diagnostic, power gate, DISCORDANT class, readings kept apart, paired power simulation, 2026 window corrected; research
design APPROVED 14:52Z, freeze after the code audit; code audit done Dec 14 17:3xZ, see the last section). Frozen with
the scan, analysis and power code in protocols/MANIFEST-PDEC14.txt (OpenTimestamps by the stamp workflow). After the freeze
this file and the code are never edited; amendments only, logged in gates/FREEZE-LOG.md.

## Question and claims under test
Does small-value payment-shaped activity return to its expected path after a fee shock, or stay below it?
Founder decisions applied: p022/04, 06, 08, 11, 16 (Dec 14). The chain shows payment-SHAPED transactions, not
payments: every result is about measured activity, never proof of fewer economic payments, and never a causal claim
about fee episodes in general (only two independent episodes exist).

## Data (independent of the exploration)
Every non-coinbase transaction NOT in the 1-in-100 discovery sample, 2015-01-01 to the last Sunday before the run (node
tip minus 6, fixed once). New PC scan protocols/pdec14/scan_dec14.py (aggregates only; ONE pass serves P154, P022 and PF17), per UTC day: counts of
payment-shaped transactions (1-2 inputs, 1-2 non-OP_RETURN outputs, non-inscription, as q022_01-04) by the value of
the SMALLEST output, in log10 bins 0.01 wide per UTC day (so dollar bands are applied in the analysis, not the scan),
by specification flag (OP_RETURN present; smallest output <= 1,000 sats; all inputs Taproot key-path) and shape (1x1,
1x2, 2x1, 2x2). Real dollars in the analysis: sats x that day's Kraken XBT/USD geometric mid sqrt(high x low)
(data/external/kraken_xbtusd_daily.csv, as the exploration; never the Bitview close) x CPI-U(2024 average) / CPI-U
(that month), official monthly CPI-U (BLS CUUR0000SA0) added to data/external/ with its hash before the freeze
(exploration used typed annual values); a month not yet published uses the latest published month; a month BLS published without a value (October 2025, not collected during the federal shutdown) is filled by log-linear interpolation of its neighbours and marked `interpolated` in the file (pc/cpi_monthly.py). File fetched before the freeze: data/external/cpi_u_monthly.csv,
155 months 2014-01 to 2026-11, sha256 3718bf814a361c5c266c8a5e54d3672a1f551867c8f7e4bbaf59d1d06764964b (2025-10 interpolated: 324.461). Bands: under $1, $1-5, $5-20, $20-100, $100-1,000, $1,000+ (2024 dollars);
a bin straddling a band edge is assigned by its midpoint (bins are about 2.3% wide; documented approximation).

## Specifications (fixed, decision p022/11 and p022/16)
| Broad | all payment-shaped transactions | upper-bound activity measure |
| OP_RETURN-excluded | remove OP_RETURN constructions only | PRIMARY (preferred conservative measure) |
| Strict | also remove dust-only (<= 1,000 sats) | sensitivity |
| Taproot-key-excluded | OP_RETURN-excluded minus shapes whose inputs are all Taproot key-path | REQUIRED sensitivity |
Taproot key-path spending is not a token classifier: the last row tests robustness to a composition change, it never
replaces the primary. Outcome series: weekly OP_RETURN-excluded counts under $20 (2024 dollars).

## Episodes (dates FIXED now from the fee-only rule, explore/p022/code/a022.py on the discovery sample)
Rule: an episode starts when the weekly median fee exceeds 3x its trailing 52-week median for 2+ consecutive weeks and
ends in the first week back below 1.5x that trailing value (frozen at the start). Dates (week starts):
| Primary | 2020-07 | 2020-07-20 to 2021-06-07 |
| Secondary (one period) | 2023-24 | 2023-11-06 to 2024-02-19 (2023-05-01 to 2023-06-26 lies inside its pre-trend) |
| Reported only | 2017-18 | 2017-03-06 to 2018-02-12 (with the price-neutral control) |
| Reported only | 2022-07 | 2022-07-11 to 2022-07-25 (counter-example, a rise) |
| Sensitivity | 2019 onset | 2019-03-25 to 2019-10-07 |
| Sensitivity | 2020-05 | 2020-05-04 to 2020-06-08 |
| Sensitivity | combined 2019-21 | 2019-03-25 to 2021-06-07 |
The dates do not move with the confirmation data. The rule is re-applied to full-chain weekly fee medians and any
date difference is reported, never used.

## Two co-primary comparisons (never averaged, never the stronger one picked)
(a) Own trend: log-linear 104-week pre-trend; gap = mean log deviation in weeks 49-56 after the episode's end.
(b) Versus large payments: change in log(under-$20 / $1,000+ real) from the 13 weeks before the episode to weeks 49-56.
Intervals: moving-block bootstrap, 1,000 resamples, seed 22, 95%; 8-week residual blocks for (a), 4-week blocks within
pre and post for (b).

## Decision rule for the primary episode (2020-07) and the 2023-24 period (thresholds for founder approval)
Materiality line: a 10% shortfall, set as economic materiality, not significance.
Scale and boundary convention (founder review 14:21Z): every gap and every interval endpoint is on the percentage-gap
scale, 100 x (exp(log gap) - 1), negative = activity below its expected path. "Wholly below -10%" means the upper
endpoint is strictly less than -10.0; an interval touching -10.0 exactly does not qualify. "Wholly below 0" means the
upper endpoint is strictly less than 0.0; "includes 0" means lower <= 0 <= upper. Endpoints are compared unrounded.
- MATERIAL SHORTFALL: both comparisons' 95% intervals lie wholly below -10%.
- SHORTFALL: both intervals wholly below 0, but at least one reaches -10% or above.
- DISCORDANT (rev 3, founder review 14:39Z): one interval wholly below 0 and the other wholly above 0. The two
  comparisons contradict each other; reported as such, never as a shortfall or as no shortfall.
- MIXED: one interval wholly below 0, the other includes 0.
- NO SHORTFALL DETECTED: neither interval lies wholly below 0 (and the case is not DISCORDANT).
Three readings that are never interchangeable, each reported as a flag beside the class:
  no shortfall detected (the class above); material shortfall excluded (both lower endpoints above -10%); activity
  above its expected path (both intervals wholly above 0). Only the last could be called recovery, and only for the
  episode tested; power (below) decides how informative a NO SHORTFALL DETECTED class is.
Classified separately for 2020-07 (primary) and 2023-24 (secondary). Exploration (sample, OP_RETURN-excluded):
2020-07 own trend -29% [-45,-12], vs large -18% [-25,-10] (would be SHORTFALL, at the line); 2023-24 own trend
-40% [-63,-10], vs large -13% [-19,-7] (SHORTFALL). These are the reasons the 10% line must be fixed now, before data.

## Validity diagnostic for the large-payment reference (descriptive; founder review 14:21Z)
Reported for every episode alongside comparison (b): the weekly $1,000+ counts and the comparison ratio; the large
series' own 104-week trend gap (same method as (a)); structural breaks in the large series (least-squares single break,
with interval) and the coefficient of variation of weekly counts in the 13-week reference window against the series'
median for 13-week windows. A flagged reference (break inside the reference or post window, or reference volatility
above the 90th percentile of all 13-week windows) is reported as a LIMITATION of that comparison. The primary
comparison is never changed and no other comparator is substituted after the results are seen.

## Sensitivities (reported, never used to change a class)
Pre-trend 78 / 156 weeks; vs-large reference 26 weeks; post window 45-60 weeks; log-price covariate in (a); Broad,
Strict and Taproot-key-excluded specifications; under-$100 band; per-block denominators; price-neutral control =
ratio of counts in fixed-sat bands (10,000-100,000 sats vs 10,000,000+ sats), which no price move reclassifies.
Required in the write-up: postage check result (10,000-sat Taproot outputs: decline 21.5% with / 21.4% without).

## Descriptive (reported, not tested)
Equal-span annual counts by specification (weeks whose Monday falls in January-November, every year including the
latest, so years are comparable; a year whose data end before late November is marked partial); where the post-2023 decline sits (shape, value band, smallest-output
type); dear vs cheap days within month (level shift vs day-to-day response).

## Power results (power022.py rev 4, Dec 14, 2026; APPROVAL GATE; 1,000 synthetic histories per value, 500
bootstrap resamples each; Monte Carlo standard error of each probability <= 1.6 points)
Synthetic histories from the discovery sample's weekly series with a known true gap in weeks 49-56. PAIRED RESAMPLING
(founder review 14:52Z): for each pre-episode week the code takes two aligned values, the own-trend residual (log
under-$20 count minus its 104-week linear trend) and the ratio deviation (log under-$20/$1,000+ ratio minus its own
104-week linear trend). Each history draws ONE set of week indices (8-week moving blocks over the 104 pre weeks; one
contiguous 8-week block for the post window) and uses it for BOTH arms, so the observed dependence between the
comparisons is kept (correlation of the two aligned series: 2020-07 0.42, 2023-24
0.82). Own-trend arm = trend + drawn residuals, post = trend extrapolation + gap + residuals of the
post draw; large-payment arm = 13-week reference mean + ratio deviations of the last 13 drawn pre weeks, post = the same
mean + ratio deviations of the same post draw + gap. Each history is judged by the full frozen rule. Probability of each
class:
| 2020-07, true gap | 0 | -5% | -10% | -15% | -20% | -30% | -40% |
| MATERIAL SHORTFALL | 0.01 | 0.01 | 0.04 | 0.09 | 0.21 | 0.60 | 0.96 |
| SHORTFALL | 0.03 | 0.06 | 0.14 | 0.24 | 0.29 | 0.29 | 0.04 |
| DISCORDANT | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 | 0.00 |
| MIXED | 0.26 | 0.33 | 0.39 | 0.37 | 0.35 | 0.10 | 0.00 |
| NO SHORTFALL DETECTED | 0.69 | 0.60 | 0.43 | 0.29 | 0.15 | 0.01 | 0.00 |
| SHORTFALL or stronger | 0.03 | 0.06 | 0.18 | 0.33 | 0.50 | 0.89 | 1.00 |
| 2023-24, true gap | 0 | -5% | -10% | -15% | -20% | -30% | -40% |
| MATERIAL SHORTFALL | 0.02 | 0.05 | 0.07 | 0.11 | 0.21 | 0.39 | 0.65 |
| SHORTFALL | 0.05 | 0.07 | 0.10 | 0.12 | 0.15 | 0.18 | 0.16 |
| DISCORDANT | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| MIXED | 0.27 | 0.31 | 0.34 | 0.38 | 0.34 | 0.30 | 0.15 |
| NO SHORTFALL DETECTED | 0.66 | 0.56 | 0.48 | 0.38 | 0.30 | 0.14 | 0.03 |
| SHORTFALL or stronger | 0.07 | 0.12 | 0.17 | 0.24 | 0.36 | 0.57 | 0.82 |
Reading: the design does NOT reliably detect a 10% shortfall (SHORTFALL or stronger 0.17-0.18). It detects a 30%
shortfall with probability 0.89 for 2020-07 and 0.57 for 2023-24; 40%: 1.00 and 0.82. FALSE SHORTFALL at a true gap of
0: 0.03 for 2020-07 and 0.07 for 2023-24 (MATERIAL SHORTFALL 0.005 and 0.02). Pairing matters: with the two arms drawn
independently (same noise model, check run only) the false-shortfall rates were 0.01 and 0.03, because shared
small-payment shocks move both comparisons together, so agreement between them is less independent evidence than two
separate tests would give. Disclosed before the run: for 2023-24 (the secondary period) a SHORTFALL class carries a
false-alarm rate of about 7%; a MIXED or NO SHORTFALL DETECTED class is not evidence of recovery; a shortfall under
about 25% is mostly undetectable here. Limiting factor: the own-trend arm (residual lag-1 correlation 0.79-0.90,
trend projected about 1.5 years ahead); the full chain removes counting noise, not this. Rev 3's unpaired results
(300 histories) are superseded.
Code audit of the pairing (power022.py rev 4): one index vector per history drives the 104 pre weeks of BOTH arms
(ip) and one contiguous 8-week vector drives the post window of BOTH arms (iq); the vs-large reference is the last 13
positions of the same ip, i.e. the 13 synthetic weeks immediately before the episode, matching study022 (13-week
reference before the episode start, weeks 49-56 after its end, separate 4-week block bootstraps of reference and post,
own trend fitted on 104 pre weeks). False-alarm check with an independent seed and 2,000 histories: 2020-07 3.6%,
2023-24 6.9% (Monte Carlo 95% intervals about +-0.8 and +-1.1 points), so the 7% figure for the secondary period stands
and is printed with any 2023-24 SHORTFALL in the publication.

## Founder decisions (recorded)
- The 10% materiality line (founder reviews 14:21Z and 14:39Z).
- Research design approved (founder review 14:52Z); no further redesign.
- The post window for the 2023-24 secondary period is weeks 49-56 after 2024-02-19, i.e. about late January to mid-March 2025. 2026
  does NOT enter it. 2026's partial year (Jan 1-Nov 30) enters only the descriptive equal-span annual table, marked
  as partial (founder review 14:52Z).
- A prospective re-check in December 2027 on new data, reported as a Research Update outside this confirmation run
  (founder review 14:52Z).
- 2020-07 is the primary test; 2023-24 is secondary evidence and never an independent replication.

## Caveats fixed in advance
Payment-shaped is not payment; 2023-24 is a secondary period and never a replication of 2020-07 in the statistical
sense (two independent episodes only); the claim tested is whether payment-shaped on-chain activity shows persistent
shortfalls after selected fee episodes, never that payments disappeared, that users abandoned Bitcoin, or that fee
shocks generally cause permanent displacement; real-dollar bands move with price (hence the fixed-sat control); own-trend extrapolation
is fragile after booms (2017-18) or rebounds (2023-05); two independent episodes cannot support a general law;
Taproot key-path spending mixes ordinary wallets and token activity and cannot be separated.

## Scan validation before analysis (founder review 14:39Z)
validate_dec14.py checks the shared scan separately for each study BEFORE any analysis and opens no outcome measure. Common to all three: every 2,000-block part present and contiguous over the fixed range; the excluded discovery sample is 0.90-1.10% of transactions overall and 0.80-1.20% in every year; reconciliation against the node's own getblockstats (an independent code path) on the first part, the last part and three parts drawn with seed = end height: blocks counted equal heights, our transactions plus the excluded sample equal the node's non-coinbase transactions exactly, block weight matches exactly, our fees are 95-100% of the node's total. P022-specific: every day 2015-01-01 to the end date has payment-shape counts; shape keys and size bins are well formed; per day, payment shapes do not exceed non-inscription transactions; the Kraken price file covers every day and the CPI file every month to two months before the end (the carry-forward study022 allows). A study whose validation fails is not analysed and keeps no run marker; the failure file is pushed to its run folder, the cause is fixed without changing frozen code (a missing input file, an incomplete part), and the validation and analysis then run once. validation.json and its pass flags are recorded in RUN.json.

## Code audit before the freeze (Dec 14, 2026, after the founder's 17:19Z approval; no confirmation data exist)
study022.py was checked line by line against this text: specifications, real-dollar conversion (geometric mid x CPI
ratio, latest published month, bin midpoint), 104-week pre-trend, weeks 49-56 after the episode end, 13-week
reference, 8-week (own trend) and 4-week (reference, post) block bootstraps, seed 22, 1,000 resamples, the five classes
with strict unrounded endpoints, the three flags, the sensitivities and the equal-span annual table all match. Four
items the text promised were missing from the code and were added before the freeze (descriptive or reported only;
no decision rule changed): (1) the episode rule re-applied to full-chain weekly fee medians (median of the days'
non-inscription median fee rates; the same loop as explore/p022/code/a022.py), reported beside the fixed dates; (2) the
95% interval of the large-series break week (8-week moving-block bootstrap of the two-mean residuals, 1,000 draws);
(3) the descriptive tables: annual under-$20 counts by real band, by shape and by the smallest output's script type
(new scan table p022t, OP_RETURN-excluded; validate_dec14.py checks it equals the OP_RETURN-excluded shapes per day and
bin), and dear vs cheap days (per year, the mean within-month difference in log daily under-$20 counts between the
dearest and cheapest third of days); (4) the latest year is labelled calendar-partial in the annual table. Kraken file
extended through 2026-12-13 from the Dec 14 weekly refresh (identical to the archive on all 715 overlapping days).
Synthetic end-to-end test protocols/p022/test_study022.py (planted 40% lasting drop after 2020-07 -> MATERIAL
SHORTFALL; no planted drop in 2023-24 -> not material; fee rule re-finds both planted spikes) passes.

## Run
pc/pdec14-run.sh, installed root-owned as /usr/local/sbin/econ-pdec14: one shared scan (scan_dec14.py) for P154,
P022 and PF17, then each frozen analysis once (marker file per study).
Outputs gates/study-22/p022-run/{results022.json,RUN.json}. Parts stay on the PC.

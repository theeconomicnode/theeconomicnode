# P154: confirmation protocol for #154 "Do people tidy up their bitcoin when fees are cheap?"

Status: FROZEN revision 4 (approved by the founder Dec 14, 2026 17:22Z subject to the H3 power sentence, added; founder reviews Dec 14, 2026 14:21Z, 14:39Z and 14:52Z: H3 on the percentage-point scale,
per-era decision tables, zero-merge days; rev 4 = L = 0.08, H3 decided on 2020-end pooled with era-specific control
slopes and an era-disagreement warning, power at 1,000 histories with Monte Carlo uncertainty). Frozen with the scan, analysis and power code
in protocols/MANIFEST-PDEC14.txt (OpenTimestamps by the stamp workflow). After the freeze
this file and the code are never edited; amendments only, logged in gates/FREEZE-LOG.md.

## Question and the claim under test
Founder's central hypothesis (frozen wording, decision p154/07, Dec 14 01:48Z): "Bitcoin housekeeping is relatively
insensitive to settlement costs in frequency, but sensitive in scale and composition."
Housekeeping = merging many coins into few, recognised by structure only. The chain shows transactions, never who
merged or why: no claim about intent, wallets or coin-selection rules is tested here.
Exploration (1-in-100 discovery sample, explore/p154/01-12) motivated three results, tested here on independent data.

## Data (independent of the exploration)
Every non-coinbase transaction NOT in the discovery sample (int(txid[-8:],16) % 100 != 0), blocks from 2015-01-01 to
the node tip minus 6 at the start of the run (height fixed once, stored). Inscriptions (any Taproot script-path input,
or a 330/546-sat Taproot output) excluded from every class and counted only in the day totals.
New PC scan protocols/pdec14/scan_dec14.py (aggregates only; ONE pass serves P154, P022 and PF17), per UTC day:
- day totals: n_tx, vbytes, fees, inscription count; fee-rate median (from a log10 histogram, bins 0.005 wide);
- per class (strict / probable / ambiguous / multi): count, inputs, vbytes, fees, input value;
- strict merges by input-count bin (3-9, 10-49, 50-99, 100-499, 500+): count, inputs, and inputs by input-value band
  (<1k, 1k-10k, 10k-100k, 100k-1M, 1M-10M, 10M+ sats), and by input script type;
- strict-merge inputs by break-even band R = marginal input vB x the merge's fee rate / input value
  (<0.5%, 0.5-1%, 1-5%, 5-20%, 20-50%, 50%+), input vB by script type (fixed table in the scan code).
Block fullness: mean block weight / 4,000,000 per day, recorded by the same scan.
Window: 2015-01-01 to the last Sunday before the run. Eras fixed: 2015-19, 2020-22, 2023-end.

## Definitions (as the exploration, unchanged)
Among transactions with 3 or more inputs, counting non-OP_RETURN outputs: strict = 1 output; probable = 2 outputs, no
change-shaped pattern; ambiguous = 2 outputs with exactly one round output (multiple of 100,000 sats) or two script
types of which exactly one matches the inputs' dominant type; multi = 3+ outputs. Lower / central / upper housekeeping
= strict / strict+probable / all four. Fee measure = the day's median fee rate over all non-inscription transactions.

## Model (fixed)
Daily regression on log(day median fee rate) with controls log n_tx, inscription share, block fullness, day of week and
calendar-month fixed effects, estimated separately per era. Outcome scale (rev 3, founder review 14:39Z):
- H1: log(daily strict-merge count); coefficient = elasticity.
- H2: log(inputs per strict merge); coefficient = elasticity.
- H3: the UNTRANSFORMED share of the day's strict-merge inputs under 10,000 sats, in percentage points (0-100), with
  log(inputs per strict merge) added as a control; coefficient = percentage points per log-fee unit.
Days with no strict merge (none expected on the full chain after 2015) are excluded from all three regressions and
counted in the results. Uncertainty: calendar-quarter block bootstrap, 1,000 resamples, seed 154, percentile 95%
intervals; endpoints compared unrounded.

## Hypotheses and decision rules (applied per era, then combined by the tables)
H1 frequency (elasticity of the daily strict-merge count), an EQUIVALENCE test: SUPPORTED means the elasticity is shown
to lie within +-L; a failure to reject 0 is never read as insensitivity, and INCONCLUSIVE is never presented as
evidence of fee insensitivity. Per era: INSIDE if L-bounded (-L < lower and upper < +L);
OUTSIDE if the interval lies wholly beyond the line (lower >= +L or upper <= -L); otherwise UNDETERMINED.
| 2015-19, 2020-22, 2023-end | Overall |
| all three INSIDE | SUPPORTED (insensitive; an informative null) |
| 2020-22 or 2023-end OUTSIDE | CONTRADICTED |
| any other combination | INCONCLUSIVE |
H2 scale (elasticity of inputs per strict merge). Per era: MET if the point is <= -0.05 AND the upper endpoint < 0;
otherwise NOT MET.
| 2020-22 | 2023-end | Overall |
| MET | MET | SUPPORTED |
| NOT MET | NOT MET | NOT SUPPORTED |
| one MET, one NOT MET | | INCONCLUSIVE |
2015-19 is reported, not decided.
H3 composition (under-10,000-sat share, percentage points per log-fee unit, inputs per merge held fixed). DECIDED ON
2020-END POOLED (founder review 14:52Z): one regression over 2020-01-01 to the end with ONE fee coefficient; era
intercepts are nested in the calendar-month effects, and every control (log n_tx, inscription share, block fullness,
log inputs per merge, day of week) gets an era-specific slope (2020-22 vs 2023-end), so the pooled fee coefficient is
not obtained by assuming the two regimes share their other relationships. SUPPORTED if the pooled point is <= -0.7
AND its upper endpoint < 0; otherwise NOT SUPPORTED. Reported beside it, never deciding: the separate 2020-22 and
2023-end estimates with intervals (and the rev 3 per-era table outcome), and an ERA-DISAGREEMENT WARNING, printed with
the H3 result, if the two era points differ in sign while at least one era's interval excludes 0, or if the 95%
interval of their difference (independent quarter resamples; the eras share no quarter) excludes 0. With a warning,
the publication says the pooled coefficient averages two eras that behave differently and leads with the era
estimates. The era bootstraps use seeds 154 (2015-19), 155 (2020-22) and 156 (2023-end) for the share, so the two
eras' resamples are independent. H3 tests composition, never the reason small coins are left out.
H1-H3 are reported separately; the overall reading is written from their combination, never one verdict. Each result
then faces the three materiality judgements (statistical confidence, economic significance, contribution) at the gate.

## Small-effect line L for H1: L = 0.08 (founder review 14:52Z)
A doubling of fees changes the number of merges by under 5.7% (2^0.08 = 1.057): economically small next to the scale response
(inputs per merge, H2), which was -0.11 to -0.20 per log-fee unit in the exploration, 1.4 to 2.5 times this line. The
line is justified by that comparison and by the power check, which shows L = 0.05 would make H1 INCONCLUSIVE in most
histories even when the true elasticity is exactly 0. The H1 outcome at L = 0.05 is reported beside the decision.
Exploration (sample) count elasticities: -0.04 (-0.09,+0.02), -0.02 (-0.05,+0.01), -0.02 (-0.07,+0.02).

## Power results (power154.py rev 4, Dec 14, 2026; discovery-sample inputs; 1,000 simulated histories per value, 200
bootstrap resamples each; Monte Carlo standard error of each probability <= 1.6 points, stored per cell in power154.json)
Probability that the complete rule returns SUPPORTED. Two noise levels: full-chain approximation (the sample's counting
noise removed; the relevant case) and sample noise (conservative bound).
| H1 true elasticity | 0 | +0.02 | -0.02 | +0.04 | -0.04 | +0.06 | -0.06 |
| L = 0.08, full-chain approx | 0.833 | 0.624 | 0.729 | 0.243 | 0.309 | 0.020 | 0.037 |
| L = 0.08, sample noise | 0.478 | 0.293 | 0.370 | 0.077 | 0.115 | 0.004 | 0.013 |
| L = 0.05, full-chain approx (reported) | 0.190 | 0.070 | 0.087 | 0.003 | 0.003 | 0.000 | 0.000 |
| H2 true elasticity (both eras) | 0 | -0.05 | -0.08 | -0.11 | -0.15 | -0.20 |
| full-chain approx | 0.000 | 0.181 | 0.763 | 0.960 | 0.999 | 1.000 |
| sample noise | 0.001 | 0.082 | 0.352 | 0.602 | 0.839 | 0.981 |
MDE at 80% (full-chain approximation): about -0.085. Exploration estimates -0.20 and -0.11: power 0.96 or more.
| H3 true effect, pp per log-fee unit (2020-end) | 0 | -0.7 | -1.5 | -2.0 | -2.5 |
| POOLED (decides), full-chain approx | 0.027 | 0.142 | 0.411 | 0.653 | 0.832 |
| POOLED (decides), sample noise | 0.020 | 0.155 | 0.443 | 0.628 | 0.818 |
| per era, rev 3 rule (reported only) | 0.002 | 0.008 | 0.091 | 0.244 | 0.447 |
H3 pooled: false SUPPORTED at a true 0 about 2-3%; power about 0.75 to 0.85 at the exploration estimates (-2.3 and -2.6);
MDE at 80% about -2.4.
H3 is designed to confirm a composition response of approximately the magnitude observed in exploration; it has low
power for effects close to the -0.7 percentage-point decision threshold (about 14% at -0.7). Failure to support H3
therefore does not rule out smaller composition effects, and a NOT SUPPORTED H3 is never presented as evidence that
composition does not respond to fees (founder review Dec 14, 2026 17:22Z). The era-specific control slopes cost some power against rev 3's simpler pooled model (0.88
from 60 histories), the price of not assuming the two regimes share their other relationships.
H1 at L = 0.08: SUPPORTED about 83% of the time at a true 0 (full chain), 62-73% at +-0.02, 24-31% at +-0.04, 2% at
+0.06; at L = 0.05 it would be 19% at a true 0.
Assumptions: the true daily pattern equals the sample's; quarters resampled with replacement; the full-chain
approximation removes the sample's counting noise (1/n for log counts, CV^2/n for log inputs per merge, binomial for
the share), which is an approximation, not a guarantee.

## Descriptive (reported, not tested)
Bytes per coin; BTC per merge; lower / central / upper housekeeping shares of block space and of fees by era (the gap
between the two is reported as an observation); break-even R band shares of included coins on cheap vs dear days
(within-month fee terciles), by input type. The no-selection repricing benchmark stays exploratory (explore/p154/12).

## Robustness (reported, never used to change a class)
Within-month fee percentile in place of log fee; probable and central classes in place of strict; excluding 500+ input
merges; under-100,000-sat share for H3; Taproot-key inputs excluded from H3 (many tiny Taproot coins since 2023); the
H3 checks are run per era and on the pooled 2020-end model (with the fee percentile as a third pooled check).

## Caveats fixed in advance
Structure is not intent; the change-shape rules misclassify some payments both ways (hence three bounds); fee and
transaction mix move together, so the fee coefficient is an association conditional on the controls, not a causal
price effect; future fees avoided by merging are not observable per coin; whether left-out small coins are merged
later (temporary vs persistent exclusion) needs UTXO linkage and is NOT part of this run.

## Scan validation before analysis (founder review 14:39Z)
validate_dec14.py checks the shared scan separately for each study BEFORE any analysis and opens no outcome measure. Common to all three: every 2,000-block part present and contiguous over the fixed range; the excluded discovery sample is 0.90-1.10% of transactions overall and 0.80-1.20% in every year; reconciliation against the node's own getblockstats (an independent code path) on the first part, the last part and three parts drawn with seed = end height: blocks counted equal heights, our transactions plus the excluded sample equal the node's non-coinbase transactions exactly, block weight matches exactly, our fees are 95-100% of the node's total. P154-specific: every day 2015-01-01 to the end date has a block; merge classes, input bins, value bands and break-even bands are known labels; per day, merges do not exceed non-inscription transactions, strict merges agree between the class and input-bin tables, value-band inputs equal strict-merge inputs, and the fee histogram does not exceed non-inscription transactions. A study whose validation fails is not analysed and keeps no run marker; the failure file is pushed to its run folder, the cause is fixed without changing frozen code (a missing input file, an incomplete part), and the validation and analysis then run once. validation.json and its pass flags are recorded in RUN.json.

## Run
pc/pdec14-run.sh, installed root-owned as /usr/local/sbin/econ-pdec14: one shared scan (scan_dec14.py) for P154,
P022 and PF17, then each frozen analysis once (marker file per study), after the PC queue ahead of it. Outputs gates/study-154/p154-run/{results154.json,RUN.json}. Parts stay on the PC.

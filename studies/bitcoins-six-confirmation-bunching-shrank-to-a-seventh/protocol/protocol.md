# PF17: confirmation protocol for F17 "Did bitcoin users stop waiting for six confirmations?"

Status: FROZEN revision 4 (founder reviews Dec 14, 2026 14:21Z, 14:39Z and 14:54Z applied; rev 4 = combined 6-7 window
as the primary measure, explicit weighted B1 interpolation, H2b defined as a separate confirmatory hypothesis, S = 5
by the founder's power rule, 1,000-history power with Monte Carlo intervals). FROZEN after the founder's approval
(Dec 14, 2026 17:19Z), with the scan, analysis and power code in protocols/MANIFEST-PDEC14.txt (OpenTimestamps by the
stamp workflow); afterwards amendments only (gates/FREEZE-LOG.md). Stage B read of Hicks et al. 2025 done before the
freeze (explore/pF17/PRIOR-RESEARCH.md): normative model only, predicts larger values wait longer (the prediction H3
confronts); no design change.

## Question and claims under test
How much settlement assurance do bitcoin users require, and did it change? Measured as bunching of coin spends at an
age of exactly six blocks (a coin spent when its funding transaction has six confirmations), against what neighbouring
ages predict. Founder decisions applied: pF17/03, pF17/06 (Dec 14). The chain shows when coins were spent, not why:
no claim that anyone waited deliberately or that a named service changed its policy.

## Data (independent of the exploration)
Every non-coinbase spend NOT in the 1-in-100 discovery sample, 2015-01-01 to the last full month before the run (node
tip minus 6, fixed once). New PC scan protocols/pdec14/scan_dec14.py (aggregates only, qf17_04 layout; ONE pass serves P154, P022 and PF17): per calendar month x spent-coin
value band (sats: under 100k, 100k-1M, 1M-10M, 10M-100M, 100M+ = 1 BTC+; qf17_04 bands; H3's "100k-10M" pools the
second and third) x spend age in blocks 0-24: count of inputs spent.
Coin value is the spent coin's value, never the payment's value.

## Measure (fixed; rev 3 after the power check of Dec 14, 2026)
Excess at depth k = observed spends at age k / expected spends at age k - 1, in percent. Convention window = ages 6 and
7: a spend broadcast when its coin reaches six confirmations is often mined one block later, so age 7 carries part of
the same bunching (2015-18 sample: +15 to +23% at 7). Neither 6 nor 7 is ever used in any baseline. Baselines:
B1 log-linear interpolation between the nearest ages outside the window on each side of k (for k = 6: ages 5 and 8);
B2 quadratic in log n over ages 3-14, excluding k and the window; B3 year-on-year (prior year's count at k scaled by
the change at the B1 neighbours; measures change, not level). Placebo depths 4, 9, 10, 11 (5 and 8 dropped: 5 shows
its own dip in every year, 8 sits next to the window), computed the same way.
PRIMARY MEASURE (rev 4, founder review 14:54Z): the combined convention-window excess
  E67 = (n6 + n7) / (e6 + e7) - 1, in percent,
where e6 and e7 are the expected counts at ages 6 and 7 from the baseline, never using ages 6 or 7. Under B1 the
interpolation is weighted by position between ages 5 and 8 (log-linear, explicit):
  e6 = n5^(2/3) * n8^(1/3),   e7 = n5^(1/3) * n8^(2/3).
Under B2, e6 and e7 are the fitted quadratic's values at 6 and 7; under B3, each is the prior year's count at that age
scaled by the change at ages 5 and 8. Placebo excess E_k (k = 4, 9, 10, 11) is the single-age excess under the same
baseline (B1 for k = 4 uses ages 3 and 5; for k = 9 ages 8 and 10; and so on, each at the midpoint). E6 and E7 are
reported separately as descriptive results. Intervals: month-block bootstrap within year, 1,000 resamples, seed 17,
95%.

## Hypotheses and decision rules
- H1 a six-block convention existed: in each year 2015-2018, D = E67 - max(E4, E9, E10, E11) is computed in EVERY
  bootstrap resample (founder review 14:21Z), under B1 and under B2 separately; the year passes if the 95% interval of
  D lies wholly above 0 (lower endpoint strictly > 0) under both baselines. SUPPORTED if all four years pass; NOT
  SUPPORTED if none does; INCONCLUSIVE otherwise.
- B2 computation (explicit): the quadratic in log n is fitted on ages 3-14 with ages 6 and 7 removed (and, for a
  placebo depth k, k removed too); it is evaluated separately at age 6 and at age 7; the two fitted COUNTS are added
  and E67 is formed from that sum. Each placebo depth uses its own exclusion (its own age plus the window under B2;
  its two nearest neighbours outside the window under B1). protocols/pf17/test_studyf17.py recomputes B1 and B2
  independently (own normal-equation solver) and must pass before the freeze. H1 needs B1 AND B2; H2 is decided by B1;
  the publication shows the B1 and B2 results side by side for every hypothesis, never one alone.
- H2 it faded (material disappearance under the margin S): in each year 2022-2025, W = E67 minus the placebo mean
  under B1 has a 95% interval inside +-S. SUPPORTED if all four years pass; CONTRADICTED if any year's interval lies wholly above +S; INCONCLUSIVE otherwise. B2 and B3 are
  reported beside it. B1 deciding is a deliberate estimand choice, not a way round the B1-B2 disagreement: the
  question is whether spends at the convention depths stand out from the IMMEDIATELY neighbouring depths, which is what
  B1 measures; B2 measures departure from a smooth curve over ages 3-14 and absorbs local curvature (2022-2025 on the sample: B2
  sits 3.5-4.6 points below B1). The H2 rule is also computed under B2 and reported next to the B1 outcome, with
  the B1 minus B2 gap per year, in the results table and the publication, not only in the appendix.
- H2b it weakened (substantial historical weakening; separately pre-specified CONFIRMATORY hypothesis, motivated by the
  discovery sample's readings, never presented as independently discovered): R = W(2022-2025) / W(2015-2018), where
  W(period) = B1 E67 minus the B1 placebo mean, both computed on that period's POOLED histogram (all bands, all 48
  months summed). Bootstrap: in each of 1,000 resamples (seed 17), the 12 months of each of the eight years are redrawn
  with replacement within their year, both periods independently; both pooled histograms are rebuilt and BOTH W values
  (numerator and denominator) recomputed inside every replicate. Resampling units are calendar months (the scan's
  finest time unit); the two periods share no month. Denominator guard: if W(2015-2018) is below 5 points at the point
  estimate or in ANY replicate, the ratio is not bounded and H2b is INCONCLUSIVE (on the sample the denominator is
  26.3, minimum over 1,000 replicates 21.6). SUPPORTED if the 95% upper
  endpoint of R < 0.25; NOT SUPPORTED if the lower endpoint >= 0.25; INCONCLUSIVE otherwise. H2 and H2b answer
  different questions (has it become materially absent vs. has it fallen to under a quarter of its historical level)
  and are reported side by side.
  Timing reported for both (descriptive): break month by least squares on the monthly B1 W series (point estimate), and
  the pre-specified candidate step January -> February 2019 as a single difference (three months either side).
- H3 the convention was not strongest for the largest coins: in 2015-2018 pooled, the convention-window excess for 1 BTC+
  coins minus that for 100k-10M sats coins (W under B1, per band) has a 95% interval that does NOT lie wholly above 0. CONFIRMATORY (founder
  review 14:21Z). It tests a difference between spent-coin value bands, never payment values or economic risk.
  Wording is asymmetric (founder review 14:39Z): SUPPORTED reads "no evidence that the largest coins showed a stronger
  six-block effect" (and, if the interval also lies inside +-S, "evidence against a materially stronger effect for the
  largest coins"); it never reads "the effect was equal across value bands". CONTRADICTED (interval wholly above 0)
  reads "the largest coins showed a stronger six-block effect".
Results reported separately; overall reading from their combination; then the three materiality judgements.
Interpretation boundary (founder review 14:21Z), fixed for the publication: H1 + H2 both SUPPORTED reads "six-block
bunching was historically distinctive and, under this measure, is no longer materially distinctive (within +-S)",
never "it disappeared" and never "users stopped waiting". With S = 5, a SUPPORTED H2 means the window excess is shown
to lie within +-5 points of the placebo mean, NOT that it vanished; the publication says so. H1, H2, H2b and H3 are
reported separately; success on one never compensates for failure on another, and a mixed result is reported as mixed. H2 establishes that the measured on-chain spending pattern
is no longer materially distinctive under the specified measure; it says nothing about off-chain policies.

## Small-effect line S for H2: S = 5 points (founder rule 14:21Z applied: "S = 2 subject to power, else 5")
Power check rev 4 (powerf17.py, combined window measure, B1 decides, 1,000 simulated histories x 200 bootstrap
resamples; 95% Monte Carlo (Wilson) intervals in brackets). The simulation applies the COMPLETE H2 rule: all four
years 2022-2025 must pass, each with its own interval, so each probability is for the joint four-year decision. Ages 6
and 7 are scaled by one common factor so the TRUE window excess minus placebo mean equals the value shown, keeping
their observed 6:7 split. Probability H2 is SUPPORTED:
| true W (points) | 0 | 1 | 2 | 3 | 5 |
| S = 2, realistic | 0.000 [0.000, 0.004] | 0.000 [0.000, 0.004] | 0.000 [0.000, 0.004] | 0.000 [0.000, 0.004] | 0.000 [0.000, 0.004] |
| S = 5, realistic | 1.000 [0.996, 1.000] | 0.995 [0.988, 0.998] | 0.458 [0.427, 0.489] | 0.000 [0.000, 0.004] | 0.000 [0.000, 0.004] |
| S = 2, no month heterogeneity | 1.000 [0.996, 1.000] | 1.000 [0.996, 1.000] | 0.000 [0.000, 0.004] | 0.000 [0.000, 0.004] | 0.000 [0.000, 0.004] |
| S = 5, no month heterogeneity | 1.000 [0.996, 1.000] | 1.000 [0.996, 1.000] | 1.000 [0.996, 1.000] | 1.000 [0.996, 1.000] | 0.000 [0.000, 0.004] |
"Realistic" keeps each sample month's own histogram (x99, Poisson): the sample's month-to-month variation is almost
entirely real (extra-Poisson s.d. 0.06-0.26 on log counts, Poisson part under 0.03), so this model is close to what
the full chain will show, not merely conservative. "No month heterogeneity" removes that real variation and is a
lower bound on noise only. Under the realistic model S = 2 can never be SUPPORTED, even at a true value of 0, so by
the founder's pre-stated rule S = 5. With S = 5, H2 is SUPPORTED with probability about 1.00 when the true value is 0-1
point, about 0.46 at 2, and 0 at 3 or more: in practice "within +-5" requires the true value to be about 2 points or
less. CORRECTION of rev 3: rev 3 reported S = 2 as usable because its simulation replaced each month's age-6 count with
a smooth expected value, removing the real heterogeneity at that age; rev 4 scales the observed counts instead.
Exploration readings (sample, rev 4 measure W = E67 minus placebo mean, B1): 2022 +5.4, 2023 +2.5, 2024 +4.0, 2025
+3.8 points (B2: +1.2, -2.1, -0.4, +0.3); 2015-18: +29.5, +23.9, +31.0, +22.1. On these readings H2 is likely
INCONCLUSIVE or CONTRADICTED (2022) even at S = 5; H2b tests the weakening directly (sample ratio about 0.15).

## Descriptive (reported, not tested)
Excess at depths 1-3 (low-depth baseline unstable: no migration claim); the 2023 dip (documented measurement
sensitivity, METHODS-KNOWLEDGE A5, no economic reading); reversal-cost context (hash rate, recorded reorg depths);
public confirmation-policy chronology (corroboration only, services named only from their own documents).

## Power for H1 (powerf17.json)
Probability all four years 2015-2018 pass the resample-wise rule (E67 minus the largest placebo, both B1 and B2) at
the observed historical pattern: 0.999 [0.994, 1.000] (realistic), 1.000 [0.996, 1.000] (no month heterogeneity).
A probability of 1.000 from 1,000 histories means at least 0.996 (Wilson lower bound), not exactly 1.

## Caveats fixed in advance
Age in blocks is confirmations only for spends of coins created by a single funding transaction; one spender's
automation can create a bunch (the placebo depths and value bands guard against reading one actor as a convention,
not perfectly); coin value is not payment value; a convention can persist off-chain (custodial ledgers) where the
chain cannot see it.

## Scan validation before analysis (founder review 14:39Z)
validate_dec14.py checks the shared scan separately for each study BEFORE any analysis and opens no outcome measure. Common to all three: every 2,000-block part present and contiguous over the fixed range; the excluded discovery sample is 0.90-1.10% of transactions overall and 0.80-1.20% in every year; reconciliation against the node's own getblockstats (an independent code path) on the first part, the last part and three parts drawn with seed = end height: blocks counted equal heights, our transactions plus the excluded sample equal the node's non-coinbase transactions exactly, block weight matches exactly, our fees are 95-100% of the node's total. PF17-specific: every month 2015-01 to the end month has spends at ages 0-24; ages lie in 0-24 and value bands are known labels. A study whose validation fails is not analysed and keeps no run marker; the failure file is pushed to its run folder, the cause is fixed without changing frozen code (a missing input file, an incomplete part), and the validation and analysis then run once. validation.json and its pass flags are recorded in RUN.json.

## Code audit before the freeze (Dec 14, 2026; no confirmation data exist)
studyf17.py checked against this text: bands, ages 0-24, B1 neighbours and weights, B2 exclusions, B3 scaling, placebo
depths, H1 resample-wise rule under B1 and B2, H2 (B1 decides, B2 reported with the gap), H2b pooled ratio with the
denominator guard, H3 asymmetric rule, timing. Added before the freeze (reported only, no decision rule changed): months
after the end month are left out of a year's histogram (so the partial latest year has no empty months); excess at
depths 1-3 (descriptive); H2b and H3 also under B2 (point estimates), so B1 and B2 stand side by side for every
hypothesis. Tests: test_studyf17.py (independent B1/B2 recomputation) and test_studyf17_e2e.py (planted +30% -> +2%
window excess: H1, H2, H2b, H3 SUPPORTED, ratio near 2/30) pass.

## Run
pc/pdec14-run.sh, installed root-owned as /usr/local/sbin/econ-pdec14: one shared scan (scan_dec14.py) for P154,
P022 and PF17, then each frozen analysis once (marker file per study).
Outputs gates/study-F17/pf17-run/{resultsf17.json,RUN.json}. Parts stay on the PC.

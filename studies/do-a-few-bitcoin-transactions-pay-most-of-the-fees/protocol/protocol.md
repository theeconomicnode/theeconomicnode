# #78 Freeze-readiness design note, version 7 (Dec 23, 2026)

Status: for the founder's QA session. Replaces versions 1 to 6. Version 7 applies the founder's Dec 23 02:23Z decisions on the rehearsal: ties included with qf078_08 references; cross-era C3 pairs excluded; C3 descriptive only. STATUS TABLE:
| Gate | Status |
| Literature search re-check (two searches; see 14-...) | Complete, search-level only; full texts of additional papers not read and not required by that scope; says "none found", not "none exists" |
| Reference code and 14 synthetic tests | Complete |
| Seen-data rehearsal qf078_08 | Complete; every difference explained (file 15); founder decisions recorded in section 9 |
| Partition mechanism 4A | Part done: the hash rule is identical in scan 2, in the frozen helper used by F95/F96, #61 and F157, and in the kept-scan code (checked by reading the three). Outstanding: discovery share by year within 0.95-1.05% and no eligible transaction lost or assigned twice, which need the full-population counts from the kept table (about 2-3 days; counts only, no held-out fees or sizes) |
| Founder review of the QA evidence | Outstanding |
Nothing is frozen, no held-out data was read, no new query was run. Discovery numbers come from qf078_01 to qf078_07. Items marked PROPOSED are yours to change. This version applies the founder's Dec 23 01:39Z assessment: C5 removed from the confirmatory claims, C2 and C4 split, C1 and C3 defined exactly, the held-out tail rule fixed, and two QA gates added.

Builds on: the discovery record (06, 08) and the stage B check. Adds beyond: the measures and pass rules are fixed before the held-out transactions are read.
Wording: "validated against the remaining transactions from the same historical period" (class C). Never "confirmed" alone, never "replicated".

## 1. A correction to version 1
Version 1 said the next-day-also-top rate stays at or above 60% in 2016-2024. That was the raw rate. The detrended rate from qf078_07 is much lower, for example 2016 0.46 (91-day), 2018 0.78, 2023 0.72, 2025 0.26, and the null-model rate is 0.39 (2016), 0.64 (2018), 0.47 (2023). So most of the raw persistence is slow drift, as the Dec 21 record warned. C4b below is rewritten on that basis.

## 2. Frozen definitions (apply to every claim)
- Population: held-out transactions only (the 99 in 100 not in the discovery sample), years 2016-2025, calendar year of block time, UTC. The reserved last 12 months (from 2025-12-18) stay untouched; 2025 has 351 days.
- Fee: total fee in sats paid by the transaction. Fee rate: fee / vsize, sat/vB. Transactions with zero fee or zero vsize are kept in fee totals but excluded from rate ranking; their counts are reported per year.
- Share of fees: fees of the group / all fees of that year in the held-out population (all transactions in the denominator).
- Top x% by fee: the ceil(x% of N) highest-fee transactions of that year; ties at the boundary are all included, and the realised group size is reported.
- Discovery reference values and their 95% bootstrap intervals are copied from qf078_07 into the protocol file with the run hash, before the run.
- Years before 2016 are excluded: too few sampled transactions (2013 top 0.1%: 5-37% interval).

## 3. Claims

**C1 Concentration level (primary).** For each year 2016-2025, the held-out top-10% and top-1% fee shares agree with the discovery values.
- Margin PROPOSED: 30% of the smallest meaningful difference, so 3 points (top 10%) and 1.5 points (top 1%). Reason: a deviation of that size cannot change a reading based on a 10-point or 5-point difference.
- A year passes only if the absolute deviation is within the fixed margin. The discovery 95% interval is reported beside it as an uncertainty reference and never overrides a miss: a year outside the margin is a failure of the equivalence rule even if it overlaps the interval. 2018, 2023 and 2024 are named in the report so a good average cannot hide them.
- Reported with it: every annual deviation, and the mean signed deviation across years (bias). The claim passes only if every year passes and the mean signed deviation is within the bias limit: 1.0 point for the top-10% share and 0.5 point for the top-1% share (one third of each margin, applied to each measure separately; both limits are written in the protocol and the machine-readable output).

**C2a Size tail (primary).** For each year, the median vsize of the transactions in the top-0.1% fee group divided by the median vsize of all held-out transactions of that year (discovery 60-220; the exact per-year discovery value from qf078_07 is copied into the protocol, not a range). Passes if at least 30 AND within a factor of 2 of the discovery value. The realised size of the top-0.1% group after ties are included is reported with it. The numerator (median vsize of the top-0.1% group), the denominator (median vsize of all held-out transactions that year) and the ratio are reported as three separate numbers, with the full distribution of the ratio across years. The 30 is PROPOSED as the lowest ratio that still means "a size tail" in plain words; say so if you want it higher.

**C2b Fee-rate tail (primary, reported separately).** Share of fees held by the top 1% by fee rate (sat/vB), ranked as in section 2. Passes if at most 25% and within 5 points of the discovery value. A pass on C2a never offsets a failure on C2b. Wording: this is the share of aggregate fee spending, not a statement that high-rate transactions do not matter.

**C3 Decomposition of changing concentration (DESCRIPTIVE ONLY, no pass or fail).** Method unchanged (deterministic weights, both directions, 45 pairs among 2016-2025, 7 classes, count shares, top-10% outcome; reconstruction as in the earlier versions and test_claims.py). Reported: all 21 computable pairs in both directions with bootstrap intervals, the 24 excluded pairs with their reason, the largest positive and negative effects, and a 5-point reading guide drawn as a line and labelled "reading guide, not a pass criterion". Not computable: every pair with one year in 2016-2021 and one in 2022-2025, because the inscription class has no transactions before 2022. The study states plainly that C3 cannot answer whether the inscription-era mix explains the post-2022 concentration pattern; no one-direction result and no assumed pre-2022 inscription distribution is added. It says how composition relates to concentration within each era and nothing about purpose or actors. Output is machine-readable with a status field "descriptive".

**C4a Daily concentration (primary).** Share of a year's fees earned on its top 10% of days. Years listed explicitly: burst 2018, 2023, 2024 (pass if at least 40%); calm 2016, 2017, 2022, 2025 (pass if at most 30%); 2019, 2020, 2021 reported, not tested. Discovery: burst 44-63%, calm 17-26%. Days with no block-time data are dropped; the number dropped and the share of annual fees on the included days are reported.

**C4b Persistence (descriptive only, no pass or fail).** Reported for 2016-2025 in three versions with bootstrap intervals: raw, detrended (91-day centred median of log daily fees removed, specification fixed), and the null model used in qf078_07. Next-day rate = days whose next day in the same year is also a top day / top days (the last day of a year is not counted). Reason: the 2018 detrended gap over the null is small with overlapping intervals (0.78 vs 0.64), the 2023 gap is larger (0.72 vs 0.47), and a result under one detrending and one null model should not read as proof of a burst process. The 2023 pattern is kept as an exploratory result for later period testing.

**C5 Halvings (descriptive only, removed from confirmation).** Report the top-10% share change from the year before to the year after the 2016, 2020 and 2024 halvings, with intervals. The text says three episodes cannot establish a halving effect, mixed signs do not show there is none, and 2024 overlaps the inscription boom. No pass or fail.

## 4. Meaningful differences, kept apart
- Sampling validation margin (C1): 3 and 1.5 points, a tolerance on one estimate.
- Smallest meaningful change between years or eras: 10 points (top-10% share), 5 points (top-1%). PROPOSED, provisional.
- Precision for the harder outcomes (C3 pairs, C4b) is not assumed small: the held-out population is large, but each one is reported with a bootstrap interval, and discovery intervals for day measures are wide (2018 persistence 0.64-0.78).

## 5. The held-out population and tail rule
The top 0.1% and every other group are computed within the held-out 99% only; the discovery 1% never enters the validation numbers. Percentiles per calendar year; rate ranking by sat/vB; ties and zero values as in section 2.
Partition (answered by the PC owner thread, Dec 23 01:44Z): the sample is NOT random with a seed. It is a deterministic hash rule on the transaction id: a transaction is in the discovery sample when int(last 8 hex digits of its txid, 16) % 100 == 0 (scan 2, tools/scan2/econ_scan.py lines 236-238; the same helper as F95/F96, #61, F157). The held-out part is exactly the complement (in_sample false), so the parts cannot overlap and each transaction is in exactly one. The only duplicate txids in history are the two BIP30 coinbases, which are excluded anyway (non-coinbase population). The rule depends only on the txid hash, not on fee, size or time. Still to PROVE, not assume (gate 4): the discovery share per year is within 0.95-1.05% of all transactions, and the characteristics below match between the partitions.
Read route: no separate scan. The kept raw-fields table (econ-kept, research PR 685, queued behind the F157 read, about 2-3 days to complete) carries per transaction block time, fee, weight, inputs, outputs, in_sample and the Taproot fields needed to rebuild the seven classes. The held-out read is a frozen analysis script on in_sample == 0, years 2016-2025, cutoff 2025-12-18, aggregates only. It does not run before the freeze and the founder's go.

## 6. Gates before a freeze card
1. Literature re-check for work since Dec 17: COMPLETE at search level (two searches; file 14). Full texts of additional papers not read; the result is "none found", not "none exists".
2. Reference code and synthetic tests: DONE (code implemented; 14 tests pass). The seen-data run of it is gate 3.: ties (including many transactions tied at the percentile boundary), zero-fee and zero-vsize, a class absent in a year, a very small class where reweighting moves the boundary sharply, missing days, year boundaries, one extreme observation, and a worked two-direction C3 example. Denominator and ranking conventions asserted. Not done.
3. Rehearsal on already-seen data only: DONE (qf078_08, file 15). 29 of 30 discovery shares reproduced; the 2016 top-10% difference is a tie-rule effect, explained. C3 finding: 24 of 45 pairs not computable (all cross-era), three computable pairs within 0.3 points of the 5-point limit. Three decisions in file 15 section 4.
4. HARD GATE, split in two so no held-out outcome is seen before the freeze.
   4A (before the freeze, no held-out outcomes): validate the partition MECHANISM. The discovery share is computed against the ELIGIBLE population: the same eligibility rules (non-coinbase, same block range, same cutoff 2025-12-18) are applied first on both sides, and only then is the partition assessed. Documented in section 5 (deterministic hash rule on the txid). To show: the rule is applied the same way to every eligible transaction and the discovery and held-out sides use identical inclusion and exclusion rules (non-coinbase, same block range, same cutoff); the discovery share of transactions by year is within 0.95-1.05% (this uses only counts of the discovery rule, not held-out fees or sizes).
   4B (after the freeze and your go, as the first output of the frozen run, before any claim is scored): partition diagnostics comparing discovery and held-out on counts by year, total fees by year, vsize, fee rate, class shares and block/day coverage. Reported as a PARTITION DIAGNOSTIC, not as proof of independence: a hash rule is deterministic, not an independent random draw. A large diagnostic difference stops the run for review and is reported.
4b. Code output: one machine-readable record per claim (claim id, year, estimate, reference, deviation, pass/fail, interval).
5. NEW: persistence coverage. Verified: qf078_05 and qf078_07 cover 2011-2025 (2016-2024 all present; 2025 351 days). Done.

## 7. The claim the study may make
"Bitcoin's fee revenue is concentrated among a small share of transactions, with much of the concentration associated with transaction size (this phrase is kept only if C2a passes; if C2a fails it is narrowed). Concentration across days varies a lot by year, with runs of high-fee days in some periods, and part of that is slow drift rather than bursts. Fee revenue is unevenly distributed across transactions and days, rather than generated at a uniform rate. Validated against the remaining transactions from the same historical period." The wording applies only if the validation passes; until then it is a proposed claim. Replaces 'should not be treated as a uniform, steady income', which implies something about miner income that the study does not measure. Nothing about payers, purpose or future funding. A new-period (class A) check on post-freeze blocks is planned, not required.

## 8. Decisions recorded from the founder's v2 assessment (for the freeze card)
C1 with the fixed margin as the only pass rule; C2a and C2b separate; C3 after a synthetic demonstration; C4a accepted; C4b and C5 descriptive; 10 and 5 point differences provisional; class C now, class A later; held-out 99% only; partition check, literature re-check, reference code and seen-data rehearsal all mandatory before any held-out access. No freeze card until those four are complete and he has reviewed the evidence.

## 9. C1 reference table and decisions recorded (Dec 23 02:23Z)
Tie rule: all transactions tied at the percentile boundary are included, the realised group size is reported, and the reference values below come from the same rule (code claims.py on the discovery sample, qf078_08). The qf078_07 values are kept as a cross-check. The 2016 top-10% difference (0.4646 against 0.4409) is the tie rule, explained in file 15.

| Year | top-10% share (reference, qf078_08) | realised group | top-1% share (reference) | realised group | cross-check qf078_07 top-10% / top-1% |
|---|---|---|---|---|---|
| 2016 | 0.4646 | 93275 | 0.2088 | 8291 | 0.4409 / 0.2086 |
| 2017 | 0.5245 | 104146 | 0.2799 | 10414 | 0.5245 / 0.2799 |
| 2018 | 0.7634 | 81397 | 0.4074 | 8140 | 0.7634 / 0.4074 |
| 2019 | 0.5900 | 119824 | 0.2858 | 11971 | 0.5898 / 0.2857 |
| 2020 | 0.5802 | 112452 | 0.2861 | 11246 | 0.5802 / 0.2861 |
| 2021 | 0.6418 | 97895 | 0.3570 | 9786 | 0.6417 / 0.3570 |
| 2022 | 0.6454 | 93051 | 0.3177 | 9306 | 0.6454 / 0.3177 |
| 2023 | 0.6322 | 153558 | 0.2905 | 15354 | 0.6321 / 0.2905 |
| 2024 | 0.7055 | 192188 | 0.3702 | 19219 | 0.7055 / 0.3702 |
| 2025 | 0.6468 | 147205 | 0.3534 | 14707 | 0.6466 / 0.3534 |

C2 reference ratios and C4a values: from qf078_08 (file 15), same code. Intermediate years 2019, 2020, 2021 stay untested; classifications are not changed after seeing the rehearsal.

## 10. Still outstanding before the freeze card
Gate 4A, the full eligible-population counts only: per year 2016-2025, the number of eligible (non-coinbase) transactions and how many are in the discovery sample, so that the discovery share is checked within 0.95-1.05% and no eligible transaction is lost or assigned twice. Source: the kept table (about 2-3 days). Requested from the PC owner thread. Then the freeze card with all evidence goes to you; nothing freezes and no held-out outcome is read before your go.

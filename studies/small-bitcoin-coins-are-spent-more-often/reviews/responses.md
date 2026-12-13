# Responses to outside review study-16-v1-r1 (Dec 13, 2026; page v2)

AI review, not peer review. The review result is in research repo reviews/results/study-16-v1-r1/review.md (internal record, not public; the review text is published here as openai-methods-v1-round1-2026-12-13.md).
The big change: finding 11 led to an exact quarter-start rescan, and the founder chose (Dec 13, 12:10Z) to publish the
narrowed result. H1 and H2 are now **unresolved**, H3 is still **supported**, and H3 leads the page. The correction record is at
gates/study-16/p016c-correction-q/ (internal record, not public; the public account is data/CORRECTION.md). The frozen output is untouched and shown next to the corrected one.

| # | Finding | Response in v2 |
|---|---|---|
| 1 | Timing of thresholds | Methods and layer 2 now say the primary yearly series was tabulated during exploration and the thresholds were set after that. The alternative specs and intervals were new to the run, not new data. The page never calls the run blind. |
| 2 | Three outcomes; -inf in JSON | The page shows all three outcomes for H1-H3 and both H3 conditions. The H2 rule is stated as a lower-bound rule. The -inf branch was not exercised in either run (0 no-fall draws). The frozen code is not edited; the note stands for any future protocol. |
| 3 | Extra 2020-22 draw in bootstrap | Disclosed in "How to read the intervals". A three-window-only check (review-r1-checks C1) showed no material change. Supplementary intervals are labelled descriptive. |
| 4 | Arithmetic and chart text | Chart descriptions are now computed from the plotted series (charts16.py). Window figures are labelled window averages of annualised quarterly rates. |
| 5 | Causal overstatement | The old headline ("mostly because they are older") is removed. The value claim is now unresolved accounting. No saving, motive or holding inference. |
| 6 | H2 "about as often" | Removed. The page reports the decline, interval and 25% threshold together. The large-output "much as before" claim is removed. 2020-22 is kept separate. |
| 7 | H3 wording | H3 is stated as a positive 2023-25 average residual for small outputs that clears the gap rule. The larger classes' intervals are shown (both include 0). "Almost all" is removed, and raw count velocity is said to have fallen. |
| 8 | Scope and terms | The page says outputs created after quarter start are excluded, change and self-transfers count, the count rate is per starting output, and sizes don't overlap at 1 BTC. CryptoSlate is described as a different measure. |
| 9 | Descriptive claims | Hazard and age-share charts are marked descriptive. "First weeks", "as fast as ever" and the retention section are removed (first-year timing is now a next question). 2026 is marked partial on every chart. |
| 10 | Alternatives | Presented as competing explanations. The fixed-supply mechanism claim is removed. |
| 11 | Quarter-start membership | Fixed by the exact rescan (bins split at quarter starts). The pre-2010 spends variant changes nothing (0.542). Effect: H1 0.74 -> 0.54, unresolved. Explained in "Why the numbers changed before publication" and in methods. |
| 12 | Reference parameter rules | Pooled weights, thin-band borrowing and zero-stock rule are stated in methods. A separate 8y+ / common-support test is not run (frozen result not revised); listed as a limitation. |
| 13 | END_TS; chart paths | END_TS (Dec 6, 2026, last bin start) is disclosed; 2026 is descriptive only. charts16.py now takes its series path from the current build. |
| 14 | Sensitivity presentation | The six-band spec's definitions are shown. The grid is labelled point estimates, effectively nine specs. Count chart dates are aligned. |
| 15 | Dependence and grid weight | The page states that the grid is not replication and has effectively nine specs, and that the full chain does not remove time dependence. |
| 16 | Differentiation | Glassnode, Liu/Zhang/Zhao, Unchained and Kitagawa are credited. The contribution is narrowed to applying standardisation to eligible quarter-start outputs, plus the count result. |
| 17 | 2027 check | Described as future research (a next question), not a condition. A two-quarter late window's limits are stated. Stock reconciliation: matches the snapshot validation (record in p016c-correction-q). |

# Responses to outside editorial reviews study-16-v2-e2 and study-16-v2-e3 (December 13, 2026; page version 4)

AI reviews, not peer review. Both reviewed the plain-language preview before the founder's own review of version 3 and version 4. The founder's rule for this pass: targeted changes to the main article, no wholesale rewrite; the methods layer stays technical. Links: the reviewers saw a text extraction without links; the page links every named source and record (release check 16).

| Review, # | Finding | Response |
|---|---|---|
| e2 1, e3 1 | Opening: population and mechanism before numbers | Done in part. The title now says "spending from existing bitcoin", the top bullet gives the size floor (1,000 sats up to 0.01 BTC), and the article explains the age-mix idea before the charts. The one-sentence finding is kept as approved. |
| e2 2, e3 2 | What a coin is; yearly rates from three-month stocks | Done: "What we measure" gives the three-month starting stock, the yearly scale with a worked example, and that each coin is spent only once. The 21% and 39% shares are of coins of 1,000 sats or more existing at the quarter start (posts updated). |
| e3 3 | "Bigger coins were not" | Done: now "Bigger coins showed no clear change"; their intervals are in the methods layer. The range is explained as depending on which quarters are compared. |
| e2 4, e3 4 | 54% and 18% as a causal split | Done: the founder's sentence "The results are consistent with both explanations ... the evidence does not tell us how much each explains" replaces "both play a part"; 39%–96% sits with 54%. |
| e2 5, e3 7 | Coins, not people; conclusion | Done: movement is not payment and coin age is not holding time, stated beside the finding and in the counterargument (three questions). |
| e2 6, e3 5 | Correction: exact membership, not exact dating | Done: the page says the correction counted exactly which coins existed at the start of each period. The founder's wording on the rerun is used in the methods layer, correction history and audit table. The procedure detail is in the methods layer and REVIEW-CHECKS.md / CORRECTION.md. |
| e2 4, e3 5 | Thresholds, 12 of 27, specification chart in the article | Partly. The unresolved result and the grouping sensitivity stay in the article in plain words; the 25% rule and the 12-of-27 tally stay in the methods layer. |
| e2 3, e3 6 | First-use glosses | Done for sat, coin, wallet moves, change and consolidation where they first matter; other terms are kept to the methods layer. |
| e2 7, e3 7 | Old-coin chart | Kept, with a note that it is descriptive and does not show who moved coins or why. |
| e2 8 | Report language, "the founder" in records | The article avoids test terms; method names are in the methods layer. Records name decisions as the founder's, as in our other studies. |
| e2 9, e3 8 | Data description and route for researchers | Done: the materials say what is published (quarter-level aggregates) and what is withheld (bin-level files with single-output cells); rebuild.py reproduces the frozen output exactly from the published data. |
| e2 10–11, e3 9 | Inline links | Already on the page; checked by release check 16. |

# Responses to the version 2 methods review (study-16-v2-m1) and red-team check (Dec 13, 2026; page v2.1)

AI reviews, not peer review. Both checked the corrected extraction data, the scan code and the rerun, not only the page (openai-methods-v2-m1-2026-12-13.md; redteam-v2-2026-12-13.md). The founder chose on Dec 13 (17:18Z) to correct and disclose while keeping the frozen verdicts: the frozen output stays as published, a loader-corrected companion sits beside it, and H3 is described as narrowly supported under the pre-specified rule, not as a robust finding. The companion is "loader-corrected" only: the node-level reconciliation of quarter boundaries, previous outputs and the full snapshot is still outstanding.

## Methods review study-16-v2-m1

| # | Finding | Response in v2.1 |
|---|---|---|
| 1 | Quarter assignment uses two clocks (header-time search not monotone; spends dated by block month) | Accepted as an open risk. Disclosed under "Validation limits". Not checked yet: it needs ordered headers from the node. Part of the node reconciliation; a material change would mean a new version. |
| 2 | Untested exclusions and silent fallbacks (nulldata vs Core unspendability, BIP30 overwrites, missing prevouts skipped, creation height fallback, cached parts) | Accepted as open. Disclosed under "Validation limits" (missing previous outputs skipped). The node reconciliation will require complete prevouts, Core-equivalent exclusions and scan parts bound to their height range and chain hashes. Age measured from the sub-bin start was already disclosed. |
| 3 | The snapshot validation does not establish quarter membership; blank cells skipped; validation_ok is a count of differences | Accepted. "Quarter-start membership is exact" removed; the page now says what the snapshot compared, what it skipped (about 3.6 million BTC in blank cells) and that 2,776 keys differ. data/README.md says the same. |
| 4 | Critical: published stocks exceed issuance (2009 spends never deducted) | Accepted and corrected by disclosure. The frozen loader loops from 2010 and never deducts the 2,887 outputs (352,633 BTC) spent in 2009. Frozen output kept; loader-corrected companion published (data/quarter_age_size_loader_corrected.csv, results016c-q-loader-corrected.json, reproduced by rebuild.py): H1 0.542, H2 0.815, H3(a) +0.128 (lower bound 0.0522), no verdict changed. A full stock-flow reconciliation table is part of the node reconciliation. |
| 5 | Last quarter's numerator and exposure end on different dates | Accepted. The 2026 descriptive row and charts now end exposure on December 11. The materials' "December 9" end date was also wrong: block 979,718 was mined on December 11 (before the 20:05Z snapshot). We use 01:44:32Z, the latest earlier block time verified on two explorers; this may overstate the last quarter by up to about 1%. Test windows unaffected. |
| 6 | Before/after comparison does not isolate the correction; C2 does not bracket H2 | Accepted. Disclosure note: the version 1 and C2 figures are not a bound on the corrected H2. A full bin-level equality check of collapsed sub-bins against version 1 is part of the node reconciliation. |
| 7 | Outputs match the frozen rules; historical execution not authenticated | Agreed. Run manifests with script, input and output hashes are part of the remediation work on stamping and run records (the run gate now logs every run). |
| 8 | Thin interval evidence; H3(a) clears its bar by 0.0023 | Accepted. Layer 1 now says H3 passed only narrowly; layer 2 gives the block-length table (1, 2, 4 quarters: 0.063, 0.052, 0.042). Leave-one-block-out and shared-2016 checks are not run: they would be descriptive and would not change the frozen verdict rule. |
| 9 | Disclosure overstates extraction accuracy | Accepted: see 3. The review record now includes this review and these responses. |

## Red-team check

| # | Finding | Response in v2.1 |
|---|---|---|
| 1 | Major: published stocks include 352,633 BTC spent in 2009 | Same as m1 finding 4. Its fix suggestion (keep the frozen output, state the defect, publish a labelled companion) is what v2.1 does. |
| 2 | Major (disclosure): H3 depends on bootstrap block length | Same as m1 finding 8. |
| 3 | Pass: recomputation matches exactly | Noted. The red-team rebuild of the published aggregate from the bin-level files matches byte for byte. |
| 4 | Pass: accounting identities | Noted. These identities could not see the 2009 carry-over, which only the issuance check found. |
| 5 | Pass, documentation fix: validation gap is blank-cell suppression | Done: data/README.md and layer 2 explain the gap and the meaning of validation_ok. |
| 6 | Pass: v1 and v2 differ only where expected | Noted. |
| 7 | No error found in cohort_scan_q.py; minor residual risks | Kept open under the node reconciliation (see m1 findings 1 and 2). |
| 8 | Minor: 2026 Q4 scaling | Same as m1 finding 5, with the corrected end date (December 11, not December 9). |
| 9 | Minor: age in 365.25-day years vs calendar quarters | Disclosed in the definitions already (age in years of 365.25 days); its effect on age-band membership is part of the node reconciliation. |

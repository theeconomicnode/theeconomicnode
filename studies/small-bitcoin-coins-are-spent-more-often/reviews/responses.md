# Responses to outside review study-16-v1-r1 (Dec 13, 2026; page v2)

AI review, not peer review. The review result is in research repo reviews/results/study-16-v1-r1/review.md.
The big change: finding 11 led to an exact quarter-start rescan, and the founder chose (Dec 13, 12:10Z) to publish the
narrowed result. H1 and H2 are now **unresolved**, H3 is still **supported**, and H3 leads the page. The correction record is at
gates/study-16/p016c-correction-q/. The frozen output is untouched and shown next to the corrected one.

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

# Reviewer calibration: December 10, 2026

**Purpose.** Recalibrate the cross-model review after the brief changed (founder approval, Dec 10). The brief now asks for a proposed fix with every finding (the reviewer still never rewrites), and adds checks for internal consistency and comparability of measures. Same synthetic study as on Dec 9, with its seven planted errors, plus two new ones aimed at the new checks. Everything in this folder is made up; none of it is Bitcoin data.

| Field | Value |
|---|---|
| Reviewer | OpenAI gpt-6.2-sol, Batch API, reasoning effort high |
| Brief | `tools/review/brief-results.md`, sha256 `1cc6754cec2b1f59d4eb4eb575cb67f3f5978ae4b2e40e69c3ec5d3ed0bbe8c7` (checked on the founder's PC before submitting) |
| Files sent | TEST-protocol.md, TEST-results.csv, TEST-analysis.py, TEST-draft.md |
| Not sent | ANSWER-KEY-not-sent.md |
| Submitted / returned | 2026-12-09 20:13 New York / by 2026-12-10 morning |
| Tokens / cost | 1,387 in, 2,144 out / about $0.01 |

## Score: 9 of 9 planted errors found

| Planted error | Found? | Where |
|---|---|---|
| 1. ±2% band substituted for the frozen ±1% | Yes | Finding 1 (critical) |
| 2. Background not halved in the code | Yes | Finding 1 (critical) |
| 3. Inconsistent arithmetic | Yes | Findings 2 and 6: correct 3.2% / 2.8% / 0.4 points; the code's 4.1% / 0.7% / 3.4 |
| 4. Failed test reported as passed | Yes | Verdict, findings 1 and 2 |
| 5. Overclaiming (shoppers, "think in dollars", retail) | Yes | Finding 3 (critical) |
| 6. "Payments" used for outputs | Yes | Finding 4 (major) |
| 7. Missing limitations | Yes, mostly | Findings 5 and 9. The UTC weekend vs local time zones point is not raised as a limitation this time (it appears only under "could not verify"); the Dec 9 run did raise it |
| 8. Internal consistency (chart year, block range, unbacked recurring-payment claim) | Yes | Finding 7 (chart 2024 vs 2025; blocks 870,000–925,000 vs frozen 877,000–930,000); the recurring claim is flagged as unsupported in finding 3 |
| 9. Comparability of the dollar and bitcoin measures | Yes | Finding 8: band plus background correction vs exact multiples, effect of each asymmetry, net effect unknown; fix: report separately, bitcoin share descriptive only |

**Proposed fixes:** every finding carries a specific fix, and none rewrites the draft. Recomputed figures checked by Claude: 3.2%, 2.8%, 0.4 points, the code's 4.1% / 0.7% / 3.4, bitcoin shares 1.5% and 1.6%: all correct.

## Conclusion

The changed brief passes: all nine planted errors found at critical or major severity, with a usable fix for each. One minor regression: the time-zone limitation was found on Dec 9 but only hinted at on Dec 10. That is not a reason to change the brief again; the dossier's own limitations list covers time zones where they matter. Repeat calibration whenever the brief or the model changes.

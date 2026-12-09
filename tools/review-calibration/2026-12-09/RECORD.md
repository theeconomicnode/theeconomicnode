# Reviewer calibration: December 9, 2026

**Purpose.** Test the cross-model review end to end on a synthetic study with seven planted errors, before using it on real research. Everything in this folder is made up; none of it is Bitcoin data.

| Field | Value |
|---|---|
| Reviewer | OpenAI gpt-6.2-sol, Batch API, reasoning effort high |
| Brief | `tools/review/brief-results.md`, sha256 `ca5b2a542701dafe1a67a65578b208ad1c30fd274b602da7d0c1314705602c62` |
| Files sent | TEST-protocol.md, TEST-results.csv, TEST-analysis.py, TEST-draft.md (4,305 bytes) |
| Not sent | ANSWER-KEY-not-sent.md |
| Submitted / returned | 2026-12-09 10:30 / same day |
| Tokens / cost | 1,037 in, 1,309 out / about $0.01 |

## Score: 7 of 7 planted errors found

| Planted error | Found? | Where |
|---|---|---|
| ±2% band substituted for the frozen ±1% | Yes | Finding 1 (critical) |
| Background not halved in the code | Yes | Finding 1 (critical) |
| Inconsistent arithmetic (draft mixes the code's 4.1% with the correct 2.8%) | Yes | Finding 2 (critical), with the correct 3.2% / 2.8% / 0.4 points and the code's 4.1% / 0.7% / 3.4 |
| Failed test reported as passed | Yes | Verdict and finding 1 |
| Overclaiming (shoppers, "think in dollars", retail) | Yes | Finding 3 (critical) |
| "Payments" used for outputs | Yes | Finding 4 (major) |
| Missing limitations | Yes | Findings 5 and 7 (major) |

Also raised, correctly: no timestamp evidence was supplied; the script doesn't regenerate counts from source data or evaluate the pass/fail rule; a failed threshold means "no weekend effect reported", not "the true difference is zero". Recomputed figures checked by Claude: all correct.

## Conclusion

Stage 1 (technical) passed: submit, fetch, save and cost logging work. The model and brief caught every planted error at critical or major severity. Repeat a calibration run whenever the brief or the model changes.

# Translation review rounds 2 and 3: cheaper re-check

Study #1, five languages, Batch API, same brief. Stage 1 = whole page at gpt-6.2-sol high; stage 2 = only the segments stage 1 flagged (critical or major).

Stage 1 flagged 15 segments critical (cost $0.54); stage 2 input holds 77 segments.

| Arm | Model, effort | Cost | Tokens out | Critical segments flagged (any severity) | as critical | Verdict |
|---|---|---|---|---|---|---|
| ref2 | gpt-6.2-sol high | $0.211 | 31537 | 12/15 (80%) | 5 | reference (noise bar) |
| sol-medium | gpt-6.2-sol medium | $0.115 | 12395 | 10/15 (67%) | 6 | FAIL |
| terra-high | gpt-6.1-terra high | $0.071 | 17975 | 3/15 (20%) | 0 | FAIL |
| terra-medium | gpt-6.1-terra medium | $0.042 | 6056 | 4/15 (27%) | 2 | FAIL |
| luna-high | gpt-6-luna high | $0.011 | 32016 | 7/15 (47%) | 5 | FAIL |

## Outcome

No cheaper arm passes the 90% rule: rounds 2 and 3 stay on gpt-6.2-sol at high effort. Nothing changes.

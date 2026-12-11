# Translation review: reasoning effort high vs medium

Study #1, five languages, gpt-6.2-sol, Batch API, same brief.

| Lang | Arm | Tokens out (reasoning) | Cost | Critical | Major | Other |
|---|---|---|---|---|---|---|
| es | high | 10334 (7423) | $0.083 | 18 | 4 | 0 |
| es | medium | 4146 (1701) | $0.052 | 9 | 11 | 0 |
| pt-BR | high | 9830 (7625) | $0.081 | 12 | 8 | 0 |
| pt-BR | medium | 3462 (1024) | $0.049 | 7 | 14 | 0 |
| zh-Hans | high | 12894 (7910) | $0.096 | 15 | 22 | 0 |
| zh-Hans | medium | 5915 (1677) | $0.061 | 19 | 18 | 0 |
| ja | high | 11100 (6973) | $0.091 | 14 | 19 | 0 |
| ja | medium | 4356 (2048) | $0.058 | 7 | 11 | 0 |
| ko | high | 12978 (9060) | $0.099 | 17 | 16 | 0 |
| ko | medium | 5278 (2048) | $0.060 | 20 | 6 | 0 |

Totals: high 57136 tokens out, $0.45; medium 23157 tokens out, $0.28.
Segments high flagged critical: 72; of those, flagged by medium at any severity: 53.

## Outcome

Medium **fails** the pass rule set before the run: it flagged 53 of the 72 segments high called critical (74%, below 90%). The translation review stays at high effort (`EFFORT = 'high'` in `tools/translate/review.py`). Medium would have cut the cost by about 38%, but not at the price of missed critical findings.

Side result: with the critical-and-major-only brief, high effort cost $0.45 for all five languages, against $0.66 for study #1's round 1 on Dec 11 with the old brief (the text differs slightly between the two runs, so the comparison is approximate). The temporary workflow that ran this test was removed before merge.

# Translation review: English in the cached prefix (shared) vs today's layout

Study #1, 5 languages, gpt-6.2-sol, effort high, Batch API, same brief and glossary.
Compared: es, zh-Hans, ko (languages where all three arms returned).

| Lang | Arm | Tokens in (cached) | Tokens out | Cost (cached input at 10%) | Critical | Major |
|---|---|---|---|---|---|---|
| es | current | 38715 (4098) | 7943 | $0.075 | 0 | 6 |
| es | current2 | 38715 (4098) | 7182 | $0.071 | 1 | 4 |
| es | shared | 39871 (0) | 7104 | $0.075 | 2 | 5 |
| zh-Hans | current | 38513 (4098) | 10793 | $0.089 | 2 | 9 |
| zh-Hans | current2 | 38513 (4098) | 8120 | $0.075 | 2 | 6 |
| zh-Hans | shared | 39669 (20691) | 9975 | $0.071 | 1 | 5 |
| ko | current | 41346 (4098) | 7907 | $0.077 | 1 | 3 |
| ko | current2 | 41346 (4098) | 8057 | $0.078 | 1 | 4 |
| ko | shared | 42502 (20691) | 10278 | $0.075 | 5 | 3 |

Totals (cost with cached input at a tenth of the input price):
- current: $0.241; 118574 tokens in, 12294 read from cache
- current2: $0.224; 118574 tokens in, 12294 read from cache
- shared: $0.222; 122042 tokens in, 41382 read from cache

Segments `current` flagged critical: 3. Flagged at any severity by current2 (noise baseline): 2 (67%); by shared: 1 (33%).
Bar: min(90%, current2) = 67%. Result: **FAIL**.

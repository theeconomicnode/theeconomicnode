# Collection counts reconciled to the analysis window (December 14, 2026)

Added at the founder's request before publication (methods review r1, finding 1). Paths beginning `explore/` or `gates/` refer to our internal research record; the numbers are in data/window-reconciliation.json.


Founder condition (Dec 14 12:52Z): the collection counts must reconcile to the analysis window before publication.
Reporting step only: query q008_10 (code sha256 8e93bf05…a7ac) read the frozen P008b parts; no estimate changed.
Results: explore/results/q008_10_p008b_window_reconciliation; page data package-v2/data/window-reconciliation.json.

## Check
- Sum of per-day counted cells ("all") = 1,192,556,828 = collection total ("seen_tx"). PASS.
- Parts 268, blocks 534,516 (445,500 to 980,015). PASS.
- The frozen analysis (study008b.py load()) already keeps only days 2017-01-01..2026-12-06 (2026 = 340 days), so
  the results were always computed on the window; this note reconciles the reported counts to it.

## Counts
| Period | Transactions counted |
|---|---|
| Before 2017-01-01 (outside analysis) | 993,927 |
| 2017 | 102,954,305 |
| 2018 | 80,347,158 |
| 2019 | 118,188,321 |
| 2020 | 111,229,775 |
| 2021 | 96,670,290 |
| 2022 | 92,059,046 |
| 2023 | 102,855,308 |
| 2024 | 166,541,594 |
| 2025 | 138,138,249 |
| 2026 (to Dec 6) | 181,270,153 |
| **In window (analysed)** | **1,190,254,199** |
| After 2026-12-06 (outside analysis) | 1,308,702 |
| Total = collection total | 1,192,556,828 |

## Set-asides by zone (counted per 2,000-block part)
| Zone | Parts | Blocks | Counted | 1-in-100 sample | No qualifying output | No price |
|---|---|---|---|---|---|---|
| Start edge (straddles Jan 1, 2017) | 1 | 2,000 | 3,706,319 | 37,520 | 682 | 0 |
| Wholly in window | 265 | 530,000 | 1,182,191,565 | 12,995,268 | 104,106,602 | 0 |
| End edge (straddles Dec 6, 2026) | 1 | 2,000 | 6,658,944 | 75,111 | 733,679 | 44,598 |
| Wholly after window | 1 | 516 | 0 | 22,771 | 0 | 2,236,755 |

Edge parts: set-asides are recorded per part, not per day, so the two edge parts' set-asides cannot be split between
inside and outside the window; they are disclosed separately. Cells under 10 were blank in the output and read as 0.

## Page changes (gen/page08v2.py)
- Technical summary: "not yet reconciled" sentence replaced by the in-window total, the before/after counts, and the
  set-asides by zone with the edge parts disclosed.
- Layer 1: "The collection counted 1.19 billion transactions in the blocks it scanned" -> "The test covers 1.19 billion
  transactions" (in-window count; same rounded figure).

# #159 confirmation step 2: independent reimplementation vs frozen run

Fresh agent, Dec 17 2026, wrote reimpl.py from the protocol text and the histograms only (did not open study159.py or results159.json). Interpretation choices in NOTES.md.

Cell-by-cell comparison (share of coins, share of supply, newly share of coins and of supply, for every scheme x fee rate x dust/costly):
- Snapshot A: 224 cells, max relative difference 2.5e-05
- Snapshot A excluding coins <= 1,000 sats: 224 cells, max 5.8e-06
- Snapshot B: 224 cells, max 2.5e-05

All differences are rounding (in-band interpolation); none beyond rounding, nothing to resolve. E1-E4 verdicts identical: E1 "count, not value" (44.8% of coins, 0.0018% of supply), E2 false (1.90/2.59/2.43/1.96, needed 5x), E3 true, E4 false (ML-DSA 23.3%, SHRINCS stateful 6.3%). Median simple output under $100: 23,082 sats in both.

Reimplementation ambiguity notes worth carrying into the page's limits section: input sizes for today's dust by own output type (C), exact-value clustering at 1,000 sats (D), one price for the whole payment year (H).

Confirmation complete. Next: draft on the full study standard.

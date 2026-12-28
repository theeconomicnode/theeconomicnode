# #159 frozen run (P159, manifest protocols/MANIFEST-2026-12-10b.txt)

Run once, Dec 17 2026 ~14:40Z, on the analysis machine.

    python3 -I protocols/p159/study159.py --utxo data/p159/A/utxo_hist.csv \
      --utxo2 data/p159/B/utxo_hist.csv --pay data/p159/pay/pay_hist.csv \
      --usd 46866.6 --out gates/study-159/p159-run/results159.json

## Inputs (sha256)
- study159.py 1c63fd7c… utxo_hist.py eae8728c… pay_hist.py d49886e2… P159-pq-cost-map.md f02a3507… (all equal to the manifest)
- A utxo_hist.csv 5be9e8b9… (height 979,536) · B utxo_hist.csv 56956b1e… (height 980,538) · pay_hist.csv 331bdcc4… (SHA256SUMS pass in each folder)
- Output results159.json 8fed8aec…

## Deviation (logged)
The protocol names price_close.json for the $100 line. The scan2 copy ends 2026-12-09, a day before snapshot A (Dec 10). The Dec 10 close 46,866.6 was taken from data/refresh/2026-12-14/price_close.json (same Bitview series, weekly refresh extension). The price only sets the "$100" payment line; no other quantity uses it.

## Confirmation step 1 (A vs B tolerance)
0 cells outside ±10% relative / ±0.05 pp. No cell is snapshot-sensitive.

## Expectations (stated before data)
- E1 (SHRINCS stateful, 5 sat/vB, newly dust): coins 44.8%, supply 0.0018% -> headline "count, not value".
- E2 (ML-DSA newly costly >= 5x SHRINCS at every rate): DOES NOT HOLD. Ratios 1.90 / 2.59 / 2.43 / 1.96 at 1 / 5 / 20 / 100 sat/vB.
- E3 (SHRINCS stateless strands >= Falcon at every rate): HOLDS.
- E4 (median fee share of simple outputs < $100 at 5 sat/vB: >= 1% ML-DSA, < 1% SHRINCS): DOES NOT HOLD. ML-DSA 23.3%, SHRINCS stateful 6.3% (both above 1%).
- Median simple output under $100: 23,082 sats.

## Next
Confirmation step 2: independent reimplementation by a fresh agent from the protocol text and histograms (gates/study-159/p159-reimpl/). Differences beyond rounding resolved and logged before drafting.

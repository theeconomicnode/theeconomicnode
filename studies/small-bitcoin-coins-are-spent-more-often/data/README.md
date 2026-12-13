# Data

Aggregates only: totals per quarter, age class and size group. No addresses, transaction ids or bin-level tables. CC0 1.0.

## quarter_age_size.csv (this version: exact quarter starts)

The data every figure on the page comes from. Built from our full-chain cohort scan of every block from 0 to 979,718
(December 9, 2026), read from our own full node, with every output dated by the 1,000-block bin it was created in and
each bin split exactly at every quarter start. Outputs created during a quarter are not in that quarter's starting stock.

One row per quarter start (2010 Q1 to 2026 Q4), age class and size group:

| Column | Meaning |
|---|---|
| year, quarter | the quarter (UTC); the stock is measured at its first moment |
| age_from_years, age_to_years | age class at the quarter start, in years of 365.25 days, from the start of the output's creation sub-bin: 0–0.25, 0.25–0.5, 0.5–1, 1–2, 2–3, 3–4, 4–5, 5–8, 8 or more (shown as 8–99) |
| size_group | the output's own value: zero-value; under 1,000 sats (0-2: sats decades 0 to 2); 1,000–9,999 sats (3); 10,000–99,999 (4); 100,000–999,999 (5, under 0.01 BTC); 0.01 to under 1 BTC (6-7); 1 BTC or more (8+) |
| stock_n, stock_sats | unspent outputs in the class at the quarter start, and their value in sats |
| spent_n, spent_sats | of those, the outputs spent during the quarter, and their value in sats |

The age classes and size groups are the union of every boundary the test uses, so every tabulation the frozen code
makes sums exactly the same numbers as the bin-level files. `code/rebuild.py` runs the frozen script on this file and
checks that it reproduces `results016c-q.json` exactly. The bin-level files are not published: some of their cells
describe a single output.

Size classes used in the page: under 0.01 BTC = groups 3, 4, 5 (with the 1,000-sat minimum); 0.01 to under 1 BTC = 6-7;
1 BTC or more = 8+. 2026 Q4 runs to December 9 and is scaled by the share of the quarter observed (see the page's
"Last quarter" rule). Some early cells, and some cells of old outputs, hold fewer than ten outputs.

## results016c-q.json

The frozen P016c code run unchanged on the exact quarter-start data (December 13, 2026): a correction record, not a
rerun with changed rules. H1 0.539 (0.386–0.957) unresolved; H2 0.818 (0.675–0.992) unresolved; H3 supported.
See CORRECTION.md. The checks run after the first outside review, before the rescan, are in REVIEW-CHECKS.md.

## run_info.json

Scan metadata: block range, the first block of every quarter (quarter_boundaries), Bitcoin Core version, finish time,
validation count.

## v1-proxy/

The first run's data and output, kept unchanged in meaning: `quarter_age_size.csv` is the same aggregate built from
the first scan, which dated every output at the start of its 1,000-block bin (the bin straddling a quarter start put
outputs created just after it into that quarter's starting stock). `results016c.json` is the frozen run's output as
written on December 12, 2026 (H1 0.744 supported, H2 0.852 supported, H3 supported). `rebuild.py` reproduces it exactly
from the aggregate.

## Validation

Both scans were checked against a UTXO-set snapshot of our node at block 979,718: the heights match, and the scan's
unspent outputs by creation bin and size decade agree with the snapshot except in cells the snapshot leaves blank or
where provably unspendable outputs differ. The validation files themselves are not published (they list single cells).

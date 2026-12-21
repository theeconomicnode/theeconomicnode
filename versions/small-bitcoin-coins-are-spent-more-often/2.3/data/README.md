# Data

Aggregates only: totals per quarter, age class and size group. No addresses, transaction ids or bin-level tables. CC0 1.0.

## quarter_age_size.csv (this version: exact quarter starts)

The data every figure on the page comes from. Built from our full-chain cohort scan of every block from 0 to 979,718
(December 11, 2026), read from our own full node, with every output dated by the 1,000-block bin it was created in and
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
1 BTC or more = 8+. 2026 Q4 runs to December 11 (block 979,718). The frozen test scales it by the share of the quarter to December 6 (see
the page's "Last quarter" rule); the charts and the page's 2026 row use December 11 (version 2.1). Some early cells, and some cells of old outputs, hold fewer than ten outputs.

**Known error (version 2.1): the stock columns include 352,633 BTC spent in 2009.** The frozen loader (study016c.py,
`load`) reads spends from 2009 but deducts only those from 2010 on, so 2,887 outputs spent in 2009 stay in every
starting stock from 2010 Q1, and the stock totals exceed the bitcoin issued by then. It affects 170 rows (stock columns
only, size groups 6-7 and 8+). This file is kept as the frozen test read it; the corrected file is below.

## quarter_age_size_loader_corrected.csv (version 2.1 companion)

The same aggregate with spends made in 2009 deducted, built from the same bin-level files. Same columns; 3,499 rows
(one 2010 Q1 row existed only because of the error). Its stocks no longer exceed scheduled issuance. "Loader-corrected"
means only that: the node-level reconciliation of quarter boundaries, previous outputs and the full snapshot (see
Validation) is still outstanding.

## results016c-q-loader-corrected.json

The frozen P016c code, unchanged, run on the loader-corrected file: H1 0.542 (0.389–0.955) unresolved; H2 0.815
(0.673–0.986) unresolved; H3 count residual +0.128 (0.052–0.213), small-output gap +0.222 (0.136–0.327), supported.
No verdict changes. `code/rebuild.py` reproduces it exactly.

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

Both scans were compared with a UTXO-set snapshot of our node at block 979,718 (December 11, 2026). The heights match.
The comparison is of terminal balances by creation bin, size decade and coinbase flag, so it cannot test which quarter an
output was assigned to. It skips cells the snapshot leaves blank (cells with fewer than ten coins): about 3.6 million BTC
of the scan total is in such cells and is not compared. 2,776 keys differ, against 2,702 blank rows, so at least 74
differences are not explained by blank cells alone. The `validation_ok` field in run_info.json is that count of
differing keys, not a pass. Quarter boundaries were found from block header times, which are not always in height
order, and missing previous outputs are skipped. The stocks were not checked against issuance at each quarter start
before publication; that check found the 2009 loader error above. A node-level reconciliation of boundaries, previous
outputs and the full snapshot is outstanding. The validation files themselves are not published (they list single cells).

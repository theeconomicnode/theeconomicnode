# Data for "Is anything priced in bitcoin, or is it all dollars?"

Aggregates only: counts per UTC day, transaction shape and size class. No addresses, transaction ids or amounts of individual outputs. CC0 1.0.

## econ_shape.csv

The daily table every frozen test reads, as written by the second scan (scan script `econ_scan.py`, every block from 0 to 979,414, read from our own full node; SHA-256 of this file in study.json `provenance.data_sha256`). Period 2010-08-16 to 2026-12-09 (UTC days with a closing price; 2026 partial).

| Column | Meaning |
|---|---|
| day | UTC date, YYYY-MM-DD |
| shape | transaction shape: `simple` (1 or 2 outputs, not a consolidation), `batch` (10 or more outputs), `consolidation` (1 output from 3 or more inputs), `other` |
| size | output value at the day's USD close: `small` under $100, `mid` $100 to $10,000, `large` over $10,000 |
| n | eligible outputs: 1,000 sats or more, not OP_RETURN, not in a coinbase transaction |
| btc_round_1000 … btc_round_100000000 | outputs whose largest round bitcoin unit is exactly that many sats (1,000; 10,000; 100,000; 1,000,000; 10,000,000; 100,000,000). Columns are exclusive: an output is counted once, at its largest unit. "Multiple of 10,000 sats" is the sum of the columns from 10,000 up; "multiple of 1,000 sats" adds btc_round_1000 |
| usd_near | outputs within ±1% (log-symmetric) of 1, 2, 2.5 or 5 × 10ⁿ dollars at the day's close, from $0.50 |
| usd_bg | outputs in the background bands 3–5% away from those levels (about twice as wide), used for the chance correction: net dollar share = (usd_near − usd_bg / 2) / n |

## calm_day_results.json

The frozen output of the calm-day check (amendment A2, code/study01_a2.py), unedited: per-year dollar and bitcoin shares on all days and on calm days (Kraken XBT/USD daily ln(high/low) ≤ 0.03), bootstrap intervals, composition ratios, the crossover year under the frozen rule and its class. It records the SHA-256 of the code, the daily table and the Kraken file it used.

## Price inputs (not included)

- Daily USD close: Bitview (bitview.space), one value per UTC day from 2010-08-16. Used by the scan to value outputs and classify dollar rounding; SHA-256 in study.json `provenance.price_file_sha256`.
- Daily high and low: built from Kraken's public XBT/USD trade history (2013-10-06 to 2026-12-08); SHA-256 in study.json `provenance.calm_day_file_sha256`. Used only by the calm-day check.

Neither file is ours to relicense, so neither is redistributed. code/rebuild.py does not need them: it reruns the frozen tests on econ_shape.csv. Rerunning the calm-day check needs the Kraken daily file in the format code/study01_a2.py reads.

## Internal paths

Paths in the code, protocol and reviews that begin `gates/`, `protocols/` or `data/scan2` refer to our internal research record, which is not public. Those files are frozen or published unedited, so they stay as written; everything a reader needs to rerun the tests is in this package.

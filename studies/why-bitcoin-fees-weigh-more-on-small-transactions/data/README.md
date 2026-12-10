# Data for "Why Bitcoin fees weigh more on small transactions"

Aggregates only: totals per UTC day and size class. No addresses, transaction ids or amounts of individual transactions. CC0 1.0.

## econ_fees.csv

The daily table the frozen analysis reads, as written by the second scan (scan script `econ_scan.py`, every block from 0 to 979,414, read from our own full node; SHA-256 of this file in study.json `provenance.data_sha256`). Period 2010-08-16 to 2026-12-09 (UTC days with a closing price). The analysis uses days up to 2026-12-08; the annual test uses 2012–2025.

A transaction is counted when it is not a coinbase transaction, has a fee field (zero fees included), falls on a day with a closing price, and has at least one output of 1,000 sats or more that is not OP_RETURN. Its value is the sum of those outputs (change included) at the day's close.

| Column | Meaning |
|---|---|
| day | UTC date of block time, YYYY-MM-DD |
| size | size class by value at the day's USD close: `small` under $100, `mid` $100 to under $10,000, `large` $10,000 or more |
| f0 … f4 | number of transactions by fee as a share of value (computed in sats): f0 under 0.01%, f1 0.01% to under 0.1%, f2 0.1% to under 1%, f3 1% to under 10%, f4 10% or more. Exactly 1% counts in f3. f3 + f4 is "paying at least 1%" |
| fee_usd_milli | sum of fees in thousandths of a US dollar, each transaction's fee converted at the day's close and truncated |
| n_tx | number of counted transactions |
| value_usd | sum of values in whole US dollars, each transaction truncated to whole dollars (so one worth under $1 adds 0) |

## Price input (not included)

Daily USD close: Bitview (bitview.space), one value per UTC day from 2010-08-16; SHA-256 in study.json `provenance.price_file_sha256`. It is not ours to relicense, so it is not redistributed. code/rebuild.py does not need it: it reruns the frozen analysis on econ_fees.csv.

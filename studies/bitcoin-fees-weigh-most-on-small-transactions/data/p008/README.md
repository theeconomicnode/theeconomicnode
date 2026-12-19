# Data for "Why Bitcoin fees weigh more on small transactions"

Aggregates only: totals per UTC day and size class. No addresses, transaction ids or amounts of individual transactions. CC0 1.0.

## Version 1

### econ_fees.csv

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

Daily USD close: Bitview (bitview.space), one value per UTC day from 2010-08-16; SHA-256 in study.json `provenance.price_file_sha256`. It is not ours to relicense, so it is not redistributed. code/rebuild.py does not need it: it reruns the frozen analyses on econ_fees.csv (version 1) and p008b_daily.csv (version 2).

## Version 2 (P008b)

### p008b_daily.csv

One row per UTC day from 2017-01-01 to 2026-12-06 (3,627 days): the per-day aggregate vector the frozen analysis `code/study008b.py` builds with its `load()` function from the collection, exported unchanged (every value written so it reads back exactly). Each day covers every eligible transaction outside the 1-in-100 discovery sample, typically hundreds of thousands. Columns `v0`–`v18`: moment sums for all transactions (count, sums of ln fee, ln vsize and ln fee rate, then for each of the three value measures (sum of qualifying outputs, largest output, US dollars) the sums of x, x², x·ln fee, x·ln vsize, x·ln fee rate); `v19`–`v37`: the same for transactions without a data-carrying pattern; `v38`–`v47`: cell sums for all transactions (small class: count, fee, vsize; large class: count, fee, vsize; all: count, fee, value in sats; small: value in sats); `v48`–`v57`: the same without data-carrying transactions. Small = under $100, large = $10,000 or more, at the day's close. Layout as documented at the top of `code/study008b.py`.

### p008b_seen.json

The collection counters the frozen analysis reports (transactions counted, the 1-in-100 sample set aside, transactions with no qualifying output, transactions on days without a price, and the number of collection parts).

### results008b.json

The output of the single run of `code/study008b.py` on December 14, 2026 (03:47 UTC). `code/rebuild.py` reruns the frozen code on p008b_daily.csv and checks its result against this file.

### window-reconciliation.json

The collection counts reconciled to the analysis window (reviews/window-reconciliation-2026-12-14.md): transactions counted by period (before the window, each year, after it) and the set-asides by collection zone.

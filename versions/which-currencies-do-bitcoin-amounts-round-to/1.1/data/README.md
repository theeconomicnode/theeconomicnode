# Data for "Do Bitcoin amounts match round dollar figures, like $50?"

Aggregates only: counts per UTC day, currency (or placebo) and size bin. No addresses, transaction ids or amounts of individual outputs. CC0 1.0.

Both files were exported from the confirmation run (every transaction in blocks 610,000 to 979,414 outside our 1-in-100 discovery sample, read from our own full node by the frozen collector `p006_scan.py` (published unchanged since December 20, 2026 with our other extraction code, at theeconomicnode.com/research/extraction/; its SHA-256 is in the protocol manifest), then binned by the frozen `code/study006.py`). Reloading them and running the frozen analysis reproduces the confirmatory results exactly (SHA-256 of both files in study.json `provenance.data_sha256`). Period 2020-01-01 to 2026-11-30, 2,526 UTC days.

## daily006_x.csv

| Column | Meaning |
|---|---|
| day | UTC date of block time, YYYY-MM-DD |
| name | currency (USD, EUR, CNY, JPY, GBP) or a placebo, written `<currency>_x<constant>`: that currency's daily rate times a fixed constant, so it moves exactly like the currency but its round numbers mean nothing |
| bin | size bin of the round amount, by its value in US dollars: a under $3,000; b $3,000 to $10,000; c $10,000 to $30,000; d $30,000 or more |
| near | outputs within ±1% (log-symmetric) of a round amount 1, 2, 2.5 or 5 × 10^k in that unit, summed over round amounts in the bin |
| expected | outputs expected near those round amounts by chance: the count in the bands 3–5% either side times the ratio of usable widths (mask-aware baseline; see protocol) |

For USD every eligible output counts. For other currencies and their placebos, outputs within 5% of a round dollar amount and multiples of 0.001 BTC are set aside first, and the bands are masked to match.

## daily006_n.csv

| Column | Meaning |
|---|---|
| day, bin | as above; here the bin is the output's own value in dollars at the day's close |
| n_all | eligible outputs (at least 1,000 sats, not OP_RETURN) in the bin: the denominator of every excess share |
| n_clean | of those, outputs left after setting aside dollar-round amounts and multiples of 0.001 BTC |
| has_fx | 1 if every exchange rate was available for the day (ECB reference rate, last rate carried over weekends and holidays) |

Excess share for a currency and bins = Σ(near − expected) / Σ n_all over the same days and bins. `python3 -I code/rebuild.py` rebuilds every table and chart from these two files with the standard library only; no price or exchange-rate file is needed.

# Data

Aggregates only: one row per Bitcoin difficulty period. No addresses, transaction ids, coinbase tags or pool names. CC0 1.0.

## periods020.csv

Built by the frozen P020 period function (`code/study020.py`, `periods()`, via `code/make_periods.py`) from per-block
statistics of every block from 1 to 979,892 (December 2026), read from our own full node with Bitcoin Core's
`getblockstats`. The block file itself is not published because it carries each block's coinbase tag; pool names stay
private. One row per complete 2,016-block difficulty period:

| Column | Meaning |
|---|---|
| e | difficulty period number (block height ÷ 2,016) |
| y | year (UTC) of the period's first block |
| bpd | blocks per day: 2,015 intervals ÷ the span in days from the first to the last block's timestamp |
| full | share of the period's blocks with weight ≥ 3,998,000 WU (primary fullness definition) |
| full_alt | share with weight ≥ 3,990,000 WU (sensitivity) |
| hl, hu | Herfindahl index of the period's blocks by mapped mining pool: lower bound (each untagged or unmatched block a separate miner) and upper bound (all of them one miner) |
| ret | log change in the BTC/USD daily close from the first to the last block's day (blank where no price) |
| fr10, fr50, fr90 | median over the period's blocks (with at least two transactions) of each block's 10th, 50th and 90th percentile fee rate, sats per virtual byte |

`code/rebuild.py` runs the frozen script on this file and checks that it reproduces `results020.json` exactly.

## results020.json

The frozen P020 output, unchanged: point estimates, 95% block-bootstrap intervals, decisions, sensitivities and the
2025–26 descriptive results.

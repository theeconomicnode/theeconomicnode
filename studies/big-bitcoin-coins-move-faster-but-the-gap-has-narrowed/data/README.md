# Data for "On Bitcoin, big coins move faster, but the gap has narrowed"

Aggregates only: totals per UTC day and size band. No addresses, transaction ids or amounts of individual outputs. CC0 1.0.

## econ_coins.csv

The daily table the frozen analysis reads, as written by the second scan (scan script `econ_scan.py`, every block from 0 to 979,414, read from our own full node; SHA-256 of this file in study.json `provenance.data_sha256`). Period 2009-01-03 to 2026-12-09 (UTC days of block time). Every spendable output counts, coinbase included. OP_RETURN data outputs (Bitcoin Core script type `nulldata`, whatever amount they carry) and zero-value outputs are not counted. The genesis coinbase output and the two duplicated 2010 coinbase outputs (150 BTC, unspendable) are counted and stay in band b7 forever: 0.003% of b7's mean 2014–2025 stock, too small to change any result. Other unspendable scripts that are not `nulldata` cannot be told apart in these aggregates; for the smallest band to stop being the quietest, about 70% of its stock (over 400 BTC) would have to be such coins.

| Column | Meaning |
|---|---|
| day | UTC date of block time, YYYY-MM-DD |
| band | size band in sats, lower bound included, upper excluded: b0 under 1,000; b1 1,000–9,999; b2 10,000–99,999; b3 100,000–999,999 (0.001 BTC); b4 0.01 BTC; b5 0.1 BTC; b6 1 BTC; b7 10 BTC; b8 100 BTC or more |
| created_n, created_sats | outputs created that day in the band, and their total value in sats |
| spent_n, spent_sats | outputs spent that day that had been created in the band (a spend is assigned to the band of the output it uses up), and their value |
| spent_age_blocks | sum over those spent outputs of (spending block height − creating block height) |

Stock by band = cumulative created − spent (an output never changes band). Rows with no activity are absent (zero).

No price input is needed: bands are in sats. code/rebuild.py reruns the frozen analysis on this file.

## p009b_results.json

Results of the construction check (protocol P009b in protocol/P009b-protocol.md, frozen December 12, 2026, run once the
same day), as written by code/study009b.py from the confirmation scan of every non-coinbase transaction outside the
1-in-100 exploration sample, blocks 276,000–931,000 (2014–2025). Per-band value-weighted mean age at spending (days),
raw and standardised to the pooled mix of transaction kinds, for 2014–2025, 2014–2022 and 2023–2025; the class mix;
the ratios R (b1 ÷ b8) and their month-bootstrap 95% intervals (1,000 resamples, seed 9); the outcome class. The
per-month aggregates the scan produced are not published here; this file is the frozen analysis output.

## p009c_results.json

Results of the period test (protocol P009c in protocol/P009c-protocol.md, frozen by commit on December 12, 2026, run once
the same day at 21:40 UTC), as written by code/study009c.py: value turnover and coin-weighted mean age at spending per
band for 2014–2025, 2014–19, 2020–22, 2023–25 and 2026 to December 8; H1–H4 quantities with month-block bootstrap
intervals (3-month blocks, 1,000 resamples, seed 9). Its inputs are econ_coins.csv and, for coins created at 10,000 BTC
or more only, the full-chain cohort aggregates of our full-chain scan (to block 979,718), which are not republished
here. Note: the file's H3 "outcome" field reads "supported" because of a labelling error in the frozen code (an
impossible negative bound); the protocol's written rule gives "not supported" (see the page, layer 2).

## p009c_correction.json

Machine-readable correction to p009c_results.json (which stays as the frozen run wrote it): H3 outcome "not supported", secondary check "unresolved", no finite upper turnover where the residual stock is non-positive, 2026 values for 10,000+ BTC coins not used, and the two reading rules (month sensitivity, not sampling uncertainty; coin movement, not economic transfers). Prompted by the outside methods review of December 12, 2026.

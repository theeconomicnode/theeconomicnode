# Data (CC0 1.0)

Aggregates only: counts and values by output type, value band, fee-rate band or year; no transaction ids, addresses, scripts or transaction-level records. The coin-set histograms hold some bands with very few coins (the largest values); they are published because the frozen analysis reads them.

**Inputs to the frozen analysis (December 17, 2026)**
- `utxo_hist_A.csv`: the unspent-output (coin) set at block 979,536 (December 10, 2026; 161,435,372 coins) reduced to counts and sats by output type and value band (20 bands per decade). Columns: `type`, `band_lo_sats`, `band_hi_sats`, `n` (coins), `sats` (their total value). `utxo_hist_A.json` is its self-check (coins parsed against the header count, total value against the node's total); `snapshot_A.json` the snapshot record (block hash, UTXO-set hash, checks).
- `utxo_hist_B.csv`, `utxo_hist_B.json`, `snapshot_B.json`: the same for block 980,538 (1,002 blocks later), used only for the confirmation.
- `pay_hist.csv`, `pay_hist.json`: recorded output amounts in the 52,560 blocks 926,977 to 979,536 by transaction shape and value band. Columns: `shape`, `band_lo_sats`, `band_hi_sats`, `n`, `sats`. Change is included.
- `price-used.json`: the one exchange rate used (the December 10, 2026 close, $46,866.6) and where it comes from; `price-refresh-provenance.json` records the weekly refresh run that added it. The full daily price series is a third party's data and is not republished.

**Results**
- `results159.json`: the output of the frozen analysis, exactly as written (run December 17, 2026; `RUN.md` is the run record).
- `results159-amended.json`: Amendment 1, the same histograms and price with six input sizes changed (run December 22, 2026).
- `own-type-baseline-all-schemes.json`, `own-type-baseline.json`: the own-type baseline, derived after the outside reviews from the frozen results (`code/baseline159.py`); not part of the frozen analysis.
- `exact-bounds.json`, `utxo_exact.json`, `exact-run.json`: exact counts of coins and sats below a few cutoffs (287 to 289, 964 to 966, 999 to 1,001, 1,122 and 1,123 sats) at block 979,536, counted on the node from the same coin set after the frozen run, with the run record. Totals only.
- `reimpl_results.json`, `reimpl_results_reconciled.json`, `reimpl-NOTES.md`, `reimpl-COMPARISON.md`, `reimpl-COMPARISON-RECONCILED.md`: the independent rebuild, its interpretation choices and its comparison with the frozen results.
- `fee_rate_bands.csv`: context only. Fee rates of a 1-in-100 sample of transactions (non-coinbase, fee known), counted by year and fee-rate band (`year`, `band`, `n`, `vbytes`); exploratory, not part of the frozen analysis. The first line is a comment naming the count column.
- `sources/SHRINCS-SOURCE-NOTE.md`: the pin of the SHRINCS draft (BIP 363, version 0.2.0) as read on December 22, 2026: its file hash, the lines the study relies on, and what it states and does not state. The draft file itself is not republished.

`code/rebuild.py` rebuilds every table and chart in `outputs/` from `results159.json`, `results159-amended.json` and `own-type-baseline-all-schemes.json`.

# Data (CC0 1.0)

- `results_f12.json`: the run output, exactly as the frozen analysis (`code/study_f12.py`) wrote it on December 19, 2026: H1 (typical-day ratio of moved value to miner reward by era, with the block-bootstrap interval, ordering shares and the held-out sampling validation), H2 (change around each halving against 110 comparison dates), H3 (share of moved value above six blocks' reward, by era), the sensitivity analyses and the dollar levels. Data: 2013-01-01 to 2025-12-17, every transaction.
- `RUN.json`: the run record (finish time, manifests and SHA-256 values of the validation and results files).
- `validation.json`: the validation checks the run made before the analysis.
- `zero_value_check.csv` and `zero_value_check_daily.csv`: a check made after the run, on the 1-in-100 exploration sample, of how much the treatment of zero-value outputs changes moved value (see the page's methods section). Cells with 1 to 9 transactions are blank.

Aggregates only: daily, yearly and per-era values; no transaction ids, addresses or transaction-level records. `code/rebuild.py` rebuilds every published chart and CSV table in `outputs/` from `results_f12.json`.

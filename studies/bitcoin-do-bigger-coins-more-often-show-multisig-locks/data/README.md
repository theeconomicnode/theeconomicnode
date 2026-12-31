# Data (CC0 1.0)

- `results_f96_seed_exact.json`: the output the page reports: the frozen analysis (`code/study_f96.py`) rerun on December 20, 2026 with the protocol's bootstrap seed 20261219 for every era (`code/rerun_seed_f96.py`). Share of single-input spends revealing a multisig pattern by coin size and period, H1 and H2 with intervals, every sensitivity, pooled spends and the dollar bands. Data: about 99 in 100 transactions (those outside the 1-in-100 exploration sample), 2013-01-01 to 2025-12-17.
- `results_f96.json`: the original frozen run (December 20, 2026, 02:30 UTC), which seeded era k with 20261219 + k. Kept unchanged.
- `seed_comparison_f96.json`: every hypothesis label, point estimate and interval of the two runs compared: 96 labels, none changed; no point estimate changed.
- `prevout_audit_f96.json`: inputs whose previous output was missing (none in any period) and zero-value inputs, by period and band (`code/audit_prevout_f96.py`).
- `RUN.json`: the run record (finish time, manifest and SHA-256 values of the validation and results files; it also names the record-only second analysis that shared the scan).
- `validation.json`: the checks the run made before the analysis.
- `shares_by_band_and_period.csv`: the same figures as a table: for each grouping (coin size in bitcoin, or dollar value at the closing price of two days before the spend, an error in the frozen code), period and band, the single-input spends, those revealing multisig, the share, and (bitcoin grouping) the Taproot single-signature share, the ceiling and the shares by kind of multisig. Written from `results_f96_seed_exact.json`.
- Dollar groups, wherever they appear in these files and in `outputs/dollars.csv`: the values use the closing price of two days before the spend (see `protocol/README.md`). They have not been recounted.

Aggregates only: counts and shares by day, band and period; no transaction ids, addresses or transaction-level records. `code/rebuild.py` rebuilds every published chart and CSV table in `outputs/` from `results_f96_seed_exact.json`.

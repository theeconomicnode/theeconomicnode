# Data (CC0 1.0)

- `results_f113.json`: the output the page reports, exactly as the frozen analysis wrote it: for each year from 2015 to 2026 (2026 to December 20), the ratio R of the share of fees assigned to coins under 0.01 bitcoin to their time-weighted share of bitcoin held, the block-concentration interval, eligibility, the sensitivities and concentration figures. Data: every block from 0 to 980,955.
- `publication_f113.json`: year-end and time-weighted held value by value band; cells under 10 coins are blanked and their totals kept under "suppressed".
- `RUN.json`: the run record (finish time, manifest and SHA-256 values of the validation and results files).
- `validation.json`: the checks the pass made before the analysis was read (blocks read, reconciliation of issued and claimed new bitcoin, single count of every output, match to the node's own list of unspent coins at the end height).
- `shares_by_year.csv` (same as `../outputs/shares.csv`): the yearly shares table behind the charts: share of bitcoin held (time-weighted) in coins under 0.01 bitcoin, share of fees assigned to them, R, and fees as a share of miners' pay. Derived as R times the held share; a redraw, not a recount.

Aggregates only: shares and counts by year and value band; no transaction ids, addresses or transaction-level records. `code/rebuild.py` rebuilds every chart and the table in `outputs/` from the two results files.

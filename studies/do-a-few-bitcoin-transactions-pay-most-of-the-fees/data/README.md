# Data (CC0 1.0)

Aggregates only: shares, medians and counts by year, day-group and claim; no transaction ids, addresses or transaction-level records.

- `claims_records.jsonl`: the 130 result records of the frozen held-out run, exactly as written (C1, C2a, C2b, C4a scored; C3, C4b, C5 descriptive). `summary.json` and `diagnostic_4b.json` are the run's other outputs (the partition diagnostic, written first). `run-record.json` is the run record (times, exit status, fingerprints of code and outputs); two lines of the original (the machine's peak memory and a withheld file name) are removed as machine details.
- `reference.json`: the discovery reference values, intervals and rules the run read, copied from the discovery results before the run.
- `gate-4A.json`, `counts_by_year.json`: the partition-mechanism check on counts only (eligible transactions by year, how many in the 1-in-100 discovery part, how many held out, and the node's own count).

`code/rebuild.py` rebuilds every table and chart in `outputs/` from `claims_records.jsonl`.

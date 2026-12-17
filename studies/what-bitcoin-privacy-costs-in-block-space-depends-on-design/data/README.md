# Data (CC0 1.0)

- `resultsp048.json`: the confirmation run output, exactly as the frozen analysis (`code/studyp048.py`) wrote it on December 17, 2026: tests H1, H3 and H4 with their 95% month-block bootstrap intervals; the classification sensitivities; yearly allocations A, B and C and fees by design; the monthly Taproot split of the JoinMarket-like group (2022 to 2026); the three JoinMarket-like series by year. Blocks 336,000 to 980,300 (December 26, 2014 to December 15, 2026). It contains literal `NaN` for undefined values (for example an empty group); `outputs/results_strict.json`, written by `code/rebuild.py`, is the same content with `null` instead.
- `cost.csv`, `by_year.csv`, `t1j_counts.csv`, `t1j_monthly_taproot.csv`, `h3_sensitivities.csv`: the run output's pooled cost results, yearly allocations and fees, JoinMarket-like series counts, monthly Taproot split (blank = fewer than 10, not zero) and the 2024 share result with its sensitivities as plain tables, identical to the copies `code/rebuild.py` writes to `outputs/`.
- `RUN.json`: the run record (times, block range, manifest, output and validation hashes, outcomes).
- `validation.json`: the six validation checks run before the analysis (all passed).

Aggregates only: counts and sums by month, year and category, with cells under 10 blanked; no transaction ids, addresses or transaction-level records. The scan's part files stay on our machine. `code/rebuild.py` rebuilds every published chart and table in `outputs/` from `resultsp048.json` into the folder given as its argument.

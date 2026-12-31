# Data (CC0 1.0)

- `resultsf23.json`: the confirmation run output, exactly as the frozen analysis (`code/studyf23.py`) wrote it on December 16, 2026: tests H1 to H4 with the 95% week-block bootstrap interval and the placebo rises; the R10 sensitivity; annual legacy shares and counts by ISO year; the weekly non-legacy share; the fee comparison by ISO year; counts of transactions seen and of discovery-sample transactions excluded. Windows 2016-W01 to 2017-W39, 2019-W02 to 2020-W52 and 2023-W01 to 2026-W48; blocks 391,300 to 488,200, 557,000 to 663,600 and 769,600 to 978,450.
- The run output's `composition` and `concentration` sections were aggregated by calendar year and month before window filtering, so they include scan margins outside the windows; they are kept unchanged and are flagged on the page as out of scope (see the methods layer and `reviews/responses.md`).
- `annual.csv`, `weekly.csv`, `fees.csv`: the run output's annual legacy shares and counts, weekly non-legacy share and fee comparison as plain tables, identical to the copies `code/rebuild.py` writes to `outputs/`.
- `RUN.json`: the run record (times, block ranges, manifest, output and input hashes, outcomes).
- `validation.json`: the six validation checks run before the analysis (all passed) and the node reconciliation.

Aggregates only: counts by week, year and category; no transaction ids, addresses or transaction-level records. The scan's part files stay on our machine. `code/rebuild.py` rebuilds every published chart and the four CSV tables in `outputs/` from `resultsf23.json` into the folder given as its argument.

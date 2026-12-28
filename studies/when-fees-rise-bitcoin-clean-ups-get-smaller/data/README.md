# Data (CC0 1.0)

- `results154.json`: the confirmation run output, exactly as the frozen analysis (`code/study154.py`) wrote it on
  December 15, 2026: per-era estimates and 95% intervals for H1 (log strict-merge count), H2 (log inputs per strict
  merge) and H3 (under-10,000-sat share of strict-merge inputs, percentage points), the three outcomes, the secondary
  outcomes, every robustness check, the descriptive shares (block space and fees, three counting rules, by era) and the
  break-even band counts (inputs by the ratio of the estimated fee of adding the input to its value, by year, within-month fee tercile
  and input type). Window January 1, 2015 to December 13, 2026 (UTC days); blocks 336,000 to 980,170.
- `estimates154.csv`: every era estimate from `results154.json` in table form (test, era, measure, estimate, 95%
  interval, days, unit, per-doubling conversion, role); the same table as outputs/tests.csv.
- `shares154.csv`: merge shares of transaction virtual bytes and of fees by era under the three counting rules, with
  virtual bytes per merged coin and bitcoin per strict merge; the same table as outputs/shares.csv.
- `breakeven154.csv`: strict-merge inputs by break-even band (the estimated fee of adding the input, as a share of the input's value), year, within-month
  fee tercile and input type, with the denominator and share; the same table as outputs/breakeven.csv.
- `RUN.json`: the run record (start and finish times, heights, end day, manifest and output hashes, validation hashes).
- `validation.json`: the frozen validator's report (failed one label check; no outcome computed).
- `validation-a1.json`: the Amendment A1 validator's report on the same scan (passed), including the reconciliation of
  sampled block ranges with the node's own totals.

Aggregates only. The daily scan tables the analysis read stay on our machine; they hold daily counts and sums, no
transaction-level records or addresses. `code/rebuild.py` rebuilds every published table and chart from
`results154.json` into the folder given as its argument.

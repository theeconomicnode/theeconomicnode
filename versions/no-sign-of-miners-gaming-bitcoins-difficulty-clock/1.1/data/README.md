# Data (CC0 1.0)

- `blocks-f19.csv.gz`: height and header time (Unix seconds) of every block 1 to 979,892, read from our own node. These
  are the only two columns the analysis reads from the block table it was frozen with (the block-supply study's table,
  SHA-256 b4ade5e8…bfebd in the protocol manifest). Public chain data. Running
  `python3 -I code/studyf19.py --blocks data/blocks-f19.csv.gz --half even --out resultsf19.json` reproduces
  `resultsf19.json` byte for byte; `--half odd` reproduces the exploration figures.
- `resultsf19.json`: the confirmation run output (even difficulty periods 16 to 484), exactly as the frozen analysis
  wrote it on December 15, 2026, including every period's values (`per_period`: D1 last-day excess minus placebo, D2
  last-timestamp shift minus placebo, in seconds, the retarget ratio and the last-12-block measure).
- `periods-f19.csv`: every confirmation period's values from `resultsf19.json` in table form (period, first height, D1, D2 in seconds, last-12-block measure, retarget ratio); the same table as outputs/periods.csv.
- `exploration-odd.json`: the same code's output on the odd periods, run before the freeze and disclosed in the protocol.
  This run is not evidence; it is shown for comparison.

No transaction-level records or addresses: block heights and times only.

Units: in `resultsf19.json` the H1 estimate and interval are log ratios (0.0155, −0.0074 to 0.0386). As percent time they are 1.56% (−0.735% to +3.94%). The figures −0.74% and +3.86% in the run record are the log values times 100, not percent-time bounds. The frozen output is unchanged.

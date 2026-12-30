# Data (CC0 1.0)

Written by the locked run (`code/study_f72.py`):

- `results.json`: the headline figures: C, R, the five other rules, the no-rule row, late blocks.
- `windows.csv`, `months.csv`: days, blocks and transactions by stretch and by month, on burst days and on other days.
- `burst_days.csv`, `episodes.csv`: the burst days and the runs of days in a row.
- `shape.csv`: Table 4. Each column names its base: transactions, outputs, or outputs that could be watched for one day.

Other files:

- `node_counts.csv`, `node_moved_on.csv`: counts by month from one full read of blocks 1 to 100,409 on our own node (December 27, 2026). Table 4 is built from them.
- `simulations.json`: results of the invented-data runs (`code/sim_f72.py`).
- `second_program_comparison.txt`: the 42 items compared with the second program (`code/second_program.py`). An AI re-implementation, not an independent review.

"Transactions" means non-coinbase transactions everywhere. Counts of 1 to 9 are blank; a true zero is shown. No transaction ids, addresses or transaction-level records. The block-level input (height, header time, number of transactions) is not republished; any Bitcoin node with the full history gives it (`getblockstats`, fields `time` and `txs`). `code/rebuild.py` rebuilds every table and chart in `outputs/`.

The row that also counts coinbase transactions (50.2%) was added after the method was fixed. It uses the `blocks` column of `windows.csv` and one more count from the block list: 6,672 blocks are dated on the 25 burst days.

`simulations.json` uses "transactions" where the simulation program, fixed earlier, says "payments" in its key names. Both mean non-coinbase transactions.

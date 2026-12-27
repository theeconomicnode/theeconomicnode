# Code

- `tools/p078/heldout_claims.py` and `explore/p078/analysis/claims.py`: the frozen analysis, byte for byte as fingerprinted in the timestamped manifest, kept in the folder layout they were written for (so the second imports from the first's `explore/p078/analysis` path without change). They read the transaction-level table, which is not published.
- `rebuild.py`: rebuilds the published tables and charts from `data/claims_records.jsonl` (`python3 -I code/rebuild.py out`; standard library only).

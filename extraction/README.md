# Extraction code

These are the programs that read the Bitcoin blockchain from our own full node and wrote the aggregate tables our published studies start from. Each study's own code (its tests and its rebuild script) starts from those aggregates; the programs here are the step before that.

Each file is published exactly as it ran, unchanged, so its SHA-256 fingerprint matches the `provenance.scan_script_sha256` that the study recorded in its `study.json` before publication.

The first two were published on December 13, 2026, and `p006_scan.py` on December 20, 2026, each after the study that used it, so that the extraction can be checked and rebuilt, not only the tests that run on its output.

## What you need

- A fully synced Bitcoin Core node that keeps full blocks (not pruned). The scripts call `getblock` at verbosity 3. We used `/Satoshi:31.1.0/`.
- Python 3 and a read-only RPC login for the node (`--cookie` takes a file with one `user:password` line; `--rpc` takes the node's address).
- A daily USD close price file. We used Bitview's daily close, which is not ours to relicense, so it is not included; each study records its fingerprint in `study.json`, `provenance.price_file_sha256`, where the study used it.

A full pass over the chain takes many hours. Every program here is restartable: finished 2,000-block batches are skipped on a rerun.

## econ_scan.py (study: Does anyone price in bitcoin?)

One pass over every block that writes several aggregate tables, among them the daily table by transaction shape and size class that the study's tests read (`econ_shape.csv`). It also writes a 1-in-100 sample of transactions for exploration; that sample is never published, because exact amounts and heights point to individual transactions.

```
python3 -I econ_scan.py --price price_close.json --cookie <RPC login file> --workers 4 --end 979414 --out econ
```

Compare `econ/econ_shape.csv` with the study's `data/econ_shape.csv`, which should match for the same days (up to December 9, 2026); the study's `code/rebuild.py` turns that table into every published result.

## cohort_scan_q.py (study: On Bitcoin, small coins are spent more often)

Counts every output created and spent, by the 1,000-block bin it was created in (split at each calendar-quarter start), its size decade, coinbase flag and spend month.

```
python3 -I cohort_scan_q.py --price price_close.json --cookie <RPC login file> --workers 4 --end 979718 --out p016_cohort
python3 agg16.py build p016_cohort quarter_age_size.csv
```

The second line uses the study's `code/agg16.py` (with `study016c.py` beside it) to turn the bin-level tables into the published file; the result should match the study's `data/quarter_age_size.csv`. The bin-level tables themselves are not published, because some of their cells describe a single output. The price file only sets a USD class that this study's published tables do not use. `--snapshot` is optional: it checks the unspent stock against a separate UTXO snapshot.

## p006_scan.py (study: Which currencies do Bitcoin amounts round to?)

Reads every transaction in blocks 610,000 to 979,414 that is not in the 1-in-100 exploration sample, and writes, per UTC day, a histogram of output amounts in fine size bins. It writes totals only: no transaction ids, no addresses and no single amounts.

```
python3 -I p006_scan.py --price price_close.json --cookie <RPC login file> --start 610000 --end 979414 --workers 4 --out p006
```

The study's `code/study006.py` bins those daily histograms by currency, and `code/p006-export.py` writes the two published tables from them (`data/daily006_x.csv.gz` and `data/daily006_n.csv.gz`); `code/rebuild.py` turns those tables into every published result. The export step also needs the daily exchange-rate file, which the study names with its fingerprint in `study.json` (`fx_file`). The study's data note was written before this program was published and still says it is not; that sentence is corrected with the study's next version.

## collect013_odd.py (study: Repeated bitcoin amounts keep their dollar value more often)

The held-out collector. It reads every block's outputs and keeps, for receiving scripts in the held-out half only (plain SHA-256 of the script with an odd first byte), one short binary record per counted output under a run-only keyed hash of the script, so no script or address is stored. The study's protocol manifest lists its fingerprint.

```
python3 -I collect013_odd.py --cookie <RPC login file> --start 1 --end 980300 --workers 3 --work p013
```

Its records are deleted after the series are built and are never published. The series code and the analysis script that turned them into the study's `data/results.json` are frozen and not published, because their usage notes name internal machine settings; their fingerprints are in the study's protocol manifest. The study's `code/rebuild.py` turns `results.json` into every published table and chart.

## About the comments in the code

The description at the top of each file is as it was written while we worked. It names tables by the internal numbers of the studies they were planned for, file locations in our private research record and example paths for the RPC login file. Those are working labels and examples; they reveal nothing about the node and do not change what the code does. Only published studies are in the research register.

Licence: MIT, like all our code.

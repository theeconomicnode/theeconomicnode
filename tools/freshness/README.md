# Freshness check: reassessment triggers for published studies

Founder decision, December 10, 2026: a published chart or result never changes by itself. The data behind each published study is refreshed automatically every week, and the founder is alerted only when the new data materially changes a result. An updated chart or a new version is published only after review, through a pull request that the founder approves (a new version changes published results, so it needs his "approve"; see AGENTS.md, Merge authority).

## What runs, and when

| When | Where | What |
|---|---|---|
| Mondays | Founder's PC (timer, run by the node and scans thread) | Incremental `econ_scan.py` over the blocks since the last run, pushed to the private research repository as `data/refresh/<date>/` (CSVs, `run_info.json`, `SHA256SUMS`, updated `price_close.json`) |
| Tuesdays | Scheduled agent run | `python3 tools/freshness/check.py --research <research checkout> --report R.md --json R.json` on `main` of both repositories |
| Only when a study is flagged | Same run | Opens a pull request in the private research repository adding the report as `gates/freshness/<date>.md`, and sends the founder a notification: "Study X may need reassessment" |
| After that | Research lead, then the founder | Reassessment through the pipeline: what moved, why, whether it is an artefact. Any change is a new version (reviewed, release-checked, merged by the founder) and is listed under corrections |

When every study is within tolerance nothing is written and nobody is asked for anything.

## What the check does

1. Chains `data/scan2/` with every `data/refresh/<date>/` whose block range starts right after the previous one ends. A gap or overlap stops the chain and is reported; every `SHA256SUMS` must match.
2. Merges the tables a study needs by summing every metric over its key. Every scan value is a sum, so a UTC day split between two runs adds up exactly. The newest block's day is partial and is never used: data end on the last Sunday before it.
3. Runs the study's frozen analysis script, byte-identical to the hash in `study.json`, with `python3 -I` and a scrubbed environment.
4. Compares each headline number the protocol names with the published confirmatory result, against the protocol's own freshness tolerance (for example P03: β and γ within ±25%), and checks that no outcome class changed.

It writes nothing into the site. The refreshed numbers stay in the report.

## Publishing with current data, and reviewed revisions

`--apply studies/<slug>` writes `data/latest/` into one study package (the refreshed aggregates from the study's export script, `results.json` and `status.json`) and regenerates `outputs/` with the study's `code/rebuild.py`. Use it only in a pull request someone reviews: at publication (pipeline-plan: data within a week of publishing) and in a reviewed revision. `build.py` then shows a fixed "Data through <date>" box on the study page. That box changes only when a reviewed pull request changes it. The release check fails a study whose `data/latest/status.json` is beyond tolerance (the protocol holds publication) or whose data end more than 13 days before the check.

## Adding a study: the `freshness` block in study.json

```json
"freshness": {
  "script": "code/scan2_studies.py",
  "script_sha256": "<sha256 of the frozen script, as in the protocol manifest>",
  "args": ["--dir", "{DIR}", "--study", "3", "--end-day", "{END_DAY}", "--end-height", "{END_HEIGHT}", "--out", "{OUT}"],
  "tables": ["econ_shape"],
  "frozen": {"end_day": "2026-12-08", "end_height": 979414, "results": "data/confirmatory/results.json"},
  "headline": [
    {"name": "beta", "label": "Weekend-shift coefficient β", "path": "study3.beta",
     "tolerance": {"relative": 0.25}, "protocol": "P03, Freshness tolerance"}
  ],
  "outcomes": [{"name": "H1", "label": "Primary test outcome", "path": "study3.H1_outcome"}],
  "export": "code/latest_export.py"
}
```

| Field | Meaning |
|---|---|
| `script`, `script_sha256` | The frozen analysis script inside the package, copied unchanged from the research repository, and its hash. A different hash stops the check |
| `args` | Arguments; placeholders `{DIR}` (merged tables), `{END_DAY}` (data-through Sunday), `{END_HEIGHT}` (last block), `{OUT}` (results JSON), `{PRICE}` (newest price file), `{TMP}` |
| `tables` | Scan tables the script reads (names as in `scan2-schema.md`, without `.csv`) |
| `frozen.results` | The published confirmatory results JSON in the package; the comparison baseline |
| `headline` | Every number the protocol's freshness rule names: `path` into the results (dots, list indexes as numbers), `tolerance` `{"relative": r}` or `{"absolute": a}`, copied from the protocol, and where the protocol says it |
| `outcomes` | Outcome classes that must not change |
| `export`, `export_args` | Optional, for `--apply` only: writes the aggregate CSVs the study's latest-data figures use. Default arguments `--dir {DIR} --results {RESULTS} --end-day {END_DAY} --out {LATEST}` |

A new study must have this block before release (release check 12, Dec 18, 2026). When its frozen code cannot rerun on the weekly refresh yet, add `"freshness_pending": {"reason": "...", "needs": "..."}` instead: the release check then warns, and the daily audit shows the reason until the block arrives. Studies published or booked by Dec 18, 2026 get their block at their next version.

Check it on the study before publication: `python3 tools/freshness/check.py --research ../research studies/<slug>`.

## Limits

- The weekly check depends on the PC's refresh running. The report gives the data-through date; a run whose data end more than 14 days ago is reported as a stopped refresh.
- Monthly tables are complete only through the last full month; protocols that use them say so.
- A study whose frozen code needs inputs other than the scan tables and price file (for example #159's coin-set snapshots) needs its own refresh input before it can have a freshness block.

Tests: `python3 -m unittest tools/freshness/test_freshness.py`.

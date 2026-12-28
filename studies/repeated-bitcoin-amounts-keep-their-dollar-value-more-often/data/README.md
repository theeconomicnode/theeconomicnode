# Data (CC0 1.0)

- `results.json`: the confirmation run output, exactly as the frozen analysis script (`studyp013.py`, fingerprint in protocol/MANIFEST-P013.txt) wrote it on December 18, 2026: dollar-side and bitcoin-side excess by period for the main comparison and the four pre-stated variants, each with its series-cluster bootstrap 95% interval (2,000 replicates); tests H1, H2 and H3 with their decisions and detectable effects; the secondary 2024–26 move-size contrasts; stratum counts. Held-out half of receiving scripts, blocks 1 to 980,300 (to December 15, 2026).
- `boot.csv`: the same period results as a plain table (series, move pairs, excess and intervals, by variant and period).
- `dist.csv`: the permutation (placebo) distribution by variant and year: mean, standard deviation and 2.5% and 97.5% quantiles of the placebo counts. Placebo variation, reported apart from the bootstrap intervals and never used as one.
- `RUN.json`: the run record (times, block range, manifest, output hashes, decisions, success class).
- `validation.json`: the check run before the analysis: series and move-pair counts per period within 0.7x to 1.4x of the explored half (passed).

Aggregates only: counts and shares by period, year and stratum; no scripts, addresses, keys, transaction ids or series-level records. Scripts were replaced by keyed codes during the scan, using a temporary salt; the salt and the keyed records were kept on the research machine for the run only and deleted after it. The daily BTC/USD close file the analysis read is hashed in the manifest and not republished here. `code/rebuild.py` rebuilds every published chart and table in `outputs/` from `results.json` into the folder given as its argument.

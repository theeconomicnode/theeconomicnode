# Data for "Unusually high Bitcoin fees are most common on quiet days"

Aggregates only. No transaction ids, addresses or individual amounts. CC0 1.0.

Three levels: **months068.json is the primary reproducibility dataset** (exact rebuild of every result); days068.csv is the daily fee-rate series (no counts); cells/ is the disclosure-controlled granular file for exploration (does not reproduce the figures). results068.json is the run output itself.

## results068.json

The output of the frozen analysis `code/study068.py`, exactly as the confirmation run wrote it on December 13, 2026 (SHA-256 in study.json `provenance.results_sha256`). The run read every non-coinbase transaction in blocks 711,000 to 979,861 outside our 1-in-100 discovery sample, from our own full node, with the frozen collector `p068_scan.py` (not published, because it holds details of our machine; its SHA-256 is in the protocol manifest). Analysis window 2022-01-01 to 2026-12-06 (1,801 UTC days, 60 calendar months).

| Key | Meaning |
|---|---|
| window, days, months | analysis dates, number of UTC days and calendar months |
| seen | transactions read: tx (non-inscription, used in the tests), sample_tx (discovery-sample transactions skipped), inscription (counted only in all fees); from block 711,000 onward, so including late 2021 |
| regime_days | days by fee regime: calm (day's median fee rate below 1.5 times the mean of the previous 30 daily medians), rising (1.5 to 3 times), spike (3 times or more) |
| H1 … H4 | each test's rule and outcome label; H2 also its yearly calm-day ratios |
| estimates.primary, estimates.without_top20 | point estimates and 95% month-bootstrap intervals (1,000 resamples, seed 68) for H1, H2_calm, H2_rising, H2_diff, H3, H4, with all transactions and without the 20 frozen repeated (fee, vsize) pairs |
| descriptive_by_year | per year: excess_usd (calm-day money paid above the day's median rate by outliers, dollars at the day's close), fees_usd (all fees on all days, inscriptions included), excess_share_of_fees, n_ofa (calm-day outliers), mean_excess_usd |
| secondary_H2_by_construction | calm-day counts by construction class and first-input type (pk = P2PKH, wpk = P2WPKH): n (transactions) and ofa (outliers) |
| bootstrap | resampling unit, number and seed |

Definitions are in the protocol (`protocol/protocol.md`) and on the study page. `python3 -I code/rebuild.py` writes every table and chart in `outputs/` from this file with the standard library only.

## results068.csv

The same output in long form, one row per value, for tools that read CSV: `key` is the path into results068.json, joined with dots (list positions as 0, 1, …; for example `estimates.primary.ci95.H1.0` is the lower end of H1's interval), and `value` the value at full precision. It carries nothing that results068.json does not.

## months068.json: the PRIMARY REPRODUCIBILITY DATASET

The counters the frozen analysis adds up, per calendar month, exactly as the confirmation run held them (written by our derive068.py, which repeats the run's day-by-day pass unchanged). `python3 -I code/from_months.py` recomputes results068.json from this file alone: every test, every 95% interval (the bootstrap resamples whole months, seed 68) and every outcome label, identical to the last digit; `code/rebuild.py` then redraws every table and chart. The smallest count in the file is 17 transactions.

| Key | Meaning |
|---|---|
| months.primary, months.without_top20 | per month (YYYY-MM): `<regime>_n` transactions, `<regime>_d2` spread-scaled outliers, `<regime>_s1pk_n`/`_s1wpk_n` one-coin sends by first-input type with `_ofa` outliers, and on calm days `ex_<pattern>` dollars paid above the day's median rate by outliers (r round sats, i whole-number rate, o other), `ex_all`, `ex_top` (the 20 frozen repeated pairs), `n_ofa` |
| year | per year: fees_usd, excess_usd, n_ofa |
| construction | calm-day counts by construction class and first-input type |
| window, days, seen, regime_days | as in results068.json |

## days068.csv

One row per day (2021-11 onward, including the 30 days before the window that set the first reference): the day's median, 10th and 90th percentile fee rate (sat/vB, bin midpoints), the mean of the previous 30 daily medians, the regime label, the dollar close used and whether the day is in the analysis window. No counts.

## cells/: the disclosure-controlled granular file (supplementary)

`cells/daily068_cells_blanked_<year>.csv.gz`: day, fee pattern, frozen-pair flag, construction class, first-input type, fee-rate bin (0.005 log10 wide; z = zero fee), then n, fee_sats and vsize. Every group with fewer than 10 transactions has n, fee_sats and vsize left empty; so do 18 further groups, chosen so that every month, year and construction total in months068.json that a withheld group feeds is fed by at least 3 withheld groups, and none can be worked out by subtracting the published groups from a published total. `cells/daily068_insc_blanked.csv`: inscription transactions per day (counted only in all fees), days under 10 withheld. `cells/BLANKING.json`: the rule, counts and SHA-256 of each file.

Withheld groups are 64% of rows but about 3% of transactions (21,227,646 of the 653,805,964 non-inscription transactions outside the 1-in-100 sample) and 15-22% of fees (the small groups are where unusual fee rates sit). Rerunning the analysis on this file therefore keeps all four outcomes but moves the figures by a median 27% (the 2023 quiet-day excess, for example, falls from $14.0 million to $3.4 million). It is a privacy-protected view of the data for exploration, not an alternative estimate of the study's figures, which come from months068.json.

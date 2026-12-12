# Data for "Has this bear market broken Bitcoin's power law?"

The only input is a daily USD closing price of bitcoin, deposited here unchanged. Two summary tables of our own results are also here as CSV (CC0).

## data/price_close.json (Bitview, CC BY 4.0)

- Bitview's daily USD price series (bitview.space), one value per day from 2009-01-01 (index `day1`); values are 0 before 2010-08-16 and are skipped. Last day 2026-12-09. SHA-256 `95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75`, the exact file the confirmatory run read (also in study.json `provenance`).
- Licence: CC BY 4.0 as far as Bitview holds rights; credit "Bitview (bitview.space)". Per Bitview's terms, prices through 2011 come from Mt. Gox trades (Bitcoincharts' archive), 2012 to January 2015 from an older exchange record of undocumented origin, and later from the last Bitfinex trade before each block, estimated from the chain from block 340,000. Exchange trades remain under their own terms. Not covered by our CC0 dedication.
- Scoring period of the confirmatory run: 2020-01-01 to 2026-12-08. The freshness update on the page runs the same code through a later day; when it uses days after this file ends, the newer price file is deposited in its place with its hash.

Format: a JSON object with `data`, a list of daily closes in USD starting at 2009-01-01.

## data/band_coverage_by_year.csv and data/forecast_errors_by_origin_year.csv (CC0)

Copies of outputs/by_year.csv and outputs/by_origin_year.csv, our statistics only (no prices).

| Column | Meaning |
|---|---|
| year | calendar year, scored days only (2026 to December 8) |
| days | scored days in the year |
| pct_inside_band, pct_below_band | share of days with the log10 residual inside the band (−0.372 to +0.702) or below it |
| pct_below_line | share of days below the line (residual < 0) |
| median_log10_residual | median of log10 price − line |
| origin_year | year of the month-end forecast origin |
| origins_12m | 12-month forecasts from that year that could be scored by 2026-12-08 |
| mae_power_law_12m, mae_last_price_12m | mean absolute log10 error of the power-law and "no change" forecasts |

## What the code writes (outputs/, CC BY 4.0)

| File | Meaning |
|---|---|
| tests.json | the confirmatory results: share of days in band, forecast errors of the model and the three benchmarks at 12 and 24 months, paired differences with block-bootstrap intervals, the outcome class |
| update.json | written only when a freshness update is run: the same measures through the latest refresh day (descriptive only) |
| residuals_monthly.csv | month-end price as a multiple of the model line (log10 residual and factor), with the band |
| by_year.csv | share of days inside the band by calendar year |
| by_origin_year.csv | mean 12-month forecast error of the model and of the naive benchmark by forecast-origin year |
| multiple.svg, errors.svg | the two charts on the page |

To rerun: `python3 -I code/rebuild.py outputs` (reads data/price_close.json; the update end as published, currently none). It stops with an error if the yearly table and the main result count different days. tests.json matches the frozen run exactly.

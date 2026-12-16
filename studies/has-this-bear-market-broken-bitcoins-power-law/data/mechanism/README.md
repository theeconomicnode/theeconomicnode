# Mechanism data (exploratory)

Retrieved from Bitview (https://bitview.space) on December 16, 2026, through its public data service; licence CC BY 4.0, credit Bitview. Aggregates only: no addresses or transactions.

- `bitview_month1.csv`: month-end values, January 2009 to November 2026: funded_address_count, active_address_count_avg_1m (distinct addresses active per block, 30-day mean), price_close, realized_price, hashrate_sma_1m, circulating_supply.
- `bitview_month3_address_count_by_balance.csv`: quarter-end counts of addresses holding 0.01-0.1, 0.1-1, 1-10 and 10-100 BTC, 2009 Q1 to 2026 Q3.
- `bitview_realized_cap_points.csv`: realized cap at 2019-12-31 and 2026-11-30.

The balance-class supply shares used by `exploratory/weighted_participation.py` are inline in that script.

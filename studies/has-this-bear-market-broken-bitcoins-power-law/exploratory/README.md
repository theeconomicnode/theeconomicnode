# Exploratory checks added after the main run

Five checks reported under "What we checked after the run" in the methods layer: distance from the line and later change, the record low against a refitted line, stationarity tests and their power, earlier deep discounts, and falling volatility. None is part of protocol P160 or the research outcome.

- `additions.py` (MIT): one script for all five. Run: `python3 -I exploratory/additions.py data/price_close.json exploratory/results --end 2026-12-08 --sims 500`. Needs numpy, pandas, scipy, statsmodels and arch (run with numpy 2.5.5, pandas 3.1.2, statsmodels 0.15.0, arch 9.0.0). Bootstrap seed 160, simulation seed 0; library versions can move the last digits of the test p-values.
- `stationarity_mc.py` and `adf_power_mc.py` (MIT): the residuals come from a fitted line, so `additions.py`'s standard-table p-values for ADF, Phillips–Perron and KPSS (in `results/3_unit_root_by_start.csv`) are not valid. These two scripts simulate the right reference distributions (same fit, same test, applied to random walks or white noise; seeds 20261211 and 0) and the ADF power with the simulated critical value. The page quotes `results/3b_unit_root_mc_pvalues.csv` and `results/3c_adf_power_mc.json`. Run: `python3 -I exploratory/stationarity_mc.py data/price_close.json exploratory/results/3b_unit_root_mc_pvalues.csv --sims-w 1000 --sims-d 300` and `python3 -I exploratory/adf_power_mc.py data/price_close.json -3.429 --sims 500`. KPSS calibrated on white noise over-rejects for residuals this persistent; it is reported, not interpreted.
- `results/`: its tables and results.json from the deposited price file (Bitview, SHA-256 95c8d6aa…ca75), through 2026-12-08.

The script reads only the price file. It is not part of the byte-for-byte rebuild of outputs/, which uses the standard library only.

## Mechanism checks (added for the rebuilt article, December 16, 2026)

Exploratory, chosen after seeing the data, on an outside record of the chain; not part of P160, P160h or any research outcome. Data in `data/mechanism/` (Bitview, CC BY 4.0, month-end and quarter-end values, retrieved December 16, 2026): funded and active address counts, price, realized price, 30-day hash rate, circulating supply, address counts and supply shares by balance class, and two realized-cap points.

- `mechanism.py` (MIT, standard library): the two links of Santostasi and Perrenod (2026) over the paper's window and in rolling windows, their adoption line against the address count, the address-implied realized price (links fitted to 2017 and 2019), time-origin sensitivity, addresses holding at least 0.01 BTC, recorded value per address. Run: `python3 -I exploratory/mechanism.py data/mechanism/bitview_month1.csv exploratory/results/mechanism.json data/mechanism/bitview_month3_address_count_by_balance.csv`.
- `hidden_exponent.py` (MIT): splits realized cap into addresses × value per address and compares growth exponents before and after 2020; joint hash-rate-and-address fit. Output `results/hidden_exponent.txt`.
- `weighted_participation.py` (MIT): balance-weighted effective count of holding addresses. Output `results/weighted_participation.txt`.
- `mechanism_svg.py` (MIT): the two charts, `addresses.svg` and `realized.svg`.
- `reconcile_holders.py` (MIT): growth exponents for holders with at least 0.01 BTC and for all funded addresses, realized cap and realized cap per holder, at breakpoints 2018 and 2020, and the share of lost growth made up under three framings. Output `results/reconcile_holders.txt`.

## Custody ceiling (added 2026-12-16, exploratory, external data)

`custodians.py` reads `data/mechanism/bitview_month1.csv` and `data/custodians/holdings.csv`
and writes `results/custodians.json` (printout in `results/custodians.txt`). A coin bought by
a fund or company is recorded in realized cap at the price paid, so the holders' cost basis
is an upper bound on what their buying added to realized cap directly. It is compared with
the realized cap above the level implied by the 2010-2019 link between realized price and
addresses. It does not measure any effect of their buying on the prices at which other
coins moved.

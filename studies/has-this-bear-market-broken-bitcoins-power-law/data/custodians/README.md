# Custodian holdings (external data)

`holdings.csv`: bitcoin held and cost basis reported by ten US spot bitcoin funds and by
Strategy Inc, each taken from the holder's own filing with the US Securities and Exchange
Commission (one link per row in `source_document`). Dates are quarter or year ends,
2019-12-31 to 2026-09-30. Cost is in US dollars as reported (funds: cost of the bitcoin
held; Strategy 2020-22: carrying value plus cumulative impairment losses, because the
company then carried bitcoin at the lowest value since purchase; 2023 on: original cost
basis as stated). The 2019 Grayscale row has no cost.

Not covered: other listed companies, funds outside the US, CoinShares Bitcoin ETF, and the
smaller US funds on dates without a row. `exploratory/custodians.py` adds a generous
allowance for them at the latest date only.

Evidence label: external, reported by the holders themselves; not checked against the chain
(the chain cannot show who owns coins held for others). No addresses are linked to any
holder. Facts from public regulatory filings; this table is released under CC0 like the
other datasets.

Collected 2026-12-16.

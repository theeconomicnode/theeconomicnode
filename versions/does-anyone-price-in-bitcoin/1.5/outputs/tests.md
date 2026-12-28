# Study #1 frozen test run

- code sha256 `cce801487eee40873a83e596f94675272cb772da12ffc6353771907e256f990d`
- econ_shape.csv sha256 `10cfa7bb3a5412df5cffe054f16231cde767fe5aa0da3826bf95c6140c35d03f`
- data days 2010-08-16 to 2026-12-09 (UTC)

## T1: consistency with the first scan (integer counts, no tolerance)

| Period | Count | First scan | Second scan | Equal |
|---|---|---|---|---|
| 2025 | n | 146,220,407 | 146,220,407 | yes |
| 2025 | multiple of 10,000 sats | 3,415,432 | 3,415,432 | yes |
| 2025 | near | 10,608,876 | 10,608,876 | yes |
| 2025 | background | 10,530,784 | 10,530,784 | yes |
| 2026-01-01..2026-12-07 | n | 186,750,341 | 186,750,341 | yes |
| 2026-01-01..2026-12-07 | multiple of 10,000 sats | 3,079,738 | 3,079,738 | yes |
| 2026-01-01..2026-12-07 | near | 11,095,045 | 11,095,045 | yes |
| 2026-01-01..2026-12-07 | background | 12,363,202 | 12,363,202 | yes |

## T2 and T3: simple transactions, small class

| Year | n | Dollar-round | Bitcoin-round (10,000 sats) | Bitcoin-round (1,000 sats) |
|---|---|---|---|---|
| 2025 | 70,736,591 | 3.940% | 2.042% | 5.614% |
| 2026 (partial) | 125,835,765 | 2.382% | 0.944% | 2.512% |

T2 (dollars > bitcoin at 10,000 sats, both years): **pass**. T3 (dollars > bitcoin at 1,000 sats, both years): **fail**.

## T4: batch-shaped vs simple, small class (reported, not pass/fail)

| Shape | Year | n | Dollar-round | Bitcoin-round (10,000) | Bitcoin-round (1,000) |
|---|---|---|---|---|---|
| batch | 2025 | 48,000,577 | 4.971% | 2.801% | 8.746% |
| batch | 2026 | 40,060,217 | 4.265% | 3.636% | 8.477% |
| simple | 2025 | 70,736,591 | 3.940% | 2.042% | 5.614% |
| simple | 2026 | 125,835,765 | 2.382% | 0.944% | 2.512% |

## T5: bitcoin-round share (1,000 sats, raw), simple, small

| Year | Share |
|---|---|
| 2015 | 33.814% |
| 2016 | 29.206% |
| 2017 | 21.409% |
| 2018 | 13.192% |
| 2019 | 9.667% |
| 2022 | 7.683% |
| 2023 | 11.744% |
| 2024 | 5.976% |
| 2025 | 5.614% |
| 2026 (partial) | 2.512% |

Mean 2015-2019 21.458%; mean 2022-2026 6.706%. T5: **pass**.

## T6: simple transactions, large class

| Year | n | Bitcoin-round (10,000) | Dollar-round |
|---|---|---|---|
| 2025 | 13,950,386 | 10.874% | 0.405% |
| 2026 | 10,723,958 | 9.925% | 0.820% |

T6: **pass**.

## Outcome (protocol v1.2 table): **Confirmed, narrower**

## A1 (amendment): the decline without the gambling and spam months

- A1b(i): 2015-2019 mean with July-September 2015 removed 21.463% vs 2022-2026 6.706%: lower.
- A1b(ii): 2016-2019 mean 18.368% vs 2022-2026 6.706%: lower.
- "Less than before" allowed on the page: **yes**.
- A1a: yearly shares 2016-2026 are in results.json and yearly.csv.

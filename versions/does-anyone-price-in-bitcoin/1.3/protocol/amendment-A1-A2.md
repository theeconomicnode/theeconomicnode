# Study #1 confirmation protocol: amendment A1 and A2

- Study: #1, "Does anyone price in bitcoin?"
- Amends: 01-confirmation-protocol.md v1.2, sha256 08938231934a6329b830e99face6c909bb90bb2f73a366400008399ae9ec8614 (frozen and timestamped 2026-12-09 09:27 New York)
- Amendment written: 2026-12-09, before any output of the second scan (blocks 0 to 979,414) was examined
- Approved by: the founder, 2026-12-09 (option "amend now, before T1 to T6")
- Valid only if this file is hashed and timestamped with OpenTimestamps before the second-scan output is opened

## 0. What this amendment does and does not do

1. It does not change T1 to T6, their thresholds, their data or their outcome classes. They run exactly as frozen in v1.2.
2. It adds two checks, A1 and A2, and fixes in advance what the published page may claim depending on their results.
3. Both checks use only (a) the per-day totals the second scan records, computed with the daily closing price file already fixed in v1.2 (price_close.json, sha256 95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75), and (b) one external file of daily high and low prices, specified in section 3. No new scan is needed.
4. Where a check needs data the second scan does not record, this file says so, and the result is reported as not identifiable from the second scan. No other scan is substituted.

## 1. Why

With a daily closing price and a band of plus or minus 1%, a payment whose amount was chosen in dollars is detected less often on days when the price moves a lot within the day, because the wallet converted at a price that differed from the close. A simulation in the dossier (03-dossier.md, section 10.1) suggests detection can be 3 to 5 times lower at 4 to 5% daily volatility than at 1 to 2%. The round-in-bitcoin measure has no such loss. An uncorrected comparison can therefore date the crossover of the two shares later than it happened.

Separately, round-bitcoin shares in 2012 to 2015 include machine-made round amounts (dice gambling, faucets, the July 2015 spam flood), which can exaggerate the decline.

## 2. Data required from the second scan

| Needed | Used by | If the second scan does not record it |
|---|---|---|
| Per UTC calendar day: number of payment-like outputs; number round in bitcoin; number within plus or minus 1% of a round dollar figure; number in the 3 to 5% bands; as defined in v1.2 | A1, A2 | A1 and A2 cannot run; report "not identifiable from the second scan" |
| The same per-day counts for the under-$100 size band (and the other v1.2 size bands) | A2 crossover rule | A2 runs on all sizes combined, and the under-$100 crossover is reported as not identifiable from the second scan |
| The same per-day counts by v1.2 transaction shape (batched vs simple) | A2, secondary | A2 is reported for all shapes combined only |

If the scan's days are not UTC days, days are matched by calendar date and the mismatch is stated as a limitation.

## 3. External file: daily high and low prices

1. Source: Kraken's free "Downloadable historical OHLCVT data" archive, pair XBTUSD, 1440-minute (daily) candles, through 30 September 2026; for 1 October to 8 December 2026, the 2026 Q4 quarterly file if released, otherwise Kraken's public OHLC API (pair XBTUSD, interval 1440).
2. If Kraken's files cannot be obtained, use Bitstamp's public daily OHLC (BTC/USD) for the whole period instead, and record the substitution before any analysis.
3. The extracted daily file (date, high, low) is saved, hashed with sha256, and the hash recorded in the test log before it is joined to any second-scan output.
4. Coverage: days before Kraken's first full XBTUSD day are not covered. A2 uses whole calendar years from the first full year covered (expected 2014) to 2026 (2026 to December 8).

## 4. Check A1: the decline in round-bitcoin shares without the gambling and spam years

Computed from the per-day totals, under-$100 band (all sizes if the band is not recorded per day):

- A1a. The yearly share round in bitcoin is reported for 2016 to 2026 alongside the full series.
- A1b. The v1.2 comparison behind Q3 (2022 to 2026 against 2015 to 2019) is recomputed twice: (i) with 1 July to 30 September 2015 excluded; (ii) as 2022 to 2026 against 2016 to 2019.

Rule for the page: the words "less than before" (or any statement that pricing in bitcoin has fallen) may appear only if the share round in bitcoin is lower in 2022 to 2026 under both A1b(i) and A1b(ii). Otherwise the page reports the decline only for the period where it holds.

Not possible from per-day totals: excluding dice, faucet or spam amounts by their amount pattern. Any comparison involving 2012 to 2014 carries that caveat; pattern-level exclusion is left to the third scan.

## 5. Check A2: is the dollar crossover real on calm days?

Definitions:

- Daily range r = ln(high / low) from the file in section 3.
- Calm day: r at most 0.03 (primary). Very calm day: r at most 0.02 (secondary).
- For a set of days in a year: bitcoin share B = (sum of round-in-bitcoin counts) / (sum of outputs); dollar share D = (sum of counts within plus or minus 1% minus half the sum of counts in the 3 to 5% bands) / (sum of outputs). These are the v1.2 definitions, pooled over the chosen days.
- A year is identifiable on calm days if it has at least 20 calm days in the scan's data.
- Uncertainty: resample days with replacement within each year, 10,000 times, random seed 20261209. A year is "dollars ahead" if the 2.5th percentile of D minus B is above zero, "bitcoin ahead" if the 97.5th percentile is below zero, and "tied" otherwise.

Steps, for the under-$100 band:

1. Y_frozen: the crossover year that T1 to T6 report, exactly as frozen.
2. Y_calm: the first identifiable year from which every later identifiable year is "dollars ahead" on calm days.
3. Report D and B by year for four range strata (r at most 0.02; 0.02 to 0.04; 0.04 to 0.08; above 0.08), and on very calm days.
4. Composition check: for each identifiable year, the ratio of B on calm days to B on all days. Round-in-bitcoin detection does not depend on volatility, so this ratio should be near 1. If it falls outside 0.8 to 1.25 in more than a third of identifiable years, calm days are flagged as a different mix of activity, and that caveat goes with any A2 claim.

Rule for the page:

| Result | What the page may say |
|---|---|
| C1: Y_calm equals Y_frozen | The crossover year may be stated, as confirmed on calm days |
| C2: Y_calm earlier than Y_frozen | Dollars ahead on calm days since Y_calm; the all-days date is described as late because of volatility |
| C3: Y_calm later than Y_frozen, or no crossover on calm days | No crossover date in the headline; the result is described as the calm-day data show |
| C4: fewer than three identifiable years after 2019, or the per-day size band not recorded | The crossover date is not identifiable from the second scan; no date in the headline |

The same rules apply to the very-calm set as a secondary result; if the primary and secondary sets disagree, the page reports both and states no single date.

## 6. Multiple testing and labelling

A1 and A2 are two pre-declared checks added to the v1.2 family. Their intervals are reported without further adjustment and labelled as amendment checks. Any other volatility analysis (for example a model-based detection correction, or recomputing with neighbouring days' prices) is exploratory and cannot change an outcome above.

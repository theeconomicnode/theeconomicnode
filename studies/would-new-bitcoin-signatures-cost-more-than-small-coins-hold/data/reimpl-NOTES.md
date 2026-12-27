# P159 independent reimplementation: interpretation choices and ambiguities

Written from protocols/p159/P159-pq-cost-map.md, the column layout of utxo_hist.py / pay_hist.py, and the three histogram CSVs only. study159.py, other gate files and results159.json were not opened. Run: `python3 -I gates/study-159/p159-reimpl/reimpl.py` (stdlib + numpy).

## Choices
1. **Spending cost of a coin** = scheme input vB x fee rate (marginal input cost only; no share of tx overhead or outputs). Dust: value <= cost; costly: value <= 10 x cost. "Costly" is read as *inclusive* of dust ("at least 10%").
2. **Newly dust / newly costly** = scheme share minus Taproot share at the same fee rate and threshold (thresholds are nested, so this equals the share in the interval between the two costs).
3. **Log-uniform within band**: coin fraction below T = log-interpolation; supply fraction below T = (T-lo)/(hi-lo) (value share of a 1/v density), applied to the band's actual sats. Band edges recomputed exactly as 10^(k/20) from the CSV's 6-significant-digit edges.
4. **Zero-value coins** (type `other`, 9,066 in A) are kept in the denominator and counted as dust/costly at every scheme (cost >= 0 = value). They cancel out of "newly" shares.
5. **Excluding coins of 1,000 sats or less**: dropped zero-value coins and all bands with upper edge <= 1,000. The band [1000, 1122) is kept whole, because under log-uniform the mass at exactly 1,000 is zero. A sensitivity variant that also drops that band is in `stranding.A_excl_le1000_and_band_1000_1122`.
6. **Today's dust at the coin's own output type**: the protocol gives no per-type sizes. Assumed input vB: p2pk 114, p2pkh 148 (compressed key), p2sh 91 (assumed P2SH-P2WPKH), p2wpkh 68, p2wsh 104.5 (assumed 2-of-3), p2tr 57.5, p2a 41. `other` is not sized and is reported separately as `unsized_type_*`.
7. **Equivalent Taproot fee rate** = scheme vB x fee / 57.5.
8. **Standard payment** = 10.5 + scheme input + 2 x 43 vB; fee = that x fee rate. The fee share of an output is fee / output value. 1% or more means value <= 100 x fee.
9. **"$100" line** = 100 / 46866.6 BTC = 213,371.6 sats. "Under $100" = simple outputs with value below that, using log-uniform interpolation in the straddling band. The median is interpolated log-uniformly. The median fee share = fee / median value (fee share is monotone in value).
10. **Payment fee shares by size decade**: for each decade, reported the fee share at both decade edges, the output counts (all shapes and simple), and the median fee share of simple outputs in the decade. The protocol does not say which statistic it wants.
11. **Expectations** are evaluated on snapshot A (full). E3 "strands" is read as the dust coin share. The costly result agrees. E2 uses the newly costly *coin* share. E1 is a three-way headline, not a true/false; `true` is set only for the "small effect" branch.
12. **A vs B tolerance**: every stranding cell (shares and newly shares) is compared within 10% relative or 0.05 pp absolute.

## Ambiguities in the protocol
- A. Whether "spending cost" is the input only (used here) or the whole standard payment.
- B. Whether "costly" includes dust (taken as inclusive here).
- C. Per-output-type input sizes for "today's dust share" are unspecified (see 6). The `other` type has no size. utxo_hist.py's `multisig` test (script length 1-5) cannot match real bare multisig, so bare multisig lands in `other`.
- D. Log-uniform ignores that values are integers and clustered (for example, band [1000,1122) has a mean of about 1,004, so many coins are exactly 1,000). This bears on the "<= 1,000 sats" exclusion (see 5).
- E. Treatment of zero-value coins in the denominators (see 4).
- F. "Fee shares by size decade": the statistic is unspecified (see 10). Payment outputs include change, as pay_hist.py notes.
- G. E1 has no pass or fail direction. E3 "strands" does not say dust vs costly. E2 does not say whether the share is coins or supply ("coin share" is taken literally).
- H. "Median fee share for simple outputs under $100": it is unclear whether "under $100" is strict or computed in USD at a per-day price. One price (the 2026-12-10 close) is used here.

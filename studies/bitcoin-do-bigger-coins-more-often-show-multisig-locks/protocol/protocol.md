# PF96 protocol (F96 multisig-by-stake), FROZEN Dec 19, 2026 01:07Z (Dec 18, 8:07 PM New York) by founder decision card ("Freeze both"). Text = confirmation plan v3 (explore/pF96/12-confirmation-plan-v3.md).


Label: F96 multisig-by-stake. v2 applied his review of 00:55Z (09-founder-review-plan-draft.md); v3 applies his three amendments of 01:00Z
(11-founder-review-v2.md),
checked against the qf96_02 record (04-second-look-qf96-02.md). Changes marked **[v2]** and **[v3]**. Thresholds provisional until
frozen. Nothing here has looked at held-out data.

## What changed in v2 and v3
1. **[v2]** H1 reports the absolute percentage-point difference and the ratio, each with an interval.
2. **[v2]** H2 renamed "no substantial further increase above the 0.1-1 BTC band", with simultaneous intervals.
3. **[v2]** Bootstrap fully specified; Taproot bound scoped; per-era evidence labels; held-out integrity documented.
4. **[v3]** H1's 2x is a point-estimate minimum effect size; the sampling frame (a deterministic transaction-hash
   partition) and what the bootstrap does and does not measure are stated; the 2-of-2 sensitivity is renamed.

## 1. Data and held-out integrity [v2]
- Held-out set: every input of every non-coinbase transaction whose txid is NOT in the discovery sample (rule: last 8
  hex digits of the txid divisible by 100; complement, mutually exclusive by construction), block time January 1, 2013
  to **December 17, 2025**. "2023-25" always means 2023-01-01 to 2025-12-17.
- **Reserved period excluded:** the PROPOSAL reserved the last 12 months; qf96_01 read them at 1-in-100, so
  transactions from December 18, 2025 onward are not used for confirmation. Disclosed on the page.
- No held-out transaction has been read for F96: qf96_01-03 read the discovery sample only.
- The classifier (spend_kind, identical to the scan-2 code), bands, rules and thresholds are frozen and hashed before
  the read. Audit before any estimate: per-year held-out and discovery counts, discovery share in [0.95%, 1.05%], the
  discovery side reproducing qf96_02 and qf96_03 cell counts exactly, and a SHA-256 checksum of the per-year counts.

**[v3] Sampling frame.** The split is a deterministic transaction-hash partition, not a random sample. It is treated as
representative because the last 8 hex digits of a txid are a hash output unrelated to a transaction's amounts, scripts
or timing; the audit checks this (discovery share per year, and per band in each era, within [0.95%, 1.05%]). Both sets
use identical eligibility (non-coinbase, spent inputs, same dates) and the identical frozen classifier.

## 2. Population and measures (fixed)
- Primary population: single-input spends. Pooled spends (2-9, 10+ inputs) are a separate analysis.
- BTC bands decide: <0.01, 0.01-0.1, 0.1-1, 1-10, 10-100, 100+. Dollar bands (<$100 ... $1M+, day's Bitview close,
  external label) are complementary and reported with the same rules; disagreements are reported, not resolved.
- Per band and era, count-weighted (primary) and value-weighted (secondary):
  - Revealed multisig (2-of-2, 2-of-3, other m-of-n apart).
  - Taproot-hidden exposure: share spent through taproot key paths.
  - Maximum possible multisig = revealed + all key-path spends. **[v2]** It assumes every key-path spend could hide a
    multi-party arrangement. It is not an estimate of adoption, and it bounds nothing outside the classifier's
    observable and explicitly unclassified categories. Hidden multisig is never imputed.
- Sample sizes and blanking (cells under 10, at publication only) reported for every band and era.

## 3. Uncertainty (fixed) [v2]
Moving-block bootstrap of days within each era: blocks of 28 consecutive days starting at any day of the era
(overlapping), never crossing an era boundary, drawn with replacement until the era's day count is reached, the last
block cut to fit. The SAME drawn days are used for every band in a draw (so band comparisons are paired). 2,000 draws,
seed 20261219. A ratio is computed in each draw from summed counts; if a draw's denominator count is 0, that draw's
ratio is recorded as undefined and the interval is reported as "unstable" if more than 1% of draws are undefined.

**[v3] What the intervals measure.** The block bootstrap measures uncertainty from variation over time (which days
and weeks happened). It does not capture uncertainty from the hash partition or from classification and observability
(what the chain reveals). The methods section reports these three separately: temporal block-bootstrap intervals;
deterministic transaction partitioning; classification and observability limits (Taproot bounds, spending selection).

## 4. Hypotheses and decision rules (count-weighted revealed multisig, BTC bands)
**H1 Security rises with stake at the low end.** Report, each with a 95% interval: share(0.1-1) − share(<0.01) in
percentage points, and share(0.1-1) / share(<0.01). **[v3]** H1 holds in an era when the observed (point-estimate)
ratio is at least 2 AND the 95% intervals establish a positive percentage-point difference (interval above 0) and a
ratio greater than 1 (interval above 1). The 2x is a minimum effect-size requirement on the point estimate; the study
does not claim the true ratio is proven to exceed 2.

**H2 No substantial further increase above the 0.1-1 BTC band.** For b = 1-10, 10-100, 100+: share(b) / share(0.1-1).
H2 holds in an era if all three have upper bounds below 1.5 using **simultaneous** 95% intervals (Bonferroni: the
99.17th percentile of each). It excludes a rise of 50% or more; it does not show a plateau, and a decline also passes
(the page reports which).

**Per-era evidence labels [v2]:** for each era and hypothesis: "holds", "contradicted" (H1: ratio interval wholly at or
below 1; H2: a ratio's simultaneous lower bound above 1.5), or "insufficient evidence" (otherwise). Study-level result:
"consistent across eras" (holds in all three decisive eras: 2017-19, 2020-22, 2023-25), "era-specific" (holds in some,
contradicted in none or some), or "not supported" (holds in none). Every era's intervals are published whatever the label.
The thin 100+ band is never fitted to a curve.

## 5. Sensitivities (reported, decide nothing)
**[v3]** 2-of-2 arrangements excluded (the exploration found them to be mostly, not exclusively, channels); maximum-possible bound; value-weighted; dollar bands; pooled spends; P2WSH only; 2013-16.

## 6. Over time (descriptive only)
Era-to-era change shown with the Taproot bounds. A fall in revealed multisig is not a measured fall in multisig use.

## 7. Fixed wording
"Observable security arrangements revealed when coins are spent", never "the security people buy". The study measures
arrangements among spending events, not the security of all held coins (coins that rarely move are under-counted).
Custodial explanations are hypotheses.

## 8. After your review
Freeze card, timestamp, runner (short-range validation shown to you first), one paste, one run (after the F12/F121 read).

# Study #8: technical artefact review of the confirmatory run

Date: 2026-12-10. Reviewer: Claude ("Prepare next studies toward 8"). Inputs: only the frozen run's output
(gates/scan2-run/results.json, sha256 8a269c08…662f, and TEST-LOG.md) plus the scan-2 code and schema. No scan-2
table was opened for this review. Figures below are arithmetic on results.json and are labelled as review checks;
the frozen outcome stays "regressive in every year" (14 of 14).

## A. Integrity
1. One run, frozen code d1fc3790… (manifest stamped 2026-12-09 16:23 New York), data hashes verified, no deviations (TEST-LOG). **OK.**
2. Classes: small < $100, mid $100–10,000, large ≥ $10,000 of the transaction's outputs ≥ 1,000 sats at the daily close (change included). Fee rate R = Σfee / Σvalue per class and year; H = share of transactions paying ≥ 1% of value. **OK as frozen.**

## B. Artefacts and their direction
1. **Change included in value** (all classes). Deflates every fee rate; pushes a small payment with large change into a bigger class. The small class is therefore transactions whose WHOLE output is under $100: genuinely small transactions. Effect on the headline: conservative for the size of the small-class burden, ambiguous for class membership. **Page: say "transactions", never "payments"; state change once where the table is introduced.**
2. **Inscriptions 2023–24.** Ordinals reveal transactions often carry one postage output of 10,000 sats (≈ $3–7), which is ≥ 1,000 sats and lands in the small class with a large fee. #1's artefact review found the same postage effect. So 2023–24 small-class burdens (8.7%, 6.5%; 86%/81% paying ≥ 1%) mix payments with data-carrying transactions. **Check:** the pattern does not depend on them: 2012–2022 (before Ordinals) are all regressive (11 of 11); the 2017 and 2021 peaks (5.7% and 7.7% small-class fee rate; 77%/76% paying ≥ 1%) are close to 2023's without inscriptions. **Page: the 2023 spike month (2023-12) and 2023–24 levels carry an inscription caveat; the headline example uses 2021 or states the caveat at the number.**
3. **Early gambling (2012–13).** SatoshiDice bets were tiny outputs; they dominate the 2012–13 small class (22–32% paying ≥ 1% even when fees were cents). Not payments for goods. **Page: start the narrative in 2014 or label 2012–13.**
4. **Consolidations** (many inputs, one output) pay a fee with no payment; small-coin sweeps land in the small class. Reading: they are still a real cost of holding money in small coins (link #54, #154). **Page: limitation, one line.**
5. **Batched withdrawals** share one fee across many recipients and fall in the large class, so a small recipient paid via a batch bears a hidden, smaller share. The table measures incidence by TRANSACTION size, not by what each person paid. **Page: key limitation, stated where the reader would otherwise conclude "small users pay X%".**
6. **Truncation** (schema note 4): each transaction's value is truncated to whole dollars, so small-class value is understated by under $1 per transaction and the small fee rate overstated by a few percent relative (e.g. 8.7% might be ~8.4–8.6% if the mean small transaction is $30–60). Does not touch H (computed in sats) or the 14/14 ordering (ratios small/large ≥ 450 every year). **Page: technical layer.**
7. **Ratio of sums** weights by value: big transactions inside a class dominate R. H (share paying ≥ 1%) is the per-transaction view and leads the page.
8. **SegWit and Taproot windows** overlap the 2017 boom and the 2021 spike respectively; the frozen protocol already forbids causal reading. Taproot's −24.5 pp mostly reflects the 2021 spike in the "before" window. **Page: report as descriptive; no rule-change attribution.**

## C. Verdict
No artefact reverses the finding. The ordering small > mid > large holds every year with ratios of 450× to 8,000×, and in every pre-inscription year. Caveats B2, B3 and B5 must appear in the main text at the numbers they affect; B1, B4, B6–B8 in the technical layer.

# Study #6: technical-artefact review (after the frozen run)

Date 2026-12-11. Reviewer: Claude (research lead). Frozen run: gates/study-06/run/results006.json (RUN.json: started 04:41Z, finished 04:45Z Dec 11; manifest 5b4e2a73…0cb3; price 95c8d6aa…ca75; fx b01ab0b5…e46a; results ae292091…0ccb). Collector read 995,869,608 transactions outside the discovery sample (10,059,755 sample transactions excluded = 1.0000%, as designed). Analysis days 2,526 (2020-01-01 to 2026-11-30), 83 months.

Outcome as produced: **confirmed: dollar-led, concentrated in small amounts** (H1, H2, H3 all pass Holm; each p = 1/10,001).

| Test | Estimate (share of eligible outputs) | 95% month-bootstrap CI |
|---|---|---|
| H1 USD excess, under $10k | 2.72 pp | 2.57 to 2.88 |
| H2 USD minus (EUR+JPY+GBP+CNY), under $10k | 2.48 pp | 2.27 to 2.68 |
| H3 USD under $3k minus USD $30k+ | 2.77 pp (2.81 vs 0.04) | 2.59 to 2.94 |

Others under $10k, whole window: EUR +0.22, CNY +0.06, JPY +0.00, GBP −0.04 pp. USD/EUR ≈ 12×.

Checks below are after the run and cannot change the outcome class.

| # | Artefact or question | Check | Result | Page wording required |
|---|---|---|---|---|
| A1 | Reproduction | pc/p006-export.py rebuilds the daily input from exported aggregates and reruns the frozen analyse() | DONE Dec 11: EXPORT.json reproduces_results006 = true (commit 94091b3); package code/rebuild.py run twice on the exported files: tests.json equals results006.json on every key, outputs byte-identical | Layer 3: "rebuild from the published daily aggregates: exact" |
| A2 | Overlap with #1 | Same chain, dollar-round outputs | H1 is a consistency check (disclosed in P006): positive and of the same order as #1's dollar-round excess | Cite #1 for the dollar level; new here = cross-currency lead, size gradient, non-dollar currencies |
| A3 | Euro 2023–26 under $10k reads "signature" (+0.19 pp, CI 0.12–0.27, above all 16 nulls, above the 0.1 pp floor) although exploration's clear-support check had withdrawn it | Synthetic null by period leaves ~+0.03 pp in 2023–26 (frozen validation); 99× more data | Passes the pre-registered secondary rule. History disclosed: on the 1% sample the clear-support version was +0.04, inside nulls | Describe as a small euro signature in 2023–26, about a thirteenth of the dollar's in that period (USD 2.57 pp; 2.57/0.19 = 13.5); secondary, descriptive; mention the earlier fragile check in layer 2 |
| A4 | Euro 2020–22 | Not read by protocol (synthetic artefact up to +0.18 pp) | Shown +0.26 / +0.08 pp, not interpreted | Layer 2 only, "not read" |
| A5 | Euro 2023–26 $10k+ | +0.10 pp, CI 0.03–0.18, above all nulls but 0.0989 < 0.1 floor | "none detected (upper bound above floor)" by rule | Do not call it a signature; report as below the floor |
| A6 | Yuan 2023–26 under $10k | +0.15 pp, CI 0.05–0.26, 3 of 16 nulls above | "none detected" by rule (nulls); yuan weakly identified (exploration MDE 0.7–0.8 pp) | "not distinguishable from placebos" |
| A7 | Yen, pound | All cells inside nulls; upper bounds ≤ 0.13 pp except GBP 2020–22 under $10k (0.12) | No yen or pound signature above about 0.1 pp | Founder asked about the yen: say "no yen signature; below about a tenth of a percent of outputs" |
| A8 | Dollar mask on other currencies | By design | Non-dollar signatures are lower bounds where a currency sits near a round ratio to the dollar (EUR ~0.9–1.0 per USD in 2022–23) | Limitation in layer 1 |
| A9 | Weekends | fx_daily.json carries the last ECB rate forward to weekends/holidays (pc/fx_daily.py); hence 2,526 of 2,526 days analysed. P006's limit line "ECB rates only (no weekend days)" describes this loosely | Not a deviation: code and data as frozen; the analysis-day rule "all four rates exist" is met by carried-forward rates | Say weekend days use Friday's reference rate |
| A10 | Change outputs, exchange withdrawals with fee deduction, wallets with fiat entry | Not separable | Change dilutes all currencies equally (denominator); fee deduction breaks roundness (biases toward zero); fiat-entry wallets are one mechanism behind the dollar signature | "Outputs, not payments; round in dollars does not show the payer thinks in dollars or lives anywhere" |
| A11 | Daily close conversion | Intraday moves push true round amounts out of the 1% band | Biases every currency toward zero, same price path | Limitation |
| A12 | Period shift | USD under $10k 2.96 pp (2020–22) vs 2.57 (2023–26); $10k+ 0.36 vs 0.57 | Small decline under $10k, rise above | Descriptive, no cause |

## Conclusion
The class "confirmed" stands. Robust reading: a dollar denomination layer about twelve times any other currency's, concentrated under $3k; no yen or pound layer above about 0.1 pp; a small euro layer in 2023–26 under $10k by the pre-registered rule, with its fragile exploratory history stated. Never "payers think in dollars".

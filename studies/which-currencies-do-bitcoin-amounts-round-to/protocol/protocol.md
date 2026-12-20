# Protocol P006: #6 "Which currencies do Bitcoin amounts round to?" (confirmation)

Frozen with p006_scan.py and study006.py (hashes in the manifest). Written December 10, 2026, by Claude (research lead), after the founder's "ready" (23:39 UTC). Exploration record: explore/p006 (SUMMARY, LOG, OBJECTIONS, two outside review rounds); gate files: gates/study-06.

## Question
Bitcoin outputs that land on a round amount in some currency, at that day's close and exchange rate, are a denomination signature. Which currencies leave one, how large is the dollar's lead, and is the dollar signature concentrated in small amounts? Outputs, not payments, people or places.

## Confirmation data (untouched)
Every transaction from block 610,000 to block 979,414 that is NOT in the 1-in-100 discovery sample (sample rule from econ_scan.py: txid's last 8 hex digits, as an integer, divisible by 100). Exploration used only the sample. Collected by p006_scan.py as daily histograms (log10 sats, bin 1e-4) of outputs that are not OP_RETURN and hold at least 1,000 sats, in two pools: all, and clean (not within 5% of a round dollar amount at the day's close, not a multiple of 0.001 BTC). Analysis days: UTC days from 2020-01-01 to 2026-11-30 on which the daily close price and all four exchange rates (EUR, JPY, GBP, CNY; ECB reference rates, data/external/fx_daily.json) exist. Price: data/prices/price_close.json (sha256 95c8d6aa…ca75).

Overlap disclosed: dollar-round counts on all transactions (three size classes) were already published in study #1 (econ_shape). The dollar level (H1) is therefore a consistency check, not new evidence. New here: the multi-currency comparison (H2), the finer size gradient (H3), and every non-dollar currency.

## Estimator (mask-aware baseline, exploration q006_12/13)
Round amounts R = 1, 2, 2.5, 5 × 10^k in a currency. Near band within 1% of R, background 3–5% from R on both sides, converted to dollars at the day's close and rate. Expected near = background count × usable near width / usable background width, where widths exclude amounts under the 1,000-sat floor and, for non-dollar currencies, the dollar-lookalike zones (within 5% of a round dollar amount). Excess = Σ(near − expected), divided by all eligible outputs in the same size bins. USD: full pool, no mask. EUR, JPY, GBP, CNY: clean pool, dollar mask. Size bins by the round amount's dollar value: a < $3k, b $3k–10k, c $10k–30k, d ≥ $30k.

## Confirmatory family (3 tests, one-sided, Holm at 5%)
Moving-block bootstrap over calendar months (resample months with replacement, 10,000 draws, seed 20261211); p = share of draws ≤ 0.
- **H1, dollar signature:** USD excess, round amounts under $10k (bins a+b) > 0.
- **H2, dollar lead:** USD excess (a+b) minus the sum of EUR, JPY, GBP and CNY excesses (a+b, same denominator) > 0.
- **H3, small-amount habit:** USD excess in bin a (< $3k) minus USD excess in bin d (≥ $30k) > 0.

| Outcome | Condition | The page may say |
|---|---|---|
| Confirmed | H1, H2, H3 pass | Round-dollar amounts lead every other currency tested, and the dollar habit sits in small amounts |
| Confirmed, narrower | H1, H2 pass; H3 fails | Dollar-led, but no confirmed size gradient |
| Partial | H1 passes, H2 fails | A dollar signature, but its lead over the other currencies is not confirmed |
| Not confirmed | H1 fails | No dollar signature in this data (would contradict #1: investigate before any page) |

## Pre-registered secondaries (descriptive, no multiplicity claim)
For each of EUR, JPY, GBP and CNY, by period (2020–22, 2023–26) and size (under $10k, $10k and over): excess, 95% month-bootstrap interval, and the number of its 16 matched-rate nulls (the currency's own rate × fixed constants chosen so no round number maps near another) at or above it.
- "Signature": interval above zero AND above all 16 nulls AND excess ≥ 0.1 percentage point of eligible outputs (materiality floor: the synthetic null leaves non-euro artefacts up to about 0.03 pp, and 99× more data than exploration makes tiny artefacts significant).
- "None detected": otherwise; the upper bound is reported, so a yen or pound non-detection reads as "below X".
- EUR 2020–22 is reported but not read: on a synthetic null the estimator leaves a +0.1 to +0.18 pp euro artefact in that period (exploration log, Dec 10 20:20). Exploration's clear-support check found the 2023–26 euro signal fragile; whatever P006 shows for EUR is reported with that history.
- The USD/EUR ratio is reported as a description.

## Validation before freezing
Synthetic samples (exploration generator, real price and FX paths, 400 outputs/day 2014–2026; dollar rounding in 6% of outputs, satoshi grids, with and without a planted euro habit in 1%): planted euro detected in every read cell (+0.51 to +0.78 pp, above all nulls); without it, no secondary "signature" in any read cell; H1/H2 pass in both, H3 fails (the generator has no size gradient). Files: gates/study-06/synthetic/.

## Known limits (page must state)
Daily close only; outputs include change; a currency near a round ratio to the dollar is partly unidentifiable under the dollar mask; amounts are not locations; exchange purchases off-chain leave no trace; ECB rates only (no weekend days).

## Freshness
At publication, the frozen code may be rerun with the weekly refresh blocks appended (same rules); the outcome class is reported from this confirmatory run; tolerance: H1–H3 estimates within ±25% relative, else hold.

## Rules
Run once, unchanged. Any deviation is a new dated amendment. Aggregates only; the parts never leave the PC except as the results JSON and daily aggregate CSV (no cells under 10 outputs needed: daily totals per currency and size bin).

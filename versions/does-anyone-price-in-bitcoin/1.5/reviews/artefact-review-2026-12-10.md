# Study #1: technical artefact review of Run 1

Date: 2026-12-10. Reviewer: Claude (research thread). Inputs: only the outputs of Run 1
(gates/study-01/run-t1-t6: report.md, results.json, yearly.csv). No raw scan-2 file was read
for this review. The sensitivity figures below are arithmetic on yearly.csv and are labelled
as artefact-review checks, not confirmatory results. The frozen outcome stays "Confirmed, narrower".

## A. Integrity
1. T1 matched all 8 baseline counts exactly. One run, no deviation, code and data hashes in RUN-LOG.md. **OK.**
2. Scan 2 re-reads the same chain as scan 1, so it is not an independent sample. It confirms the
   frozen computation on frozen rules. The article must say so (protocol wording rule). **Article wording.**

## B. Denominator surges (dust and token outputs)
3. Simple small outputs jump in 2024 (100.1M against 69.0M in 2023) and in 2026 (125.8M by Dec 7,
   against 70.7M in 2025). The timing fits token protocols that create many tiny fixed-sat outputs
   (Runes launched April 2024). Scan 2 has no script-type or protocol field, so these outputs can't be
   removed. **Limitation, to be stated.**
4. T2, T3, T4 and T6 compare two shares with the same denominator, so the surge can't change which side leads. **No effect on those tests.**
5. T5 and A1 compare shares across years, so a swollen denominator pushes recent bitcoin shares
   down and biases the result toward "fell". Bound: cap 2022–2026 n at the 2022 level (pro-rated for
   2026) and treat all excess outputs as having no bitcoin rounding. Extended share then has a 2022–26
   mean of **8.68%** against **21.46%** for 2015–19 (frozen run: 6.71%). **The trend survives the bound.**

## C. Inscription postage (10,000 sats)
6. The ord wallet's default inscription postage was 10,000 sats (`TARGET_POSTAGE = 10_000`, ord
   0.4.2 source). Each inscription leaves a 10,000-sat output, which the 10,000-sat level counts as bitcoin-round.
   This fits the 2023 jump (simple small btc main 5.37%, extended 11.74%, against 3.82% and 7.68% in 2022)
   and the 2023–24 return of the bitcoin lead. **Likely artefact.**
7. Consequence for T2: the bias inflates bitcoin rounding, so the 2025 and 2026 dollar lead is
   conservative. **Result strengthened, not weakened.**
8. Consequence for the crossover date: dollars led in 2021 and 2022. The 2023–24 reversal may be an
   inscription artefact, so "persistent from 2025" could be late. The article should say "dollars lead in
   every year from 2025, and also led in 2021–22. 2023–24 is likely distorted by inscription outputs." A2
   tests the separate volatility bias. **Article wording plus limitation.**

## D. The low 2024 dollar share (1.66%)
9. In 2024 the background band (3–5%) holds more outputs than the near band (bg/near = 1.33; 0.94 in 2025).
   Fixed-sat outputs move through both bands at random as the price moves. This raises the background
   that the estimator subtracts, and swells n. With n capped (item 5) the 2024 dollar share is 2.76%, still
   the lowest year. A2 (calm days) is the right check. **Flag; revisit after A2.**

## E. Measure comparability
10. The dollar measure subtracts a chance background, but the bitcoin measure doesn't. For amounts
    spread at random, the chance that a sats value is a multiple of 10,000 (or 1,000) is about 0.01% (0.1%).
    That is small next to the observed 1–10% shares, but the article's definitions table should state it.
    **Article wording.**
11. T3 failed: at the 1,000-sat level bitcoin rounding still leads (2025: 5.61% against 3.94%). The
    protocol's narrower headline applies, with the 1,000-sat figure beside it. Part of the 1,000-sat count may be
    wallet change and fee-adjusted amounts, but this can't be tested from scan 2. Report it as found. **Wording fixed by protocol.**

## F. Reading of large outputs
12. T6: bitcoin-round amounts dominate large simple outputs (2025: 10.87% against 0.41%). The likely reading
    is custody, exchange and treasury movements set in bitcoin units. That isn't evidence of pricing in
    bitcoin, so the article must not call it that. **Article wording.**

## Summary
No finding overturns the outcome. Three things must go into the article: the denominator bound (item 5),
inscription postage and the softer crossover date (items 6–8), and the comparability note (item 10).
The 2024 dollar share waits on A2.

## Correction (2026-12-10, after outside review round 1)
Item 3: the 125.8M simple-small count for 2026 runs from January 1 to December 9 (the last day in the file), not "by Dec 7". December 7 is the T1 common-window cutoff; December 8 is the A2 (Kraken) cutoff.
Item 5: with 2026 pro-rated over 343 days, the capped 2022–26 mean is 8.67% (8.6748%), not 8.68%. It is a conditional denominator sensitivity, not a bound on the true token effect.
Item 4 (correction after outside review round 2): a shared denominator does not by itself protect the ordering. Added outputs can enter either bitcoin count, the dollar near band or the background band, so token activity could affect T2 and T3. The ordering is preserved only if the added outputs leave the difference between the numerators unchanged, which scan 2 cannot show.

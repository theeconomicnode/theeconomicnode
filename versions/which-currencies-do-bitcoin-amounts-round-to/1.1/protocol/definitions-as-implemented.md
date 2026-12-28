# Study 6: definitions as implemented

This note records how the frozen analysis code defines each measure. The protocol and the code are unchanged and the findings are unchanged. It was written after publication to help anyone recomputing the numbers (December 23, 2026).

All references: `code/study006.py`.

## Measures, bins and denominators
- `excess`: sum over months of (near − expected), divided by the sum of `n_all` over the same bins. Every currency uses `n_all`, not `n_clean`.
- Numerator bins use the round amount's dollar value (`sbin(k + c - s)`). Denominator bins use each output's own value (`sbin(x)`, `day_stats`).
- `EDGES = (math.log10(3000), 4.0, math.log10(30000))`; `bisect_right` puts an edge value in the higher bin. "Under $10k" is `('a', 'b')`.
- H2 is USD minus the sum of the four `excess` values, all over a+b. H3 is `excess(USD, 'a')` minus `excess(USD, 'd')`, each over its own bin's `n_all`.
- Usable widths exclude amounts under `math.log10(1000 / 1e8 * px)` and, for non-USD, `USD_MASK`.
- USD uses pool `'a'`, no mask; EUR, JPY, GBP, CNY use pool `'c'` with `USD_MASK`.

## Resampling and intervals
- `random.Random(SEED)`, `SEED, BOOT = 20261211, 10000`, one shared stream: H1–H3 first, then secondary cells (2,000 draws each).
- Each draw is `months[rng.randrange(len(months))]` once per month, with replacement (block length 1).
- Interval: `pct(draws, 0.025)` and `pct(draws, 0.975)`, linear interpolation.
- p: `(sum(1 for v in draws[h] if v <= 0) + 1) / (BOOT + 1)`.
- Holm: sorted by `(p, name)`, threshold `0.05 / (len(order) - i)`, on those p-values; after one failure, all later ones fail.

## Empty groups
- A missing (name, bin) on a day counts as 0 in the numerator; the day's `n_all` stays in the denominator.
- `instances` skips a round amount if a width is ≤ 1e-12 or both counts are 0.
- `day_stats` skips a currency with no rate that day. Analysis days need `has_fx` for all four.
- `excess` returns NaN if the denominator is 0.

## Descriptive and secondary results
- Period: `'p3'` before `'2023-01-01'`, else `'p4'`; months are rebuilt within each period.
- Cell estimate: `excess(rp, [c], bins, mp_)`. `nulls_at_or_above` counts null point estimates `>=` it.
- `FLOOR = 0.001`. "signature" is `lo > 0 and rank == 0 and e >= FLOOR`; otherwise "none detected" if `hi < FLOOR`, else "none detected (upper bound above floor)". `hi` is the 97.5th percentile.
- The USD/EUR ratio is `tab['USD'] / tab['EUR']` in `rebuild.py`: whole-window a+b `share`, no interval.

## Decision rule
- `outcome`: all three Holm passes, "confirmed"; H1 and H2, "confirmed, narrower"; H1 only, "partial"; else "not confirmed".

## Differences between protocol text and code
- Protocol: "Moving-block bootstrap over calendar months". Code: single months, no blocks.
- Protocol: "p = share of draws ≤ 0". Code: `(count + 1) / (BOOT + 1)`.
- Protocol: "within 1% of R". Code: log-symmetric `L(1.01)`.
- Protocol: "ECB rates only (no weekend days)". Code: `has_fx` needs a rate in the supplied file.

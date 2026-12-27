# Study 16: definitions as implemented

This note records how the frozen analysis code defines each measure. The protocol and the code are unchanged and the findings are unchanged. It was written after publication to help anyone recomputing the numbers (December 23, 2026).

## Measures and classes
- Age (`study016c.py`): years of 365.25 days at quarter start; bands half-open, `b[1] <= age < b[2]` (`tabulate`). Primary edges (years): 0, .25, 1, 2, 4, 8, 99.
- Size: `d < min_dec` excluded; small `d <= 5`, mid `d <= 7`, else large (`SIZE`). `w`: 1 value, 0 count.
- Band velocity: `4 * spent / f / stock`, 0.0 if band stock is 0 (`quarter_vals`). A = Σ mix·h, M = Σ mix·H, F = Σ MIX·h, R = A − M. Quarters with `f <= 0` or zero total stock are skipped; window = `fmean`.
- `f = qfrac`: share of the quarter's seconds to `END_TS = 1796553333`, clipped to [0, 1]; divides spending only.
- Base H and MIX are pooled: `4 * spd / st`, `st / tot` over summed base quarters (`base_params`).
- Thin bands: for `i >= 1`, `st[b] < THIN * tot` (`THIN = 0.005`) sets `H[b] = H[labs[i - 1]]`, in order, so borrowing cascades. MIX is not borrowed.
- Windows, inclusive years, `qfrac > 0`: `(2013, 2016)`, `(2016, 2017)`, `(2023, 2025)`, `(2020, 2022)`.

## Resampling and intervals
- `random.Random(SEED)`, `SEED = 16`, `B = 2000`; new generator per `boot` call.
- Draw order per replicate: base, early, late, mid (if given).
- `resample`: `ceil(n / 2)` blocks, start `rng.randrange(n)`, `qs[(s + j) % n]` for `j` in 0..1, cut to `[:n]`. Windows are resampled independently, overlapping ones included. H and MIX are recomputed per draw.
- Interval: `[v[int(.025 * len(v))], v[int(.975 * len(v)) - 1]]` on sorted draws (`pct`).
- Undefined: `share_accounted` becomes `-math.inf` if `decline_actual <= 0` or NaN; kept, sorts lowest.
- H3: each size class has its own `tabulate` (decade ≥ 3), base parameters and bootstrap; overall count R is one decomposition. Gap draws: `a - max(b, c)` per aligned resample, then `pct`.

## Denominators and empty groups
- `share_accounted = (E[1] - Lt[1]) / d_act` if `d_act > 0`, else NaN.
- `fixed_mix_ratio = Lt[2] / E[2]` if `E[2]` nonzero, else NaN.

## Descriptive results
- 2026: `qsel(Y2026)`, value, primary-base H and MIX.
- `study016c.py` has no retention-curve or synthetic-detection code.

## Decision rule
- `classify`: `'supported'` if `lo >= bar`; `'not supported'` if `hi < bar`; else `'unresolved'`. Bars 0.5 (H1), 0.75 (H2).
- H3 (a) on `cic['late.R']`, (b) on `gap_ci`: pass if lower `>= 0.05`; contradicted if upper `< 0.05`. Supported if both pass; not supported if either contradicted; else unresolved.
- Robust: at least 18 of 27.

## Differences between protocol text and code
- Protocol: "Last quarter scaled to the days observed." Code: `min(1.0, max(0.0, (END_TS - s) / (e - s)))`.
- Protocol: "all coins". Code: `'all': 0` with `d < min_dec`; `agg16.load_agg` gives the zero-value group decade `-99`, so it is excluded.
- Protocol: reads three cohort files. `rebuild.py`: `S.load = lambda chain: agg16.load_agg(agg)`.

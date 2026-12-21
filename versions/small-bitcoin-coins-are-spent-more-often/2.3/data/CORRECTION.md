# Correction record: P016c on exact quarter-start data (December 13, 2026)

The same frozen code was rerun on the corrected quarter-start data. This was a correction to the input data, not a change to the protocol, hypotheses, thresholds or test windows. An outside AI review of the first version (finding 11) noted that
the frozen data dated every output at the START of its 1,000-block creation bin. The bin straddling each quarter start
therefore put outputs created after the quarter start, and their same-quarter spends, into that quarter's starting
stock. The founder chose an exact rescan: every bin was split at each quarter start, from the whole chain (blocks 0 to
979,718), with the same validation result as the first scan. The frozen test script (`code/study016c.py`, unchanged)
was rerun on the corrected files. The first run's output is kept unchanged in `v1-proxy/`. Thresholds, windows and the
specification grid are unchanged.

| | First run (bin-start dating) | Exact quarter starts | Variant: spends deducted from 2009 |
|---|---|---|---|
| H1 ageing share of the 2016–17 to 2023–25 value fall | 0.744 (0.626–0.879) supported | **0.539 (0.386–0.957) unresolved** | 0.542 (0.389–0.955) unresolved |
| H1 grid: specifications with share ≥ 0.5 | 24/27 (robust) | **12/27 (not robust)** | 12/27 |
| H2 fixed-mix ratio, late ÷ early | 0.852 (0.787–0.924) supported | **0.818 (0.675–0.992) unresolved** | 0.815 (0.673–0.986) unresolved |
| H2 grid: specifications with ratio ≥ 0.75 | 27/27 | 27/27 | 27/27 |
| H2 against 2020–22 (reported) | 0.954 | 0.971 | 0.968 |
| H3 count residual 2023–25 | +0.144 (0.065–0.234) | +0.128 (0.052–0.213) | – |
| H3 outputs under 0.01 BTC, residual | +0.234 (0.154–0.334) | +0.178 (0.099–0.277) | – |
| H3 small-output gap | +0.295 (0.202–0.399) supported | +0.222 (0.135–0.327) **supported** | – |
| Actual value velocity, early → late | 1.85 → 1.06 | 0.99 → 0.63 | – |

Reading: the first run's dating overstated velocity levels (fast-cycling outputs entered quarter-start stocks) and the
size of the fall. With exact quarter starts, ageing still predicts about half of the fall (0.54) and fixed-mix velocity
is about 18% lower (0.82), but both intervals cross their bars: H1 and H2 are unresolved and H1 is no longer robust
across the grid. H3 stays supported. The variant (the frozen loader starts deducting spends in 2010; this one from 2009)
changes nothing material. (Version 2.1: it is now published as a loader-corrected companion; see below.)

## Version 2.1 (December 13, 2026): the 2009 loader error

The "variant" column above was computed before publication but its meaning was not stated: the frozen loader deducts
spends only from 2010, so every published stock includes 352,633 BTC (2,887 outputs) spent in 2009, and the published
stocks exceed scheduled issuance at every quarter start (by 352,553 to 352,633 BTC). A methods review and a red-team
check of the corrected data found this independently. The frozen output is kept unchanged. The variant is now published
as a loader-corrected companion that rebuild.py reproduces (quarter_age_size_loader_corrected.csv,
results016c-q-loader-corrected.json), including H3: count residual +0.128 (0.052–0.213), gap +0.222 (0.136–0.327),
supported. No verdict changes. "Loader-corrected" is not "validated": quarter boundaries, previous outputs and the full
snapshot are still to be reconciled at node level, and any material change there would mean a new version.

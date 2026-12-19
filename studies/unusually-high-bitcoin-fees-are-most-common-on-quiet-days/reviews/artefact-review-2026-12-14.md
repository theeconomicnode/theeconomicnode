# Study #68: technical-artefact review (after the frozen run)

Date 2026-12-14. Reviewer: Claude (research lead). Frozen run: gates/study-68/p068-run/results068.json (RUN.json: started 01:34:02Z, finished 01:34:25Z Dec 13; blocks 711,000 to 979,861; window 2022-01-01 to 2026-12-06; manifest 160b5ef1…5ea; results e5f2baaa…3fd). Manifest stamped Dec 12 14:27:48Z, attested in block 979,831 (gates/STAMPS.csv), before any confirmation data were collected (FREEZE-LOG row 17). Checks below are after the run and cannot change any outcome label.

Outcome as produced (frozen labels): **H1 supported; H2 supported; H3 threshold met; H4 threshold met.**

| Test | Point | 95% month bootstrap (1,000, seed 68) | Rule | Label |
|---|---|---|---|---|
| H1 calm/spike d2 rate | 2.316 | 1.679 to 3.261 | point ≥ 2 and lower > 1 | supported |
| H2 calm P2PKH/P2WPKH ofa, simple1 | 1.991 | 1.550 to 2.590 | ≥ 1.5, lower > 1, yearly > 1 in ≥ 4/5, (calm − rising) excludes 0 | supported (5/5 years; diff 1.122, 0.619 to 1.719) |
| H2 rising (contrast) | 0.869 | 0.681 to 1.162 | – | – |
| H3 r+i share of calm excess | 32.5% | 29.2% to 35.9% | ≥ 25% | threshold met |
| H4 top-20 share of calm excess | 4.1% | 3.0% to 5.3% | < 10% | threshold met |

| # | Artefact or question | Check | Result | Page wording required |
|---|---|---|---|---|
| A1 | Integrity | sha256 of protocol, study068.py and manifest vs MANIFEST-P068.txt and RUN.json | all match (796725f6, 627699ae, 160b5ef1; results e5f2baaa) | Layer 3 hashes |
| A2 | Sample exclusion | seen.sample_tx / all seen = 8,059,686 / 805,917,563 | 1.0001%, as designed | Technical summary |
| A3 | Window and days | 2022-01-01 to 2026-12-06 = 1,801 days; END date = last Sunday before a Sunday-01:34Z start, as the protocol says | correct; 60 months, December 2026 only 6 days (a short bootstrap unit, negligible) | "2026 to December 6" everywhere |
| A4 | Counts read | seen.tx 653,805,964 includes blocks 711,000 onward (late 2021, needed for the 30-day reference), not only the window | page must not call it the window count | "read from block 711,000"; done |
| A5 | Regimes | calm 1,565, rising 190, spike 46 days | H1 rests on 46 spike days in few months; the month bootstrap carries that (wide interval) | Layer 2 states day counts |
| A6 | Reproduction | code/rebuild.py from data/results068.json, run twice | byte-identical outputs; every number on the page traces to results068.json | Layer 3: rebuild from run output: exact |
| A7 | Reproduction of the analysis | Day-level aggregates (parts) stay on the PC; no exporter yet (unlike #6's p006-export.py) | analysis cannot be rerun from published files | Layer 2/3 state it; **founder decision: run an exporter on the PC before release, or publish with this disclosed** |
| A8 | Per-bin rules | ofa and d2 applied at bin midpoint, bins 1.16% wide | misclassification only within half a bin of a cut-off; documented in P068 | Layer 2 bullet |
| A9 | H1 is day-relative | a fixed sat/vB setting counts as outlier on calm days and not on spike days | that is the phenomenon, not evidence of behaviour changing with conditions | Layer 1 "What we can't tell" and layer 2 bullet |
| A10 | H3 base rate | exploration: whole-rate share 26% of all simple1 vs 33% of ofa; whole-rate rule matches ~5/vsize by chance | H3 is a share of excess, not an over-representation | Never "fixed settings explain a third"; "looks like fixed settings", "a clue, not proof" |
| A11 | H4 | frozen list from sample; without the pairs H4 = 0 by construction | concentration in repeated pairs is low; says nothing about sender count | "cannot show how many senders" |
| A12 | H2 secondary | consolidation reverses (0.63% vs 0.95%); batch 7.9× | gradient is not universal; batches suggest services | Layer 1 mentions both; "address type ≠ who" |
| A13 | H2 yearly | 1.42, 1.33, 5.14, 1.15, 2.72 | 5/5 above 1 but unstable; 2025 near 1 | Chart and caption say it moved a lot |
| A14 | Descriptive share | calm-day excess ÷ all fees on all days incl. inscriptions | not like-for-like within calm days | Layer 2 bullet; layer 1 says "of all fees" |
| A15 | Excess | median benchmark; dollars at close; median per outlier not computable | mean only ($14.62 overall, $5.25 to $28.75 by year) | "average", never "typical" outlier |
| A16 | Without top-20 | H1 2.11 (1.57–2.89), H2 2.47 (1.93–3.26), diff 1.53 (0.93–2.28), H3 30.8% | every rule still met (yearly H2 not recomputed) | Layer 2 bullet |
| A17 | Power | H1 point 2.32 vs MDE 2.31 | passed; note closeness | Layer 2 power bullet |
| A18 | Multiple tests | four separately decided rules, no family correction declared | disclosed | Layer 2 bullet |

## Conclusion
Labels stand as produced. Robust reading: fees far above the day's typical rate are concentrated on calm days, and on calm days more common among legacy-address simple sends; about a third of the calm-day excess sits in fixed-looking fee patterns and little in a few repeated pairs. Never "mistakes", "waste" or "older wallets are to blame". Open item for release: A7 (day-level export).

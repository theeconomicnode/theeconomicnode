# Protocol files

- `protocol.md`: protocol P006, frozen on December 10, 2026 (file name in the manifest: P006-protocol.md).
- `MANIFEST-2026-12-10d.txt`: the manifest that lists the SHA-256 of P006, the collector (p006_scan.py, which reads our node; published unchanged since December 20, 2026 at theeconomicnode.com/research/extraction/) and the analysis script (code/study006.py).
- `MANIFEST-2026-12-10d.txt.ots`: the OpenTimestamps proof of that manifest, submitted on December 11, 2026 at 01:27 UTC and attested in Bitcoin block 979,624 (01:44 UTC), before the confirmation data were read.
- `protocol.md.ots`: a copy of the manifest proof. P006 was not stamped on its own: it is timestamped through the manifest, which records its hash. To verify, check that `sha256sum protocol.md` matches the P006 line of the manifest, then run `ots verify MANIFEST-2026-12-10d.txt.ots` on the manifest.

These files are never edited. Any change would be a new, dated amendment.

## Clarifications recorded after the run (December 11, 2026)

The timestamped protocol (protocol.md) is never edited. These notes sit beside it:

1. **Weekends: deviation from the protocol's wording.** The limits line says "ECB rates only (no weekend days)". The analysis-days rule ("days on which the daily close price and all four exchange rates exist" in the frozen data/external/fx_daily.json) admitted every day, because that file carries the last published rate over weekends and holidays. The confirmatory run therefore includes all 2,526 days. Sensitivity (exploratory/results/2_no_weekends.json): weekdays only (1,804 days) H1 2.54, H2 2.31, H3 2.58 points; days with a newly published rate (1,772) H1 2.53; all three tests pass.
2. **Bootstrap: wording correction.** "Moving-block bootstrap over calendar months" is loose: study006.py resamples individual calendar months with replacement (83 months, 10,000 draws, seed 20261211), p = (draws ≤ 0 + 1) / (10,000 + 1); no draw was ≤ 0 for H1–H3. Secondary cells use 2,000 draws (not specified in the protocol). Moving blocks of 3 and 6 consecutive months: exploratory/results/3_month_block_bootstrap.json.
3. **Bands.** "Within 1%" and "3–5%" are implemented log-symmetrically (near R/1.01 to 1.01R; background R/1.05 to R/1.03 and 1.03R to 1.05R; widths in log units).

# Protocol files

- `protocol.md`: protocol P154 (file name in the manifest: P154-protocol.md), approved by our founder and frozen on December 14, 2026 at 17:22 UTC.
- `MANIFEST-PDEC14.txt`: the manifest listing the SHA-256 of the shared confirmation scan (scan_dec14.py, not published whole because it holds our node's connection settings), its validator (validate_dec14.py), the analysis (code/study154.py), their synthetic tests and the protocols of the three studies that share the scan. The other studies' files are listed by hash only.
- `MANIFEST-PDEC14.txt.ots`: the OpenTimestamps proof of that manifest, submitted on December 14, 2026 at 17:31 UTC and attested in Bitcoin block 980,169, before the scan's confirmation data were opened.
- `protocol.md.ots`: a copy of the manifest proof. P154 was not stamped on its own: it is timestamped through the manifest. To verify, check that `sha256sum protocol.md` matches the P154 line of the manifest, then run `ots verify MANIFEST-PDEC14.txt.ots`.
- `AMENDMENT-A1.md`, `MANIFEST-PDEC14-A1.txt` and its `.ots`: Amendment A1. The frozen validator failed one label check (it knew three merge classes; the scan writes four). A1 is a new validator (`validate_dec14_a1.py` in its manifest), identical except for the missing label (`validator-a1.diff`). The amendment text was written as a draft for our founder's approval, given on December 15, 2026 at 09:09 UTC; it keeps its draft header because frozen files are never edited. Its manifest was attested in Bitcoin block 980,264 before the analysis ran.
- `validator-a1.diff`: the only difference between the original and amended validators (both are listed by hash in their manifests). Their reports are in `data/validation.json` (failed; no outcome computed) and `data/validation-a1.json` (passed).

These files are never edited. Any change would be a new, dated amendment. The analysis ran once, on December 15, 2026 from 11:25 to 11:28 UTC (run record: data/RUN.json).

# Protocol files

- `protocol.md`: protocol PF96 v3, approved by a human editor and frozen on December 19, 2026 (01:07 UTC). `protocol.md.ots` is a copy of the freeze manifest's OpenTimestamps proof; the protocol's SHA-256 is the first line of `MANIFEST-PF96.txt`.
- `MANIFEST-PF96.txt` and `MANIFEST-PF96.txt.ots`: the freeze manifest (protocol plus the exploration record it rests on) and its proof.
- `MANIFEST-PF95-PF96-RUN.txt` and its `.ots` proof: the manifest of the frozen code that ran (code/common.py, code/scan_f95_f96.py, code/study_f96.py, code/validate.py). It also lists the code of a second analysis that shared the scan (study_f95.py, record only), the frozen test file (test_f95_f96.py, which starts a local mock server our privacy check refuses; it reads no data), exploration queries and a price file: these are not published here. To verify: check `sha256sum` of the code files against the manifest lines, then run `ots verify MANIFEST-PF95-PF96-RUN.txt.ots`.
- Deviation, corrected: the protocol names bootstrap seed 20261219; the frozen `study_f96.py` seeded era k with 20261219 + k. `code/rerun_seed_f96.py` reran the frozen analysis unchanged except for the seed (December 20, 2026, through the run gate); `data/seed_comparison_f96.json` compares every label and interval. `code/audit_prevout_f96.py` counted inputs whose previous output was missing (none). Neither tool is part of the frozen manifest.
- Deviation, not rerun: the protocol says the day's close for the dollar bands. The frozen `code/scan_f95_f96.py` (line 34) took the first entry of the price list as January 3, 2009; it is January 1. Every dollar value used the close of two days earlier. No bitcoin-band result uses a price. Found December 30, 2026.
- Exploration saw a 1-in-100 sample of every year, including the period the opening plan reserved, so the held-out run is sampling validation, not an unseen test (evidence class C).

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol and manifests that begin `explore/`, `gates/`, `protocols/`, `tools/`, `pc/` or `data/` refer to our internal research record, which is not public. The code files are published under `code/` with the same contents.

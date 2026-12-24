# Protocol files

- `protocol.md`: protocol PF12 v3, approved by a human editor and frozen on December 18, 2026 (23:04 UTC), with `FREEZE-DAY.txt` (the freeze date the analysis reads). Their SHA-256 values are lines of `MANIFEST-PF12.txt`.
- `MANIFEST-PF12.txt` and `MANIFEST-PF12.txt.ots`: the freeze manifest and its OpenTimestamps proof.
- `MANIFEST-PF12-PF121-RUN-b.txt` and its `.ots` proof: the manifest of the frozen code that ran on December 19, 2026 (code/common.py, code/scan_f12_f121.py, code/study_f12.py, code/validate.py). It also lists the frozen test file (tools/pF12_121/test_f12_f121.py), which is not published because it starts a local mock server on a loopback address that our publication privacy check refuses; it tests the scan against synthetic blocks and reads no data. It also lists the protocol and code of a second analysis that shared the scan (protocols/pf121/..., study_f121.py), which is not published, and the PC runner script (pc/pF12_121-run.sh), which is not published because it holds details of our machine. To verify: check that `sha256sum` of the code files matches the manifest lines, then run `ots verify MANIFEST-PF12-PF121-RUN-b.txt.ots`.
- The run counted every transaction. The 1-in-100 exploration sample had already covered every year, including the most recent, so the held-out comparison is sampling validation, not an unseen test (evidence class C).

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol and manifests that begin `explore/`, `gates/`, `protocols/`, `tools/`, `pc/` or `data/` refer to our internal research record, which is not public. The code files are published under `code/` with the same contents.

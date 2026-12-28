# Protocol files

- `protocol.md`: protocol PF113, approved by a human editor and frozen on December 17, 2026. `protocol.md.ots` is a copy of the freeze manifest's OpenTimestamps proof; the protocol's SHA-256 is the first line of `MANIFEST-PF113.txt`.
- `amendment-A1.md` (December 20, 2026): the analysis code, the year-by-height rule, and the move of the suppressed-cell check into the full pass. `amendment-A2.md`: how worker processes start. Each has a manifest and an OpenTimestamps proof (`MANIFEST-PF113-A1.txt`, `MANIFEST-PF113-A2.txt`, each with `.ots`). The timestamps were requested before the run that read the blockchain started; the Bitcoin block that confirms them (980,959) came 27 minutes after it started, before any result was scored. An earlier start under the first amendment stopped in its synthetic test and read no blocks.
- `published-code-differences.md` lists the only changes between the published `code/run_pf113.py` and the frozen file the manifests fingerprint (names of the node-login option, so the privacy check passes).
- The manifests also list the frozen test files (`test_pass113.py`, `test_full113.py`), which start local mock servers our privacy check refuses and read no data; they are not published here. To verify: check `sha256sum` of the files in `code/` and `/research/extraction/full113.py` against the manifest lines, then run `ots verify <manifest>.ots`.

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol and manifests that begin `explore/`, `gates/`, `protocols/`, `tools/`, `pc/` or `data/` refer to our internal research record, which is not public. The code files are published under `code/` with the same contents.

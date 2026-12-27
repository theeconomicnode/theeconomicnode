# Protocol files

- `protocol.md`: protocol P078, the freeze-readiness design note version 7, accepted December 23, 2026. It is the design as it was frozen; its status table and some of its wording describe that day's state (for example "Nothing is frozen"), and it is kept byte for byte because its fingerprint is in the manifest.
- `MANIFEST-P078.txt` and `.ots`: the freeze manifest (37 files: protocol, the analysis code, reference values, rehearsal and second-code evidence) and its OpenTimestamps proof. It was confirmed in Bitcoin block 981,698 on December 26, 2026, before the held-out run. To verify: check `sha256sum` of each listed file against the manifest, then run `ots verify MANIFEST-P078.txt.ots`. Only some of the 37 files are published here (the analysis code is under `code/`; the rest belong to our internal research record).
- `freeze-record.md`: the record written at the freeze, with the four limitations carried with it, kept as written.

These files are never edited. Any change would be a new, dated amendment. Paths in the protocol and the manifest that begin `explore/`, `gates/`, `protocols/`, `data/`, `pc/`, `tools/` or `process/` refer to our internal research record, which is not public, except `tools/p078/heldout_claims.py` and `explore/p078/analysis/claims.py`, published under `code/` in the same folders.

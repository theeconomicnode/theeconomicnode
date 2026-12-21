# Protocol files

- `protocol.md`: protocol P020, approved by the founder with four amendments and frozen on December 13, 2026 by a dated commit in our research record (13:30:39 UTC), then run once (13:31:46 UTC). `P020-protocol.md` is the same file under its working name.
- `MANIFEST-2026-12-13-p020.txt`: the manifest listing the SHA-256 of the protocol, the test script (code/study020.py), the pool-mapping code and the synthetic test.
- `protocol.md.ots` and `MANIFEST-2026-12-13-p020.txt.ots`: OpenTimestamps proof of the manifest, submitted at 17:01:47 UTC on December 13, 2026, AFTER the run. It proves the files existed by that time, not that they came before the result. The freeze before the run rests on our own dated commit. To verify: check that `sha256sum protocol.md` and `sha256sum ../code/study020.py` match the manifest lines, then run `ots verify MANIFEST-2026-12-13-p020.txt.ots`.
- P020 is a same-history analysis: every block it uses had been examined in exploration before it was frozen. Its tests are pre-specified checks on explored data, not held-out confirmation.

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol that begin `explore/`, `gates/`, `protocols/` or `data/p020/` refer to our internal research record, which is not public. The protocol is frozen, so they stay as written.

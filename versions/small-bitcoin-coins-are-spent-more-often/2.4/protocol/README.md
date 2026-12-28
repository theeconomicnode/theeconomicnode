# Protocol files

- `protocol.md`: protocol P016c, approved by the founder and frozen on December 12, 2026 (by a dated commit in our research record) before it was run once. The file `P016c-protocol.md` is the same file under its working name.
- `MANIFEST-2026-12-12-p016c.txt`: the manifest that lists the SHA-256 of the protocol, the test script (code/study016c.py) and the three input files of the first scan.
- `protocol.md.ots` and `MANIFEST-2026-12-12-p016c.txt.ots`: OpenTimestamps proofs of the manifest. They were made on December 13, 2026, AFTER the test had been run: the timestamp servers were not reachable when the protocol was frozen. They prove the files existed by that date, not that they came before the result. The freeze before the run rests on the dated commit. To verify: check that `sha256sum protocol.md` and `sha256sum ../code/study016c.py` match the manifest lines, then run `ots verify MANIFEST-2026-12-12-p016c.txt.ots`.
- The correction of December 13, 2026 (exact quarter starts, ../data/CORRECTION.md) changed the data, not the protocol: the same script ran unchanged.

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol that begin `explore/`, `gates/` or `data/p016/`, and the "research repo" paths in the review files, refer to our internal research record, which is not public. The protocol is frozen and the reviews are published unedited, so they stay as written.

# Protocol files

- `protocol.md`: protocol PF23, approved by the founder and frozen on December 15, 2026 (16:58 UTC), then run once on December 16, 2026 (09:05 UTC). Its SHA-256 is the `PF23-protocol.md` line of the manifest (the working name of the same file).
- `MANIFEST-PF23.txt`: the manifest listing the SHA-256 of the protocol, the scan (code/scan_f23.py), the validation (code/validate_f23.py), the analysis (code/studyf23.py), its synthetic tests (code/test_studyf23.py), the frozen copy of the Kraken daily price file (not redistributed) and the run script (not published: it holds machine settings).
- `MANIFEST-PF23.txt.ots` and `protocol.md.ots`: the same OpenTimestamps proof of the manifest, attested in Bitcoin block 980,300, before the confirmation run. To verify: check that `sha256sum protocol.md` and the code files match the manifest lines, then run `ots verify MANIFEST-PF23.txt.ots`.
- PF23 is a held-out confirmation: the 1-in-100 discovery sample used in exploration is excluded from every test.

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol that begin `explore/`, `gates/`, `protocols/` or `data/` refer to our internal research record, which is not public. The protocol is frozen, so they stay as written.

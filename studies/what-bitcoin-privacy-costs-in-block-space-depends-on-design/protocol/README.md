# Protocol files

- `protocol.md`: protocol P048 (revision 2), approved by the human editor and frozen on December 15, 2026 (22:32 UTC), then run once on December 17, 2026 (06:03 UTC). Its SHA-256 is the `P048-protocol.md` line of the manifest (the working name of the same file).
- `MANIFEST-P048.txt`: the manifest listing the SHA-256 of the protocol, the scan (code/scan_p048.py), the validation (code/validate_p048.py), the analysis (code/studyp048.py), its synthetic tests (code/test_p048.py), the expected-sample file used by the validation (not published: it is derived from the private discovery sample) and the run script (not published: it holds machine settings).
- `MANIFEST-P048.txt.ots` and `protocol.md.ots`: the same OpenTimestamps proof of the manifest, attested in Bitcoin block 980,333, before the confirmation run. To verify: check that `sha256sum protocol.md` and the code files match the manifest lines, then run `ots verify MANIFEST-P048.txt.ots`.
- P048 is a held-out confirmation: the 1-in-100 discovery sample used in exploration is excluded from every test.

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol that begin `explore/`, `gates/`, `protocols/` or `data/` refer to our internal research record, which is not public. The protocol is frozen, so they stay as written.

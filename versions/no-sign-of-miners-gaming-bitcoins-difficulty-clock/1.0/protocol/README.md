# Protocol files

- `protocol.md`: protocol PF19 (file name in the manifest: PF19-protocol.md), approved by our founder and frozen on December 14, 2026 at 21:37 UTC.
- `MANIFEST-2026-12-14-pf19.txt`: the manifest listing the SHA-256 of the protocol, the analysis script (code/studyf19.py), its synthetic tests (test_studyf19.py), the block table and the split file.
- `MANIFEST-2026-12-14-pf19.txt.ots`: the OpenTimestamps proof of that manifest, submitted on December 14, 2026 at 21:38 UTC and attested in Bitcoin block 980,194 (22:13 UTC), before the confirmation half was opened.
- `protocol.md.ots`: a copy of the manifest proof. PF19 was not stamped on its own: it is timestamped through the manifest. To verify, check that `sha256sum protocol.md` matches the PF19 line of the manifest, then run `ots verify MANIFEST-2026-12-14-pf19.txt.ots`.
- `test_studyf19.py`: the synthetic checks (no effect: both ruled out; a 10% slower last day: H1 supported; a 1,800-second pushed timestamp: H2 supported).
- `split.md`: the file that fixed, before any look, which periods were for exploration (odd) and which for confirmation (even).

These files are never edited. Any change would be a new, dated amendment. The confirmation run read the even half once on December 15, 2026, through a gate that refuses to run until the manifest's proof is in a Bitcoin block; a first attempt stopped before writing output (missing output folder) and the identical rerun wrote the results. Both are in the run log.

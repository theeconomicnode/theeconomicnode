# Protocol files

- `protocol.md`: protocol P068 (file name in the manifest: P068-protocol.md), frozen on December 12, 2026. Its first line still reads "DRAFT for freezing": that is the text as frozen; it became binding when the manifest was timestamped.
- `MANIFEST-P068.txt`: the manifest listing the SHA-256 of P068, the collector (p068_scan.py, which reads our node and is not published because it holds details of our machine) and the analysis script (code/study068.py).
- `MANIFEST-P068.txt.ots`: the OpenTimestamps proof of that manifest, submitted on December 12, 2026 at 14:27 UTC, before any confirmation data were collected; attested in Bitcoin block 979,831.
- `protocol.md.ots`: a copy of the manifest proof. P068 was not stamped on its own: it is timestamped through the manifest. To verify, check that `sha256sum protocol.md` matches the P068 line of the manifest, then run `ots verify MANIFEST-P068.txt.ots`.
- `power068.json`: the power and minimum-detectable-effect calculation the protocol cites, computed before any confirmation data were collected from the discovery sample's monthly counts.

These files are never edited. Any change would be a new, dated amendment. The run started after the frozen code was checked against the manifest, collected the data and ran the analysis once on December 13, 2026.

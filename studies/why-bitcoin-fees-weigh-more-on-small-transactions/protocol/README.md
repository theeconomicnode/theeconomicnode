# Protocol files

- `protocol.md`: protocol P08, frozen on December 9, 2026 (its working title was "Fees as a regressive tax"; the published title changed, the protocol did not).
- `COMMON.md`: the common rules for the scan-2 protocols (#3, #5, #8, #9), frozen with it.
- `MANIFEST-2026-12-10.txt`: the batch manifest that lists the SHA-256 of P08, COMMON.md, the analysis script (code/scan2_studies.py) and the other protocols of the batch.
- `MANIFEST-2026-12-10.txt.ots`: the OpenTimestamps proof of that manifest, attested in Bitcoin block 979,472 (December 9, 2026, 21:51 UTC). The same proof is on the public protocol ledger (protocol-ledger/ledger.csv).
- `protocol.md.ots`: a copy of the manifest proof. P08 was not stamped on its own: it is timestamped through the manifest, which records its hash. To verify, check that `sha256sum protocol.md` matches the P08 line of the manifest, then run `ots verify MANIFEST-2026-12-10.txt.ots` on the manifest.

These files are never edited. Any change would be a new, dated amendment.

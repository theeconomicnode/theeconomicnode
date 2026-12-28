# Protocol files

- `protocol.md`: protocol P09, frozen on December 9, 2026 (its working title was "Bitcoin's banknotes"; the published title changed, the protocol did not).
- `COMMON.md`: the common rules for the scan-2 protocols (#3, #5, #8, #9), frozen with it.
- `MANIFEST-2026-12-10.txt`: the batch manifest that lists the SHA-256 of P09, COMMON.md, the analysis script (code/scan2_studies.py) and the other protocols of the batch.
- `MANIFEST-2026-12-10.txt.ots`: the OpenTimestamps proof of that manifest, attested in Bitcoin block 979,472 (December 9, 2026, 21:51 UTC). The same proof is on the public protocol ledger (protocol-ledger/ledger.csv).
- `MANIFEST-2026-12-12-p009b.txt` and `.ots`: the manifest of the construction check (P009b: its protocol, scan script and test script) and its OpenTimestamps proof, attested in Bitcoin block 979,831 (December 12, 2026), before the output was opened.
- `MANIFEST-2026-12-12-p009c.txt` and `.ots`: the manifest of the period test (P009c: its protocol and test script) and its proof, attested in block 979,977 (December 13, 2026), after the run, so it does not prove the order.
- `protocol.md.ots`: a copy of the manifest proof. P09 was not stamped on its own: it is timestamped through the manifest, which records its hash. To verify, check that `sha256sum protocol.md` matches the P09 line of the manifest, then run `ots verify MANIFEST-2026-12-10.txt.ots` on the manifest.

The protocols, manifests and proofs are never edited. Any change would be a new, dated amendment.

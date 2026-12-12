# Protocol files

- `protocol.md`: protocol P160, frozen on December 9, 2026 (working title "The power law, tested"; published as a Claim check, the protocol did not change).
- `MANIFEST-2026-12-10.txt`: the batch manifest that lists the SHA-256 of P160, the analysis script (code/study160.py) and the other protocols of the batch.
- `MANIFEST-2026-12-10.txt.ots`: the OpenTimestamps proof of that manifest, attested in Bitcoin block 979,472 (December 9, 2026, 21:51 UTC). The same proof is on the public protocol ledger (protocol-ledger/ledger.csv).
- `protocol.md.ots`: a copy of the manifest proof. P160 was not stamped on its own: it is timestamped through the manifest, which records its hash (listed there as protocols/p160/P160-power-law.md). To verify, check that `sha256sum protocol.md` matches that line of the manifest, then run `ots verify MANIFEST-2026-12-10.txt.ots` on the manifest.

These files are never edited. Any change would be a new, dated amendment.

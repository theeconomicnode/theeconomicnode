# Protocol files

- `protocol.md`: protocol P159, written December 9, 2026 and frozen with the three frozen code files before any coin-set or payment-size data for this study was opened. `protocol.md.ots` is a copy of the freeze manifest's OpenTimestamps proof; the protocol's SHA-256 is the first line of `MANIFEST-2026-12-10b.txt`.
- `MANIFEST-2026-12-10b.txt` and `.ots`: the freeze manifest (protocol, `code/study159.py`, `code/utxo_hist.py`, `code/pay_hist.py`) and its proof. To verify: check `sha256sum` of the files against the manifest lines (`code/pay_hist.py` differs in two strings, see `published-code-differences.md`), then run `ots verify MANIFEST-2026-12-10b.txt.ots`.
- `amendment-1-input-framing.md`, `MANIFEST-2026-12-22-p159a.txt` and `.ots`: Amendment 1, dated December 22, 2026, a new file that changes only six input sizes and reruns the same histograms. The manifest was submitted to three OpenTimestamps calendars before the run; the Bitcoin attestation had not yet been confirmed when this package was written and is added to the proof file when it is. The frozen run remains the pre-registered result.
- Deviation, logged: the protocol names a price file that ends the day before snapshot A; the December 10 close was used for the "$100" line (see `data/README.md`).

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol and manifests that begin `explore/`, `gates/`, `protocols/`, `data/` or `pc/` refer to our internal research record, which is not public. The code files are published under `code/`.

# Protocol files

- `protocol.md`: protocol P013 (revision 1), approved and frozen on December 15, 2026 (22:25 UTC), then run once on December 18, 2026 (19:37 to 19:59 UTC). Its SHA-256 is the `P013-protocol.md` line of the manifest (the working name of the same file).
- `MANIFEST-P013.txt`: the manifest listing the SHA-256 of the protocol, the collector (`collect013_odd.py`), the series code (`series013c.py`, `series013d.py`), the analysis (`studyp013.py`), its synthetic tests (code/test_p013.py), the explored half's expected counts used by the validation, the daily price file and the run script.
- Published here: the protocol, the manifest, its proof, the synthetic tests (code/test_p013.py) and the chart and table rebuild (code/rebuild.py), which rebuilds every chart and table from data/results.json and data/dist.csv and checks data/boot.csv against data/results.json. The collector is published unchanged with our other extraction programs at /research/extraction/ (its fingerprint matches the manifest line). Not published: the series code and the analysis script, because the frozen files name internal machine settings in their usage notes, and frozen files are never edited; the run script, for the same reason; the explored half's counts (they appear in data/validation.json); and the daily price file (a third-party series). Their SHA-256 values stay in the manifest, so the frozen versions can be checked against it.
- `MANIFEST-P013.txt.ots` and `protocol.md.ots`: the same OpenTimestamps proof of the manifest, attested in Bitcoin block 980,333, before the held-out half was collected. To verify: check that `sha256sum protocol.md` and the code files match the manifest lines, then run `ots verify MANIFEST-P013.txt.ots`.
- P013 is a held-out confirmation: receiving scripts whose plain SHA-256 has an even first byte were used in exploration; the confirmation used only the odd half, never collected before.

These files are never edited. Any change would be a new, dated amendment.

Paths in the protocol that begin `explore/`, `gates/`, `protocols/` or `data/` refer to our internal research record, which is not public. The protocol is frozen, so they stay as written.

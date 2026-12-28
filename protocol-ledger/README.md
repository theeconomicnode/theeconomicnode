# Protocol ledger

A public, append-only list of research protocols we froze, each with a Bitcoin timestamp proof. Each entry is a SHA-256 hash, an [OpenTimestamps](https://opentimestamps.org/) proof and two dates. Nothing else: no titles, study numbers or progress, so questions we are still working on stay private and an abandoned study leaves only a hash.

| Column | Meaning |
|---|---|
| `sha256` | SHA-256 of the frozen file: a protocol, an amendment, or a manifest that lists the hashes of several files frozen together |
| `submitted_utc` | when the proof was submitted to the OpenTimestamps calendars, from our freeze record (our own claim) |
| `proof` | the proof file, `proofs/<sha256>.ots` |
| `bitcoin_block` | the earliest Bitcoin block that attests the hash |
| `block_time_utc` | that block's timestamp: the independent date. The file existed, unchanged, no later than this |

## Coverage (December 24, 2026)

On December 13, 2026 we added the nine proofs that had attested since December 9, with their real submission and block times. On December 24, 2026 we added seven more proofs, attested between December 13 and December 19, for the studies published since then. The ledger now lists 19 proofs.

`freezes.csv` lists the protocol freeze behind every published study, and every freeze we made up to December 13, 2026, including ones not yet run. Freezes made after that date for studies not yet published are added when their study is published. For each it gives our internal freeze time (a git commit, our own claim), the first run time, the stamp's submission and Bitcoin block times, and whether the Bitcoin timestamp came before or after the run. Of 19 freezes, 9 were timestamped on Bitcoin before their run, 1 while its data were still being collected, 7 after their run, 1 has not run, and for 1 the start of data collection was not recorded. A freeze timestamped after its run rests only on our internal record. No date in either file has been changed to look earlier.

From December 13, new protocols are stamped automatically when they are committed, and a run may start only once the protocol's proof is attested in a Bitcoin block mined before the run.

## Rules

- **Only verified entries.** A hash is listed once its proof carries a Bitcoin block attestation (after `ots upgrade`). Until then it is not described as independently timestamped anywhere.
- **Append-only.** Rows are never edited, reordered or removed, and a listed proof never changes. CI (`tools/ledger_check.py --base`) rejects any pull request that does.
- **Checked on every change and weekly.** CI verifies each proof against the block it names, using two independent public block explorers, and fails if they disagree with the proof or with each other.
- **What a timestamp proves.** That the file existed by that time. It does not prove the research was done honestly, that no other protocol was written, or that the data had not been seen; the study's own record covers those.

## Matching an entry to a study

When a study is published, its package carries the frozen protocol (`protocol/protocol.md`) and its proof, and `study.json` gives the same SHA-256. For a batch frozen as a manifest, the published manifest lists each file's hash. Anyone can check the match:

```
sha256sum protocol.md             # equals the ledger's sha256
ots verify protocol.md.ots        # against your own Bitcoin node
```

Adding an entry (agents): `python3 tools/ledger_check.py add <upgraded proof.ots> --submitted <YYYY-MM-DDTHH:MMZ>`, then `python3 tools/ledger_check.py --online` (or let CI print the block time) and open a pull request.

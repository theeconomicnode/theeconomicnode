# Protocol ledger

A public, append-only list of the research protocols we froze before looking at the data that tests them. Each entry is a SHA-256 hash, an [OpenTimestamps](https://opentimestamps.org/) proof and two dates. Nothing else: no titles, study numbers or progress, so questions we are still working on stay private and an abandoned study leaves only a hash.

| Column | Meaning |
|---|---|
| `sha256` | SHA-256 of the frozen file: a protocol, an amendment, or a manifest that lists the hashes of several files frozen together |
| `submitted_utc` | when the proof was submitted to the OpenTimestamps calendars, from our freeze record (our own claim) |
| `proof` | the proof file, `proofs/<sha256>.ots` |
| `bitcoin_block` | the earliest Bitcoin block that attests the hash |
| `block_time_utc` | that block's timestamp: the independent date. The file existed, unchanged, no later than this |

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

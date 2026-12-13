# Outside review of 2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-coins-not-people

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.02 (one call shared by 7 posts on the same source).

Block as written: the standalone wording gives the measure broader coverage than it has. The examples of own-wallet transfers, change and merging coins are supported.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “The measure counts every movement” and “every movement of a coin” are unbounded in this standalone post. The source uses that wording after defining the coins measured; it excludes coins under 1,000 sats and does not see second-layer payments.  
  Fix: Replace “counts every movement” with “The measure counts coin movement, including transfers between one owner's own wallets, change and merging coins together.” Add “Coins under 1,000 sats were left out” and “Payments on second layers such as the Lightning Network don't appear at all.”
- **F2** (minor, rule 0, Bluesky, Nostr and X, part 1 opening): “What this can't tell” and “What this measure can't tell” refer to a measure the post has not introduced. The limitation is useful, but the post does not connect it to a study finding with a figure and period.  
  Fix: Lead with “Over 2014 to 2025, bitcoin in coins of 100 BTC or more was spent about 45 times a year, for the amount held, and bitcoin in the smallest coins about once a year.” Then give the limitation.

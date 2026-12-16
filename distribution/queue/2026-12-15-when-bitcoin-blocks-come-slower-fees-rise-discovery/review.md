# Outside review of 2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.03 (one call shared by 3 posts on the same source).

Block publication until “likely between” is corrected and the post and card explain the Bitcoin terms in plain language. The +36% estimate and the two range endpoints match the study, but the range is not a probability statement.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “Likely between 21% and 46%” implies that the true increase probably lies in that range. The study explicitly says the range shows how the estimate shifts when stretches of the study history are resampled, not the chance that the true value lies inside it.  
  Fix: Replace “likely between 21% and 46%” with “with a range of 21% to 46% based on repeating the calculation with different stretches of that history”.
- **F2** (critical, rule 0, Bluesky, Nostr and X part 1): “Bitcoin blocks” and “per unit of block space” assume the reader knows that a block is a batch of transactions with limited room. “10% slower” also leaves the measure implicit.  
  Fix: Explain on first use that blocks are batches of bitcoin transactions with limited room. Say “10% fewer blocks a day” and keep the fee expressed per unit of space.
- **F3** (critical, rule 0, Bluesky, Nostr and X part 2): “Mining pools,” “hold back space” and “these totals” leave a newcomer without a clear picture of who could be doing what or why it might not be visible.  
  Fix: Say “The study cannot tell whether any group of miners working together deliberately left room unused. If one group did, it would not necessarily show up in the figures for each roughly two-week period.”
- **F4** (critical, rule 0, Bluesky and Nostr part 1 image alt): “Blocks came 10% slower,” “typical (median) fee rate” and “pools … in these totals” reproduce specialist shorthand in the card description. “Typical” does not explain what the fee is measured per.  
  Fix: Use “when 10% fewer batches of bitcoin transactions were added each day, the typical fee for each unit of room in a batch was about 36% higher”. Explain that the 21% to 46% range comes from recalculating the estimate with different stretches of the study history, and describe pools as groups of miners working together. Keep the dates and source.
- **F5** (major, rule 2, Bluesky, Nostr and X part 1; Bluesky and Nostr part 1 image alt): “When bitcoin blocks came 10% slower, the typical fee … was about 36% higher” gives the estimated relationship without saying that the comparison was between consecutive roughly two-week periods and allowed for bitcoin price moves.  
  Fix: Add “Comparing one roughly two-week period with the next, and allowing for bitcoin price moves” to the finding where space permits.

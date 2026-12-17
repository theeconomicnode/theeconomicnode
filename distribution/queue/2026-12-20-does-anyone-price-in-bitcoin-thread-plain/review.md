# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

No publication blocker. The 2025 figures match the study, the comparison goes both ways depending on how bitcoin rounding is counted, and the thread makes clear that it measures amounts recorded on the blockchain, not prices or payments.

## Findings

- **F1** (minor, rule 0, Bluesky, Nostr and X, part 1): The opening packs the size limits, transaction shape and result into one sentence. In particular, “transactions making 1 or 2 pieces (not combining 3+ into 1)” makes the reader work to distinguish the pieces a transaction combines from the pieces it creates.  
  Fix: Split the opening into two sentences. Say “transactions that created 1 or 2 pieces, excluding those that combined 3 or more pieces into 1”, and keep the 2025 period, size limits and chance adjustment.
- **F2** (minor, rule 0, Bluesky, Nostr and X, part 2): “Dollars lead at 10,000 sats, but bitcoin leads at 1,000 sats” can sound as though the comparison is between pieces of those two sizes. The preceding sentence gives the right figures, but the summary could name what is being compared.  
  Fix: Write “The round-dollar estimate is higher than the share at exact multiples of 10,000 sats, but lower than the share at multiples of 1,000 sats.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 3): “Within 1% of the study's round dollar figures, then subtract the chance share” does not show how narrow the dollar test is or how the expected share was estimated. Those details help readers compare it with the direct counts of sat multiples.  
  Fix: Add “The dollar test does not count $30, $40 or $75 as round. We estimate the share expected by chance from amounts 3% to 5% away from the round figures, and subtract half the share in those bands.”
- **F4** (major, rule 2, Bluesky, Nostr and X, parts 2–3): The contrast between “Dollars lead” and “bitcoin leads” does not say that the same piece can count in both measures. The shares are not a split into dollar and bitcoin groups.  
  Fix: Add “A piece can count in both units: at a bitcoin price of $100,000, 10,000 sats is $10.”
- **F5** (minor, rule 0, Bluesky, Nostr and X, parts 4–5): “We couldn't separate other data, like images on the blockchain” is imprecise about what could not be separated. The study could not identify the pieces of bitcoin carrying that data in its counts.  
  Fix: Write “We couldn't separate other pieces carrying data, such as images written into Bitcoin.”
- **F6** (major, rule 2, Bluesky, Nostr and X, part 5): “Individual Lightning payments aren't visible on the blockchain” is correct but names just one of the two gaps in what the study can see. Payments inside accounts held by an exchange or similar service are also not visible one by one.  
  Fix: Write “Individual payments over Lightning or inside accounts held by an exchange or similar service aren't visible on the blockchain; the transactions that fund or settle them are.”
- **F7** (minor, rule 8, X, part 6): “A sat is a hundred-millionth of a bitcoin” adds no standalone value as a closing instalment for the assumed audience. The preceding part already ends on the study's key limit.  
  Fix: End the X thread at part 5.
- **F8** (note, rule 2, Claim table): “Lightning not visible” is broader than both the published source and the public thread, which distinguish individual payments from the transactions that fund or settle them.  
  Fix: Say “Individual Lightning payments aren't visible on the blockchain; the transactions that fund or settle them are.” Cite the published T2 and T3 results and the “What we can't tell” section for the row.

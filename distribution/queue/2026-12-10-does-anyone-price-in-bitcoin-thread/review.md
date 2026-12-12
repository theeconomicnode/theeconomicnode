# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.02 (one call shared by 6 posts on the same source).

No publication blocker. The thread gives the measured population, reports both rounding levels and directly states that neither result establishes pricing.

## Findings

- **F1** (major, rule 4, Bluesky, Nostr and X part 2; claim table, first claim): “Count 1,000-sat amounts too” could mean adding only outputs of exactly 1,000 sats to the 10,000-sat count. The 5.6% figure is for all exact multiples of 1,000 sats.  
  Fix: Use “At multiples of 1,000 sats,” and retain “5.6% of the same outputs were round in bitcoin.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 3): “The bitcoin test is a fixed sat step, which grew stricter for small outputs” could apply the below-grid limitation to both rounding levels. Every counted output meets the 1,000-sat floor, so this exclusion applies to the 10,000-sat grid, not the finer one.  
  Fix: Use “The bitcoin test is a fixed step of 10,000 sats” and “The fixed-step effect remains untested.”
- **F3** (major, rule 2, Claim table, both entries beginning “When people send small amounts of bitcoin”): The wording is reproduced from the source, but in the claim table it is broader than the thread's actual claim. “When people send” can be read as a claim about payments or people, and “bitcoin's main round units” leaves the threshold implicit.  
  Fix: Use “Among small outputs in simple transactions, the net round-dollar share is above the 10,000-sat share in 2025 and 2026,” followed by “At 1,000 sats bitcoin rounding still leads.” Remove the duplicate entry.
- **F4** (minor, rule 0, Bluesky, Nostr and X part 5): “Timestamped them on Bitcoin before the second scan's outputs were opened, then ran the tests once” is supported, but is methods detail at the end of a findings thread. If it is kept, the earlier exploratory scan and the reuse of the same chain matter to its interpretation.  
  Fix: Use “Confirmed, narrower” and, on Bluesky and Nostr, keep “The study, data and code” with the study link. If retaining the methods detail, add “the first scan suggested the predictions, the second tested them” and “it isn't an independent sample.”
- **F5** (minor, rule 0, Bluesky, Nostr and X part 2): “Outputs” and “sats” appear at the first numerical result without a plain explanation. “We count outputs, not payments” later draws the distinction but does not define either term.  
  Fix: At first use, gloss an output as “a coin that a transaction creates” and a sat as “a hundred-millionth of a bitcoin.”

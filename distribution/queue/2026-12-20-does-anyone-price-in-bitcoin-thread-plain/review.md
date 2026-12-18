# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-18, about $0.05.

Blocks publication: the thread expands the measured population, and part 2 omits the chance adjustment needed for its comparison. The adjustment also needs a plain-language explanation in part 1.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Transactions creating 1 or 2 amounts” includes transactions that combine three or more earlier amounts into one. The study excludes those transactions.  
  Fix: Add: “excluding transactions that combine 3 or more earlier amounts into 1.” Say the amounts were worth under $100.
- **F2** (critical, rule 8, Bluesky, Nostr and X, part 1): “3.9% (within 1%, minus chance)” uses an unexplained statistical adjustment. The figure is an estimate, not the actual share found near round dollar figures.  
  Fix: Write: “3.9% estimated near selected round dollar figures, after subtracting the share expected there by chance.”
- **F3** (critical, rule 2, Bluesky, Nostr and X, part 2): “Small amounts on Bitcoin's network” presents the comparison as applying to all such amounts. The figures cover amounts in the study's eligible one- or two-output transactions, excluding consolidations.  
  Fix: Specify amounts of at least 1,000 sats and under $100 in transactions creating 1 or 2 amounts, excluding those combining 3 or more earlier amounts into 1.
- **F4** (critical, rule 1, Bluesky, Nostr and X, part 2): “More often round in dollars … but less often than multiples of 1,000 sats” omits the chance adjustment. Without it, the raw share near the selected dollar figures was higher than the 1,000-sat share in 2025.  
  Fix: Describe the dollar figure as an estimated share after subtracting the share expected near selected round dollar figures by chance.
- **F5** (critical, rule 2, Bluesky, Nostr and X, part 3): “Among small amounts” gives neither the size definition nor the transaction restriction. On its own, the part presents the two percentages as applying more broadly than the study measured.  
  Fix: Specify amounts of at least 1,000 sats and under $100 in transactions creating 1 or 2 amounts, excluding those combining 3 or more earlier amounts into 1.
- **F6** (major, rule 2, Bluesky, Nostr and X, part 3): “2022–26” does not identify 2026 as a partial year in the annual average.  
  Fix: Add: “2026 through December 9.”
- **F7** (major, rule 10, Bluesky, Nostr and X, parts 1 and 2): The comparison depends on a narrow set of dollar figures and the day's closing price. For example, the dollar test does not count $30, and price swings can cause it to miss amounts that were round when recorded.  
  Fix: For human approval, consider noting that the dollar test uses selected figures and the day's closing price, which can miss some dollar-round amounts.

# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-18, about $0.05.

Blocks publication: the transaction definition changes the measured population, and the period averages are presented as yearly figures. The scope and two research terms also need clarification.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “None merging 3+ coins” excludes more transactions than the study did. The study excluded transactions with one output from three or more inputs, not all transactions merging three or more coins.  
  Fix: Say: “one or two amounts out, excluding transactions that combine three or more separate pieces of bitcoin into one amount.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, parts 1–3): “Few small bitcoin amounts are round” and the subsequent figures never say the amounts were recorded on the blockchain. The finding does not cover Lightning or payments inside custodial accounts.  
  Fix: Say “small amounts recorded on Bitcoin’s blockchain in simple transactions” and specify amounts of at least 1,000 sats worth under $100.
- **F3** (critical, rule 0, Bluesky, Nostr and X, part 1): “Coins” has a special meaning here but is not explained.  
  Fix: Use “separate pieces of bitcoin” when explaining the transaction definition.
- **F4** (critical, rule 0, Bluesky, Nostr and X, parts 1–2): “Estimate, beyond chance” does not explain the chance adjustment to a general reader.  
  Fix: Say the 3.9% is an estimate after subtracting how many amounts might be near a round dollar figure just by chance.
- **F5** (critical, rule 4, Bluesky, Nostr and X, part 3): “21.5% a year in 2015–19 and 6.7% in 2022–26” presents the period averages as yearly figures. The shares varied within each period.  
  Fix: Say the share “averaged 21.5% in 2015–19 and 6.7% in 2022–26.”
- **F6** (major, rule 2, Bluesky, Nostr and X, parts 1–3): The post does not say that the amounts include change and moves between wallets, which affects what readers can infer from them.  
  Fix: Add: “The amounts include change and moves between someone’s own wallets.”
- **F7** (major, rule 10, Bluesky, Nostr and X, parts 1–2): The comparison does not mention that amounts below 10,000 sats cannot be multiples of 10,000 sats. The study cannot tell how much this affects the comparison.  
  Fix: Add: “Amounts below 10,000 sats cannot pass that test; how much this affects the result is unknown.”
- **F8** (minor, rule 0, Bluesky, Nostr and X, part 3): “None of this shows a price” is less clear than the study’s qualification.  
  Fix: Say: “No result here shows that goods or services are priced in dollars, or in bitcoin.”

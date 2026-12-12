# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-money-vs-unit

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.05.

Block publication until the X version and claim table distinguish individual off-chain payments from the on-chain transactions that fund or settle them. The unit-of-account interpretation is supported as a qualified reading, but all three versions should name what was measured, give a published result and state what rounding cannot show.

## Findings

- **F1** (critical, rule 2, X part 1; claim table, second claim): “Lightning is invisible on the chain” and “Lightning and custodial accounts are invisible on the chain” drop the qualification that it is individual payments that are not visible. The transactions that fund or settle them are visible.  
  Fix: Use the page’s qualification: “Payments over Lightning or inside custodial accounts aren't visible one by one on the chain; only the transactions that fund or settle them are.”
- **F2** (major, rule 3, Bluesky part 1; Nostr part 1; X part 1): “One window on the question, not the answer” signals caution but does not say why “little sign of bitcoin as a unit of account” is an interpretation rather than a direct finding about pricing. The Lightning caveat on X addresses coverage, not what rounding can tell us.  
  Fix: State the limitation directly: “These numbers describe how amounts are written, not what anything is priced in.”
- **F3** (major, rule 2, Bluesky part 1; Nostr part 1; X part 1): “How small amounts are written on the chain” does not identify the measured unit or the headline population. The headline result is about outputs under $100 in simple transactions, not a count of small payments.  
  Fix: Name the population as “small outputs (under $100) in simple transactions”.
- **F4** (minor, rule 0, Bluesky part 1; Nostr part 1; X part 1): “Little sign” gives readers an interpretation but no published figure or period to show what it rests on.  
  Fix: Add the published finding: “The share of small simple outputs round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26.”

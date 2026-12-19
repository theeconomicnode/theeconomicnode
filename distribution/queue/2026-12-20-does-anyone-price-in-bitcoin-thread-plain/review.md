# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.05.

Publication is blocked by an overbroad opening. The figures support specific rounding measures in selected transactions, not all ways an amount can be round in sats.

## Findings

- **F1** (critical, rule 1, Bluesky, Nostr and X, part 1): “Few small amounts recorded on Bitcoin's blockchain are round, in dollars or in sats” extends the finding beyond the tested sat thresholds and transaction population. The later figures test multiples of 1,000 and 10,000 sats, not every way an amount might be round in sats.  
  Fix: Replace the opening with: “In simple 2025 transactions, few small amounts were multiples of 1,000 sats; 3.9% were round in dollars after subtracting those expected by chance.”
- **F2** (major, rule 2, Bluesky, Nostr and X, parts 1–3): The post describes recorded amounts and says they do not show prices, but omits that the amounts include change, which can shift either share.  
  Fix: Add: “Change is included and can shift either share. This data can't separate it.”
- **F3** (major, rule 10, Bluesky, Nostr and X, part 3): The decline is reported accurately, but the post omits that part of it may come from using a fixed sat step rather than a change in behavior.  
  Fix: Add: “As bitcoin's price rose, the same 1,000-sat step became a bigger share of a small dollar amount. How much this explains the decline is unknown.”

# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.08.

Block publication until the first part identifies which bitcoin amounts were counted. The three figures are supported, but the opening makes the comparison sound broader than the study and initially describes the dollar estimate as if it were a direct count.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “In 2025, amounts near a round dollar figure were more common” does not say which amounts were measured. The comparison is for separate pieces of bitcoin on the blockchain worth under $100 and at least 1,000 sats, in transactions that made 1 or 2 pieces and did not combine 3 or more into 1. Giving that scope in part 2 leaves the opening broader than the finding when read on its own.  
  Fix: Move the population from part 2 into the opening comparison: “Among pieces of bitcoin worth under $100 and at least 1,000 sats, created by transactions making 1 or 2 pieces and not combining 3 or more into 1…”
- **F2** (major, rule 3, Bluesky, Nostr and X, parts 1 and 4): “Amounts near a round dollar figure were more common … but not than” reads as a comparison of direct counts until the next sentence qualifies it. The unadjusted dollar share was 7.452%, above both bitcoin shares; the 3.9% estimate after subtracting the share expected by chance falls between them.  
  Fix: Put the adjustment inside the comparison: “After subtracting the share expected by chance, the dollar estimate was 3.9%. Of the same pieces, 2.0% divided evenly by 10,000 sats and 5.6% by 1,000 sats.”
- **F3** (major, rule 2, Bluesky, Nostr and X, parts 2–3): “Change … counts” is accurate, but it leaves implicit that the study counts pieces, not payments, and cannot separate change from the other pieces. A transaction making 1 or 2 pieces can also be a withdrawal or a move between someone's own accounts.  
  Fix: Say: “We count pieces of bitcoin created by transactions, not payments. Change (leftover bitcoin sent back to the sender) is included, and we can't separate it.”
- **F4** (major, rule 2, Bluesky, Nostr and X, part 3): “We can't see Lightning or prices” is too broad. The study cannot see individual Lightning payments, but it can see the transactions that fund or settle them. It uses bitcoin's dollar price; what it does not observe is what anyone charges for goods or services.  
  Fix: Say: “Individual Lightning payments aren't visible on the blockchain; the transactions that fund or settle them are. The amounts don't show whether goods or services are priced in dollars or bitcoin.”
- **F5** (major, rule 10, Bluesky, Nostr and X, part 4): “Exact multiples: 2.0% for 10,000 sats and 5.6% for 1,000 sats” reports both levels, but leaves out a limitation that matters to the comparison: counted pieces below 10,000 sats cannot pass that test at all. The study cannot say how much that affects the result.  
  Fix: Add: “Pieces below 10,000 sats can't pass the 10,000-sat test. We don't know how much that affects the comparison.”
- **F6** (minor, rule 0, Bluesky, Nostr and X, parts 2–4): The thread puts the exclusions beginning “We also left out” and the pricing caveat before the figures beginning “Using bitcoin's dollar price.” This buries the evidence behind the methods.  
  Fix: Give the three figures with the opening observation or immediately after it. Follow with the limits, then keep the study link last on Bluesky and Nostr.

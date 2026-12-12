# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-short-limits

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.04 (one call shared by 2 posts on the same source).

No blocking issues: the stated limits are supported, but the Short does not tell a standalone viewer what result they qualify. Add the measured comparison and distinguish the headline 10,000-sat test from the finer 1,000-sat test.

## Findings

- **F1** (major, rule 2, YouTube part 1, fixed-step caveat): “The bitcoin test is a fixed step of 10,000 sats” followed by “The test grew mechanically stricter for small outputs” leaves it unclear that this exclusion applies to the headline measure, not to the finer measure reported alongside it.  
  Fix: Use “Round in bitcoin: Exact multiple of 10,000 sats (headline) or of 1,000 sats (reported beside it).” Add “The 1,000-sat measure has no such exclusion, because every counted output is at least 1,000 sats.”
- **F2** (minor, rule 8, YouTube part 1, opening and standalone context): “No result here shows that goods or services are priced in dollars, or in bitcoin” leads with a caveat without giving the result. “These are small on-chain outputs only” does not tell the viewer the dollar cutoff, transaction shape or year of the headline comparison.  
  Fix: Lead with “Among small outputs (under $100) in simple transactions in 2025, 3.9% were round in dollars (net of chance) and 2.0% were round to 10,000 sats.” Follow with “Counted down to 1,000 sats, 5.6% of the same outputs were round in bitcoin, so bitcoin rounding still leads at that finer level.” Then keep the pricing caveat.
- **F3** (minor, rule 0, YouTube part 1, output and change terminology): “We count coins created by transactions, and change outputs are included” can leave a newcomer unsure whether the study counts newly issued coins or payments.  
  Fix: Lead with the source’s distinction “Outputs, not payments.” Use “a coin that a transaction creates” to define an output and retain “change outputs are included”.
- **F4** (minor, rule 0, YouTube part 1, explanation of the fixed step): “The test grew mechanically stricter” and “The fixed-step effect remains untested” are accurate but leave unstated what became stricter and what is still unknown.  
  Fix: Add “As the price rose, that step became a bigger share of a small payment. At 2025 prices, outputs under about $10 can’t pass it at all.” Say what remains unresolved: “how much of the decline and the size pattern the fixed step explains”.
- **F5** (minor, rule 0, YouTube part 1, study link and sign-off): “With its frozen protocol, data, code and reviews” adds process detail to the link, and “The Economic Node: understanding Bitcoin’s economy, one finding at a time” does not preserve the promise line as a standalone sentence.  
  Fix: Keep “The full study” and the existing study URL. Set the promise line apart as “Understanding Bitcoin’s economy, one finding at a time.”

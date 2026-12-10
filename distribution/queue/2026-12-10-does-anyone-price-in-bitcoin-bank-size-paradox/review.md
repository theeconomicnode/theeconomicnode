# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.04.

Hold for revision. The figures match the study, but the posts need to restore the sample and rounding qualifications, state what the size comparison cannot show, and send the unresolved fixed-step effect for human approval.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1; claim table): “Small and large bitcoin outputs” reads as a claim about all outputs. The headline comparison covers on-chain outputs in simple transactions, not all transaction shapes or payments. The Bluesky and Nostr alt text supplies the transaction restriction, but the post text and claim summaries do not.  
  Fix: Use “outputs in simple transactions” for both size groups in the text and claim table.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1; small-output claim in the claim table): “Now edge out” leaves the small-output result undated while the large-output result is explicitly for 2025. The source supports the current comparison for 2025 and partial 2026.  
  Fix: Use “in 2025” for both sides of the size comparison, or replace “now” with “in 2025 and 2026 so far” for the small-output claim.
- **F3** (major, rule 2, Bluesky, Nostr and X part 1; claim table): “Over $10,000 it flips” leaves the 10,000-sat definition implicit for the 10.9%, and the text never says that bitcoin still leads under $100 at the 1,000-sat threshold. The alt text gives that evidence on Bluesky and Nostr, but X has no equivalent.  
  Fix: Use “10.9% were exact multiples of 10,000 sats” for large outputs. For small outputs, add “Counted down to 1,000 sats, 5.6% were round in bitcoin” to the 2025 comparison.
- **F4** (major, rule 2, Bluesky, Nostr and X part 1; Bluesky and Nostr image alt; claim table): “Round in dollars” is presented like a directly counted share alongside exact sat multiples. The dollar share is estimated after subtracting the amount expected by chance. The alt text matches the approved chart alt but carries the same omission.  
  Fix: Label the dollar measure “share round in dollars (net of chance).”
- **F5** (major, rule 2, Bluesky, Nostr and X part 1): The large-output comparison, “10.9% ... against 0.4%,” omits the qualification already in the claim table: bitcoin rounding leads the dollar measure but is not typical of large outputs.  
  Fix: After the large-output comparison, add “Most are round in neither.”
- **F6** (major, rule 3, Bluesky, Nostr and X part 1): Bluesky and Nostr go from “it flips” straight to the link, with no interpretive caveat. X correctly says “The chain shows the difference, not its reason,” but leaves unstated that the result is about how amounts are written, not what anything is priced in.  
  Fix: Before the study link, use “These numbers describe how amounts are written, not what anything is priced in.”
- **F7** (major, rule 10, Bluesky, Nostr and X part 1): Flag “Over $10,000 it flips” for human approval. The same fixed 10,000-sat grid can exclude small outputs by construction but not large ones; the study has not established how much of the size pattern this explains.  
  Fix: Add “Small outputs can fall below the 10,000-sat grid, large ones never do” and “The fixed-step effect remains untested.”
- **F8** (major, rule 5, Bluesky and Nostr chart presentation): The supplied alt text starts “Bar chart for 2025” and preserves the year, percentages and size bands. The supplied chart presentation does not show an explicit source credit or the approved caption; the study link alone does not establish what the image retains.  
  Fix: Retain the published chart caption and credit “Data from our own full node” and “Bitview daily bitcoin price in US dollars (close).”
- **F9** (minor, rule 7, Bluesky, Nostr and X part 1): “Small and large bitcoin outputs tell different stories” introduces identical Bluesky and Nostr posts and nearly identical X copy. Only X adds a caveat.  
  Fix: Give one version the distinct lead “At multiples of 10,000 sats (0.0001 BTC), dollars lead among small outputs. At multiples of 1,000 sats, bitcoin does.”
- **F10** (major, rule 9, X part 1): The post ends after “The chain shows the difference, not its reason” without linking to the original study.  
  Fix: End with https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/.

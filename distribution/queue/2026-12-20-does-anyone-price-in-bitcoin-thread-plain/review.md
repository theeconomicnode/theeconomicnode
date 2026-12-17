# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

Hold publication on all three platforms. The figures match the study, but the text describes a wider group of transactions than the study counted and does not explain what the 3.9% dollar estimate measures.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 2): “In transactions making 1 or 2 pieces” includes transactions that combine 3 or more pieces into 1. The study excluded those transactions from the group behind all three percentages.  
  Fix: Add “excluding transactions that combine 3 or more pieces into 1.”
- **F2** (critical, rule 3, Bluesky, Nostr and X, part 2): “3.9% were round in dollars beyond chance” leaves the statistical adjustment unexplained and reads like a count of pieces identified as dollar-round. The 3.9% is an estimate after subtraction.  
  Fix: Say “We used each day’s closing price to value the pieces. In 2025, the share within 1% of a round dollar figure such as $50 was 3.9% after subtracting the share expected there by chance.”
- **F3** (major, rule 3, Bluesky, Nostr and X, parts 2–3): “Round to 10,000 sats” and “to 1,000 sats” can sound like the amounts were rounded rather than counted as written. “So it depends how round you mean” leaves readers to work out which comparison goes which way.  
  Fix: Say “2.0% were exact multiples of 10,000 sats and 5.6% were exact multiples of 1,000 sats.” Then say “The dollar share was higher at the 10,000-sat level, but not at the 1,000-sat level.”
- **F4** (major, rule 10, Bluesky, Nostr and X, part 3): “So it depends how round you mean” points to the choice of threshold, but not to why that choice matters for the trend: pieces below 10,000 sats cannot pass the stricter test. Flag for human approval because the thread asks whether bitcoin is becoming the money people count in.  
  Fix: Add “Pieces below 10,000 sats can’t pass that test. We don’t know how much of the decline this explains.”
- **F5** (major, rule 2, Bluesky, Nostr and X, part 3): “Pieces include change sent back to the payer, and Lightning payments aren't visible” gives two useful limits but leaves the distinction between pieces and payments implicit. The study also cannot see individual payments inside custodial accounts.  
  Fix: Say “We count pieces, not payments, and the data can’t separate change. Payments over Lightning or inside custodial accounts aren’t visible one by one on the chain.”
- **F6** (major, rule 5, Bluesky and Nostr, part 2 chart): The supplied chart copy begins “Line chart, 2014 to 2026” and gives the units, partial-year cutoff and source in the alt text, but no visible caption is supplied.  
  Fix: Keep the alt text and use the study caption “Share of small outputs (under $100) in simple transactions that are a round amount, by year, 2014–2026 (2026 to December 9).” Retain the chart credit: “Source: The Economic Node, main run of December 10, 2026.”
- **F7** (minor, rule 0, X, part 2): The “Line chart, 2014 to 2026” alt text indicates a chart attachment, but the house format for X is text only.  
  Fix: Remove the chart and its alt text from X. Keep the 2025 comparison in the thread text.
- **F8** (minor, rule 7, Bluesky, Nostr and X, all parts): All three versions repeat the same thread verbatim, from “Is bitcoin becoming the money people count in?” to “Nothing here shows that anything is priced in dollars or in bitcoin.” Only the links differ.  
  Fix: Give one version a distinct finding from the same study, such as the decline in the share at the 1,000-sat level, from 21.5% in 2015–19 to 6.7% in 2022–26, with 2026 marked partial.

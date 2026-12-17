# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.08.

Hold publication until part 2 explains what was counted and what makes a transaction “simple” in this study. The three 2025 figures are supported, and the thread correctly says that rounding does not establish pricing.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 2): “Of amounts under $100 (from 1,000 sats, in simple transactions)” leaves the study term “simple transactions” unexplained. It also leaves readers to infer that the figures count separate pieces of bitcoin created by transactions, not whole transactions or payments.  
  Fix: In 2025, we counted separate pieces of bitcoin created by transactions, each at least 1,000 sats and worth under $100. The transactions created 1 or 2 pieces; we excluded those that combined 3 or more existing pieces into 1.
- **F2** (major, rule 4, Bluesky, Nostr and X, part 2): “3.9% were round in dollars beyond what chance gives” signals the chance adjustment, but it still reads like a share of individually identified amounts. The study estimates an excess share, using amounts close to round dollar figures at the day's closing price.  
  Fix: At the day's closing price, the share within 1% of a round dollar figure was an estimated 3.9% after subtracting the share expected by chance.
- **F3** (major, rule 2, Bluesky, Nostr and X, part 2): “Round to 10,000 sats” and “rounder-to-1,000-sats amounts too” can sound as if amounts were rounded after the fact. The study counted exact multiples, and the 5.6% includes the amounts already counted at 10,000 sats.  
  Fix: 2.0% were exact multiples of 10,000 sats. At the finer 1,000-sat level, 5.6% were exact multiples, including the 10,000-sat multiples.
- **F4** (major, rule 10, Bluesky, Nostr and X, part 3): “So it depends how round you mean” captures the reversal but not a reason the comparison needs care: amounts below 10,000 sats cannot pass the headline bitcoin test at all. Flag for human approval because the opening asks how people count, and the measurement itself may account for part of the pattern.  
  Fix: Amounts below 10,000 sats cannot pass the 10,000-sat test. This study can't say how much that affects the result.
- **F5** (major, rule 3, Bluesky, Nostr and X, parts 1 and 3): “Change sent back to the payer” frames the activity as payments, although the study cannot distinguish payments from withdrawals or moves between someone's own accounts. “Nothing here shows that anything is priced” keeps the pricing caveat, but does not directly answer the opening question about what money people count in.  
  Fix: We count amounts recorded on the blockchain, not payments. Change is included. Rounding shows how amounts were written, not what people intended. No result here shows that goods or services are priced in dollars, or in bitcoin.
- **F6** (minor, rule 5, Bluesky, Nostr and X, part 2 image alt): “Source: The Economic Node, own full node” identifies the data origin but drops the published chart's run date. The alt otherwise gives the date range, units and main trends.  
  Fix: Source: The Economic Node, main run of December 10, 2026.
- **F7** (minor, rule 0, X, part 2): “[x part 2 image alt]” presents a chart for a version that is text only by house rule.  
  Fix: Remove the chart and its alt text from the X version; retain the findings in the text.
- **F8** (minor, rule 4, Claim table): “Launch thread (reviewed)” cites another post rather than the published evidence, even though the supplied study supports the figures and caveats.  
  Fix: Cite T2 and T3 in “What we tested, before looking” for the figures, “What we can't tell” for change and Lightning, and “What it means” for the pricing caveat.

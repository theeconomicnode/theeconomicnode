# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

Revise before publication. The 2025 figures and the chart summary match the study, but all three versions leave transaction change unexplained and describe a broader set of pieces than the study counted.

## Findings

- **F1** (critical, rule 0, Bluesky, Nostr and X, part 1): “This counts change too” uses a Bitcoin term without explaining it where it first appears. The caveat matters because these pieces are counted alongside amounts sent to someone else, not separated as payments.  
  Fix: Say “We also count change: leftover bitcoin a transaction sends back to the sender.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 2): “We counted pieces of bitcoin that transactions create, each 1,000 sats or more and under $100” reads as the definition of the measured group. It gives the transaction-shape exclusion but leaves out the study’s exclusions for mining reward transactions and unspendable data entries.  
  Fix: Add “We also left out pieces created in mining reward transactions and entries marked to carry data rather than be spent.”
- **F3** (major, rule 2, Bluesky, Nostr and X, parts 2 and 3): “Under $100” does not say when the pieces were valued. “At each day’s closing price” appears only with the rounding figures, although that price also determines which pieces qualify as under $100.  
  Fix: In part 2, say “worth under $100 using the bitcoin price at the end of that day.”
- **F4** (major, rule 2, Bluesky, Nostr and X, part 3): “3.9% were within 1% of a round dollar figure” sounds like a direct count until the subtraction is mentioned. “Round to 10,000 sats” and “to 1,000 sats” do not make clear that the bitcoin amounts had to be exact multiples, not amounts rounded to the nearest step.  
  Fix: Say “In 2025, an estimated 3.9% were round in dollars: we counted amounts within 1% of a round dollar figure and subtracted the share expected by chance. Exact multiples of 10,000 sats made up 2.0%; exact multiples of 1,000 sats made up 5.6%.”
- **F5** (major, rule 2, Bluesky, Nostr and X, part 1): “Can’t see Lightning” is broader than the study’s limitation: individual Lightning payments are not visible on the blockchain, but the transactions that fund or settle them are.  
  Fix: Say “The blockchain doesn’t show individual Lightning payments.”
- **F6** (major, rule 10, Bluesky, Nostr and X, part 1 framing and part 2 chart): The question “Is bitcoin becoming the money people count in?” frames the chart as a clue about behaviour, but “can’t see … what anything is priced in” only addresses pricing. As bitcoin’s price rose, the 10,000-sat test also became harder for small amounts to pass. The study does not know how much of the decline this explains.  
  Fix: Add “As bitcoin’s price rose, more small amounts fell below 10,000 sats and couldn’t pass that test. We don’t know how much of the fall this explains, or which money people count in.”
- **F7** (minor, rule 0, Bluesky, Nostr and X, thread order): Part 1 gives the caveat before the evidence, while part 3 ends with “2.0% were round to 10,000 sats, 5.6% to 1,000 sats” and leaves the reader to work out why reporting both measures matters.  
  Fix: After the figures, state “Dollars led at 10,000 sats, but not at 1,000 sats.” Put the pricing caveat after that takeaway and before the study link where one is used.
- **F8** (minor, rule 0, X, part 2 image): The “Line chart” attachment is outside the house’s text-only format for X.  
  Fix: Remove the image from X. Keep the figures in the thread text.

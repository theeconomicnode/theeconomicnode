# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

Block pending edits. The figures match the study, but the thread overstates which data-carrying entries were excluded and leaves its price measure unexplained.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 2): “Entries that carry data” says the study excluded all such entries. It excluded entries set aside to record data rather than send bitcoin, but could not separate small pieces of bitcoin carrying inscriptions from the rest of the count.  
  Fix: Replace “entries that carry data” with “entries that record data instead of sending bitcoin”.
- **F2** (critical, rule 0, Bluesky, Nostr and X, parts 2–3): “At each day's closing price” leaves a financial term unexplained. It also appears only beside the rounding result, although the same price determines which pieces are “under $100”.  
  Fix: In part 2, say “worth under $100 at the end of the day”. In part 3, say “using bitcoin's dollar price at the end of each day”.
- **F3** (major, rule 2, Bluesky, Nostr and X, part 3): “A round dollar figure” does not say that the study used a specific set of figures, and “round to 10,000 sats, 5.6% to 1,000 sats” can sound as though amounts were rounded to the nearest step. The bitcoin counts require exact multiples.  
  Fix: Say “within 1% of one of the round dollar figures we tested, such as $50” and “2.0% were exact multiples of 10,000 sats and 5.6% were exact multiples of 1,000 sats”. Keep the subtraction for chance.
- **F4** (major, rule 2, Bluesky, Nostr and X, part 1): “Can't see Lightning or prices” is too broad. The blockchain can show transactions that fund or settle Lightning payments, but not the individual payments. The study uses bitcoin prices; what it cannot see is what goods or services are priced in.  
  Fix: Say “Individual Lightning payments aren't visible on the blockchain. Round amounts don't show what goods or services are priced in.”
- **F5** (major, rule 10, Bluesky, Nostr and X, part 1 and part 2 chart): The opening asks whether bitcoin is becoming “the money people count in”, and the chart describes the 10,000-sat share falling “from about 31% to under 1%”. Flag for human approval: the fixed 10,000-sat step became harder for small amounts to meet as bitcoin's price rose, so part of the decline may reflect the test rather than a change in behaviour.  
  Fix: Add: “Amounts below 10,000 sats can't pass that test. As bitcoin's price rose, more small amounts fell below that step. We can't tell how much of the decline this explains.”
- **F6** (minor, rule 5, Bluesky, Nostr and X, part 2 image alt): “Source: The Economic Node, own full node” identifies the blockchain data but drops the chart's published run attribution and does not identify the price data behind the dollar line.  
  Fix: Use “Source: The Economic Node, main run of December 10, 2026. Daily US dollar closing prices from Bitview.”
- **F7** (minor, rule 0, Bluesky, Nostr and X, thread order): After the question, the thread goes from “We looked at one clue” to the caveat and then to eligibility filters. The reader does not get the measured answer until part 3.  
  Fix: Put the 2025 comparison, with its population and both sat measures, after the opening question. Follow it with the caveat, then keep the study link last where applicable.
- **F8** (minor, rule 0, X, part 2 image): The supplied “part 2 image alt” indicates a chart attachment, but X versions are text only.  
  Fix: Remove the X chart attachment and its alt text.

# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-definition

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

Block publication as written. The three figures match the study, but every post body omits the population restriction and presents the net dollar estimate without its chance correction.

## Findings

- **F1** (critical, rule 2, Bluesky part 1, Nostr part 1, X part 1, and claim table (first claim)): “Small outputs, 2025” presents the figures as applying to small outputs generally. They apply to outputs under $100 in simple transactions; batch-shaped transactions have different figures. The Bluesky and Nostr alt text gets the population right, but the post bodies must stand on their own.  
  Fix: Replace “Small outputs, 2025” with “Small outputs (under $100) in simple transactions, 2025” and retain that qualifier in the claim table’s source excerpt.
- **F2** (critical, rule 2, Bluesky part 1, Nostr part 1, X part 1, and claim table (first claim)): “3.9% round in dollars” reads like a raw share comparable to the two satoshi shares. It is a net estimate after subtracting a chance baseline. The raw near-band share was 7.452%; reading 3.9% as a raw share obscures a distinction that changes the ordering against the 1,000-sat measure.  
  Fix: Use “3.9% round in dollars (net of chance),” as the alt text already does.
- **F3** (major, rule 10, Bluesky part 1, Nostr part 1, and X part 1): “Which ‘wins’” and “the answer flips” describe the ordering of the measured shares, not which currency people price things in. The wording does not explicitly claim a pricing result, but the standalone posts leave that distinction implicit.  
  Fix: After the figures and interpretation, add the study’s caveat: “These numbers describe how amounts are written, not what anything is priced in.”
- **F4** (major, rule 5, Bluesky part 1 and Nostr part 1, chart alt text): “Bar chart of outputs under $100 in simple transactions in 2025” gives the population, year and percentage units, but the supplied chart description does not name the source. The study link in the post is separate from the chart.  
  Fix: Retain the source with the chart: “Source: The Economic Node, main run.”
- **F5** (minor, rule 7, Bluesky part 1 and Nostr part 1): The two versions are verbatim duplicates, from “Dollars or bitcoin” through “the answer flips.”  
  Fix: Lead with the scoped figures on Nostr and replace the repeated framing with “We fixed both levels before running the test, and we report both.”
- **F6** (minor, rule 0, Claim table, second support excerpt): The stitched quotation “dollars lead ... still leads” drops the change of subject and threshold, so the excerpt does not clearly show what leads at each level.  
  Fix: Quote the source directly: “At multiples of 10,000 sats (0.0001 BTC), dollars lead among small outputs. At multiples of 1,000 sats, bitcoin does. We fixed both levels before running the test, and we report both.”

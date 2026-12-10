# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

Block publication: all three post bodies present results for outputs in simple transactions as if they applied to Bitcoin outputs generally. The figures match the study, but the 10,000-sat threshold and the finer 1,000-sat result should be explicit in the post text.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1 body): “Small and large bitcoin outputs” sets a population broader than the study measured for these results. Both size comparisons use outputs in simple transactions. The Bluesky and Nostr alt text names that population, but the post bodies do not; X has no chart.  
  Fix: Frame both comparisons as “outputs in simple transactions” in the opening line.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1 body): “It flips” refers back to the 10,000-sat comparison, but “10.9% were round in bitcoin” leaves that threshold implicit. The finer measure changes the size contrast: at 1,000 sats, bitcoin rounding also leads under $100. The image alt text shows this on Bluesky and Nostr; none of the bodies states it.  
  Fix: Use “10.9% were round to 10,000 sats” and, after the under-$100 comparison, add “Counted down to 1,000 sats, 5.6% were round in bitcoin” for 2025.
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1 body; Bluesky and Nostr, image alt): “Dollar-round amounts” and “round in dollars” leave out how the reported dollar shares were estimated. They are net of a chance baseline, not raw counts of outputs within the dollar band.  
  Fix: Label the dollar measure “round in dollars (net of chance)” in the text and chart description.
- **F4** (major, rule 5, Bluesky and Nostr, part 1 chart and image alt): “Bar chart for 2025, simple transactions, by output size” gives the year and population, and the values give the units, but the supplied chart description does not name the source or say that size is measured at the daily close.  
  Fix: Retain the values and use “Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close” and “Source: The Economic Node, main run. Calendar year 2025; 154.5 million outputs in simple transactions.”
- **F5** (major, rule 10, Bluesky, Nostr and X, part 1 caveat): Flag for human review: Bluesky and Nostr go from “it flips” straight to the link. X correctly says “The chain shows the difference, not its reason,” but none of the versions mentions that the fixed sat step itself may explain part of the size pattern.  
  Fix: Add “Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts.” On Bluesky and Nostr, place it before the study link.
- **F6** (minor, rule 7, Bluesky and Nostr, part 1 body): Both platforms use the same copy verbatim, beginning “Small and large bitcoin outputs tell different stories.”  
  Fix: Give one version a different lead: “Only under $100 do dollars beat the 10,000-sat measure.” Keep the simple-transaction scope and the 1,000-sat result beside it.

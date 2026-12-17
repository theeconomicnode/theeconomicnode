# Outside review of 2026-12-18-small-bitcoin-coins-are-spent-more-often-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.04 (one call shared by 3 posts on the same source).

Block for the unqualified “two thirds” in all three versions. The thread otherwise explains what a coin is, what counts as spending and which coins were studied.

## Findings

- **F1** (critical, rule 4, Bluesky, Nostr and X part 3): “To two thirds” gives the rounded comparison as an exact fraction. The published rate is 0.63; the study says “about two thirds.”  
  Fix: Change “to two thirds” to “to about two thirds.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 2): “About one extra spend a year for every five or six coins” matches the study, but the thread omits that the small-coin result passed the study's test only narrowly.  
  Fix: Add: “This passed the test we set, but only narrowly.”
- **F3** (major, rule 2, Bluesky, Nostr and X part 3, first sentence): “Across all sizes, the share of coins' bitcoin spent each year” relies on part 2 for the population and can be read as a share measured by following one set of coins for a year. The study reports a yearly rate based on spending over three-month periods.  
  Fix: Keep “coins in the study” explicit and use the study's rate framing: “At the pace measured over three months, bitcoin worth about as much as those coins together would have been spent in a year in 2016–17, compared with about two thirds in 2023–25.”
- **F4** (major, rule 3, Bluesky, Nostr and X part 3, ageing comparison): “Would explain about half (39%–96%)” correctly states the comparison as conditional, but the bare range leaves the answer to the opening question implicit. The estimate changes with which three-month periods are compared, and the study did not settle whether older coins explain at least half.  
  Fix: Keep the condition about 2013–16 spending and say: “Older coins alone would explain about half of the slowdown. The estimate ranges from 39% to 96%, depending on which three-month periods are included, so how much is unresolved.”
- **F5** (major, rule 5, Bluesky and Nostr part 2, chart and image alt text): “Line chart, 2014 to 2026” gives the span but omits the December 11 cutoff and the source. “0.01–1 BTC” also leaves the boundary with “1 BTC or more” ambiguous.  
  Fix: Retain the published chart caption and units. Add “2026 to December 11, a partial year. Source: The Economic Node. Existing coins only; coins, not people.” Use “0.01 to under 1 BTC.”
- **F6** (minor, rule 0, X part 2, image): The supplied “image alt” indicates a chart attachment on a text-only X version.  
  Fix: Keep the text finding; omit the chart and its alt text on X.
- **F7** (note, rule 4, claim table): The table cites the one-sentence finding for the slowdown, but that sentence does not give the two rates or comparison periods used in part 3.  
  Fix: Cite “Less bitcoin moves, and the coins got older” or the “Value velocity by window” table for the slowdown figures.

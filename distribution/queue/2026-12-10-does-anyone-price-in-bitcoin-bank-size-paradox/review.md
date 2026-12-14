# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-14, about $0.02 (one call shared by 5 posts on the same source).

Hold until the measured output population and timeframe are explicit. The figures match the study, but the chart description also needs its source and the post should explain why the size contrast may partly reflect the test.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt): “Outputs in simple transactions: under $100” and “Bar chart for 2025, simple transactions, by output size” present the shares as covering all outputs in those size classes. The study excludes outputs below 1,000 sats, a material denominator restriction for the under-$100 group.  
  Fix: State “outputs of 1,000 sats or more” in the text and chart description, keeping “in simple transactions.”
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1): “Under $100, dollar-round amounts now edge out 10,000-sat ones” makes a present-tense claim with no endpoint. The following “in 2025” is attached to the large-output statistic, not the small-output comparison. The study measured the lead in 2025 and partial 2026, not in 2027.  
  Fix: Put “2025” at the start of the comparison so it applies to both size classes, as it does in the chart.
- **F3** (major, rule 2, Bluesky, Nostr and X part 1): The contrast between “under $100” and “over $10,000” omits the known asymmetry in the test. X's “The chain shows the difference, not its reason” correctly avoids explaining behaviour, but does not tell readers that some small outputs cannot pass the 10,000-sat test at all.  
  Fix: Add the chart's qualification: “Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts.”
- **F4** (major, rule 5, Bluesky, Nostr and X image alt): “Bar chart for 2025, simple transactions, by output size” gives a period and values but no chart source. The shorthand “5.6% of 1,000 sats” also obscures that the unit is the share of outputs that are exact multiples of 1,000 sats. The body gives the dollar chance correction; the chart description does not.  
  Fix: Add “Source: The Economic Node, main run. Calendar year 2025”; label the three series as shares of outputs “round in dollars (net of chance),” exact multiples of 10,000 sats, and exact multiples of 1,000 sats.
- **F5** (minor, rule 0, Bluesky, Nostr and X part 1): “Outputs in simple transactions” and “10,000-sat ones” ask newcomers to know the units before the comparison starts.  
  Fix: Gloss an output as “a coin that a transaction creates” and a sat as “a hundred-millionth of a bitcoin”; use “exact multiples of 10,000 sats.”
- **F6** (minor, rule 0, X part 1 image attachment): The supplied “Bar chart for 2025” is an image attachment in a text-only X version.  
  Fix: Keep the size comparison in the text and omit the chart attachment on X.

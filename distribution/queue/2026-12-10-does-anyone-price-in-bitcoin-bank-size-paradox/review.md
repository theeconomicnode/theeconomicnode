# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.06.

No publication-blocking factual error: the figures match the study, and the comparison is limited to outputs in simple transactions. State the finer 1,000-sat result in the text and carry over the study’s caveat about how the fixed sat step may affect the size contrast.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “Under $100, dollar-round amounts now edge out 10,000-sat ones” names the narrower comparison, but no platform states in the body that bitcoin rounding still leads at 1,000 sats. Bluesky and Nostr leave readers to infer that from the chart; the text-only X version needs the qualification in the copy.  
  Fix: Add beside the under-$100 comparison: “At multiples of 1,000 sats, bitcoin does.”
- **F2** (major, rule 10, Bluesky, Nostr and X, part 1): The contrast between “under $100” and “over $10,000” is accurate, but part of it may come from the test itself: outputs below 10,000 sats cannot pass the 10,000-sat test. X’s “The chain shows the difference, not its reason” guards against a causal reading but does not identify this measurement limitation. Flag the contrast for human approval.  
  Fix: Add: “Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts.”
- **F3** (major, rule 2, Bluesky and Nostr, part 1): “Dollar shares are net of chance” qualifies the estimate but does not tell readers what the rounding pattern can establish. Unlike X, these versions do not say that the data cannot tell why amounts are round.  
  Fix: Before the study link, add: “The data show the difference in rounding, not its reason.”
- **F4** (minor, rule 0, Bluesky, Nostr and X, part 1): In “dollar-round amounts now edge out 10,000-sat ones,” “now” leaves the period implicit and “10,000-sat ones” could mean outputs of exactly 10,000 sats. The explicit “in 2025” appears only in the large-output sentence.  
  Fix: Use “in 2025 and 2026 so far” and “exact multiples of 10,000 sats” in the under-$100 comparison.
- **F5** (minor, rule 0, Bluesky, Nostr and X, part 1): “Outputs in simple transactions” and “sats” are introduced without a gloss, making the finding harder for a newcomer to follow.  
  Fix: Gloss an output as “a coin that a transaction creates,” a simple transaction as “one or two outputs, not a consolidation,” and a sat as “a hundred-millionth of a bitcoin.”
- **F6** (major, rule 5, Bluesky and Nostr, part 1 chart and alt text): “Bar chart for 2025, simple transactions, by output size” gives the period and population, and the values match the approved chart. The supplied chart description does not name the source or say that the size bands use the daily close. The post body identifies the dollar shares as net of chance, but the chart description does not.  
  Fix: Retain “Source: The Economic Node, main run” and “Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close” with the chart. Label the dollar series “round in dollars (net of chance).”
- **F7** (minor, rule 0, X, part 1 image alt): The supplied “Bar chart for 2025” alt text indicates a chart is planned for X, which is text only under house rules.  
  Fix: Remove the chart and its alt text from the X version.

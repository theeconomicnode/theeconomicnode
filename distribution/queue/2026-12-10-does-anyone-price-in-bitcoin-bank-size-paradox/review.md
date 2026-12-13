# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.07.

No publication blocker: the figures match the study, and the copy keeps the comparison to outputs in simple transactions and the 10,000-sat measure. State the finer-measure result in the text, explain why the size contrast may partly reflect the test, and keep X text only.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1, opening sentence): “Now edge out” leaves the small-output comparison undated. The explicit “in 2025” applies to the large-output sentence, while the small-output result is supported for 2025 and partial 2026.  
  Fix: Replace “now” with “in 2025 and 2026 so far”, or use “in 2025” if keeping both comparisons to the chart year.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1, opening sentence): “Dollar-round amounts now edge out 10,000-sat ones” correctly names the threshold but leaves the reversal at 1,000 sats implicit in the chart alt text. The text-only X version would not carry that result at all.  
  Fix: Add beside the small-output comparison: “At multiples of 1,000 sats, bitcoin does.”
- **F3** (major, rule 10, Bluesky, Nostr and X part 1, comparison by size): The contrast between “under $100” and “over $10,000” omits a qualification specific to this finding: outputs below 10,000 sats cannot pass the fixed-step test. The post reports the measured shares accurately, but human review should check that the contrast is not read as a difference in behaviour.  
  Fix: Add: “Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts.”
- **F4** (major, rule 2, Bluesky and Nostr part 1, before the study link): “Dollar shares are net of chance” explains the adjustment but not what the rounding pattern can establish. Unlike X, these versions go straight from the figures to the link without saying that rounding does not identify prices.  
  Fix: Add before the link: “These numbers describe how amounts are written, not what anything is priced in.”
- **F5** (major, rule 5, Bluesky and Nostr part 1, chart and accompanying text): The supplied chart description starts “Bar chart for 2025” but does not credit the source. The study link is present; the chart artwork is not supplied, so its source line cannot be checked.  
  Fix: Ensure the chart or its caption retains “Source: The Economic Node, main run.”
- **F6** (minor, rule 5, Bluesky and Nostr part 1 image alt): “5.6% of 1,000 sats” reads as a percentage of a sat amount rather than a share of outputs. The middle and upper rows then list three percentages without naming the series, and the dollar series is not labelled net of chance in the alt text.  
  Fix: Introduce the three series in order as shares of outputs: “round in dollars (net of chance)”, “exact multiples of 10,000 sats” and “multiples of 1,000 sats”. Keep the published percentages.
- **F7** (minor, rule 0, X part 1 image alt): The supplied “Bar chart for 2025” alt text is for an image, but the house X version is text only.  
  Fix: Remove the chart and alt text from the X version. Keep the 1,000-sat comparison in the post text.
- **F8** (minor, rule 0, Bluesky, Nostr and X part 1, first use of technical terms): “Outputs in simple transactions” and “10,000-sat ones” lead with terms a newcomer may not know.  
  Fix: Use the study's short glosses at first use where space permits: an output is “a coin that a transaction creates”; simple transactions have “one or two outputs, not a consolidation”; “a sat is a hundred-millionth of a bitcoin”.

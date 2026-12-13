# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.07.

No publication-blocking error: the figures and transaction scope match the study. Put the 1,000-sat reversal and the fixed-step caveat in the post text so the size comparison stands on its own.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1, opening comparison): “Under $100, dollar-round amounts now edge out 10,000-sat ones” names the narrower comparison, so it does not claim that dollars beat both bitcoin measures. But the reverse result at 1,000 sats is left to the chart alt text. “Now” also leaves the small-output period implicit while the large-output figure is explicitly dated to 2025.  
  Fix: Date both size comparisons to 2025. For outputs under $100, give the published figures together: 3.9% round in dollars, net of chance; 2.0% exact multiples of 10,000 sats; 5.6% exact multiples of 1,000 sats.
- **F2** (major, rule 10, Bluesky, Nostr and X part 1, size comparison): The contrast between “under $100” and “over $10,000” is measured, but part of it may come from the test itself. Bluesky and Nostr omit that caveat; X’s “The chain shows the difference, not its reason” is accurate but does not identify the measurement issue. Flag the caveat for human approval because it changes how the size contrast should be read.  
  Fix: Add the study’s caveat before the link on Bluesky and Nostr, and use it in place of the general caveat on X: “Part of this pattern may come from how the bitcoin test works.” Outputs below 10,000 sats cannot pass it at all.
- **F3** (major, rule 5, Bluesky and Nostr part 1, chart and accompanying text): “Bar chart for 2025, simple transactions, by output size” gives the period and population, and the post links to the study, but the supplied chart text does not identify the chart’s source or say that the size bands use the daily close.  
  Fix: Retain the published source line on the chart or in its caption: “Source: The Economic Node, main run.” Describe the size bands as “by size at the daily close.”
- **F4** (minor, rule 5, Bluesky and Nostr part 1, image alt text): “5.6% of 1,000 sats” is an unclear shorthand for a share of outputs, and the next two size bands give unlabelled percentages. The figures match the approved alt text, but the series are harder to follow without the visual.  
  Fix: Name the three series in order before listing the percentages: share of outputs round in dollars (net of chance), exact multiples of 10,000 sats, and exact multiples of 1,000 sats.
- **F5** (minor, rule 0, Bluesky, Nostr and X part 1, opening): “Outputs in simple transactions” assumes a newcomer knows what an output is, and “10,000-sat ones” can be read as outputs of exactly 10,000 sats rather than multiples.  
  Fix: Gloss an output as “a coin that a transaction creates” where space permits, and use “exact multiples of 10,000 sats.”
- **F6** (minor, rule 0, X part 1, image attachment metadata): The X version has an image-alt field beginning “Bar chart for 2025” even though the X version is meant to be text only.  
  Fix: Remove the X chart and its alt field. Keep the 1,000-sat result in the text.

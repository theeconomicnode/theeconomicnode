# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.06.

No publication blocker: the figures and the stated 10,000-sat comparison match the study. Put the 1,000-sat result in the text, and flag the fixed-step caveat for human review because it affects how readers interpret the contrast by size.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “Under $100, dollar-round amounts now edge out 10,000-sat ones” correctly names the comparison, but leaves the opposite result at 1,000 sats out of the post text. The alt text supplies the 2025 figures, but the study states the finer result beside the headline finding.  
  Fix: Add: “At 1,000 sats, bitcoin rounding still leads.”
- **F2** (major, rule 10, Bluesky, Nostr and X, part 1): The contrast between “under $100” and “over $10,000” is accurate, but the fixed 10,000-sat step rules out some small outputs by construction. X’s “The chain shows the difference, not its reason” does not name this measurement limitation. Flag for human review because the size contrast can be read as a difference in behaviour.  
  Fix: Add: “Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts.”
- **F3** (major, rule 3, Bluesky and Nostr, part 1): “Dollar shares are net of chance” explains the estimate, but neither version says what the observed rounding can establish about pricing. Unlike X, both go straight from the figures to the study link.  
  Fix: Before the link, add: “No result here shows that goods or services are priced in dollars, or in bitcoin.”
- **F4** (minor, rule 0, Bluesky, Nostr and X, part 1): “Now” leaves the period for the under-$100 comparison implicit, even though the following sentence dates the over-$10,000 figures to 2025.  
  Fix: Replace “now” with “in 2025 and 2026 so far” for the under-$100 comparison.
- **F5** (minor, rule 0, Bluesky, Nostr and X, part 1): “Outputs in simple transactions” and “sats” are used without a gloss, making the finding harder for newcomers to follow.  
  Fix: Gloss an output as “a coin that a transaction creates” and add “one sat is a hundred-millionth of a bitcoin.”
- **F6** (major, rule 5, Bluesky and Nostr, part 1 chart): “Bar chart for 2025, simple transactions, by output size” gives the period and population, and the values are percentages, but the supplied chart text does not carry the study’s source credit.  
  Fix: Retain “Source: The Economic Node, main run.” with the chart.
- **F7** (minor, rule 5, Bluesky and Nostr, part 1 image alt): “5.6% of 1,000 sats” does not explicitly say that the percentage counts outputs that are exact multiples of 1,000 sats. The alt text also leaves the dollar adjustment to the post body.  
  Fix: Use “5.6% multiples of 1,000 sats” and label the dollar series “round in dollars (net of chance).”
- **F8** (minor, rule 0, X, part 1 image alt): The supplied “Bar chart for 2025” alt text indicates an image is planned for X, where the house version is text only.  
  Fix: Remove the chart and its alt text from X; keep the rounding comparison in the post text.

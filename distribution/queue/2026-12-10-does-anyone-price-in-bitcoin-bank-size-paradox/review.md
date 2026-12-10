# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.06.

Hold publication until all three versions make clear that the percentages describe outputs in simple transactions, not the transactions themselves. The figures match the study, but the visible copy should also state that the dollar lead does not hold at the 1,000-sat level.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “In simple transactions: under $100” and “Over $10,000, in 2025, 10.9% were” leave the unit of measurement unstated. Both the dollar thresholds and the percentages apply to individual outputs, not to whole transactions. The alt text identifies output size, but the visible copy does not.  
  Fix: Name the groups as “Small outputs (under $100) in simple transactions” and “Large outputs (over $10,000) in simple transactions.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): “Now” leaves the small-output comparison undated, while the large-output comparison and the chart are explicitly for 2025. The small-output lead holds in 2025 and in the partial 2026 data.  
  Fix: Replace “now” with “in 2025 and 2026 so far.”
- **F3** (major, rule 2, Bluesky, Nostr and X part 1): “Dollar-round amounts now edge out 10,000-sat ones” correctly names the threshold, but the visible copy leaves out the result that makes the finding narrower: the 1,000-sat share still exceeds the dollar share. The 2025 numbers appear only in the alt text.  
  Fix: Add “At 1,000 sats bitcoin rounding still leads.”
- **F4** (major, rule 10, Bluesky, Nostr and X part 1): The contrast between “under $100” and “Over $10,000” warrants human attention because the fixed 10,000-sat test itself can contribute to the size pattern. X says the chain cannot show the reason, but none of the versions identifies this specific measurement limitation.  
  Fix: Add “Outputs below 10,000 sats … can't pass it at all” and “How much, this data can't say.”
- **F5** (major, rule 3, Bluesky and Nostr part 1): “Dollar shares are net of chance” explains the adjustment, but the copy then goes straight to a study titled “Does anyone price in bitcoin?” without distinguishing measured rounding from pricing. The post does not claim to identify prices; making the distinction explicit would preserve the study's caveat.  
  Fix: Before the link, add “These numbers describe how amounts are written, not what anything is priced in.”
- **F6** (major, rule 5, Bluesky, Nostr and X image alt): “Bar chart for 2025, simple transactions, by output size” and the values retain the year, units and data, but the supplied chart text omits the source and does not say that size is measured at the daily close or that the dollar percentages are net estimates.  
  Fix: For any chart retained, use “Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close” and “Source: The Economic Node, main run.” Label the dollar share “net of chance.”
- **F7** (minor, rule 0, X image alt): The “Bar chart for 2025” alt entry indicates a planned image for the text-only X version.  
  Fix: Remove the image and its alt text; keep the finding in the post text.
- **F8** (minor, rule 7, Bluesky and Nostr part 1): The study rollout repeats the same copy verbatim on Bluesky and Nostr, starting with “In simple transactions: under $100.” Both versions are informative, but they do not offer distinct treatments of the study.  
  Fix: Give one version the large-output lead and use the study's interpretation: “Most are round in neither.”

# Outside review of 2026-12-17-why-bitcoin-fees-weigh-more-on-small-transactions-bank-two-answers

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-14, about $0.02 (one call shared by 6 posts on the same source).

Hold until the two figures are tied to their respective populations and comparisons. The 72% is from the full-count fitted trend; the published 4.0× comparison excludes transactions matching data-carrying patterns.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1 and claim table): “Large ones took about 4 times the space” drops the exclusion behind the quoted 4.0× estimate and does not identify the size classes. Following the full-count trend, it reads as the same population. The study reports 3.8× for the full count and 4.0× when data-carrying transactions are excluded.  
  Fix: Use “Leaving out data-carrying transactions and averaging the ten years equally (on a logarithmic scale), the average transaction of $10,000 or more took about 4.0 times as much space” as “the average transaction under $100.”
- **F2** (major, rule 3, Bluesky, Nostr and X, part 1): “Mostly a higher bid per byte (about 72%)” does not name what the percentage is a share of. It is not a share of the fee paid or a pooled estimate over transactions. It is the rate's contribution to the mean fitted elasticity across ten years, measured per virtual byte.  
  Fix: Use “In the fitted relationship across transactions” and “Averaged over the ten years, the fee rate accounts for about 72% of the elasticity.” Use “per virtual byte” rather than “per byte.”
- **F3** (major, rule 10, Bluesky, Nostr and X, part 1): “Mostly a higher bid per byte (about 72%)” does not identify the full count or show how much the result changes under the exclusion used for the second answer. That contrast matters when the two figures are presented side by side.  
  Fix: Identify 72% with “the full count” and add “Without data-carrying transactions, the rate accounts for about 55% of the elasticity rather than 72%, and was the larger part in only 5 of 10 years.”
- **F4** (major, rule 3, Bluesky, Nostr and X, part 1): “Mostly size: large ones took about 4 times the space” gives the space ratio, but not the fee gap it is being compared with. The parallel phrasing also makes it easy to read the second answer as an exact fee breakdown, like the fitted slope split.  
  Fix: Add “The size difference was about 80% of the fee difference” and “This is a comparison, not an exact breakdown.”
- **F5** (major, rule 5, Bluesky and Nostr, chart companion text): “Stacked bar chart, 2017 to 2026” gives the date labels and the main takeaway but no source or exact cutoff. It also leaves “elasticity” undefined for a reader using the alt.  
  Fix: Retain “Source: The Economic Node, nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample, 2017 to December 6, 2026 (run of December 14, 2026).” Gloss elasticity as “the percentage rise in the fee for a 1% rise in value.”
- **F6** (minor, rule 9, X, part 1 image): The supplied “Stacked bar chart” image alt indicates an image in the text-only X version.  
  Fix: Omit the chart on X and retain the two comparisons in the post text.

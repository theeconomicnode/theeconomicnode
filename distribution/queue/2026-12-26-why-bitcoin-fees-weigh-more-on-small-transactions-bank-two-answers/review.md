# Outside review of 2026-12-26-why-bitcoin-fees-weigh-more-on-small-transactions-bank-two-answers

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 5 posts on the same source).

Block as written. The two answers and the space ratios are supported, but the post does not delimit what the 72% measures or which transactions and years the comparisons cover.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1; claim table): “Across transactions, mostly a higher bid per byte (about 72%)” and “In the trend across transactions” leave 72% unqualified. It is the fee-rate share of the equal-weighted mean of the annual fitted elasticities in the full-count series, not a share of fees or a result for any transaction population. With data-pattern matches excluded, the corresponding share is about 55%.  
  Fix: Specify “nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample, 2017 to December 6, 2026”, then use “Averaged over the ten years, the fee rate accounts for about 72% of the elasticity”. Gloss elasticity as “the percentage rise in the fee for a 1% rise in value” and identify the series as “counting all transactions” within that population.
- **F2** (major, rule 3, Bluesky, Nostr and X, part 1; claim table): “Mostly size, 3.8 times the space (4.0 without data-carrying)” gives the space ratios but not the fee gaps they are meant to explain. It also leaves the average sounding pooled and does not distinguish this comparison from the exact split of the fitted slope. The claim table gives only the data-excluded space ratio.  
  Fix: Add “averaging the ten years equally (on a logarithmic scale)” and retain the source’s paired ratios: “about 4.0 times as much space and paid about 5.7 times the fee” without data-carrying transactions, and “counting all transactions: 3.8 and 6.7 times”. Add: “This is a comparison, not an exact breakdown”.
- **F3** (major, rule 5, Bluesky, Nostr and X, part 1 image alt): “2017 to 2026” does not identify the partial final year, and “elasticity (all transactions)” does not explain the unit or identify the source population.  
  Fix: Use “2017 to December 6, 2026”, define elasticity as “the percentage rise in the fee for a 1% rise in value”, and retain the credit: “Source: The Economic Node, nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample”.
- **F4** (minor, rule 0, X, part 1 image): The supplied “image alt” indicates an image in a version that should be text only.  
  Fix: Remove the X image and its alt text; retain the two comparisons in the post text.

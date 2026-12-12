# Outside review of 2026-12-12-bitcoins-big-coins-move-its-small-coins-sit-bank-narrowing

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.02 (one call shared by 7 posts on the same source).

Block publication until the alt text is corrected: 41 days is not the highest age shown when the smallest band is at 45 days. The adjusted ratios in the post text are supported.

## Findings

- **F1** (critical, rule 4, Bluesky, Nostr and X part 1 image alt): “With 0.1-1 BTC highest at 41 days” contradicts both the 45 days stated for the smallest band in the same alt and the page's explicit statement that the smallest coins were still the oldest when spent. The same wording in study.json does not resolve that contradiction.  
  Fix: Delete “with 0.1-1 BTC highest at 41 days” and use “The smallest coins were still the oldest when spent.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 1 and image alt): “With the same adjustment” on Bluesky and Nostr has no antecedent, and “Adjusted for how transactions are built” on X is less precise than the actual comparison. The alt explains the same mix of transaction kinds but leaves out value weighting, and the body does not name the endpoint bands.  
  Fix: Use “with the same mix of transaction kinds” and identify the comparison as “mean age of coins when spent, in days, weighted by value”, for “1,000–9,999 sats” and “100 BTC or more”.
- **F3** (major, rule 10, Bluesky, Nostr and X part 1): “About 2.0 times in 2023-2025” describes the same-mix comparison, not a gap that persisted in every kind of transaction. For human review: the recent simple-send comparison went the other way.  
  Fix: Keep the 2.0 result explicitly tied to the same mix. If including the contrasting result, use “In 2023–2025, within one-coin sends, small coins were no longer older than large ones when spent (0.78 times).”
- **F4** (major, rule 5, Bluesky, Nostr and X part 1 chart as supplied): The supplied “Mean age at spending by coin size” chart description gives years and units but no source line.  
  Fix: Retain “Source: The Economic Node, construction check of December 12, 2026.”
- **F5** (minor, rule 0, X part 1 image): The supplied “image alt” indicates a chart attachment, but the house format for X is text only.  
  Fix: Remove the attachment from X and keep the adjusted comparison in the post text.

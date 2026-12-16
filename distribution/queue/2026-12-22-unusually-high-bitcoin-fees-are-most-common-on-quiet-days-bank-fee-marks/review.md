# Outside review of 2026-12-22-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-bank-fee-marks

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 8 posts on the same source).

Block until the post identifies which fees contribute to the 32.5% and how the marks were counted. The distinction between a mark and a cause is sound.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt; claim table): “Money paid above the typical rate on quiet days” reads as all money above that rate. The 32.5% is a share of the amount above the benchmark from far-above-typical fees, not from every fee above typical.  
  Fix: Specify “the part above what the day's typical rate would have charged for that size” for “every far-above-typical fee on a quiet day”.
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt; claim table): “Round sat amounts or whole sat-per-unit rates” and “whole sat-per-byte rates” change what readers would count. The test used multiples of 1,000 sats and counted near matches to whole rates; the unit was virtual size, not raw bytes.  
  Fix: Use “a round number of sats (a multiple of 1,000)” or “within 2 sats of a whole number of sats per unit of space”.
- **F3** (critical, rule 2, Bluesky, Nostr and X image alt): “The 20 most repeated fee and size pairs: 4.1%” presents the list as the 20 most repeated in the analysis data. The 4.1% is for a list selected from quiet-day outliers in the exploratory sample and fixed before the confirmation run.  
  Fix: Use “the 20 most frequent exact (fee, vsize) pairs among calm-day outliers in the discovery sample”, “frozen before the run”.
- **F4** (major, rule 5, Bluesky, Nostr and X chart description): “Two 100% bars” gives the units but neither the source nor the period. The description also leaves out that the groups overlap.  
  Fix: Retain “Source: The Economic Node” and “2022 to December 6, 2026”. Add “The two groups overlap, so the bars are separate views, not parts of one total.”
- **F5** (minor, rule 0, X image alt): “Two 100% bars” is supplied as alt text for X, whose version is text only.  
  Fix: If an attachment is queued for X, omit the attachment and its alt text there.

# Outside review of 2026-12-13-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-largest-coins

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.03 (one call shared by 3 posts on the same source).

Block publication. The 2020–22 finding is supported, but the chart alt text gives 2026 figures for a cutoff the published methods explicitly say those figures could not be aligned to; have a human check the artwork as well as the alt text before release.

## Findings

- **F1** (critical, rule 4, Bluesky, Nostr and X part 1 image alt): “22% in 2026 to December 8” and the corresponding “11 days” appear in study.json’s chart alt field, but the published methods explicitly exclude the 2026 share and age because the records for these coins could only be aligned through November. The metadata does not support presenting either figure as a result through December 8.  
  Fix: Remove both 2026 figures from the alt text and from the chart if they appear there. Retain 5%, 54% and 14%, and 31 days, 0.7 days and 19 days, for 2014–19, 2020–22 and 2023–25, respectively.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1 text; claim table): “Removing them cuts” and “taking them out would lower” can read as an established drop. The 47% figure is the most favourable bound, not an estimate of the drop, and the data set no floor on the cut. The post also does not say that the calculation removes both spending and holdings, which explains why the spending share and turnover cut are different measures.  
  Fix: Specify “with both their spending and the bitcoin they held” and add “the data set no floor on the cut.” Keep the bound tied to 2020–22 turnover for coins of 100 BTC or more.
- **F3** (major, rule 2, Bluesky, Nostr and X part 1 text): “Bitcoin spent” is not identified as on-chain coin movement. The post does not claim these were payments, but readers could take the 54% as a share of money changing hands.  
  Fix: Add: “This is about coins, not people, and coin movement includes transfers between one owner's own wallets.”
- **F4** (major, rule 5, Bluesky and Nostr part 1 image alt and chart caption): “Columns: share of all spending” describes the measure, periods and units, but the supplied alt text does not retain the chart's source credit. The study link in the post is separate from the chart.  
  Fix: Retain “Source: The Economic Node. Coins, not people.” with the chart and in the alt text.
- **F5** (minor, rule 0, Bluesky, Nostr and X part 1 text): “Turnover” is not defined, so a newcomer has to infer why excluding 54% of the bitcoin spent does not exclude 54% of turnover.  
  Fix: Gloss turnover as “the bitcoin spent from a band in a year, divided by the bitcoin the band held on an average day.”
- **F6** (minor, rule 0, X part 1 image attachment): An “image alt” entry is supplied for a version that should be text only.  
  Fix: Remove the X image and its alt text; keep the finding and caveat in the post text.

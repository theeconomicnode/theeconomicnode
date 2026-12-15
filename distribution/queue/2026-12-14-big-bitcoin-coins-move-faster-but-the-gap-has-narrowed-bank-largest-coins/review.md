# Outside review of 2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-largest-coins

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.07.

Block publication until the 2026 figures are removed from the chart material and the copy makes clear that the 47% bound is on spending relative to holdings. The 54% and 5% spending shares and the rounded 47% upper bound are supported.

## Findings

- **F1** (critical, rule 4, Bluesky, Nostr and X part 1 image alt text): “22% in 2026 to December 8” and the corresponding “11 days” appear in study.json's chart alt text, but the published methods explicitly say that the 10,000+ BTC figures were not aligned to the December 8 cutoff and that the page shows no 2026 share or age for those coins. Flag the conflict between the chart metadata and the methods for human approval.  
  Fix: Remove the 2026 figures from the alt text and from the chart if present. Retain 5% (2014–19), 54% (2020–22) and 14% (2023–25), with mean ages at spending of 31, 0.7 and 19 days, respectively.
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1 body; claim table): “Cuts how often that group was spent” and “would lower how often that group was spent” present the 47% bound as a change in spending frequency without saying that the rate is measured relative to holdings. The study bounds the change in bitcoin spent per year relative to the bitcoin held, after removing both the spending and the holdings of the 10,000+ BTC coins. It does not bound the change in how many times coins were spent.  
  Fix: Use the study's wording: “Take them out, with both their spending and the bitcoin they held, and the spending rate for coins of 100 BTC or more in 2020–22 falls by at most 47%.” Define the spending rate as how often the band was spent “for the amount held”.
- **F3** (major, rule 2, Bluesky, Nostr and X part 1 body; claim table): “Cuts” and “would lower” can sound as though the study established a reduction. “At most 47%” gives the supported upper bound, but the records cannot establish a minimum cut.  
  Fix: Add: “Our records can't put a floor under the cut either.”
- **F4** (major, rule 3, Bluesky, Nostr and X part 1 body): “The half we set as the bar” gives the threshold without saying what it was meant to establish. The point is that more than half of spent value does not establish that the busy period rested on these coins.  
  Fix: Replace the threshold clause with: “We had set a cut of half or more as the bar for saying the busy period rested on them.”
- **F5** (major, rule 2, Bluesky, Nostr and X part 1 body): “Bitcoin spent from coins” refers to on-chain coin movement, but the standalone copy does not say that this includes own-wallet transfers and change. The post does not claim to count payments, but readers could mistake the spending share for money changing hands.  
  Fix: Add: “This is about coins, not people, and coin movement includes transfers between one owner's own wallets.”
- **F6** (major, rule 5, Bluesky and Nostr part 1 chart material): “Share of all spending” does not explicitly identify the percentages as shares of bitcoin value, and the supplied alt text omits the chart source. The rendered chart and its caption were not supplied.  
  Fix: Use “share of all bitcoin spent” and describe age as an average “over coins”. Retain the three supported periods and the caption “The very largest coins: a burst of quick re-spending”, with “Source: The Economic Node. Coins, not people.”
- **F7** (minor, rule 0, Bluesky and Nostr part 1 opening): “Coins of 10,000 BTC or more were 54% of the bitcoin spent” is less clear than saying they made up that share of the amount spent.  
  Fix: Change “were 54% of the bitcoin spent” to “made up 54% of all the bitcoin spent”.
- **F8** (minor, rule 0, X part 1 image alt text): The image alt-text field suggests a chart attachment, but the X version is text only by house rule.  
  Fix: Remove the chart and its alt-text field from the X version.

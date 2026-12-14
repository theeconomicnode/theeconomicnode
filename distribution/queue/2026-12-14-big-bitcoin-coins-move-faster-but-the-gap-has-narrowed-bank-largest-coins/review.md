# Outside review of 2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-largest-coins

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-14, about $0.07.

Block publication until the cutoff-misaligned 2026 figures are removed and the 47% bound is explicitly tied to bitcoin spent relative to holdings. The 54% and 5% shares, the rounded 47% bound and the 50% threshold are supported.

## Findings

- **F1** (critical, rule 4, Bluesky, Nostr and X, part 1 image alt): The alt text gives “22% in 2026 to December 8” and a mean age of “11 days” for that period. Both values appear in study.json’s chart alt text, but the published methods explicitly say the 10,000+ BTC figures are not aligned to the December 8 cutoff and the page shows no 2026 share or age for them.  
  Fix: Remove both 2026 values from the alt text and from the chart if plotted. Retain the published shares of 5% (2014–19), 54% (2020–22) and 14% (2023–25), with coin-weighted mean ages at spending of 31, 0.7 and 19 days, respectively.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1 text; claim table): “Cuts how often that group was spent” and “would lower how often that group was spent” can read as claims about the frequency of spending events. The FAQ uses that shorthand after the page defines the measure. In a standalone post, the 47% bound needs to identify value turnover: bitcoin spent relative to the amount held, with both spending and holdings removed for the 10,000+ BTC coins.  
  Fix: Replace the shorthand with “Take them out, with both their spending and the bitcoin they held, and the spending rate for coins of 100 BTC or more in 2020–22 falls by at most 47%.” Define the spending rate as “bitcoin spent per year relative to average stock.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1 text): “By at most 47%, short of the half we set as the bar” gives the ceiling but leaves the purpose of the threshold unstated. It also leaves readers to infer that the data do not establish a minimum reduction.  
  Fix: Say that half was “the bar for saying the busy period rested on them” and that “the data set no floor on the cut.”
- **F4** (major, rule 2, Bluesky, Nostr and X, part 1 text): “The bitcoin spent” uses the study’s accounting term without saying that own-wallet transfers count. The post does not claim to measure payments or people, but the distinction would help readers interpret the spending share.  
  Fix: Add “Coins, not people; transfers between one owner's wallets count.”
- **F5** (major, rule 5, Bluesky, Nostr and X, part 1 chart material): The supplied caption-like text starts “Columns: share of all spending” and gives units and periods, but omits the chart’s source credit. The rendered chart was not supplied.  
  Fix: Retain the published caption “The very largest coins: a burst of quick re-spending” and the credit “Source: The Economic Node.”
- **F6** (minor, rule 0, X, part 1 image): The supplied image alt indicates a chart attachment, but the house format for X is text only.  
  Fix: Remove the chart attachment from X and keep the corrected finding in the post text.

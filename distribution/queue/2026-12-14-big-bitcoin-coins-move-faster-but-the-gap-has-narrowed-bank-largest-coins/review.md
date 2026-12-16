# Outside review of 2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-largest-coins

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.07.

Block publication: the alt text reports 2026 figures that the published methods explicitly exclude, and the post describes a value-turnover bound as spending frequency without naming the denominator. Check the attached chart against the published methods before approval.

## Findings

- **F1** (critical, rule 4, Bluesky, Nostr and X part 1 image alt): The alt text gives '22% in 2026 to December 8' and a mean age of '11 days'. Those figures appear in study.json's chart alt, but the published methods explicitly say the 10,000+ BTC figures were not aligned to the December 8 cutoff and that the page shows no 2026 share or age for those coins.  
  Fix: Remove the 2026 figures from the alt text and from the chart if shown. Retain '5% (2014–19), 54% (2020–22), 14% (2023–25); coin-weighted mean age at spending 31, 0.7 and 19 days.'
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1; claim table): 'Cuts how often that group was spent' and 'would lower how often that group was spent' can read as a reduction in the number or frequency of spends. The 47% bounds the change in bitcoin spent per year relative to average holdings, after removing both the spending and the holdings of the 10,000+ BTC coins. It is an upper bound, not an observed reduction or evidence that any reduction is guaranteed.  
  Fix: Use 'spending rate for coins of 100 BTC or more in 2020–22, for the amount held' in place of 'how often that group was spent'. Specify 'with both their spending and the bitcoin they held' and retain 'at most 47%'. If stating the direction of the change, add 'Our records can't put a floor under the cut either.'
- **F3** (major, rule 2, Bluesky, Nostr and X part 1): 'Bitcoin spent' can suggest payments. The text refers to coins rather than people, but does not tell a standalone reader that the measure includes transfers between the same owner's wallets.  
  Fix: Add 'Coins, not people; transfers between one owner's wallets count.'
- **F4** (major, rule 5, Bluesky and Nostr part 1 image alt): 'Share of all spending' does not explicitly say that the columns measure a share of bitcoin value rather than a share of spending events. The supplied alt text also omits the chart's source credit.  
  Fix: Use 'the share of all bitcoin spent from coins of 100 BTC or more that came from coins of 10,000 BTC or more' and retain 'Source: The Economic Node. Coins, not people.'
- **F5** (minor, rule 0, X part 1 image alt): The supplied 'Columns: share of all spending' alt text indicates a chart attachment for a text-only X version.  
  Fix: Omit the chart and its alt text on X.

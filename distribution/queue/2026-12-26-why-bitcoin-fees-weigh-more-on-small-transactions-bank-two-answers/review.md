# Outside review of 2026-12-26-why-bitcoin-fees-weigh-more-on-small-transactions-bank-two-answers

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 6 posts on the same source).

Block until the 72% figure is tied to the ten-year mean fitted relationship in the full eligible analysis. The 3.8 and 4.0 space ratios are correct, but the comparison should not read as an exact breakdown of the fee gap.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1 and image alt): “Mostly a higher bid per byte (about 72%)” does not identify what the percentage is of, the years averaged, or the population. The chart's “all transactions” does not establish that these are the eligible transactions in the study, with data-carrying transactions retained. The 72% is not a share of fees or a result for either population indiscriminately.  
  Fix: Use “Averaged over the ten years, the fee rate accounts for about 72% of the elasticity.” Identify this as “the fitted relationship” on “nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample, 2017 to December 6, 2026,” counting data-carrying transactions.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1): The post switches populations for “3.8 times the space (4.0 without data-carrying)” but does not say that the rate result also changes when those transactions are excluded. “Mostly” becomes a much narrower result in that series.  
  Fix: Add “Without data-carrying transactions, the rate accounts for about 55% of the elasticity rather than 72%, and was the larger part in only 5 of 10 years.”
- **F3** (major, rule 3, Bluesky, Nostr and X, part 1): “Mostly size: about 3.8 times the space” gives the space ratio but not the fee gap it is compared with. Next to the fitted breakdown, it can make the large–small comparison sound like a second exact breakdown.  
  Fix: Give both ratios: “the average transaction of $10,000 or more took about 4.0 times as much space and paid about 5.7 times the fee of the average transaction under $100 (counting all transactions: 3.8 and 6.7 times).” Add “This is a comparison, not an exact breakdown.”
- **F4** (minor, rule 0, Bluesky, Nostr and X, part 1): “Bid per byte” leaves out the measurement term used in the study, and the alt text introduces “elasticity” without explaining it.  
  Fix: Use “bid per virtual byte of block space” and gloss elasticity as “the percentage rise in the fee for a 1% rise in value.”
- **F5** (major, rule 5, Bluesky and Nostr, part 1 chart): “Stacked bar chart, 2017 to 2026” gives the takeaway but does not state the December 6 cutoff, explain the slope units, or give the chart source credit.  
  Fix: Retain “Each year’s elasticity split into its size part and its fee-rate part,” gloss elasticity as “the percentage rise in the fee for a 1% rise in value,” and retain the source line beginning “Source: The Economic Node” and ending “2017 to December 6, 2026 (run of December 14, 2026).”
- **F6** (major, rule 4, Claim table): The support for “large took about 4.0 times the space” checks the data-excluded figure but leaves the posted 3.8 figure untraced and omits the averaging basis.  
  Fix: Include “averaging the ten years equally (on a logarithmic scale)” and the source's parenthetical “(counting all transactions: 3.8 and 6.7 times).”
- **F7** (minor, rule 0, X, part 1 image): The supplied “image alt” indicates an attachment on a text-only channel.  
  Fix: Remove the attachment and its alt text; keep the distinction between the fitted relationship and the large–small comparison in the post text.

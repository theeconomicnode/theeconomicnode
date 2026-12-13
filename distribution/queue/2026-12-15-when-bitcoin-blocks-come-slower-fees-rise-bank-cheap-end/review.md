# Outside review of 2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-bank-cheap-end

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.02 (one call shared by 7 posts on the same source).

Block publication: Bluesky and Nostr omit the years to which the estimates apply, and all three versions say “fees” where the study measured fee rates.

## Findings

- **F1** (critical, rule 2, Bluesky and Nostr, part 1): “When bitcoin blocks came 10% slower” gives the 79% and 16% estimates without their 2016–2024 test window. The study reports 2025–26 separately, with a different result at the median.  
  Fix: Add “From 2016 to 2024” to the opening sentence.
- **F2** (critical, rule 4, Bluesky, Nostr and X, part 1): “Fees at the cheap end were about 79% higher” can be read as a change in the total fees transactions paid. The estimates describe fee rates per unit of block space at three points of the market, not total fees or changes in what individual transactions paid.  
  Fix: Use “fee rates” rather than “fees”. Identify the cheap end as “the fee rate paid for the cheapest tenth of each block's space” and the dear end as “the fee rate for the dearest tenth”.
- **F3** (major, rule 3, Bluesky, Nostr and X, part 1): “Cheapest transactions lose out first” followed by “Miners holding back space would hit them first too” gives two explanations without saying that the measured pattern cannot distinguish them. The study measured fee rates inside blocks, not which transactions were pushed out or why.  
  Fix: Add “this pattern does not tell us whether ordinary competition or something else is at work”.
- **F4** (major, rule 4, Bluesky, Nostr and X, part 1): “10% slower” does not specify that the change is in blocks per day, rather than in the time between blocks. The quoted estimates are for 10% fewer blocks per day.  
  Fix: Add “(10% fewer a day)” after “10% slower”.
- **F5** (major, rule 5, Bluesky and Nostr, part 1 chart and alt text): “Dot chart with 95% intervals” gives the response units and estimates, but the supplied chart description does not carry the date range or chart source.  
  Fix: Retain “The cheap end of the fee market moves most”, “Change in fee rate for each 1% more blocks per day, at three points of the fee market, 2016–2024”, and the source credit to The Economic Node’s per-block statistics from its own full node.
- **F6** (minor, rule 0, X, part 1 image attachment): “Dot chart with 95% intervals” is supplied as image alt text for a version that must be text only.  
  Fix: Remove the chart and its alt text from X; keep the finding in the post text.

# Outside review of 2026-12-26-why-bitcoin-fees-weigh-more-on-small-transactions-bank-small-group

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 6 posts on the same source).

Block until the Bluesky and Nostr copy distinguishes the range from a rise, and the chart descriptions no longer claim that every eligible transaction was counted. The full-count percentages themselves are correct.

## Findings

- **F1** (critical, rule 4, Bluesky and Nostr, part 1): After “rose from 29.8% in 2023 to 56.8% in 2026,” the parallel “Without data-carrying: 23.5% to 26.7%” reads as another rise between those years. The excluded series was 26.7% in 2023 and 25.9% in 2026; 23.5% to 26.7% is the range across the four years.  
  Fix: Use “Leaving data-carrying transactions out of both the small group and the total, the share from 2023 to 2026 stayed between 23.5% and 26.7%.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1 image alt): “Counting every eligible transaction” explicitly includes a population wider than the chart measured: it leaves out the 1-in-100 exploration sample.  
  Fix: Identify the population as “nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample.” Use “counting everything” for the series that retains transactions matching the data-carrying patterns.
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1): “Data-carrying traffic” does not tell readers that the split is based on detected patterns, not a determination of what a transaction was for.  
  Fix: Use “transactions that match data-carrying patterns” when introducing the two counts.
- **F4** (minor, rule 0, X, part 1): “Who counts as a ‘small’ Bitcoin transaction” uses a word for people and suggests the definition changes. The $100 threshold stays fixed; the measured share changes.  
  Fix: Lead with “Transactions under $100 as a share of all transactions, counting everything and excluding data-carrying transactions.”
- **F5** (major, rule 5, Bluesky and Nostr, part 1 chart): “Line chart … on our full node” gives the metric, period and takeaway, but the supplied chart description does not give the published source credit.  
  Fix: Retain the study caption and its credit: “Source: The Economic Node, nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample, 2017 to December 6, 2026 (run of December 14, 2026).”
- **F6** (minor, rule 0, X, part 1 image): The supplied “image alt” indicates an attachment on a text-only channel.  
  Fix: Remove the attachment and its alt text; keep the figures in the post text.

# Outside review of 2026-12-17-why-bitcoin-fees-weigh-more-on-small-transactions-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 5 posts on the same source).

Block as written. The figures are supported, but part 1 makes a fitted annual relationship read like a result for individual transactions, and part 2 drops the measured population for the earlier comparison.

## Findings

- **F1** (critical, rule 3, Bluesky, Nostr and X, part 1): “For nearly every eligible transaction … 100 times the value went with 1.5 to 4.3 times the fee” makes the range sound as though it describes individual transactions. It is what the annual fitted estimates imply, not a comparison between particular transactions.  
  Fix: Use “On these estimates, a 100-fold increase in transaction value was associated with only a 1.5- to 4.3-fold increase in the fee.” Keep the population and date range as the basis of the estimates, not as a qualifier on individual transactions.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 2): “In every year 2012–2025 transactions under $100 gave up a far larger share” starts a separate comparison without saying that it covers eligible transactions measured in version 1. Part 1's population applies to a different run and period.  
  Fix: Introduce the comparison with “Our first version of this study measured every eligible transaction from 2012 to 2025, grouped by its dollar value”. For the 2021 comparison, retain “at least 1% of their value in fees”.
- **F3** (major, rule 2, Bluesky, Nostr and X, parts 1–3): “The value a transaction moves” and “their value” do not say what the study counts. “Transactions, not people or purchases” is a useful caveat, but it does not explain that the recorded value can include change returned to the sender.  
  Fix: Add to part 3: “The value we measure is the total of a transaction’s outputs, which can include change and several payments, so it is not the amount of any one payment.”
- **F4** (major, rule 3, Bluesky, Nostr and X, part 3): “2026’s 0.32 counts all transactions” does not name the measure and can be read more broadly than the full-count series introduced earlier. The contrast is between two sets within the study, not between all Bitcoin transactions and a subset.  
  Fix: Use “The 2026 elasticity in the main series, 0.32” and gloss elasticity as “the percentage rise in the fee for a 1% rise in value”. Keep “That is a contrast between two sets of transactions, not a measured cause.”
- **F5** (major, rule 5, Bluesky, Nostr and X, parts 1 and 2 image alt): The descriptions beginning “Dot chart” and “Line chart” give dates and meaningful descriptions but omit source credits. In the dot-chart alt, “all eligible transactions between 0.08 and 0.32” also makes the range sound like transaction-level values rather than annual estimates.  
  Fix: Use “each dot is one year” and “in the main series between 0.08 (2017) and 0.32 (2026)”. Retain the separate source lines: “Source: The Economic Node, nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample, 2017 to December 6, 2026” and “Source: The Economic Node, main run of December 10, 2026.”
- **F6** (minor, rule 0, X, parts 1 and 2 images): The supplied “image alt” entries indicate images in a version that should be text only.  
  Fix: Remove the X images and their alt text; retain the findings in the thread text.

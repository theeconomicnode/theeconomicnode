# Outside review of 2026-12-26-why-bitcoin-fees-weigh-more-on-small-transactions-bank-small-group

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 5 posts on the same source).

Block as written. Bluesky and Nostr make a four-year range read like a change between two endpoints, and the alt text overstates which transactions were counted.

## Findings

- **F1** (critical, rule 4, Bluesky and Nostr, part 1): “Without data-carrying: 23.5% to 26.7%” follows a 2023-to-2026 comparison and reads as another pair of endpoints. The data-excluded share was 26.7% in 2023 and 25.9% in 2026; 23.5% was the 2024 low.  
  Fix: Use: “Leaving data-carrying transactions out of both the small group and the total, the share from 2023 to 2026 stayed between 23.5% and 26.7%.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1 image alt; claim table): “Counting every eligible transaction” and “counting all” overstate the population. The full series retains transactions matching data-carrying patterns, but it still excludes the exploration sample.  
  Fix: State the population as “nearly every eligible transaction on our own full node outside the 1-in-100 exploration sample”; use “counting everything” only within that population.
- **F3** (minor, rule 0, X, part 1 opening): “Who counts as a ‘small’ Bitcoin transaction” sounds as though the definition of small changes. The cutoff stays at under $100; what changes is the share when the counted population changes.  
  Fix: Use the chart heading: “Data-carrying traffic swells the small group.”
- **F4** (major, rule 3, Bluesky, Nostr and X, part 1 and image alt): “Without data-carrying” and “excluding data-carrying transactions” give the result without stating that the exclusion is pattern-based and applies to both the numerator and the denominator. The gap is not a measure of how many transactions carry data.  
  Fix: Use “leaves out transactions with data patterns from both the small group and the total”.
- **F5** (minor, rule 0, X, part 1 image): The supplied “image alt” indicates an image in a version that should be text only.  
  Fix: Remove the X image and its alt text; retain the finding in the post text.

# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Not ready to publish: the opening needs the study’s population and day definitions, and the chart alt text needs the address comparison’s scope.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Among Bitcoin transactions (leaving out …)” presents the two listed exclusions as the population boundary. The study also excludes mining-reward transactions and observes only confirmed transactions.  
  Fix: Say “Among confirmed Bitcoin transactions, leaving out mining-reward transactions, ones flagged as recording data such as images, and a 1-in-100 sample”.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1): “Quiet days” and “fee-spike days” have specific comparative meanings that are not explained where they first appear. Part 3 explains quiet days only vaguely, and never defines spike days. Quiet does not necessarily mean cheap or uncongested.  
  Fix: In part 1, explain: “Quiet means the day’s typical fee rate was less than 1.5 times the average of the previous 30 days’ typical rates; fee-spike means at least 3 times that average.”
- **F3** (critical, rule 2, Bluesky, Nostr and X, part 1 image alt): “Older vs newer address type” gives both address ratios without saying they apply to transactions spending one coin and creating one or two. Part 2 supplies this scope for the quiet-day result, but the first part and chart alt can suggest a broader comparison; the relationship reverses for some other transaction shapes.  
  Fix: Add to both address comparisons: “among transactions spending one coin and creating one or two”.
- **F4** (major, rule 2, Bluesky, Nostr and X, part 3): “The bar for far above differs between the two comparisons, and rises when fees are more spread out” does not make clear that the spread-based bar applies to the quiet-versus-spike comparison, not the address comparison.  
  Fix: Say: “The bar for far above differs between the two comparisons. For quiet versus fee-spike days, it rises when fees are more spread out, which can lower the share counted.”
- **F5** (minor, rule 9, X, part 1 image): An image and alt text are supplied for X, but the house rule says X posts are text only.  
  Fix: Remove the image and alt text from the X version.

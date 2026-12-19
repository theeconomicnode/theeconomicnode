# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.05.

Do not publish yet. The opening broadens the measured population and misstates the quiet-day definition; the first chart’s address comparisons also need their transaction scope.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Among confirmed Bitcoin transactions” presents the 2.3-times result as applying to all confirmed transactions. The study excludes transactions identified by an approximate inscription rule, mining-reward transactions and the discovery sample. Part 2 gives exclusions, but the opening makes the broader claim on its own.  
  Fix: Identify the measured population in part 1: confirmed transactions excluding mining-reward transactions, transactions identified by an approximate rule as recording data, and the 1-in-100 discovery sample.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1): “Quiet: typical fee rate low against the previous month” implies the rate was below the previous month’s average. Quiet days also include rates above that average, up to less than 1.5 times it.  
  Fix: Define quiet as less than 1.5 times the average of the previous 30 daily typical rates, and spike as at least 3 times that average.
- **F3** (critical, rule 2, Bluesky, Nostr and X, part 1 image alt): “Older vs newer address type” gives both the 1.99 and 0.87 ratios without saying they cover transactions spending one coin and creating one or two outputs. The address-type result differs by transaction shape; for transactions combining several coins into one, the direction reverses. Part 3 qualifies the quiet-day result but not the rising-day figure.  
  Fix: Add the one-coin-in, one-or-two-out scope to the first chart’s caption and alt text.
- **F4** (major, rule 2, Bluesky, Nostr and X, part 1 image alt): The rising-day point estimate, “0.87 times (0.68 to 1.16),” is presented without explaining that its range includes no difference. Readers may take the point estimate as an established difference.  
  Fix: Add: “On rising-fee days the data cannot tell them apart.”
- **F5** (major, rule 1, Bluesky, Nostr and X, part 3): “The oldest address kind” is broader than the source’s “oldest common kind.” The source does not establish that it is the oldest address kind of all.  
  Fix: Use “the oldest common kind of address.”
- **F6** (minor, rule 9, X, parts 1 and 3): The X version includes image alt text for two charts, although the house rule makes X posts text only.  
  Fix: Remove the chart attachments and their alt text from X.
- **F7** (minor, rule 0, Bluesky, Nostr and X, thread): The thread reports the comparisons but does not explain their economic interest or what the chain cannot tell about a high fee.  
  Fix: Add: “Fees are often set by software. The chain does not record why a fee was chosen.”

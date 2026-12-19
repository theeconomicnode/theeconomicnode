# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Publication is blocked because the opening misdefines quiet days. The comparison also needs a clearer explanation of how its changing threshold affects the result.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Quiet days (typical rate near its recent average)” misstates the study’s classification. Quiet days also include days when the typical rate is far below its recent average.  
  Fix: Define quiet days as days when the typical rate was below 1.5 times its average over the previous 30 days.
- **F2** (major, rule 10, Bluesky, Nostr and X, part 1): “A bar allowing for how spread out fees were” does not explain that a wider fee spread raises the bar and can lower the share counted. The study did not test a common bar across days.  
  Fix: Add: “On days when fees vary more, the bar is higher, which can lower the share counted. The study did not compare the days using a common bar.”
- **F3** (minor, rule 0, Bluesky, Nostr and X, part 2): “At least ten times the typical rate, by a minimum gap” leaves the minimum gap unclear.  
  Fix: Say the rate was at least ten times the typical rate and at least 10 sats per unit of space above it.
- **F4** (minor, rule 0, Bluesky, Nostr and X, thread): The thread reports the comparisons but does not explain why they matter or what the chain cannot reveal about the fees.  
  Fix: Add: “Fees are often set by software. The chain records fees, not reasons.”
- **F5** (minor, rule 9, X, part 1 image): The X version includes an image with alt text, but X posts are text only under the house rule.  
  Fix: Remove the image from the X version and retain the finding in the text.

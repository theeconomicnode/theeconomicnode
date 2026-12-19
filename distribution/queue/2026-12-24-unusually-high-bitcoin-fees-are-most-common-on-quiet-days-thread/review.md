# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Critical revision needed: the thread does not clearly distinguish the two yardsticks used for unusually high fees. The chart’s retained details also need checking.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, parts 1–2): Part 1 describes a bar that “rises when fees are more spread out,” while part 2 uses “at least ten times the typical rate.” It does not say these are different yardsticks, making the two ratios look directly comparable as measures of the same fees.  
  Fix: Say: “The two comparisons use different yardsticks for ‘far above’: the quiet-versus-spike comparison allows for how spread out each day’s fees were, and the address comparison uses a fixed ten-times rule and a minimum gap.”
- **F2** (major, rule 10, Bluesky, Nostr and X, part 1): “The bar rises when fees are more spread out” does not explain that a higher cutoff can itself lower the measured share. The study did not run a common-cutoff sensitivity check.  
  Fix: For human review, add: “A higher or wider range raises the cutoff and can lower the measured share. A common-cutoff sensitivity was not run.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1): “2022 to 2026” does not show that the final year ends on December 6.  
  Fix: Change it to “2022 to December 6, 2026.”
- **F4** (minor, rule 0, Bluesky, Nostr and X, thread): The thread reports the comparisons but gives no interpretation or economic tension.  
  Fix: Add: “Fees are often set by software. The chain does not record why a fee was chosen.”
- **F5** (minor, rule 9, X, part 1 image): An image is indicated by the X image alt text, but X posts are text only by house rule.  
  Fix: Remove the image from X and keep the text-only thread.

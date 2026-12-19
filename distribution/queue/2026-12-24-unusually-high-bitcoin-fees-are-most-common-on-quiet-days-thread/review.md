# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Blocks publication: the opening does not explain the study’s special meaning of quiet days, and the first chart’s alt text omits the population for the address comparison. Other qualifications and presentation need attention.

## Findings

- **F1** (critical, rule 8, Bluesky, Nostr and X, part 1): The opening uses “quiet days” and “fee-spike days” without explaining that these are classifications relative to the previous month. The explanation comes only in part 2.  
  Fix: In part 1, explain that quiet days had a typical fee rate below 1.5 times its average over the previous 30 days, while fee-spike days had a rate at least 3 times that average.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1 image alt text): “Older vs newer address type on quiet days: 1.99 times” omits that the address comparisons cover transactions spending one coin and creating one or two. Presented in the standalone opening, it can be read as applying to transactions generally; the gap reverses for one other transaction shape.  
  Fix: Add that both address-type comparisons are for transactions spending one coin and creating one or two.
- **F3** (critical, rule 8, Bluesky, Nostr and X, part 3): “The oldest common kind of address” uses an unexplained Bitcoin term needed to understand the comparison.  
  Fix: Explain at first use that each separately spendable piece of bitcoin sits at an address, and that address types were introduced over the years.
- **F4** (major, rule 2, Bluesky, Nostr and X, part 1): “Leaving out ... ones recording data such as images” presents the inscription exclusion as exact. The study uses an approximate technical rule that can misclassify transactions in either direction.  
  Fix: Say that an approximate technical rule was used to leave out transactions recording data such as images.
- **F5** (minor, rule 0, Bluesky, Nostr and X, thread): The thread gives findings and measurement details but does not explain why the comparison is interesting.  
  Fix: Add that a fee setting chosen once can be ordinary on a busy day but far above typical on a quiet day, while the chain cannot show why a particular fee was chosen.
- **F6** (minor, rule 0, X, parts 1 and 3): The supplied X version includes image alt text for two charts, but the house rule says X posts are text only.  
  Fix: Remove the chart attachments and alt text from X.

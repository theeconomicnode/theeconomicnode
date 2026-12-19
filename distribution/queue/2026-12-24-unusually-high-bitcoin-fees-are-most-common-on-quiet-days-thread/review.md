# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.05.

Not ready for publication. The opening and chart need clearer population limits, and the address comparison needs a plain-language definition.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): The standalone opening presents the 2.3-times comparison as applying to Bitcoin "transactions" generally. The material exclusions appear only in part 3.  
  Fix: In part 1, restrict the finding to confirmed transactions outside the 1-in-100 sample and transactions flagged by the approximate rule for data such as images.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1 image alt): "Older vs newer address type on quiet days: 1.99 times" does not identify the transaction shape measured. The ratio is not for transactions of every shape; the comparison reverses for transactions combining many coins into one.  
  Fix: Identify both address comparisons as transactions spending one coin and creating one or two, in the alt text and chart caption.
- **F3** (critical, rule 0, Bluesky, Nostr and X, part 2): "The oldest common type of address" uses a Bitcoin term without explaining what an address is.  
  Fix: Explain at first use that each coin sits at an address of a particular type.
- **F4** (major, rule 2, Bluesky, Nostr and X, part 1): "Typical rate not far above its recent average" leaves the comparison period and the distinction from a fee-spike day imprecise.  
  Fix: Say that quiet days had a typical rate less than 1.5 times its average over the previous 30 days; fee-spike days had a rate at least 3 times that average.
- **F5** (major, rule 2, Bluesky, Nostr and X, part 2): "At least ten times the typical rate, by a minimum gap" does not say what the minimum gap is or what it is measured against.  
  Fix: Say the rate was at least 10 times the day's typical rate and at least 10 sats per unit of space above it.
- **F6** (major, rule 10, Bluesky, Nostr and X, part 1 and image alt): The post says "the bar rises when fees are more spread out" but does not say that a wider spread can lower the measured share. This matters to the quiet-versus-spike comparison.  
  Fix: Add that a wider range raises the cutoff and can lower the measured share; a common-cutoff sensitivity was not run.
- **F7** (major, rule 10, Bluesky, Nostr and X, part 1 image alt): The rising-fee-day ratio is shown as "0.87 times (0.68 to 1.16)" without explaining that its range includes no difference.  
  Fix: Add that the data are compatible with equal rates on rising-fee days, not evidence that the rates were equal.
- **F8** (minor, rule 0, Bluesky, Nostr and X, thread): The thread reports the comparisons but does not explain why the pattern is interesting.  
  Fix: Add: "A fee that does not follow the market looks ordinary when space is dear. It looks far above typical when space is cheap."

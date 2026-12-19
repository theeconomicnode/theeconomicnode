# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Blocks publication: the address comparison omits part of the study’s definition of an unusually high fee. The thread also needs a text-only X version.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 2): “Paid at least ten times the typical rate about twice as often” applies the 1.99 ratio to a broader group than the study measured. The study also required the rate to be at least 10 sats per unit of space above the typical rate.  
  Fix: Say “paid a rate at least ten times the typical rate and at least 10 sats per unit of space above it about twice as often.”
- **F2** (major, rule 10, Bluesky, Nostr and X part 1): “Allowing for how spread out its fees were” does not explain that a wider spread raises the cutoff and can lower the measured share. This matters to interpreting the quiet-versus-spike comparison; the study did not run a common-cutoff sensitivity.  
  Fix: Add that busy days vary more, a wider spread raises the cutoff and can lower the measured share, and a common-cutoff sensitivity was not run.
- **F3** (major, rule 10, Bluesky, Nostr and X thread): The thread gives exclusions but omits the study’s central limit on interpretation: the chain cannot show why a fee was chosen or whether a high fee was a mistake.  
  Fix: Add: “The chain records fees, not reasons. Paying far above the typical rate is not necessarily a mistake.”
- **F4** (minor, rule 0, Bluesky, Nostr and X thread): The thread lists comparisons and exclusions without explaining why the finding is interesting.  
  Fix: Add the study’s possible mechanism: “A setting chosen once can be ordinary on a busy day but many times the going rate on a quiet one.”
- **F5** (minor, rule 5, Bluesky, Nostr and X part 1 image alt): The alt text gives the ratios but does not say they compare shares of transactions paying unusually high fees, or give the source and date range.  
  Fix: Add that the dots compare shares of transactions paying a fee far above the day’s typical rate, from 2022 to December 6, 2026; source: The Economic Node.
- **F6** (minor, rule 9, X part 1 image): An image is supplied for X, but the house rule says X posts are text only.  
  Fix: Remove the image from the X version.

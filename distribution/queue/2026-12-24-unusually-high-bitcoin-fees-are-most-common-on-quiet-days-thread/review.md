# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Blocks publication: the thread leaves a fee-rate term unexplained and misstates the address comparison’s fee threshold. The chart’s rising-day comparison also needs its population identified.

## Findings

- **F1** (critical, rule 0, Bluesky, Nostr and X, part 1): “Fee rate” is used without explaining that it measures the fee relative to the space a transaction takes up.  
  Fix: At first use, explain it as “the fee per unit of space a transaction takes up.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 2): “Paid ten times the typical rate or more about twice as often” omits the second requirement: the rate also had to be at least 10 sats per unit of space above the typical rate. The stated ratio does not apply to every transaction meeting the ten-times rule alone.  
  Fix: Say the rate was “at least ten times the day’s typical rate and at least 10 sats per unit of space above it.”
- **F3** (critical, rule 0, Bluesky, Nostr and X, part 2): “The oldest common kind of address” introduces a Bitcoin term without explaining what an address is.  
  Fix: Explain at first use that each separate piece of bitcoin “sits at an address of a particular type.”
- **F4** (critical, rule 2, Bluesky, Nostr and X, part 1 image alt text): “Older vs newer address type on rising-fee days: 0.87 times” does not identify the restricted transaction population. Part 2 supplies that scope for the quiet-day comparison, but not for the rising-day figure.  
  Fix: Identify both address comparisons as transactions spending one coin and creating one or two. Add that the rising-day range includes 1, so the data cannot tell the types apart.
- **F5** (major, rule 10, Bluesky, Nostr and X, part 1): “Allowing for how spread out its fees were” does not say that a wider spread raises the bar for counting a fee and can lower the measured share. The study did not run a comparison using a common cutoff.  
  Fix: For human approval, add: “The bar was higher when fees were more spread out, which can lower the measured share. A comparison using the same bar was not run.”
- **F6** (minor, rule 0, X, part 1 image): The X version includes an image, but the house rule says X posts are text only.  
  Fix: Remove the image and its alt text from X.

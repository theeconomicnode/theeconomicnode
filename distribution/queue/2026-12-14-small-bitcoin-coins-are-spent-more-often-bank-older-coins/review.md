# Outside review of 2026-12-14-small-bitcoin-coins-are-spent-more-often-bank-older-coins

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.04 (one call shared by 2 posts on the same source).

Block until the claim table names the measured population. The platform copy gives the right denominator for the 21% and 39% figures, but should state the effect of ageing as a conditional comparison.

## Findings

- **F1** (critical, rule 2, Claim table): “Coins 4+ years old held about 21% of bitcoin in 2016 and 39% in 2025” expands the denominator to all bitcoin. The article uses similar shorthand, but the definitions and study.json identify the denominator as the value of outputs of 1,000 sats or more existing at each quarter’s start. The platform copy already preserves that scope.  
  Fix: Use the study.json wording “outputs four or more years old held 21% of its value in 2016 and 39% in 2025”, with “its” referring to the “existing stock of outputs at each quarter start” of “1,000 sats or more”.
- **F2** (major, rule 3, Bluesky, Nostr and X part 1): “So less moves even at unchanged rates by age” and “so less moves even if each age is spent as often as before” point to the right mechanism, but the present tense blurs the observed slowdown with the ageing-only comparison. The study held spending rates at their 2013–16 values for that comparison; it did not find that rates actually stayed unchanged or settle how much ageing explains.  
  Fix: Use the conditional from the page: “suppose coins of each age had kept being spent exactly as often as in 2013–16, and only their ages had changed. Then the yearly rate would have fallen”.
- **F3** (major, rule 5, Bluesky, Nostr and X part 1 chart presentation): The supplied chart text gives the measure and a useful description, but has no source credit. “2012 to 2026” also leaves out that 2026 is partial.  
  Fix: Retain the description and add the published chart text “2026 is to December 9, a partial year” and “Source: The Economic Node. Existing coins only; coins, not people.”
- **F4** (minor, rule 0, Bluesky, Nostr and X part 1): “Coins” and “sats” are not glossed. A newcomer may not know that the chart ages separate pieces of bitcoin, not people’s balances or holding periods.  
  Fix: Use the page’s first-use glosses: “separate pieces, here called coins” and “a sat is a hundred-millionth of a bitcoin”.
- **F5** (minor, rule 0, X part 1 image alt): The supplied “Stacked area chart” alt text indicates an image for a text-only X version.  
  Fix: Remove the X image and its alt text; keep the finding in the post text.
- **F6** (note, rule 10, Publication approval): The post is scheduled for December 19. The supplied page says “Founder approval to publish Pending”, while the dated study.json changelog says “approved by the founder”.  
  Fix: Confirm which approval status is current before release.

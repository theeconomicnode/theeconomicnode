# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

The figures, periods and pricing caveat match the study. Publication is blocked because the text and card descriptions give a broader eligibility rule than the study used.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1; Bluesky and Nostr image alt): “Outputs of 1,000 sats or more worth under $100 in simple transactions” does not exclude OP_RETURN or coinbase outputs. The reported shares apply only to counted outputs, with dollar size determined at the daily close.  
  Fix: Add “not OP_RETURN, not coinbase” after “1,000 sats or more” and “at the daily close” after “under $100”.
- **F2** (major, rule 4, Bluesky, Nostr and X part 1; Bluesky and Nostr image alt): “Averaged 21.5% in 2015–19 and 6.7% in 2022–26” gives the approved figures but leaves open whether they are means of yearly shares or shares of all outputs pooled within each period.  
  Fix: Add “The period figure is the mean of the yearly shares.”
- **F3** (minor, rule 8, Bluesky, Nostr and X part 1; Bluesky and Nostr image alt): “Round to 1,000 sats” can be read as rounding to the nearest thousand rather than counting amounts already on that grid.  
  Fix: Replace “the share round to 1,000 sats” with “the share that are exact multiples of 1,000 sats”.
- **F4** (minor, rule 7, Bluesky, Nostr and X, both parts): All three platforms use the same two-part copy, from “21.5% → 6.7%” through “No result here shows that goods or services are priced in dollars, or in bitcoin.”  
  Fix: Keep the figures and pricing caveat. In Nostr part 2, replace “These numbers describe how amounts are written” with “Outputs, not payments. We count coins created by transactions, and change outputs are included.” In X part 2, use “Rounding shows how amounts were written, not what people intended.”

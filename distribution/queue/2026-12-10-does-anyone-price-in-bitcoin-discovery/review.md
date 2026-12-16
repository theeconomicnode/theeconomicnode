# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.06.

No publication-blocking findings. The figures and pricing caveat match the study; clarify how the shares were calculated, update the card’s source version, and keep X text-only.

## Findings

- **F1** (major, rule 5, Bluesky, Nostr and X, part 1 image alt): The source line says “v1.0” but links to the page headed “Study Version 1.1”, which also matches study.json. The page’s own citation still says “Version 1.0”, so the discrepancy is understandable; it does not change the figures.  
  Fix: Replace “v1.0” with “Version 1.1” on the card and in its alt text wherever the card is retained.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1 and image alt): “Worth under $100” leaves out that the study assigns the size class at the daily close and counts outputs only on days with a closing price.  
  Fix: Add “at the day’s close” to the dollar size condition and “on a day with a closing price” to the output eligibility conditions.
- **F3** (major, rule 4, Bluesky, Nostr and X, part 1 and image alt): “The share round to 1,000 sats averaged” gives the correct figures but leaves it unclear whether the study averaged yearly shares or pooled all outputs in each period.  
  Fix: Add the methods wording: “The period figure is the mean of the yearly shares.”
- **F4** (minor, rule 0, Bluesky, Nostr and X, part 1 and image alt): “Outputs of 1,000 sats or more (not OP_RETURN, not coinbase)” puts specialist terms before any plain-language explanation. “Round to 1,000 sats” can also sound as though the researchers rounded the amounts.  
  Fix: Use “exact multiples of 1,000 sats” and gloss the terms on first use: an output is “a coin that a transaction creates”; “one sat is a hundred-millionth of a bitcoin”. Keep the eligibility exclusions.
- **F5** (minor, rule 0, X, part 1 image attachment and alt text): The “Data discovery card” is an image attachment, but the house format for X is text-only.  
  Fix: Remove the card and its alt text from X; retain the finding and caveat in the post text.

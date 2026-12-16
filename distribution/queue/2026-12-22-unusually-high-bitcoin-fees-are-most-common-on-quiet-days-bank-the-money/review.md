# Outside review of 2026-12-22-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-bank-the-money

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 8 posts on the same source).

The dollar figure and benchmark caveat are supported, but the standalone wording makes the measured transaction population too broad. State the exclusions and make the period and denominator explicit.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt; claim table): “Bitcoin fees far above the day's typical rate came to about $106.6 million above that rate” attributes the estimate to all such Bitcoin fees. The numerator excludes transactions caught by the study's inscription rule and the discovery sample; the denominator includes inscriptions.  
  Fix: Specify “non-inscription, non-coinbase transactions” “outside the 1-in-100 discovery sample” for the amount above typical, and “all fees on all days (inscriptions included)” for the denominator.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): Bluesky and Nostr give no period for “$106.6 million” in the post text. X says “2022 to December 2026” without the December cutoff. “About 5% of all fees” could also be clearer about the comparison spanning all days.  
  Fix: Use “2022 to December 6, 2026” and “all fees on all days”.
- **F3** (major, rule 5, Bluesky, Nostr and X chart description): “Column chart of dollars paid above the typical rate” gives the dates and values but does not name the study source or the daily USD conversion.  
  Fix: Retain “Prices: daily USD close (Bitview). Source: The Economic Node.”
- **F4** (minor, rule 0, X image alt): “Column chart” is supplied as alt text for X, whose version is text only.  
  Fix: If an attachment is queued for X, omit the attachment and its alt text there.

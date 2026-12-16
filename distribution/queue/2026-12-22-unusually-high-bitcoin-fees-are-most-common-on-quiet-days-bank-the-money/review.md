# Outside review of 2026-12-22-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-bank-the-money

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 7 posts on the same source).

Block as written. The amount and benchmark caveat are supported, but the text presents the numerator as a total for Bitcoin's far-above-typical fees without identifying the excluded transactions.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “Bitcoin fees far above the day's typical rate came to about $106.6 million above that rate” reads as a total across all such Bitcoin fees on quiet days. The study excluded transactions flagged by its inscription rule and the 1-in-100 exploration sample from that amount.  
  Fix: Keep “far above the day's typical rate” and add that “transactions that record inscriptions” and “a 1-in-100 sample we had used to explore the question first” were left out of the counts.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): After “On quiet days”, “about 5% of all fees” leaves readers to infer that the denominator spans all days and includes inscriptions, unlike the numerator.  
  Fix: Use “about 5% of all fees” and specify “all fees on all days (inscriptions included)”.
- **F3** (major, rule 0, Bluesky, Nostr and X part 1): The $106.6 million total has no date range in the Bluesky and Nostr body. X gives “2022 to December 2026” but does not specify that the last year stops on December 6. The alt, not the body, supplies the exact endpoint.  
  Fix: Put “2022 to December 6, 2026” beside the total.
- **F4** (major, rule 5, Bluesky, Nostr and X image alt): The alt gives the dollar amounts, shares and years but omits the published study and price credits and the denominator's all-days scope.  
  Fix: Add “Prices: daily USD close (Bitview). Source: The Economic Node” and specify “every fee paid in the year, on all days, including inscriptions”; note that the “1-in-100 exploration sample is left out of both”.
- **F5** (minor, rule 0, X image attachment): The supplied X image alt indicates a chart attachment; the house specifies text-only X posts.  
  Fix: Remove the X chart attachment and keep the corrected finding in the post text.

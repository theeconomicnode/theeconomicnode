# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-definition

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.02 (one call shared by 6 posts on the same source).

Hold for the denominator correction. All three 2025 percentages and the reversal between rounding levels match the study.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt; claim table, first claim): “Outputs under $100 in simple transactions, 2025” presents the three percentages as shares of the entire size class in those transactions. The study counted eligible outputs of at least 1,000 sats, which is especially important to the 1,000-sat comparison.  
  Fix: Specify “eligible” outputs “of 1,000 sats or more” in the population label.
- **F2** (major, rule 3, Bluesky, Nostr and X part 1): “Which ‘wins’” and “the answer flips” work for the ordering of the measured rounding shares, not for which currency people price things in. The post gives the ordering but doesn't explicitly mark that limit.  
  Fix: Use “At multiples of 10,000 sats ... dollars lead among small outputs. At multiples of 1,000 sats, bitcoin does.” Add “These numbers describe how amounts are written, not what anything is priced in.”
- **F3** (major, rule 5, Bluesky, Nostr and X image alt): “Bar chart of outputs under $100 in simple transactions in 2025” gives the year and percentages, but the supplied chart material does not give the source credit.  
  Fix: Retain “Source: The Economic Node, main run. Calendar year 2025.”
- **F4** (minor, rule 0, Bluesky, Nostr and X part 1): “Round to 10,000 sats,” “round to 1,000 sats” and “Move the line” are less clear than the alt text. The tests count exact multiples; they don't round the observed amounts.  
  Fix: Use “exact multiples of 10,000 sats” and “multiples of 1,000 sats.” If defining the unit, use “one sat is a hundred-millionth of a bitcoin.”
- **F5** (minor, rule 9, X image alt): The “Bar chart of outputs under $100” alt text indicates an image is planned for a text-only X version.  
  Fix: Keep the three percentages in the X text and remove the image and its alt text.

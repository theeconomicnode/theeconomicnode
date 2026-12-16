# Outside review of 2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-construction

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.06.

Block publication until the post identifies which coins and years the 14-to-5 comparison covers and makes clear that the check measured age at spending, not how often coins were spent. The rounded figures and the factor-of-2 threshold are supported.

## Findings

- **F1** (critical, rule 3, Bluesky, Nostr and X part 1, opening sentence): “Part of the size gap comes from how transactions are built” (X: “Part of bitcoin's coin-size gap comes from how transactions are built”) presents transaction construction as an established explanation of the general size gap. The evidence that follows shows how the age comparison changes when the transaction mix is held fixed. It does not establish a causal effect on how often coins were spent.  
  Fix: Drop the opening sentence. Describe the result as “a separate check on how old coins were when spent (not on how often they were spent)”.
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1, numerical finding; claim table): “Giving every size the same mix of transaction kinds shrinks the gap in age at spending from about 14 times to about 5” leaves both ends of the comparison and the period unstated. The figures compare coins of 1,000–9,999 sats with coins of 100 BTC or more over 2014–2025. The adjusted ratio was 1.98 in 2023–25, so the unqualified statement also makes the result sound more stable over time than it was.  
  Fix: Specify “2014–2025” and that, “holding the mix of transaction kinds fixed”, “coins of 1,000–9,999 sats were” about 5 times “older when spent than coins of 100 BTC or more”, against about 14 times unadjusted.
- **F3** (major, rule 2, Bluesky, Nostr and X part 1, measure): “The gap in age at spending” does not identify the statistic as a comparison of value-weighted means. It can read as a claim about the age of a typical individual coin.  
  Fix: Name the measure as “value-weighted mean age at spending”.
- **F4** (minor, rule 0, Bluesky and Nostr part 1, threshold): “Above our bar of 2” leaves readers to work out that 2 is a ratio and why it was chosen. The X version explains both.  
  Fix: Use “above the factor of 2 we set in advance as the smallest gap that matters”.

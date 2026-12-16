# Outside review of 2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-construction

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.06.

Block publication as written. The rounded figures match the study, but the opening implies an explanation for the turnover gap, and the post does not identify the years or coin sizes behind the age comparison.

## Findings

- **F1** (critical, rule 3, Bluesky, Nostr and X, part 1 opening): “Part of the size gap comes from how transactions are built” (X: “Part of bitcoin's coin-size gap”) presents transaction construction as an explanation for the size gap generally. The figures that follow are from a separate check on age at spending; that check did not recompute turnover, the study’s main measure.  
  Fix: Replace the opening with “A separate check on how old coins were when spent (not on how often they were spent)” and lead into the measured result.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1 numerical finding and claim table): “Giving every size the same mix of transaction kinds shrinks the gap in age at spending from about 14 times to about 5” leaves the comparison and period unstated. The ratio compares the smallest and largest measured bands over 2014–2025. The adjusted ratio was 1.98 in 2023–2025, so the unqualified statement that the gap remained above 2 can mislead about the later period.  
  Fix: “Holding the mix of transaction kinds fixed, coins of 1,000–9,999 sats were 4.78 times older when spent than coins of 100 BTC or more (unadjusted 13.9), 2014–2025.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1 description of the measure): “Age at spending” does not say that the check compares value-weighted mean ages, rather than giving each spent coin equal weight.  
  Fix: Use “value-weighted mean age at spending” for the measure.
- **F4** (major, rule 2, Bluesky, Nostr and X, part 1 use of “spending”): The standalone post does not explain that “spending” means a coin being used up by a transaction, including transfers to the sender’s own wallet or change. It does not explicitly claim these are purchases, but the distinction would help readers interpret the finding.  
  Fix: “A coin counts as spent whenever a transaction uses it up, even if the bitcoin goes to the sender's own wallet or comes back as change.”
- **F5** (minor, rule 0, Bluesky and Nostr, part 1 threshold): “Above our bar of 2” leaves the unit and purpose of the threshold implicit.  
  Fix: “Still above the factor of 2 we set in advance as the smallest gap that matters.”

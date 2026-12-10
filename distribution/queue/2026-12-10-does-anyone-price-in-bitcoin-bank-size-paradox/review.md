# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.07.

Block publication until the dollar-rounding figures are identified as net estimates and the claim table restores the scope of the under-$100 comparison. The posted figures match the study, and the public copy correctly limits the comparison to outputs in simple transactions.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt; claim table): “Dollar-round amounts now edge out,” “0.4% round in dollars” (X: “0.4% in dollars”), and the chart label “round in dollars” leave the dollar figures reading as direct counts. They are net estimates after subtracting the share expected by chance; the sat figures are raw shares. For example, the 2025 under-$100 dollar share is 7.452% before the correction and 3.940% after it.  
  Fix: Use “the estimated share that are round in dollars (net of chance)” for the under-$100 comparison and “round in dollars (net of chance)” for the 0.4% figure and the chart’s dollar series.
- **F2** (critical, rule 2, Claim table, under-$100 support entry): “Among outputs under $100, 2025 and 2026” drops both “in simple transactions” and “so far” from the cited short answer. The support entry thus describes a wider population and period than the result it cites.  
  Fix: Use “Among outputs worth under $100 in simple transactions, in 2025 and 2026 so far, the estimated share that are round in dollars (net of chance) exceeds the share that are exact multiples of 10,000 sats.”
- **F3** (major, rule 2, Bluesky, Nostr and X part 1; claim table, large-output claim): The copy names the 10,000-sat threshold but leaves the reader to infer from the chart that the under-$100 result reverses at 1,000 sats. The claim table also calls the 10.9% figure simply “round in bitcoin,” although the chart reports 12.2% at the finer threshold.  
  Fix: State the small-output qualification beside the comparison: “At 1,000 sats bitcoin rounding still leads.” In the 10.9% claim, use “exact multiples of 10,000 sats.”
- **F4** (major, rule 3, Bluesky, Nostr and X part 1): “Under $100, dollar-round amounts now edge out 10,000-sat ones. Over $10,000 it flips: in 2025” gives an explicit year only for the large-output figure. The attached chart compares both size groups in calendar year 2025.  
  Fix: Use “Small outputs (under $100) in simple transactions, 2025: 3.9% were round in dollars and 2.0% were round to 10,000 sats,” with “net of chance” qualifying the dollar share.
- **F5** (major, rule 10, Bluesky, Nostr and X part 1, size contrast): Flag “Over $10,000 it flips” for human approval. The reversal is measured, but part of the size contrast may come from the test itself. Bluesky and Nostr give no caveat before the link; X’s “The chain shows the difference, not its reason” is accurate but does not identify this measurement issue.  
  Fix: Add after the comparison: “Small outputs can fall below the 10,000-sat grid, large ones never do.”
- **F6** (major, rule 5, Bluesky, Nostr and X chart descriptions): “Bar chart for 2025, simple transactions, by output size” and the values preserve the date and units, but the supplied chart descriptions omit the source credit and do not say that size is valued at the daily close. The artwork itself was not supplied for review.  
  Fix: Retain the values and carry over the caption “Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close” and the credit “Source: The Economic Node, main run. Calendar year 2025; 154.5 million outputs in simple transactions.”
- **F7** (minor, rule 7, Bluesky and Nostr part 1): The two versions repeat the full text verbatim, starting with “In simple transactions, small and large outputs differ.” Both are informative, but the platform versions are not differentiated.  
  Fix: Lead one version with “Large outputs (over $10,000) in simple transactions, 2025” and the other with “Small outputs (under $100) in simple transactions, 2025.”
- **F8** (minor, rule 0, X part 1 image alt): “Bar chart for 2025” indicates a planned image attachment, but the house format for X is text only.  
  Fix: Remove the X chart and alt text. Keep the comparison and its qualification in the post text: “At 1,000 sats bitcoin rounding still leads.”

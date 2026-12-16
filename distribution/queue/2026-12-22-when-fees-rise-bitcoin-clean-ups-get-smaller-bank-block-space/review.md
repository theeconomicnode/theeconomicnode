# Outside review of 2026-12-22-when-fees-rise-bitcoin-clean-ups-get-smaller-bank-block-space

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.01 (one call shared by 9 posts on the same source).

Hold for a unit correction. The space and fee shares match the study, but the fee comparison is per virtual byte, not per byte.

## Findings

- **F1** (critical, rule 4, Bluesky, Nostr and X part 1; claim table): “Paid less per byte” changes the denominator. The study measured transaction space in virtual bytes and does not establish the same comparison per raw byte. “Their share of fees is lower” also leaves the comparator implicit.  
  Fix: Use “Merges' share of fees is lower than their share of space in every era and counting rule” and “on average they paid less per virtual byte.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): “Depending on how merges are counted” is accurate, and “merge-shaped” avoids calling every transaction a clean-up. It would help to explain that the broad count captures other activity, so the range is not an estimate of the minimum and maximum shares of genuine tidying.  
  Fix: Add “The broadest count also includes other activity with many coins in, so the bars are shares under narrower and broader counting rules, not bounds on genuine tidying.”
- **F3** (major, rule 5, Bluesky and Nostr part 1 image alt): “Range bars by era” gives the right percentages, but does not credit the source, specify that space is measured in virtual bytes, or explain what the ends and central marks represent. The final era label does not give the December 13, 2026 cutoff.  
  Fix: Add “Share of the space used by transactions (in virtual bytes) and of fees paid that went to merge-shaped transactions, from the strictest counting rule to the broadest”, “The tick is the middle estimate”, and “Source: The Economic Node”. Give the period as “January 1, 2015 to December 13, 2026” and keep the listed values.
- **F4** (minor, rule 0, X part 1 image alt): The X package includes “Range bars by era” as image alt even though X is text only. The X copy should not rely on the image to supply the study period.  
  Fix: Keep X text only and put “January 1, 2015 to December 13, 2026” in the text.

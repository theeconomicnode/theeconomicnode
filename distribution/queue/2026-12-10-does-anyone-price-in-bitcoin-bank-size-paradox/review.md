# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.07.

Hold the X version: “it flips” reads as a reversal in bitcoin versus dollar rounding, but the reversal holds only at the 10,000-sat level. The Bluesky and Nostr chart descriptions report both sat measures, but their body copy should name the measure explicitly and retain the caveat about the size comparison.

## Findings

- **F1** (critical, rule 2, X part 1): “Over $10,000 it flips” followed by “10.9% were round in bitcoin” makes the contrast sound broader than the 10,000-sat comparison. At the finer 1,000-sat level, bitcoin rounding also leads under $100, so there is no reversal at that level.  
  Fix: Outputs in simple transactions, 2025: Under $100: 3.9% round in dollars (net of chance), 2.0% round to 10,000 sats, 5.6% round to 1,000 sats. Over $10,000: 0.4%, 10.9%, 12.2%. The data show the difference in rounding, not its reason.
- **F2** (major, rule 2, Bluesky and Nostr part 1): “10,000-sat ones” can mean outputs of exactly 10,000 sats rather than multiples. “10.9% were round in bitcoin” does not name the grid, although the chart description distinguishes the 10.9% and 12.2% results.  
  Fix: Replace “10,000-sat ones” with “exact multiples of 10,000 sats” and “round in bitcoin” with “round to 10,000 sats”.
- **F3** (major, rule 2, Bluesky, Nostr and X part 1; Bluesky and Nostr image alt): “Round in dollars” is left unqualified. The dollar shares are net estimates after subtracting a chance baseline, not raw counts of outputs near round dollar figures. The figures themselves match the source.  
  Fix: Label the dollar measure “round in dollars (net of chance)”.
- **F4** (major, rule 2, Bluesky, Nostr and X part 1): “Now” does not say that the under-$100 comparison holds in 2025 and partial 2026. The only explicit year in the copy is attached to the over-$10,000 result.  
  Fix: Replace “now” with “in 2025 and 2026 so far”, or use “in 2025” if reporting only the chart year.
- **F5** (major, rule 10, Bluesky, Nostr and X part 1): Flag “small and large outputs tell different stories” and “it flips” for human review. The fixed 10,000-sat step excludes some small outputs from passing at all, so part of the size contrast may come from the test itself. X says the chain cannot explain the difference; Bluesky and Nostr have no equivalent caveat.  
  Fix: Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts. The data show the difference in rounding, not its reason.
- **F6** (major, rule 5, Bluesky and Nostr chart caption and image alt): “Bar chart for 2025, simple transactions, by output size” gives the year and grouping, and the percentages give the units. The supplied text links to the study but does not explicitly credit the chart’s source.  
  Fix: Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close. Source: The Economic Node, main run.
- **F7** (minor, rule 0, Bluesky and Nostr image alt): “5.6% of 1,000 sats” can read as a percentage of a sat amount rather than a share of outputs. The next two size groups give bare percentages whose series labels must be inferred from the first group.  
  Fix: Use “5.6% were round to 1,000 sats” and repeat the series labels for each size group: “round in dollars (net of chance)”, “round to 10,000 sats” and “round to 1,000 sats”.
- **F8** (minor, rule 7, Bluesky and Nostr part 1): Both versions repeat the same copy verbatim, beginning “In simple transactions, small and large outputs tell different stories.”  
  Fix: Lead one version with the definition-sensitive finding: “At multiples of 10,000 sats (0.0001 BTC), dollars lead among small outputs. At multiples of 1,000 sats, bitcoin does.”

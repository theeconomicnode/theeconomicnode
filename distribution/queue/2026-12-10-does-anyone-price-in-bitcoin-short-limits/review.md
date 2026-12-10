# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-short-limits

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

All six research lines match the study’s published limitations, but the standalone Short drops context that narrows the rounding comparison and explains what the 2025 crossover means. Restore that context, specify the 10,000-sat grid in the fixed-step caveat, and send the revised wording for human approval before publication.

## Findings

- **F1** (major, rule 2, YouTube part 1 and video subtitles — rounding comparison): “At 1,000 sats, bitcoin rounding still leads; the dollar lead holds only at 10,000 sats” does not say that the comparison is for outputs under $100 in simple transactions, in 2025 and partial 2026. It also omits that the dollar share is net of chance.  
  Fix: Among outputs worth under $100 in simple transactions, in 2025 and 2026 so far, the estimated share that are round in dollars (net of chance) exceeds the share that are exact multiples of 10,000 sats. It does not exceed the share that are multiples of 1,000 sats. 2026 figures are partial: to December 9.
- **F2** (major, rule 2, YouTube part 1 and video subtitles — fixed sat step): “The bitcoin test is a fixed sat step, which grew stricter for small outputs as the price rose” leaves the step unnamed. Next to the two-grid comparison, this can suggest that outputs below either grid were excluded by the rounding test. The study says the 1,000-sat measure has no such exclusion.  
  Fix: The bitcoin test is a fixed step of 10,000 sats. As the price rose, more small outputs fell below that grid. The 1,000-sat measure has no such exclusion, because every counted output is at least 1,000 sats. The fixed-step effect remains untested.
- **F3** (major, rule 2, YouTube part 1 and video subtitles — calm-day check): “The calm-day check keeps the 2025 crossover” can read as dating the first dollar lead. Dollars led in earlier years too; 2025 is the start of the lasting lead under the study’s rule.  
  Fix: Under the frozen rule, the year from which dollars lead in every later year is 2025 on calm days, the same as on all days.
- **F4** (note, rule 0, YouTube part 1 and video — opening and sequence): “No result here shows that goods or services are priced in dollars, or in bitcoin” opens with the caveat before the viewer knows what was measured or what the comparison found.  
  Fix: Open with “The ledger shows which currency output amounts are round in.” Follow with the scoped comparison, then “That is consistent with amounts being chosen in that currency, but it doesn't prove it.” Keep the pricing caveat and other limits before the study link.

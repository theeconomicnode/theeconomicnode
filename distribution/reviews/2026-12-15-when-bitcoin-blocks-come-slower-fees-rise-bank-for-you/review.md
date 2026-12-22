# Outside review of 2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-bank-for-you

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-21, about $0.02.

Block publication: the post applies a block-level fee-rate pattern to individual users and leaves a key term unexplained. The claim table also uses an outdated quotation and omits a condition on its figure.

## Findings

- **F1** (critical, rule 1, Bluesky, Nostr and X, part 1): “If you usually pay the lowest Bitcoin fee rate, slow-block stretches mattered most” presents the result as an effect on particular users. The study measured fee rates within blocks, not what individuals paid; its cheap-end measure was the cheapest-tenth point, not necessarily the lowest rate. A larger percentage change also need not mean the largest change in total fees.  
  Fix: Replace the opening with: “From 2016 to 2024, fee rates were higher in periods when Bitcoin made fewer blocks a day, and the cheap end of the fee market rose most.”
- **F2** (critical, rule 8, Bluesky, Nostr and X, part 1): “Bitcoin fee rate” is research terminology used without explaining how a rate differs from a total fee.  
  Fix: At first use, explain that a fee rate is “the fee a transaction offers for each unit of block space it uses.”
- **F3** (major, rule 10, Bluesky, Nostr and X, part 1): “Slow-block stretches” does not say that the study compared consecutive roughly two-week periods. The final test also used years already explored, not unseen data.  
  Fix: Add: “We compared each two-week period with the one before it.” If space permits, add: “The test was fixed shortly before it was run, after we had already explored the same years.”
- **F4** (critical, rule 2, Claim table): The table attributes “If you send bitcoin when blocks have been coming slowly, expect to pay more” to the current “What this means for you” section. That section now says the historical pattern is not a forecast and does not show a cause; the changelog says the “expect to pay more” wording was removed because it overstated a historical association.  
  Fix: Replace the claim and quotation with the current page wording: “In the years we studied, fee rates were higher when blocks had been coming slowly, and the cheap end moved most. That is a pattern from 2016 to 2024. It is not a forecast of your next fee.”
- **F5** (critical, rule 2, Claim table): “cheap end about 79% higher” omits the condition for the estimate: 10% fewer blocks a day. Without it, the figure appears to apply to slow blocks generally.  
  Fix: Use the study’s wording: “For blocks coming 10% slower, fees at the cheap end were about 79% higher.”

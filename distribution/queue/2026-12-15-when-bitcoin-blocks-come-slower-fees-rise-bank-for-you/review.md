# Outside review of 2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-bank-for-you

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-21, about $0.02.

Publication is blocked. The post applies a block-level finding to individual fee payers, and the claim table uses an obsolete quotation and omits a condition on the 79% figure.

## Findings

- **F1** (critical, rule 1, Bluesky, Nostr and X, part 1): “If you usually pay the lowest Bitcoin fee rate, slow-block stretches mattered most” applies the finding to individual fee payers and to the minimum rate. The study measured fee rates within blocks, including the cheapest-tenth point, not what particular people paid or the minimum rate.  
  Fix: Replace with: “From 2016 to 2024, fee rates were higher in periods when Bitcoin made fewer blocks a day, and the cheap end of the fee market rose most.”
- **F2** (critical, rule 8, Bluesky, Nostr and X, part 1): “Bitcoin fee rate” is used without explaining how a fee rate differs from a total fee.  
  Fix: Add: “A fee rate is the fee offered for each unit of room. It is not what anyone paid in total.”
- **F3** (major, rule 10, Bluesky, Nostr and X, part 1): “That’s a past pattern, not a forecast” is useful, but the post does not tell readers that the final test used years already explored.  
  Fix: Consider adding: “We explored these same years before setting the final test.”
- **F4** (critical, rule 1, Claim table): The table attributes “expect to pay more, especially if you usually pay the minimum” to the current “What this means for you” section. The changelog says that wording was replaced because it overstated a historical association.  
  Fix: Replace the claim and quotation with: “In the years we studied, fee rates were higher when blocks had been coming slowly, and the cheap end moved most. That is a pattern from 2016 to 2024. It is not a forecast of your next fee.”
- **F5** (critical, rule 2, Claim table): “cheap end about 79% higher” omits that the estimate is for 10% fewer blocks a day; it can be read as applying to any slowdown.  
  Fix: Use: “From 2016 to 2024, when blocks came 10% slower, fee rates for the cheapest tenth of each block’s room were about 79% higher.”

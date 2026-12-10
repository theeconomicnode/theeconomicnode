# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.06.

Hold publication. The 21.5% and 6.7% figures match the study, but the output scope, the definition of the dollar share, and the fixed-step caveat need correction and human approval.

## Findings

- **F1** (critical, rule 2, Bluesky and Nostr, part 1 image alt text): “The share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26” leaves out that the shares are for eligible outputs under $100 in simple transactions. Read on its own, the alt text makes the finding sound like it applies to all outputs and does not say that 2026 is partial.  
  Fix: Among outputs of 1,000 sats or more worth under $100 in simple transactions, the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26 (2026 to December 9).
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1 body): “Among small bitcoin outputs (under $100, simple transactions)” gives the size and transaction shape but leaves outputs below 1,000 sats in the apparent denominator. Those outputs were not counted, a material distinction for a share measured at the 1,000-sat level.  
  Fix: Among counted outputs of 1,000 sats or more worth under $100 in simple transactions
- **F3** (critical, rule 2, Bluesky, Nostr and X, part 1 body; claim table, first row): “The dollar share moved between 1.7% and 5.1% a year” reads like a directly counted share alongside the bitcoin share. The range is for the estimate net of chance, not the raw share within the dollar rounding band. The years covered by the range are also unstated.  
  Fix: The net round-dollar share moved between 1.7% and 5.1% a year, 2014–2026 (2026 to December 9).
- **F4** (critical, rule 2, Bluesky, Nostr and X, part 2; claim table, first row): “The bitcoin test is a fixed sat step, which grew stricter for small outputs as the price rose” follows a result at 1,000 sats, so it reads as a caveat about that measure. The source explains the growing below-grid exclusion for the 10,000-sat test and explicitly says the 1,000-sat measure has no such exclusion.  
  Fix: Outputs below 10,000 sats can't pass the 10,000-sat test at all, and as the price rose, more small outputs fell below that grid. The fixed-step effect remains untested. The 1,000-sat measure has no such exclusion, because every counted output is at least 1,000 sats.
- **F5** (major, rule 3, Bluesky, Nostr and X, part 1 body): “Round-bitcoin amounts are fading” sounds like a claim about an ongoing trend. The evidence cited in the post is a lower historical period average for the measured group.  
  Fix: Round bitcoin amounts have faded among small outputs.
- **F6** (minor, rule 7, Bluesky, Nostr and X, both parts): All three versions repeat the same “21.5% → 6.7%” announcement and follow-up verbatim.  
  Fix: Keep the scoped figures and lead one version with: “The decline holds in both checks we set in advance and in one further sensitivity check.”

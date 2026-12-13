# Outside review of 2026-12-13-small-bitcoin-coins-are-spent-more-often-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.02 (one call shared by 6 posts on the same source).

Correct the small-coin cutoff before publication. The thread otherwise reports the supported small-coin contrast and the unresolved ageing estimate, but should distinguish the count and value measures more clearly.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “Those up to 0.01 BTC” can include coins of exactly 0.01 BTC. The figure of one extra spend per five or six coins is for outputs strictly below that boundary.  
  Fix: Use “those under 0.01 BTC”, retaining the preceding 1,000-sat floor and quarter-start restriction.
- **F2** (major, rule 2, Bluesky and Nostr part 1; first claim-table entry): “Bigger coins saw no such rise” can be read as ruling out an increase. The study finds no clear change for either larger class; it does establish a contrast between small coins and the larger classes.  
  Fix: Use “Bigger coins showed no clear change.”
- **F3** (major, rule 3, Bluesky, Nostr and X parts 1–2; second claim-table entry): “Are spent less often than before” opens with a count result but does not state the count comparison. Part 2 then gives the different, value-weighted rates, which could be read as the evidence for the count claim. The claim table's “Older coins explain about 54%” also drops the counterfactual wording preserved in part 2.  
  Fix: For the opening, use “Counting coins one by one” and “about 60 spends a year for every 100 coins in 2016–17, and about 47 in 2023–25.” Introduce part 2 with “Measured by amount of bitcoin” and retain “Older coins alone would explain” in the claim table.
- **F4** (major, rule 2, Bluesky, Nostr and X part 2): “Coins, not people” is accurate, but does not explain why a recorded spend need not be a payment. The claim table mentions holding time, which the posted text does not spell out.  
  Fix: Use “Coins, not people: a coin's age is not how long anyone held bitcoin, and moves between one owner's own wallets count as spending.”
- **F5** (major, rule 5, Bluesky, Nostr and X image alt): “Coins spent per year per coin held” is less clear than the published unit for a difference from the reference rates. The label “0.01–1 BTC and 1 BTC or more” also leaves the 1 BTC boundary ambiguous. The supplied chart text does not carry the published caption, source or partial-year cutoff.  
  Fix: Use “Small coins are spent more often than coins of the same age used to be”; “Extra spends per coin each year, compared with coins of the same age in 2013–16”; “0.01 to under 1 BTC” and “1 BTC or more”; “2026 to December 9, a partial year”; and “Source: The Economic Node. Existing coins only; coins, not people.”
- **F6** (minor, rule 0, Bluesky, Nostr and X part 1; X image alt): “Sats” is unglossed, and a chart is supplied for the text-only X version.  
  Fix: Gloss “sats” with “a sat is a hundred-millionth of a bitcoin”. On X, keep the published small-coin result in the text without the chart.
- **F7** (minor, rule 7, Bluesky, Nostr and X parts 1–2): Bluesky and Nostr are identical, and X is largely a shortened copy of the same sequence.  
  Fix: Lead one version with “Less bitcoin moves, and the coins got older”, then give the value comparison and its uncertainty.

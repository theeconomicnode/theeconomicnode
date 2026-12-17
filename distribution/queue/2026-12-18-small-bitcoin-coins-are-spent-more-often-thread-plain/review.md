# Outside review of 2026-12-18-small-bitcoin-coins-are-spent-more-often-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.04 (one call shared by 3 posts on the same source).

Hold part 3 until it describes the slowdown as a yearly rate calculated from three-month measurements, not a share directly observed over a year. The small-coin figure is supported; the estimate for older coins needs a clearer statement of what remains unresolved.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 3, slowdown result): “The share of coins’ bitcoin spent each year fell from about all of it” reads as a share actually spent from one starting set of coins over a year. The study instead measured spending over three months from the eligible coins already there, then expressed it as a yearly rate.  
  Fix: Use: “Across all coin sizes in the study, we measured spending over three months and turned it into a yearly rate. At that pace, bitcoin worth about their whole value would have been spent in a year in 2016–17, compared with about two thirds in 2023–25.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 2): “About one extra spend a year for every five or six coins” is the published estimate, but the thread does not say that the overall small-coin result passed the study’s test only narrowly.  
  Fix: Add: “This passed the test we set, but only narrowly.”
- **F3** (major, rule 3, Bluesky, Nostr and X part 3, ageing comparison): “Older coins alone would explain about half (39%–96%)” correctly makes the comparison conditional, but the bare parenthesis leaves the reader to infer what varies and whether the study settled that older coins explain at least half.  
  Fix: Keep the condition about spending at each age staying as in 2013–16. Then say: “The best estimate is 54% of the fall, but it ranges from 39% to 96% depending on which three-month periods are included. We cannot say whether older coins explain at least half.”
- **F4** (major, rule 2, Bluesky, Nostr and X part 1, holding caveat): “Because people hold it longer, or just because coins got older?” asks about people’s holding habits. The own-wallet example is relevant, but the thread never explicitly says that a coin’s age does not measure holding time.  
  Fix: Add to the parenthesis: “A coin’s age is not how long anyone held bitcoin.”
- **F5** (major, rule 5, Bluesky and Nostr part 2 image alt): “2014 to 2026” and the chart units are supplied, but the alt omits the source, the existing-coins-only scope and the fact that 2026 ends on December 11. “0.01–1 BTC and 1 BTC or more” also makes the two size groups appear to overlap at exactly 1 BTC.  
  Fix: Use “0.01 to under 1 BTC” for the middle group. Retain the caption “Small coins are spent more often than coins of the same age used to be,” and add “2026 to December 11, a partial year. Source: The Economic Node. Existing coins only; coins, not people.”
- **F6** (minor, rule 0, X part 2 image alt): The supplied “Line chart” alt indicates an image is queued for a version that should be text only.  
  Fix: Remove the image and its alt from the X version. Keep the published one-extra-spend figure in part 2.
- **F7** (note, rule 4, Claim table): The cited “finding_sentence” gives the direction of the change, but not the part 3 figures or the eligibility rule.  
  Fix: Cite “What we measure is simple: how often existing coins are spent” for eligibility and “Less bitcoin moves, and the coins got older” for the yearly rates and comparison periods.

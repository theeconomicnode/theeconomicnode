# Outside review of 2026-12-18-small-bitcoin-coins-are-spent-more-often-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.08.

Hold publication. The figures match the study, but the thread broadens the slowdown to all bitcoin movement, presents a comparison about coin age as a causal finding, and describes a yearly rate as spending observed over a full year.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, parts 1 and 3): “Yet bitcoin overall is spent less” and “why does bitcoin overall move less?” imply a finding about all bitcoin movement. The study measured spending from coins of 1,000 sats or more already there at the start of each three-month period, not spending from coins created during it.  
  Fix: In part 1, say “Yet less bitcoin was spent from the coins we followed.” Keep the population definition in part 2 and refer to “those coins” rather than “bitcoin overall” in part 3.
- **F2** (critical, rule 3, Bluesky, Nostr and X, part 3): “One reason is that coins got older” states a causal conclusion. The 39% to 96% range comes from a comparison that holds spending at each age at its 2013–16 level. The range qualifies the estimate but does not explain that assumption.  
  Fix: Say “If coins of each age had kept being spent as often as in 2013–16, older coins alone would explain about half of the slowdown. The estimate ranges from 39% to 96%, depending on which three-month periods are included.”
- **F3** (critical, rule 2, Bluesky, Nostr and X, part 4): “Across all sizes, bitcoin worth about the coins' whole value was spent in a year” reads as an observed full-year total. The study turned three-month spending into a yearly rate and averaged those rates; it did not follow one set of coins through a year. “Across all sizes” also leaves the 1,000-sat cutoff implicit.  
  Fix: Say “Across the coins we followed, we turned three-month spending into a yearly rate. At that pace, bitcoin worth about the coins’ whole value would have been spent in a year in 2016–17, against about two thirds in 2023–25.”
- **F4** (major, rule 10, Bluesky, Nostr and X, part 2): The observation “about one extra spend a year for every five or six coins” is supported. Flag for human approval that the thread leaves out how narrowly the small-coin result passed the study’s test: a different way of working out the range would have left the result unsettled.  
  Fix: Add “This passed the test we set, but narrowly.”
- **F5** (major, rule 2, Bluesky, Nostr and X, parts 1, 2 and 4): “A coin here is one separate piece of bitcoin” and “This is about coins, not people” are useful, but they leave two distinctions implicit: “spent more often” means more coins were spent, not that the same coin was spent again, and a coin’s age is not how long anyone held bitcoin.  
  Fix: Define a coin as “a separate piece of bitcoin, created by one transaction and used up whole by a later one.” Add “A coin’s age is not how long anyone held bitcoin.”
- **F6** (minor, rule 0, Bluesky, Nostr and X, parts 3 and 4): The thread asks “So why does bitcoin overall move less?” before giving the figures that show how much spending fell. This puts interpretation before the evidence it explains.  
  Fix: Move the 2016–17 and 2023–25 spending figures before the comparison about older coins. Keep the closing caveat and the study link at the end where applicable.
- **F7** (note, rule 4, Claim table): The cited “finding_sentence” does not give the 1,000-sat cutoff, the three-month starting rule or the slowdown dates. The wording “those under 0.01 BTC saw about one extra spend” is a paraphrase presented as a quotation. The supplied source supports the figures and scope elsewhere.  
  Fix: Cite “What we measure is simple” and “Value velocity by window” for the population and dates, and use the published discovery sentence for the small-coin figure.

# Outside review of 2026-12-18-small-bitcoin-coins-are-spent-more-often-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.04 (one call shared by 3 posts on the same source).

Block publication until the opening and the small-coin finding name the measured population, and part 3 makes clear that the ageing estimate concerns the amount of bitcoin moved, not the number of coins spent. The figures are supported within those limits.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “Existing bitcoin is spent less often than it used to be” does not tell readers that the measure excludes coins below 1,000 sats and coins created during each three-month period. It also leaves “less often” open to a count reading, although the ageing estimate in part 3 is about the amount of bitcoin moved.  
  Fix: Specify coins of 1,000 sats or more that already existed at the start of each three-month period. Then say that the bitcoin spent from those coins, at a yearly rate, fell from about their whole value in 2016–17 to about two thirds in 2023–25.
- **F2** (major, rule 3, Bluesky, Nostr and X parts 1 and 3): “Is that because people hold longer, or just because the coins got older?” poses a question about people that the study cannot answer. Part 3 notes that moves between one's own wallets count, but does not explicitly say that those moves reset a coin's age.  
  Fix: Ask “How much of the slowdown is just because the coins got older?” Keep the wallet example and add “A coin's age is not how long anyone held bitcoin.”
- **F3** (critical, rule 2, Bluesky, Nostr and X part 2 and image alt text): The sentence beginning “In 2023–25, coins from 1,000 sats to under 0.01 BTC” omits the start-of-period requirement. The chart's “Coins under 0.01 BTC” also omits the minimum size, and “0.01–1 BTC and 1 BTC or more” leaves the boundary at 1 bitcoin ambiguous.  
  Fix: Limit both the result and the chart description to coins already there at the start of each three-month period. Name the groups as “1,000 sats to under 0.01 bitcoin,” “0.01 to under 1 bitcoin” and “1 bitcoin or more.”
- **F4** (critical, rule 0, Bluesky, Nostr and X parts 1–2 and image alt text): “Coins,” “sats” and “BTC” are not explained where readers need them. The chart wording “coins spent per year per coin held, actual minus what 2013–16 rates by age predict” also obscures what an above-zero result means.  
  Fix: Introduce a coin as a separate piece of bitcoin that can be spent only once, define a sat as a hundred-millionth of a bitcoin, and write “bitcoin” instead of “BTC.” Describe the chart as “extra spends per coin each year, compared with coins of the same age in 2013–16.”
- **F5** (major, rule 10, Bluesky, Nostr and X part 2): “Small coins buck the trend” puts the same-age comparison for small coins next to the overall slowdown without distinguishing the measures. The numerical estimate is supported, but the formal small-coin test passed narrowly.  
  Fix: Replace “Small coins buck the trend” with “Counting coins one by one, small coins were spent more often than coins of the same age used to be.” Keep the figure and add “This passed the test we set, but only narrowly.”
- **F6** (critical, rule 2, Bluesky, Nostr and X part 3): “Older coins alone would explain about half of the overall slowdown” follows a finding about the number of coins spent. The 39% to 96% range applies to the fall from 2016–17 to 2023–25 in the share of existing coins' bitcoin spent at a yearly rate, not to the fall in the number of coins spent or to all bitcoin movement.  
  Fix: Specify the decline in the yearly share of bitcoin spent from eligible coins already there at the start of each three-month period. Say that if coins of each age had kept being spent as often as in 2013–16, older coins would explain about half of that decline, with estimates from 39% to 96% depending on which three-month periods are included. State that how much ageing explains is unresolved.
- **F7** (major, rule 5, Bluesky and Nostr part 2 image alt text): “Line chart, 2014 to 2026” includes the units and date range, but the supplied text omits the chart's source and does not identify 2026 as a partial year.  
  Fix: Retain the caption “Small coins are spent more often than coins of the same age used to be” and add “Source: The Economic Node. 2026 is to December 11, a partial year.”
- **F8** (minor, rule 9, X part 2 image): The supplied “Line chart” alt text indicates an image in the text-only X version.  
  Fix: Omit the chart on X and retain the same-age comparison and the extra-spend figure in part 2.

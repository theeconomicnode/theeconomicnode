# Outside review of 2026-12-18-small-bitcoin-coins-are-spent-more-often-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.03 (one call shared by 4 posts on the same source).

The public thread defines coins and scopes the small-coin estimate correctly, but the claim table still expands the slowdown to bitcoin overall. Correct that scope and make the slowdown dates, the hypothetical comparison and the unresolved result explicit in part 3.

## Findings

- **F1** (critical, rule 2, Claim table, first claim): “Bitcoin overall is spent less” repeats the page's shorthand without the qualification that makes it accurate. The study measures spending from eligible coins already there at the start of each three-month period, not all bitcoin movement.  
  Fix: Use “the share of bitcoin spent from coins of 1,000 sats or more already there at the start of each three-month period fell”.
- **F2** (major, rule 3, Bluesky, Nostr and X, parts 1 and 3): The opening asks whether “people hold it longer”. Part 3 says moves between your own wallets count, but never explicitly answers that part of the question: coin age does not measure how long anyone held bitcoin.  
  Fix: After the wallet sentence, add “A coin's age is not how long anyone held bitcoin.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 2): “Were spent more often” is supported as a comparison of the stated periods, but the thread does not say that the small-coin result passed the study's test only narrowly.  
  Fix: Add “The small-coin result passed the test we set, but narrowly.”
- **F4** (major, rule 4, Bluesky, Nostr and X, part 3): “The share of their bitcoin spent each year fell” gives no dates. Carrying over the dates from part 2 would give the wrong starting period: 2013–16 supplies the rates by age, but the observed fall is from 2016–17 to 2023–25.  
  Fix: Add “from 2016–17 to 2023–25” after “fell”.
- **F5** (major, rule 10, Bluesky, Nostr and X, part 3): “Older coins alone would explain about half of that fall (range 39% to 96%)” retains the wide range, but leaves the assumption unstated and can make half sound like a settled attribution. The study holds spending at each age at its 2013–16 rate and does not settle how much the older mix explains.  
  Fix: Say “If coins of each age had kept being spent as often as in 2013–16, the older mix would explain about half the fall. The estimate ranges from 39% to 96%, so how much it explains is unresolved.”
- **F6** (major, rule 5, Bluesky, Nostr and X, part 2 image alt): “Line chart, 2014 to 2026” omits the source, starting-coin population and partial-year endpoint. “0.01–1 BTC and 1 BTC or more” also leaves the boundary at 1 BTC ambiguous.  
  Fix: Retain the published caption and add “Source: The Economic Node. Coins of 1,000 sats or more existing at the start of each three-month period. 2026 is to December 11, a partial year.” Use “0.01 to under 1 BTC” for the middle group.
- **F7** (minor, rule 0, X, part 2 image attachment): The supplied “part 2 image alt” indicates an image attachment, but the X version is text only under the house format.  
  Fix: Remove the X image attachment; keep the estimate in the thread text.

# Outside review of 2026-12-13-small-bitcoin-coins-are-spent-more-often-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.03 (one call shared by 3 posts on the same source).

Hold for a scope correction in part 2: “those coins” can attach the 0.99, 0.63 and 54% figures to a size class from part 1. The figures describe the full eligible quarter-start stock by value, not the small-coin result by count.

## Findings

- **F1** (critical, rule 2, All platforms, part 2 opening): “Bitcoin spent yearly from those coins” follows the findings for “those under 0.01 BTC” and, on Bluesky and Nostr, “Bigger coins.” This can assign the value rates and ageing share to one size class. They apply to all coins of 1,000 sats or more that existed at the start of each quarter.  
  Fix: Reset the population explicitly to coins of 1,000 sats or more that exist at the start of each quarter. Then use “Measured by amount of bitcoin, the bitcoin spent each year from coins that already existed was worth about as much as all of those coins together in 2016–17 (0.99 times). In 2023–25 it was about two thirds (0.63 times).”
- **F2** (major, rule 3, All platforms, part 1 opening): “Are spent less often than before” is supported by count, but does not name the count measure or its comparison periods. Part 2 switches to value, making it easy to read the two as the same result.  
  Fix: Use “Counting coins one by one, whatever their size, existing coins are spent less often than they used to be: about 60 spends a year for every 100 coins in 2016–17, and about 47 in 2023–25.” Keep the quarter-start scope and 1,000-sat minimum.
- **F3** (major, rule 2, All platforms, part 2 closing caveat): “Coins, not people” is accurate but leaves the distinction implicit: measured spending includes transfers to one's own wallet, and coin age is not holding time.  
  Fix: Use “A coin's age is not how long anyone held bitcoin, and moves between one owner's own wallets count as spending.”
- **F4** (minor, rule 5, Bluesky and Nostr, part 1 chart alt): The alt gives the dates and comparison, but “coins spent per year per coin held” is less clear than the study's unit. It omits the source and partial-year note, and “0.01–1 BTC and 1 BTC or more” leaves the 1 BTC boundary ambiguous.  
  Fix: Use “Extra spends per coin each year, compared with coins of the same age in 2013–16, by coin size, 2014 to 2026.” Use “0.01 to under 1 BTC” and add “Hollow dots: 2026 to December 9, a partial year” and “Source: The Economic Node. Existing coins only; coins, not people.”
- **F5** (minor, rule 0, X, part 1 image alt): “Line chart, 2014 to 2026” is supplied as image alt for a text-only X version.  
  Fix: Keep the X version text only; retain “about one extra spend a year for every five or six coins” in the post text.
- **F6** (major, rule 3, Claim table, both claims): “Bigger coins not” is less careful than “no clear change,” and “Older coins explain about 54%” drops the conditional wording from the post. The study did not establish no change for larger coins or settle that ageing explains at least half of the value slowdown.  
  Fix: Use “Bigger coins showed no clear change” and “Older coins alone would explain about half of the slowdown (54%), but the uncertainty runs from 39% to 96%.” Identify the latter as the fall in value velocity.

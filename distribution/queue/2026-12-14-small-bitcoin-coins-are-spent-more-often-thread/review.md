# Outside review of 2026-12-14-small-bitcoin-coins-are-spent-more-often-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.04 (one call shared by 2 posts on the same source).

Block until the small-coin class is stated as strictly under 0.01 BTC and part 2 unambiguously attributes the value slowdown to the full eligible stock. The reported spending figures and uncertainty range are supported.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “Those up to 0.01 BTC” can include outputs worth exactly 0.01 BTC. Although the page summary and discovery field use “up to”, the formal size classes put exactly 0.01 BTC in the next group. The finding does not cover that boundary value.  
  Fix: Use “coins under 0.01 BTC”, keeping the stated minimum of 1,000 sats.
- **F2** (critical, rule 2, Bluesky, Nostr and X part 2): “Bitcoin spent yearly from those coins” can refer back to the size groups just discussed, especially the small coins in the X version. The 0.99 and 0.63 rates and the 54% ageing estimate are for the full eligible quarter-start stock, not for any one size group.  
  Fix: Replace “from those coins” with the full population: “from coins of 1,000 sats or more existing at each quarter’s start”.
- **F3** (major, rule 4, Bluesky, Nostr and X part 1 opening): “Are spent less often than before” leaves the overall count comparison undated. The next sentence introduces 2013–16, which is the age-specific reference for the small-coin result, not the early window for the overall count decline quoted on the page.  
  Fix: Use the published count comparison: “about 60 spends a year for every 100 coins in 2016–17, and about 47 in 2023–25”.
- **F4** (major, rule 2, Bluesky and Nostr part 1; claim table, first row): “Bigger coins saw no such rise” and “bigger coins not” can be read as ruling out any increase. The study distinguishes the small-coin rise from the larger groups, but the larger groups’ ranges include zero and a small increase.  
  Fix: Use “Coins of 0.01 to under 1 BTC” and “coins of 1 BTC or more” “show no change we can tell apart from zero”.
- **F5** (major, rule 3, Bluesky, Nostr and X part 2; claim table, second row): The public copy says “would explain” and gives the correct 39% to 96% range, but does not say that the comparison holds spending rates by age at their 2013–16 values. The claim table’s “Older coins explain about 54%” also drops the conditional. The estimate does not settle whether ageing explains at least half.  
  Fix: Keep “would explain” in the post and claim table. Add “if coins of each age had been spent as often as in 2013–16” and “the answer is unresolved”.
- **F6** (major, rule 5, Bluesky, Nostr and X part 1 chart presentation): The supplied chart text gives the unit, comparison and a useful description, but no source credit. “2014 to 2026” does not identify the partial final year, and “0.01–1 BTC and 1 BTC or more” makes the 1 BTC boundary less clear than the formal classes.  
  Fix: Use “0.01 to under 1 BTC” and retain the published chart text “Hollow dots: 2026 to December 9, a partial year” and “Source: The Economic Node. Existing coins only; coins, not people.”
- **F7** (minor, rule 0, Bluesky, Nostr and X parts 1–2): “Spent more often” may sound as if an individual coin can be spent repeatedly. “Coins, not people” is a useful caveat, but does not explain what a coin spend counts.  
  Fix: Use the page’s plain-language gloss: “a coin is spent only once” and “moves between one owner’s own wallets count as spending”.
- **F8** (minor, rule 0, X part 1 image alt): The supplied “Line chart” alt text indicates an image for a text-only X version.  
  Fix: Remove the X image and its alt text; keep the finding in the post text.
- **F9** (note, rule 1, Claim table, first row source citation): The quotation beginning “in 2023–25, coins under 0.01 BTC” is attributed to “In 30 seconds”, but that section says “coins of 1,000 sats up to 0.01 BTC”. The strict cutoff is supported elsewhere on the page.  
  Fix: Cite “Small coins are spent more often than before” and “Definitions and rules” for “under 0.01 BTC”.
- **F10** (note, rule 10, Publication approval): The thread is scheduled for December 14. The supplied page says “Founder approval to publish Pending”, while the dated study.json changelog says “approved by the founder”.  
  Fix: Confirm which approval status is current before release.

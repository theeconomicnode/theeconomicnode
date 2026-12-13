# Outside review of 2026-12-14-small-bitcoin-coins-are-spent-more-often-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.08.

Fix the small-coin cutoff before publication: outputs of exactly 0.01 BTC belong to the next size group. The headline figures are supported, but confirm that version 2 is approved and live before posting.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Those up to 0.01 BTC” can include coins worth exactly 0.01 BTC. The study summary uses the same shorthand, but the methods and study.json define the tested group as strictly under 0.01 BTC.  
  Fix: Replace “those up to 0.01 BTC” with “those under 0.01 BTC”.
- **F2** (major, rule 2, Bluesky and Nostr, part 1; claim table, first claim): “Bigger coins saw no such rise” and “bigger coins not” can sound as though the study ruled out any rise. It supports a contrast with small coins, but the estimates for both larger groups are indistinguishable from zero.  
  Fix: Use “Bigger coins showed no clear change.”
- **F3** (major, rule 3, Bluesky, Nostr and X, part 1 opening): “Are spent less often than before” leaves the count comparison undated. The nearby “vs 2013–16” is the reference for the same-age small-coin result, not the early window for the overall count decline.  
  Fix: Specify the count comparison: “about 60 spends a year for every 100 coins in 2016–17, and about 47 in 2023–25.”
- **F4** (major, rule 5, Bluesky, Nostr and X, part 1 image alt): The supplied chart text gives the units and comparison, but omits the source credit and describes the range as “2014 to 2026” without saying that 2026 is partial. “0.01–1 BTC” also leaves the boundary with “1 BTC or more” ambiguous.  
  Fix: Retain the chart explanation and add “Source: The Economic Node. Existing coins only; coins, not people.” and “Hollow dots: 2026 to December 9, a partial year.” Label the middle group “0.01 to under 1 BTC”.
- **F5** (major, rule 3, Bluesky, Nostr and X, part 2; claim table, second claim): The posts preserve the conditional in “older coins alone would explain” and report the 39% to 96% range, but they do not state what is held fixed or say plainly that the half-or-more result is unresolved. The claim table's “Older coins explain about 54%” is more categorical than the posts.  
  Fix: Use “Ageing alone predicts” in the claim table. In part 2, state the assumption that “coins of each age had kept being spent exactly as often as in 2013–16” and, after the range, add “the answer is unresolved.”
- **F6** (major, rule 2, Bluesky, Nostr and X, part 2): “Bitcoin spent yearly from those coins” can sound like a stock followed through a full year. The figures are averages of annualised quarterly rates, with the stock rebuilt at each quarter start.  
  Fix: Clarify that the figures are “averages of annualised quarterly rates, not one stock followed through a year.”
- **F7** (major, rule 2, Bluesky, Nostr and X, part 2 caveat): “Coins, not people” is accurate but leaves the practical distinction implicit: spending need not be a payment, and a coin's age does not measure how long someone held bitcoin. The claim table records the latter caveat, but the reader-facing text does not.  
  Fix: Extend the caveat with the study's wording: “A coin's age is not how long anyone held bitcoin, and moves between one owner's own wallets count as spending.”
- **F8** (minor, rule 0, Bluesky, Nostr and X, part 1): “Bitcoin coins of 1,000 sats or more” uses both study terms without a first-use gloss. A newcomer may also read “spent more often” as the same coin being spent repeatedly.  
  Fix: Introduce coins as “separate pieces” of bitcoin and gloss “a sat is a hundred-millionth of a bitcoin”. Where space permits, use the page's explanation: “‘spent more often’ means more of the coins were spent in a year.”
- **F9** (minor, rule 7, Bluesky and Nostr, both parts; X, both parts): Bluesky and Nostr repeat both parts verbatim, and X is nearly the same. The versions offer real information, but the copy is repetitive across platforms.  
  Fix: Give one version a distinct lead using “Small coins are spent more often than coins of the same age used to be”; keep the same figures and qualifications.
- **F10** (minor, rule 9, X, part 1 image alt): The supplied image alt indicates a chart attachment for a version that is text-only under the X house rule.  
  Fix: Remove the chart attachment and its alt text from X; retain the finding in the thread text.
- **F11** (major, rule 10, All platforms, scheduled publication): The Bluesky and Nostr versions link to the correct study URL, but the supplied page says “Pending publication approval” while the December 14 study.json changelog says “First published, as version 2” and “approved by the founder.” The supplied records do not establish the status at posting time.  
  Fix: Confirm founder approval and that version 2 is live at the cited study URL before the thread goes out.

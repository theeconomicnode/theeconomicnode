# Outside review of 2026-12-13-small-bitcoin-coins-are-spent-more-often-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-18, about $0.05.

Do not publish yet. The opening expands the measured population and presents a narrowly supported result without its material qualification; the second thread part also needs to stand alone.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Coins under 0.01 BTC” includes coins below 1,000 sats, which the study excluded. The opening also does not say that the comparison covers only coins existing at the start of each three-month period.  
  Fix: Say the comparison covers coins “from 1,000 sats to under 0.01 BTC” that “exist at the start of each three-month period.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1; Bluesky and Nostr, part 1 image alt): “Small pieces of bitcoin are moving more” and “Small coins are spent more often” present the finding without the source’s material qualification: it passed the test only narrowly and is not firmly established. A different way of calculating the range would leave the test unresolved.  
  Fix: Add: “This passed the test we set, but only narrowly; it is not firmly established.”
- **F3** (critical, rule 8, Bluesky, Nostr and X, part 2): “Moves between one owner's own bitcoin wallets count as spending here” and “coins created within each three-month window are left out” give caveats without identifying the finding or what the coins are left out of. A newcomer cannot follow this part on its own.  
  Fix: Rewrite: “Small bitcoin pieces of 1,000 sats to under 0.01 BTC moved more in 2023–25 than same-age pieces in 2013–16; the result passed its test only narrowly. Moves include transfers between one owner's wallets. The study counted only pieces existing at the start of each three-month period.”
- **F4** (major, rule 10, Bluesky, Nostr and X): The post does not disclose that the test thresholds were set after rough estimates had been seen. This was not a blind test, which matters when interpreting the narrowly supported result.  
  Fix: For human approval, consider adding: “We chose that bar after we had seen rough estimates, so this was not a blind prediction.”
- **F5** (minor, rule 5, Bluesky and Nostr, part 1 image alt): The source line gives the older title and “v2”; the supplied page’s citation and study.json identify the current study as version 2.3 under “Small bitcoin coins move more; bitcoin overall moves less.”  
  Fix: Update the card’s source line and its alt text to the current title and version 2.3.

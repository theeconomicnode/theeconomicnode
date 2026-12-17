# Outside review of 2026-12-13-small-bitcoin-coins-are-spent-more-often-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.03 (one call shared by 4 posts on the same source).

No publication blocker: the text gives the measured population, periods and approved estimate. The second part could usefully explain what counts as a spend and how narrowly the result passed, rather than repeating the starting-population caveat.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, parts 1–2): “Were spent more often” accurately describes the measured contrast, but the only caveat repeats which coins were counted. The study says the small-coin result passed its test narrowly and was not firmly established.  
  Fix: Keep the population in part 1 and use part 2 to say, “The small-coin result passed the test we set, but narrowly.”
- **F2** (major, rule 3, Bluesky, Nostr and X, parts 1–2): “One extra spend” counts coin movement, not necessarily an extra payment. The current caveat does not make that distinction.  
  Fix: Add “Moves between one owner's own wallets count as spending.”
- **F3** (major, rule 5, Bluesky and Nostr, part 1 image alt): “Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed, v2” uses the former headline and an imprecise version label. The supplied study citation and study.json identify the current version as 2.3.  
  Fix: Use “Small coins move more, while bitcoin as a whole moves less, version 2.3” in the card's source line and alt text.
- **F4** (minor, rule 5, Bluesky and Nostr, part 1 discovery card as described in the alt text): The large-type “1 in 5 or 6” can look like the share of coins spent, rather than a comparison with the earlier spending rate. The smaller text explains it correctly.  
  Fix: Label the large figure “About one extra spend a year for every five or six coins”.

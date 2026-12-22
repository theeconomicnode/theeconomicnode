# Outside review of 2026-12-21-bitcoins-six-confirmation-bunching-shrank-to-a-seventh-bank-second-baseline

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-22, about $0.02 (one call shared by 2 posts on the same source).

Blocks publication: all three versions leave the comparison method unexplained and describe a combined six- and seven-block measure as though it covered six alone.

## Findings

- **F1** (critical, rule 2, Bluesky part 1; Nostr part 1; X part 1): “Extra spending at six blocks old” omits that the reported ratio combines coins spent at six and seven blocks old.  
  Fix: Say “extra spending of coins at six to seven blocks old,” and explain that a coin is a separately spendable piece of bitcoin.
- **F2** (critical, rule 8, Bluesky part 1; Nostr part 1; X part 1): “Two different baselines,” “our main one,” and “a second” use an unexplained statistical term for the comparison on which the finding depends.  
  Fix: Explain that each baseline is a way of predicting the expected level from nearby ages.
- **F3** (major, rule 8, Bluesky part 1; Nostr part 1): “To about a seventh” gives neither the earlier period whose size is being compared nor the later period measured.  
  Fix: Say “to about a seventh of its 2015 to 2018 size by 2022 to 2025.”
- **F4** (major, rule 8, X part 1): “A seventh of its 2015 to 2018 size” does not say when the smaller pattern was measured.  
  Fix: Add “by 2022 to 2025.”
- **F5** (major, rule 8, Bluesky part 1; Nostr part 1; X part 1): “Six blocks old” does not tell a cold reader why six matters to the study.  
  Fix: Add that six confirmations is a convention, not a rule of Bitcoin itself.

# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-bank-small-shift

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-20, about $0.01 (one call shared by 2 posts on the same source).

Blocks publication: the X version misstates how the gaps affect the measure, and uses an unexplained technical term.

## Findings

- **F1** (critical, rule 1, X, part 1): “A longer or shorter gap alone raises this” is false without saying which gap. A longer gap into the last block raises the measure, as does a shorter gap out of it; the reverse changes do not.  
  Fix: Say: “A longer gap into the last block, or a shorter gap out of it, raises the measure without any clock change.”
- **F2** (critical, rule 8, X, part 1): “the last block’s timestamp” uses a technical term without explaining that it is the time written into the block.  
  Fix: Say “the time miners wrote into the last block.”
- **F3** (major, rule 8, Bluesky and Nostr, part 1): “In 235 tested two-week mining periods since 2009” does not name Bitcoin or explain that these are periods between mining resets.  
  Fix: Name Bitcoin and say the study examined 235 roughly two-week periods between mining resets since 2009.
- **F4** (major, rule 8, Bluesky, Nostr and X, part 1): “the explored half, -48” is study shorthand: it does not explain which periods were explored or plainly say what the negative number means.  
  Fix: Say that the other half of the periods was explored first and averaged 48 seconds earlier than expected.
- **F5** (major, rule 8, Bluesky and Nostr, part 1): “A gap change can raise it” does not identify the gaps, and “it” could be read as the block’s recorded time rather than the estimated shift.  
  Fix: Say: “A longer gap into the last block, or a shorter gap out of it, raises the measure without any clock change.”
- **F6** (major, rule 8, Bluesky, Nostr and X, part 1): The posts do not explain why the last block’s recorded time matters to the mining reset.  
  Fix: Add: “The reset reads the last block’s time; dating it ahead makes the period look longer.”
- **F7** (major, rule 2, X, part 1): “every two weeks” presents the reset as occurring on an exact schedule; the source says roughly every two weeks.  
  Fix: Say “about every two weeks.”

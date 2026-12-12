# Outside review of 2026-12-12-bitcoins-big-coins-move-its-small-coins-sit-bank-narrowing

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.04 (one call shared by 2 posts on the same source).

Hold for a measurement correction. The 9.6 and 2.0 ratios match the study, but the post and alt text do not say that the averages are weighted by value.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt): “Coins of 1,000-9,999 sats were about 9.6 times older when spent” and “Mean age at spending by coin size with the same mix of transaction kinds” leave out that larger outputs carry more weight within each band. Holding the transaction mix fixed is not the same as weighting by value; the study's other age chart counts each spent coin equally.  
  Fix: Name the measure as “mean age at spending, weighted by value, with the same mix of transaction kinds” in the post and wherever the chart is described.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): “In 2023-2025: about 2.0 times” is correct with the same mix of transaction kinds. The recent result was different within simple one-coin sends, useful context for a post specifically about how the gap changed.  
  Fix: If space permits, add: “In 2023–2025, within one-coin sends, small coins were no longer older than large ones when spent (0.78 times).”
- **F3** (major, rule 5, Bluesky and Nostr chart and image alt): “Mean age at spending by coin size with the same mix of transaction kinds” describes the measure, and the alt gives days and both periods, but the supplied chart copy does not identify the construction check as the source.  
  Fix: Retain the published caption and credit: “Source: The Economic Node, construction check of December 12, 2026.”
- **F4** (minor, rule 0, Bluesky, Nostr and X part 1): “The size gap has narrowed” sounds as though the difference in coin sizes narrowed. The finding is about age at spending. The standalone copy also leaves “coins” and “sats” unexplained.  
  Fix: Lead with “The gap in age at spending has narrowed.” Where space permits, use the study's definitions: a coin is an “unspent transaction output” used up whole when spent, and “A sat is a hundred-millionth of a bitcoin.”
- **F5** (minor, rule 5, Bluesky, Nostr and X image alt): “1,000-10,000 sats” follows the published chart shorthand, but the standalone alt does not carry the note that the upper bound is excluded. “The smallest coins” also reads more clearly when tied to the bands tested.  
  Fix: Use “1,000–9,999 sats” and “the smallest coins we tested”.
- **F6** (minor, rule 0, X part 1 image): The entry “x part 1 image alt” indicates an image attachment, but the house format for X is text only.  
  Fix: Remove the X image and alt text; keep the finding in the post.

# Outside review of 2026-12-19-no-sign-of-miners-gaming-bitcoins-difficulty-clock-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 6 posts on the same source).

The thread reports the two estimates and preserves the main no-evidence conclusion. The warnings are about the exact reset cadence, the confirmation sample, what smaller effects can be ruled out, and the chart context.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “Every two weeks Bitcoin resets” makes the reset sound calendar-based. Two weeks is the approximate time it takes to reach a block-count boundary.  
  Fix: Use “Every 2,016 blocks, about every two weeks, Bitcoin resets how hard it is to mine.”
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1): “Across 235 periods, the last day came about 1.6% slower than trend” gives the count but not the dates or the selection of every other period. It also leaves implicit that the percentage refers to how slowly blocks came.  
  Fix: Use “Across 235 two-week periods (every other period from December 2009 to late November 2026), blocks on the last day came about 1.6% slower than trend.”
- **F3** (major, rule 10, Bluesky, Nostr and X, part 2 and threshold chart alt text): “Measurable” is supported in the tested half, and the text correctly says it is not evidence of coordination. But “last timestamp pushed” in the alt text can sound like an observed clock change, and the exploration estimate is given without saying the positive shift was not replicated.  
  Fix: Use “last-timestamp shift” in the chart description. For context, use “The small timestamp shift need not be a clock change at all” and “a small, sub-threshold shift, not replicated.”
- **F4** (major, rule 2, Bluesky, Nostr and X, part 3 and claim table): “Can't see … effects smaller than the bars we set” suggests the study cannot detect any sub-threshold effect, even though part 2 reports a measurable one. The study cannot rule those effects out.  
  Fix: Use “It cannot rule out isolated manipulation by one miner or pool, or effects below the bars we set in advance. It sees only the network as a whole, so offsetting behaviour would not show.”
- **F5** (major, rule 5, Bluesky, Nostr and X, part 1 threshold chart description): The description lists estimates and a 100% line but gives no source or dates. It puts raw percentages and seconds next to a normalised scale without explaining that each estimate is compared only with its own benchmark.  
  Fix: Retain “Source: The Economic Node”, “December 2009 to December 2026” and “each dot is an average over 235 two-week periods; the line is its 95% interval.” Add “The two tests are measured differently (the slowdown in logs, the timestamp in seconds), so compare each dot only with its own bar.”
- **F6** (minor, rule 0, X, part 1 image): An image is listed for the text-only X version.  
  Fix: Omit the X image and retain the findings and qualifications in the text.

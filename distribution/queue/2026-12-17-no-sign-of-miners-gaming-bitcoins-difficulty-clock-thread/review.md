# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.07.

No publication blocker. The figures and main conclusion match the study, but the thread should identify the tested dates, distinguish recorded block times from arrivals, and make clear that the 74-second estimate need not reflect a clock change.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “Across 235 periods” gives the count but not when those periods occurred or that the test used every other two-week period.  
  Fix: Specify “235 two-week periods, every other period from December 2009 to late November 2026”.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 2): “Blocks came about 1.6% slower … (after the same check mid-period)” leaves unstated that the test used the times written into blocks, not observed arrival times. “After” also makes it sound as if the middle-of-period check merely happened first, rather than being subtracted from the last-day result.  
  Fix: Use “By the times written into the blocks, the last day took about 1.6% longer than expected from the 5 days before it, after subtracting the same difference measured in the middle of the period.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 2): “The last block was dated 74 seconds later than expected on average, cause unknown” matches the article’s summary, but “cause unknown” does not tell readers that the measure can rise without any change to the clock.  
  Fix: After the 74-second estimate, add “A longer gap before the last block or a shorter gap after it could raise the estimate without a clock change.”
- **F4** (major, rule 3, Bluesky, Nostr and X, parts 2–3): “5% would have mattered”, “600 would have mattered” and “acting together enough to matter” leave the benchmark implicit. These are the study’s thresholds, set before the test, for effects averaged across the network.  
  Fix: Say “We set 5% and 600 seconds in advance as the smallest effects that would matter.” In part 3, tie the interpretation to those figures: “This is evidence against miners regularly acting together to produce network-wide effects that large on average.”
- **F5** (major, rule 5, Bluesky, Nostr and X, part 1 chart): “Dot-and-interval chart, each estimate as a share of the smallest meaningful effect” matches the approved alt text and gives the chart’s units, but the supplied chart text does not show the source or date range, or give the caption’s takeaway.  
  Fix: Keep the approved alt text. Where the chart is used, credit “The Economic Node”, give the overall range “December 2009 to December 2026”, and retain the caption “Both tests land well short of the smallest effects we set in advance as worth reporting: the timestamp shift is 12.3% of its bar.”
- **F6** (minor, rule 0, X, part 1): The supplied “image alt” indicates a chart is planned for a text-only X thread.  
  Fix: If the chart is queued on X, remove it and its alt text. Keep the findings in the thread text.

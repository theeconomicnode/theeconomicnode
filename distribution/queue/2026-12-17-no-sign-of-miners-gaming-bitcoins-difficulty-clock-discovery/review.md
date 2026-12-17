# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.06.

No publication blocker. The figures and network-wide caveat are supported, but the post should clarify what Bitcoin measures, what the two percentages compare, and what counted as a meaningful slowdown.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “Slower blocks before a reset would make mining easier afterwards” leaves out which clock the reset uses. Bitcoin uses the times miners write into blocks, not the times the network sees them arrive. The study also used those written times.  
  Fix: Say: “About every two weeks, Bitcoin resets how hard mining is using the times miners write into blocks. A slower or later-dated end to that stretch would make mining easier afterwards, all else equal.”
- **F2** (major, rule 2, Bluesky, Nostr and X, part 2): “Within 2% of its usual pace” does not say what the pace was compared with. The study compared the last day with what the previous five days suggested, then subtracted the same comparison made in the middle of the stretch.  
  Fix: Replace “of its usual pace” with “of what the previous five days would suggest, after allowing for the same comparison in the middle of the stretch”.
- **F3** (major, rule 3, Bluesky, Nostr and X, part 2; Bluesky and Nostr, part 1 image alt): “−0.8% in one half of the data, +1.6% in the other” leaves the direction of each figure implicit and does not distinguish the half explored first from the 235 stretches used for the formal test.  
  Fix: Say: “−0.8% (faster) in the half we explored first; 1.6% slower in the 235 stretches we tested.”
- **F4** (major, rule 2, Bluesky, Nostr and X, parts 1 and 3): “No meaningful slowdown” and “effects smaller than we decided in advance would matter” do not give the study’s 5% benchmark. With “within 2%” as the headline figure, readers could mistake 2% for the cutoff.  
  Fix: Add in part 3: “We had set 5% in advance as the smallest last-day slowdown that would matter.”
- **F5** (minor, rule 0, Bluesky, Nostr and X, part 2; Bluesky and Nostr, part 1 image alt): “Since December 2009” gives the start but not the end of the fixed data range for the 470 stretches.  
  Fix: Use “from December 30, 2009 to December 12, 2026” for the full set of 470 stretches.
- **F6** (minor, rule 7, Bluesky, Nostr and X, parts 1–3): All three versions repeat the same copy, beginning “We found no meaningful slowdown”; only the link and image treatment differ.  
  Fix: Lead one version with the study’s slowdown question and another with the 1.6% result. Keep the network-wide caveat in each.

# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.06.

Hold for revision. The lead reads as a finding about miners’ behaviour generally, but the study found no meaningful last-day slowdown on average across the network. The figures are supported; the thread should make clear what they measure and which half of the data was tested.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “No sign that miners slow Bitcoin's blocks before its mining reset” drops three limits: the study tested the last day, measured the network-wide average, and ruled out a slowdown of a specified size. It did not establish that individual miners do not slow down. Part 3 restores some of that scope, but the opening needs to stand alone.  
  Fix: We found no meaningful slowdown in Bitcoin blocks on the last day before mining resets, on average across the network.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1): “Slower blocks before a reset would make mining easier afterwards” leaves out which clock the reset reads. It uses the times miners write into blocks, not the times the network saw them arrive.  
  Fix: If the last 2,016 blocks took more than two weeks according to the times miners wrote into them, mining gets easier.
- **F3** (major, rule 4, Bluesky, Nostr and X, part 2): “Within 2% of its usual pace (−0.8% in one half of the data, +1.6% in the other)” can sound like a comparison with Bitcoin’s usual block pace, and the signs do not tell the reader which half was slower. The figures compare the last day with the pace expected from the five days before it, allowing for the same comparison in the middle of the period.  
  Fix: We compared the last day with the pace expected from the five days before it, allowing for the same difference in the middle of the period. The last day was 0.8% faster in the half we explored first and 1.6% slower in the half we tested.
- **F4** (major, rule 3, Bluesky, Nostr and X, part 3): “Effects smaller than we decided in advance would matter” preserves the caveat but does not tell readers what counted as meaningful. The 2% in part 2 describes the estimates, not the cutoff the study used.  
  Fix: We set 5% slower in advance as the smallest last-day slowdown that would matter. The study cannot rule out smaller effects or isolated manipulation by one miner or pool.
- **F5** (minor, rule 0, Bluesky, Nostr and X, part 2; Bluesky and Nostr, part 1 image alt): “Since December 2009” gives the start but not the end of the fixed study period.  
  Fix: Use “December 30, 2009 to December 12, 2026” for the full set of 470 periods.

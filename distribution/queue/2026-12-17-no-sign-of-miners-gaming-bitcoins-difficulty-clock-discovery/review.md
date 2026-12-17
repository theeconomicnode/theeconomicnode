# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.08.

Hold for one material correction: part 2 gives the right 1.6% figure but does not make clear that the middle-of-period result was subtracted. The network-wide finding and the caveat about individual miners are supported.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 2): “The last day was about 1.6% slower than the pattern in the days before it, after the same comparison mid-period” reads as a direct comparison with earlier days. The 1.6% is what remained after subtracting the result of the same check halfway through each period.  
  Fix: We compared the last day with what the previous 5 days would predict. After subtracting the result of the same check halfway through each period, blocks came about 1.6% slower on the last day, on average.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 2): “The data fit 0.7% faster to 3.9% slower, below our 5% benchmark” does not clearly say that this is a range for the estimated average or that 5% was set before the test as the smallest slowdown that would matter.  
  Fix: The data were consistent with an average anywhere from 0.7% faster to 3.9% slower. The whole range was below the 5% we had set in advance as the smallest slowdown that would matter.
- **F3** (major, rule 2, Bluesky, Nostr and X, parts 1–2): “The reset uses the times miners write into blocks” explains the rule but leaves unstated that the study also used those written times. “Blocks did not meaningfully slow” can thus sound like a finding based on independently observed arrival times.  
  Fix: The reset and our test both use the times miners write into blocks, not when the network saw them arrive.
- **F4** (minor, rule 0, Bluesky, Nostr and X, parts 1–2 and image alt): “In the next two weeks,” “two-week periods” and “repeats every two weeks” can make the resets sound like calendar events. They happen every 2,016 blocks, roughly every two weeks.  
  Fix: Use “until the next reset” in part 1, “periods of about two weeks” in part 2 and “repeats about every two weeks” on the card and in its alt text.
- **F5** (minor, rule 0, Bluesky, Nostr and X, parts 1, 3 and 4): “Blocks did not meaningfully slow before” does not name the last day as clearly as part 2 does. “Miners who do give up their own blocks while off” can sound like miners forfeit blocks they already mined, and “It cannot rule out” has no clear subject at the start of part 4.  
  Fix: In part 1, say “blocks did not come meaningfully slower on the last day before the reset.” In part 3, say “Miners who switch off give up their chances at a reward while their machines are off.” Start part 4 with “The study cannot rule out.”
- **F6** (minor, rule 5, Bluesky, Nostr and X, image alt): “Across 470 periods since December 2009” leaves the end of the card’s data range open, and “Source: No sign of miners gaming Bitcoin's difficulty clock” does not use the published page title. The study URL is correct.  
  Fix: Give the range as “December 30, 2009 to December 12, 2026” and cite “Bitcoin's mining reset tempts miners. No sign they act on it,” v1.0. Keep the study URL.
- **F7** (minor, rule 0, Bluesky, Nostr and X, image alt): “Offsetting behaviour” uses UK spelling rather than the house’s US spelling.  
  Fix: Use “offsetting behavior” on the card and in the alt text.
- **F8** (minor, rule 9, X, part 1 image): The supplied image alt describes an attached “Data discovery card” and includes the study URL. The X version is text only under the house rule.  
  Fix: Remove the card and its alt text from X. Keep the thread text without a link.

# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-video

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.08.

Hold for revision: the 74-second result needs to be identified as an estimate from gaps between recorded block times, not as a measured delay. The network-wide slowdown finding and its figures are supported.

## Findings

- **F1** (critical, rule 2, Bluesky part 3, X part 3, YouTube paragraph 3): “Comparing the gaps before and after the last block gave an average of 74 seconds later than expected” does not say what was estimated to be later. It can read as if the last block actually arrived 74 seconds late. The next sentence rules out the need for a clock change, but it does not distinguish this estimate from a measured delay in arrival.  
  Fix: Using the times miners wrote into blocks, we compared the gaps on either side of the last block with gaps earlier in the same stretch. That gave an estimated shift towards a later recorded time of 74 seconds on average.
- **F2** (major, rule 2, Bluesky part 1, X part 1, YouTube paragraph 1): “The last day” and “the 5 days before it” sound like exact days, and “before Bitcoin reset” can make the final comparison sound as if it ends before the reset. The study used groups of 144 gaps between blocks, each about a day long; the final group includes the gap into the first block after the reset. “The middle of the period” and “mid-period” also appear before the stretch between resets is named.  
  Fix: We compared the last group of 144 gaps between blocks, about a day’s worth, with the pace suggested by the 5 groups before it. The last group runs into the first block after the reset. After subtracting the same comparison halfway between resets, blocks took about 1.6% longer than expected.
- **F3** (major, rule 2, Bluesky part 2, X part 2, YouTube paragraph 2): “Below the 5% slowdown we set in advance” does not say that 5% was the smallest slowdown the study had decided would matter. The stated range also treats each stretch as independent; the source says the range could be somewhat wider if neighbouring stretches move together.  
  Fix: The estimated range ran from 0.7% faster to 3.9% slower, below the 5% we had set as the smallest slowdown that would matter. The range could be somewhat wider if neighbouring stretches move together.
- **F4** (major, rule 2, Bluesky part 3, X part 3, YouTube paragraph 3): “74 seconds later than expected” lacks the 600-second benchmark in the standalone text, even though the claim table records it. “It went the other way: 48 seconds earlier” also makes the first half sound like it established an opposite shift, when that half's result was consistent with no shift.  
  Fix: The range was 18 to 132 seconds later, well below the 600 seconds we had set as the smallest shift that would matter. In the half we explored first, the estimate was 48 seconds earlier, but those data were also consistent with no shift.
- **F5** (major, rule 3, Bluesky part 4, X part 4, YouTube paragraph 4): “A slower end to the period would make mining easier afterwards” can be read as saying that any slowdown in the measured last day necessarily makes mining easier than it was before. The reset uses the recorded span of the period, and the comparison is with how hard mining would otherwise have been.  
  Fix: If the times miners wrote into blocks make the period look longer, mining is easier after the reset than it otherwise would be.
- **F6** (major, rule 5, Video alt, charts 2 and 3): Chart 2 says “averaged over the tested half” without giving its calendar range. Chart 3 lists approximate eras, but “to 2012” has no start date and “2022 to 2026” does not give the late-November cutoff. Both depend on the date range in the description of chart 1.  
  Fix: Give the tested date range with each chart: December 2009 to late November 2026.
- **F7** (minor, rule 5, Video alt, charts 1 and 2): Chart 1's description gives the tested estimates but mentions “the half explored first” only for its end date, without identifying its plotted results. Chart 2 omits the dashed 5% line and why it is shown.  
  Fix: For chart 1, add the estimates from the half explored first: 0.8% faster and 48 seconds earlier. For chart 2, note that the dashed 5% line is shown only for scale.
- **F8** (minor, rule 0, Video title): “Do miners slow down” can suggest that the study tracked what individual miners did. The study asks about collective behaviour and measures blocks across the network.  
  Fix: Do miners slow down together before Bitcoin resets how hard it is to mine?
- **F9** (minor, rule 0, Bluesky part 4, X part 4, YouTube paragraph 4): The explanation beginning “A slower end to the period” comes after “The averages cannot rule out,” so the copy returns to interpretation after giving its closing caveat.  
  Fix: Move the explanation of why slowing down might pay before the caveat about what the averages cannot rule out.

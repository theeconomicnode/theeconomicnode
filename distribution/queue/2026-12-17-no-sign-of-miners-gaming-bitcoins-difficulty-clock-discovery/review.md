# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

No publication-blocking finding. The figures and network-wide conclusion match the study, but the thread should make the comparison behind 1.6% clearer, especially on the discovery card.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, parts 1–2): “Blocks did not come meaningfully slower on the last day” can sound like a claim about observed arrivals over the final 24 hours. Part 1 does say the test uses the times miners write into blocks, but the study's “last day” is 144 gaps between blocks, ending at the first block after the reset.  
  Fix: In part 2, add: “We used the times miners wrote into blocks, not when the network saw them arrive. The last day covers 144 gaps between blocks and ends at the first block after the reset.”
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1): “A slower end would make mining easier until the next reset” can sound like a guarantee that mining gets easier than it was. The reset uses how long the whole period took according to the recorded times. A slower end can make mining easier than it would otherwise have been, even if mining still gets harder at the reset.  
  Fix: Use: “If a slower end makes the whole period look longer, mining is easier for everyone than it would otherwise be until the next reset.”
- **F3** (major, rule 3, Bluesky, Nostr and X, part 2): “After subtracting the same check halfway through, blocks came about 1.6% slower” gives the right figure but makes readers infer what was subtracted. The 1.6% is the last day's difference from what the previous five days predict, after allowing for the same difference halfway through.  
  Fix: Use: “We compared the last day with what the previous 5 days predicted. After allowing for the difference we found doing the same check halfway through, the last day took about 1.6% longer than expected, on average.”
- **F4** (major, rule 2, Bluesky, Nostr and X, part 3): “The data were consistent with an average from 0.7% faster to 3.9% slower” gives the approved bounds but does not say this is the study's 95% range or that it could be wider if neighboring periods move together.  
  Fix: Call it “the 95% range of values consistent with the data” and add: “If neighboring periods move together, the range could be wider.”
- **F5** (major, rule 2, Bluesky, Nostr and X, part 1 discovery-card alt text): “Within 2% of its trend in both halves of the data” repeats the approved discovery line, but on its own it reads as a direct comparison with the prior days. Both figures account for the same comparison halfway through. “In one” and “in the other” also leave out which half was explored and which was tested.  
  Fix: Use: “After allowing for the same comparison halfway through each period, the last day was 0.8% faster than expected in the half we explored first and 1.6% slower in the half we tested.” Keep the card and alt text aligned.
- **F6** (minor, rule 0, Bluesky, Nostr and X, part 1 discovery-card alt text): “Since December 2009” leaves the card's end date open, “every two weeks” makes an approximate schedule sound exact, and “offsetting behaviour” uses non-US spelling and is less plain than the caveat in the thread. The source credit gives the correct URL and version but not the current published title.  
  Fix: Use “December 30, 2009 to December 12, 2026,” “about every two weeks,” and “a network-wide average can hide behavior if miners' changes offset one another.” Credit “Bitcoin's mining reset tempts miners. No sign they act on it,” version 1.0.
- **F7** (minor, rule 7, Bluesky, Nostr and X, all parts): All three versions repeat the same thread verbatim, from “On average across the network” to the final caveat, apart from X's omitted link.  
  Fix: Give one version a distinct lead using the study's private cost and shared benefit, while keeping the measured finding in the first two sentences.
- **F8** (minor, rule 9, X, part 1 image attachment): The supplied “Data discovery card” alt text indicates an image attachment, but the house format for X is text only.  
  Fix: Remove the card and its alt text from X. Keep the X thread text only, with no study link.
- **F9** (note, rule 10, Claim table): The table attributes “It sees only the network as a whole, so offsetting behaviour would not show” to `study.json`'s `does_not_show` field. That field supports the preceding sentence, not this one. The page does support both, and it also supports the body figures that the table does not list.  
  Fix: Cite “What we can't tell” for the offsetting-behavior sentence and “No meaningful slowdown before the reset” or “Full results” for the body figures.

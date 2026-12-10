# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.04.

Revise before publishing. The discovery figures match the study, but the dollar comparison needs its measurement caveats, the cards need the sample scope and partial-year label, and X needs the study link.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1): “Among small bitcoin outputs (under $100, simple transactions)” gives the upper cutoff but omits the 1,000-sat eligibility floor. The reported share is not a share of all outputs under $100.  
  Fix: Specify “outputs of 1,000 sats or more (not OP_RETURN, not coinbase)” worth under $100 in simple transactions.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1; claim table): “The dollar share moved between 1.7% and 5.1% a year” gives the approved range but leaves out that it is net of chance and that the annual comparison starts in 2014. The dollar measure also misses some dollar-round amounts on volatile days.  
  Fix: Use “The share round in dollars, net of chance, moved between 1.7% and 5.1% a year since 2014.” If keeping the dollar comparison, add “Daily closing prices miss some dollar-round amounts on volatile days.”
- **F3** (major, rule 3, Bluesky, Nostr and X part 1; claim table): “Round-bitcoin amounts are fading” follows evidence about two period averages but reads as a broader, continuing trend. The observation is about eligible small on-chain outputs, including change, not about payments or how people choose amounts. The sentence is also missing from the claim table.  
  Fix: Delete “Round-bitcoin amounts are fading” and let the two period averages state the observation. If retaining an interpretation, use “this one measure shows no sign of round-bitcoin amounts spreading among small on-chain outputs” and cite “What it means” in the claim table.
- **F4** (major, rule 10, Bluesky, Nostr and X parts 1–2): Flag for human approval: the post puts the dollar range next to the 1,000-sat decline but omits that bitcoin still leads at 1,000 sats. Then “the bitcoin test is a fixed sat step” leaves it unclear that the page’s discussion of the mechanical effect describes the 10,000-sat test. The threshold changes the interpretation of the comparison.  
  Fix: If keeping the dollar comparison, add “At 1,000 sats, bitcoin rounding still leads; the dollar lead holds only at 10,000 sats.” In part 2, use “The bitcoin test is a fixed step of 10,000 sats” and “The fixed-step effect remains untested.”
- **F5** (major, rule 5, Bluesky and Nostr part 1 image alt): The card description gives the source, figures and periods, but “the share round to 1,000 sats” does not identify the measured population, and “2022–26” does not say 2026 is partial.  
  Fix: Add “Small outputs (under $100) in simple transactions” and label the later period “2022–26 (2026 partial).”
- **F6** (major, rule 9, X part 2): The thread ends after “no result here shows that anything is priced in dollars or in bitcoin” without linking to the original study.  
  Fix: End with https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/.
- **F7** (minor, rule 7, Bluesky, Nostr and X parts 1–2): All three platforms repeat the same “21.5% → 6.7%” opening, evidence and caveat verbatim.  
  Fix: Keep the discovery comparison on one platform and use distinct evidence from “In 30 seconds” on the others, such as the 2025 comparison at both sat thresholds or the large-output comparison with its caveat.

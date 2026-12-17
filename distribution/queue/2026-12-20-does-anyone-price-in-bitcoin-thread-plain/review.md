# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

Block publication on all three platforms. The opening gives the comparison a wider scope than the study measured, and Part 3 presents the adjusted 3.9% estimate as if it were the share actually within 1% of a round dollar figure.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, parts 1–2): Part 1 says the comparison is among all “pieces of bitcoin worth under $100 on the blockchain”. The finding is for pieces of at least 1,000 sats created in a specific group of transactions. Part 2 adds the minimum and the one-or-two-piece rule, but still includes transactions that combine three or more pieces into one, which the study excluded.  
  Fix: Put the scope in Part 1: “We counted pieces of bitcoin worth under $100 and at least 1,000 sats, created by transactions making 1 or 2 new pieces. We left out transactions that combined 3 or more pieces into 1.” Keep the other exclusions in Part 2.
- **F2** (critical, rule 8, Bluesky, Nostr and X, parts 1 and 3): “Round 10,000-sat amounts”, “round 1,000-sat amounts” and “round to 10,000 sats” do not explain the study's rule. A reader could take these to mean amounts rounded to the nearest step rather than amounts that already divide evenly by it.  
  Fix: In Part 1, say “amounts that divide evenly by 10,000 sats” and “amounts that divide evenly by 1,000 sats”. Use “exact multiples” for the figures in Part 3.
- **F3** (critical, rule 2, Bluesky, Nostr and X, part 1): “After subtracting chance” neither explains what was subtracted nor makes clear that the adjustment applies only to the dollar share. The two bitcoin shares in the comparison are unadjusted.  
  Fix: Attach the explanation to the dollar share: “For dollars, we subtracted the share we’d expect to land near a round figure by chance. The bitcoin shares are direct counts.”
- **F4** (critical, rule 4, Bluesky, Nostr and X, part 3): “3.9% were within 1% of a round dollar figure” states the raw test result, even though the parenthesis calls it an estimate after subtraction. The raw share was 7.452%; 3.9% is the reported adjusted estimate.  
  Fix: Say “Using bitcoin’s dollar price at the end of each day, we counted amounts within 1% of the study’s round dollar figures. After subtracting the share expected there by chance, the 2025 estimate was 3.9%.”
- **F5** (major, rule 2, Bluesky, Nostr and X, part 1): “We can't see Lightning or prices” blurs two different limits. The study uses bitcoin market prices, but cannot tell what goods or services cost. It cannot see individual Lightning payments, though funding and settlement transactions can appear on the chain.  
  Fix: Say “We can’t see individual Lightning payments or tell what goods or services are priced in.”
- **F6** (major, rule 10, Bluesky, Nostr and X, part 2 chart and accompanying text): Flag for human approval: the long-run fall “from about 31% to under 1%” is supported, but the thread does not say that some of the fall may come from the test itself. As bitcoin’s dollar price rose, more small amounts became too small to be exact multiples of 10,000 sats. The study did not establish how much this explains.  
  Fix: Add to the chart caption: “As bitcoin’s price rose, more small amounts fell below 10,000 sats and could not pass that test. The study can’t say how much of the decline this explains.”
- **F7** (major, rule 5, Bluesky, Nostr and X, part 2 image alt and chart caption): The alt text retains the units, date range and trend, but “Source: The Economic Node, own full node” drops the published chart’s run attribution. The chart explanation also drops the stretched scale and the warning that data such as images may inflate the 2023 bitcoin shares. Part 2 mentions images but does not explain their effect on the chart.  
  Fix: Use “Source: The Economic Node, main run of December 10, 2026.” Keep the chart’s reading notes in the caption: the scale stretches small numbers, the early years include dice-gambling and spam, and pieces carrying data such as images may inflate the 2023 bitcoin shares.
- **F8** (minor, rule 0, Bluesky, Nostr and X, thread order): The exclusions in “We counted pieces of 1,000 sats or more” and “We left out mining reward transactions” come before the numerical evidence in Part 3. The reader has to get through the methods before seeing the size of the difference.  
  Fix: Keep the population and pricing caveat in the opening. Put the 3.9%, 2.0% and 5.6% comparison before the detailed exclusions, and keep the study link last where links are allowed.
- **F9** (minor, rule 7, Bluesky, Nostr and X, all parts): All three versions repeat the same thread beginning “In 2025, among pieces of bitcoin worth under $100”, with only the link omitted on X.  
  Fix: Give one version a distinct, supported lead, such as the 2025 comparison at both bitcoin steps, while keeping the same population and caveat.
- **F10** (minor, rule 9, X, part 2 image): The “Line chart, 2014 to 2026” alt entry indicates a planned image on X, where the house version is text only.  
  Fix: Omit the chart attachment and its alt text on X; retain the supported comparison in the thread text.

# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.06.

Revise before publishing. The reported percentages and chart trends match the study, but the thread overstates what is known about the timestamping procedure, omits qualifications that affect the rounding comparison, and leaves X without a study link.

## Findings

- **F1** (major, rule 3, Bluesky, Nostr and X parts 1 and 4): “Is bitcoin becoming the money people count in?” asks about a change in monetary use, while “when small amounts move” leaves the measured unit implicit. Part 4 rules out an inference about prices but not about which currency people had in mind or whether Bitcoin is moving through a monetary stage.  
  Fix: Open with “The blockchain offers little sign that small amounts are increasingly round in bitcoin.” Add to part 4: “Rounding doesn't identify prices, the currency anyone thinks in, or a monetary stage.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 2): “Outputs under $100 in simple transactions” leaves out the 1,000-sat eligibility floor and does not define “simple.” The floor matters when comparing exact-multiple tests, and the transaction shape is not a payment classification.  
  Fix: Specify “transaction outputs of 1,000 sats or more (not OP_RETURN, not coinbase)” in “simple transactions (one or two outputs, not a consolidation).”
- **F3** (major, rule 2, Bluesky, Nostr and X parts 2–3): “3.9% were round in dollars (net of chance)” gives the correct estimate, but the thread explains only the mechanical limitation of the sat test. The dollar estimate uses the daily close, which misses some dollar-round amounts on volatile days; the calm-day check matters to interpreting the lead.  
  Fix: Use “estimated share” for the dollar result and add: “Daily closing prices miss some dollar-round amounts on volatile days; the calm-day check keeps the 2025 crossover.”
- **F4** (note, rule 0, Bluesky, Nostr and X part 2): “Count 1,000-sat amounts too” uses shorthand found on the page, but it can be read as adding a separate category. The 5.6% is the share at the finer threshold, which already includes multiples of 10,000 sats.  
  Fix: Use “multiples of 1,000 sats” for the 5.6%.
- **F5** (major, rule 2, Bluesky, Nostr and X parts 1–3): “Are they round in dollars, or round in bitcoin?” can read as a choice between mutually exclusive categories. An output can count in both, and the study has not established whether its chance correction accounts for that overlap.  
  Fix: Add: “An output can count in both units. … We have no evidence on whether the chance correction offsets this.”
- **F6** (major, rule 2, Bluesky, Nostr and X part 3): “Change is included” omits that change cannot be separated and could shift either share. “Lightning and custodial payments aren't visible one by one” omits where they aren't visible: on the chain.  
  Fix: Use “Outputs, not payments: change outputs are included and cannot be separated” and “Lightning and custodial payments are not visible one by one on the chain.”
- **F7** (major, rule 5, Bluesky and Nostr part 2 image alt and chart caption): The alt text gives the approved percentages, units and 2014–2026 chart range, including the partial final year. But “Source: The Economic Node, own full node” credits only the output data, not the daily USD price used for the dollar series. No separate trend caption is supplied; the accompanying post text gives only the 2025 comparison.  
  Fix: Credit “Data from our own full node” and “Bitview daily USD close.” Use “Most of the long-run change comes from round-bitcoin amounts fading” as the caption.
- **F8** (critical, rule 1, Bluesky, Nostr and X part 5): “Timestamped them on Bitcoin before the second scan's outputs were opened” asserts an anchoring method and a specific point when scan outputs were accessed. The metadata gives UTC timestamps, and the page says predictions were fixed before results were examined. Neither establishes the extra procedural details.  
  Fix: Use “Tested against predictions fixed before the results were examined.”
- **F9** (major, rule 2, Bluesky, Nostr and X part 5): “The second scan … then ran the tests once” omits that the test scan reread the same blockchain as the earlier scan that suggested the predictions. Fixing predictions in advance did not make the second scan an independent sample.  
  Fix: Add: “The scan that tested our predictions re-read the same blockchain as the earlier scan that suggested them, so it isn't an independent sample.”
- **F10** (minor, rule 0, Bluesky, Nostr and X parts 1 and 3–5): The thread opens with a question rather than the observation, and “then ran the tests once” puts methodological evidence after the interpretive caveats. That breaks the house order.  
  Fix: Open with “The blockchain offers little sign that small amounts are increasingly round in bitcoin.” Put “Tested against predictions fixed before the results were examined” with the figures, before the interpretation and caveats. End with the study link.
- **F11** (major, rule 9, X part 5): The thread ends at “then ran the tests once” without linking to the original study.  
  Fix: Add https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/
- **F12** (note, rule 9, Bluesky and Nostr part 5): The URL goes to the right study, but “The study, data and code” promises access to artifacts that the supplied page text and metadata do not establish are available at that link.  
  Fix: Use “Does anyone price in bitcoin?” with the existing study URL.
- **F13** (minor, rule 7, Bluesky, Nostr and X threads): The threads repeat “Is bitcoin becoming the money people count in?” and the same sequence of findings and caveats verbatim. The chart and link omissions on X do not create a distinct informational angle.  
  Fix: Use a different published observation to lead one version, such as “The share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26.”
- **F14** (minor, rule 8, Bluesky, Nostr and X visible thread text): The visible text gives a useful 2025 snapshot, but “Dollars lead at one level of rounding, bitcoin at a finer one” leaves out the study's main explanation of how the gap changed. The trend is described only in the Bluesky and Nostr alt text and is absent from X.  
  Fix: Add “Most of the long-run change comes from round-bitcoin amounts fading.”
- **F15** (note, rule 0, Claim table): “When people send small amounts of bitcoin…” is listed twice with identical wording from the finding sentence and chart caption. Meanwhile, the procedural claim in part 5 and the quantitative chart alt text have no dedicated support rows.  
  Fix: Keep one row for the repeated finding. Cite `key_chart.alt` for the plotted trends and “Tested against predictions fixed before the results were examined” for the revised procedure wording.
- **F16** (major, rule 10, Bluesky, Nostr and X parts 1–5): Flag for human approval: “the money people count in,” “Dollars lead,” and “timestamped them on Bitcoin” together can make a threshold-dependent description of one ledger sound like a stronger test of monetary behavior.  
  Fix: Use the published limits: “These numbers describe how amounts are written, not what anything is priced in” and “It tests predictions fixed in advance, using splits the earlier scan didn't have.”

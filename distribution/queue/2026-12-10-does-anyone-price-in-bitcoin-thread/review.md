# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

Hold for revision. The 2025 figures and the figures in the chart alt text match the study, but the protocol line claims more than the source establishes, the threads omit material measurement caveats, and X does not link to the study.

## Findings

- **F1** (critical, rule 1, Bluesky, Nostr and X part 5): “We fixed the test and timestamped it on Bitcoin before examining the confirming data” goes beyond the source. The protocol fields list UTC timestamps but do not establish an on-Bitcoin timestamp. The page says predictions were fixed before the results were examined, not that the underlying data had not already been examined.  
  Fix: Tested against predictions fixed before the results were examined.
- **F2** (major, rule 10, Bluesky, Nostr and X part 5): “Confirming data” can imply a fresh sample or a broader confirmation than the published outcome. The test re-read the same blockchain. Flag the evidence-stage wording for human approval.  
  Fix: Confirmed, narrower. The scan that tested our predictions re-read the same blockchain as the earlier scan that suggested them, so it isn't an independent sample.
- **F3** (major, rule 3, Bluesky, Nostr and X parts 1 and 4): “Is bitcoin becoming the money people count in?” opens with a question about people and a monetary stage rather than the observed change in output amounts. Part 4 rules out a conclusion about prices, but does not explicitly rule out an inference about which currency people had in mind.  
  Fix: Open with “The blockchain offers little sign that small amounts are increasingly round in bitcoin.” In part 4, add “Rounding shows how amounts were written, not what people intended.”
- **F4** (major, rule 2, Bluesky, Nostr and X part 2): “Outputs under $100 in simple transactions” does not state the 1,000-sat eligibility floor or define “simple.” The floor matters to the 1,000-sat share: the denominator is not all outputs under $100.  
  Fix: Transaction outputs of 1,000 sats or more (not OP_RETURN, not coinbase) in simple transactions (one or two outputs, not a consolidation), by dollar size at the daily close.
- **F5** (note, rule 3, Bluesky, Nostr and X part 2): “Count 1,000-sat amounts too and bitcoin reaches 5.6%” can be read as adding a separate group, or as counting only outputs of exactly 1,000 sats. The 5.6% is the share of all eligible outputs that are exact multiples of 1,000 sats, including multiples of 10,000 sats.  
  Fix: 5.6% were multiples of 1,000 sats.
- **F6** (major, rule 2, Bluesky, Nostr and X parts 2–3): “3.9% were round in dollars (net of chance)” gives the right estimate, but the caveat covers only the mechanical effect on the bitcoin measure. It omits the dollar measure’s sensitivity to daily closing prices and the published check on whether that changes the crossover.  
  Fix: Daily closing prices miss some dollar-round amounts on volatile days; the calm-day check keeps the 2025 crossover.
- **F7** (major, rule 2, Bluesky, Nostr and X parts 1–3): “Round in dollars, or round in bitcoin?” can suggest mutually exclusive categories. The same output can count in both, and the study does not establish that the chance correction offsets the overlap.  
  Fix: An output can count in both units. We have no evidence on whether the chance correction offsets this.
- **F8** (major, rule 2, Bluesky, Nostr and X part 3): “Change is included” leaves out that change cannot be separated and could shift either share. The output-versus-payment distinction does not resolve that measurement issue.  
  Fix: Outputs, not payments: change outputs are included and cannot be separated. Change can land in the bitcoin count, near a round dollar figure, or in the background band, so it could shift either share.
- **F9** (note, rule 8, Bluesky, Nostr and X part 2, especially X): “Dollars lead at one level of rounding, bitcoin at a finer one” conveys the threshold comparison but drops the study’s main long-run interpretation. Bluesky and Nostr show the trend in their chart descriptions; the supplied X thread gives only the 2025 snapshot.  
  Fix: Most of the long-run change comes from round-bitcoin amounts fading.
- **F10** (note, rule 5, Bluesky and Nostr part 2 images): The supplied alt text retains the units, date range, partial-year cutoff and full-node attribution. No visible caption is supplied for review, and “Source: The Economic Node, own full node” does not identify the price input for the dollar series.  
  Fix: Caption: “Most of the long-run change comes from round-bitcoin amounts fading.” Source: “Data from our own full node”; “Bitview daily bitcoin price in US dollars (close).”
- **F11** (minor, rule 7, Bluesky, Nostr and X parts 1–5): The three threads repeat the same substantive copy verbatim, from “Is bitcoin becoming the money people count in?” through the limitations. Removing the link on X is not a distinct treatment.  
  Fix: For X, lead with “Less than before: the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26.”
- **F12** (major, rule 9, X part 5): “The study, its data, code and reviews are on our site” supplies no link to the original study.  
  Fix: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/
- **F13** (note, rule 2, Claim table, limitations row): “Lightning and custodial payments not visible” drops “one by one on the chain.” The page says funding and settlement transactions are visible.  
  Fix: Lightning and custodial payments are not visible one by one on the chain.

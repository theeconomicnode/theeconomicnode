# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-video

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.06.

Hold for revision and human approval. The headline comparison and chart figures match the study, but the package does not answer its pricing title with the study’s central caveat: output rounding does not show what anything is priced in.

## Findings

- **F1** (major, rule 2, Bluesky part 1, X part 1, YouTube part 1, and video): The copy stops at “It does not exceed the share that are multiples of 1,000 sats.” With the video titled “Does anyone price in bitcoin?”, neither the copy nor the supplied video text explains that the comparison does not identify prices or the currency people had in mind.  
  Fix: These numbers describe how amounts are written, not what anything is priced in.
- **F2** (major, rule 2, Video trend caption and corresponding claim-table entry): “When people send small amounts of bitcoin” is the published caption, but without the surrounding qualification it can read as a finding about people or payments. The study counts on-chain outputs, including change, and does not observe individual Lightning or custodial payments.  
  Fix: Outputs, not payments: change outputs are included and cannot be separated. Lightning and custodial payments are not visible one by one on the chain.
- **F3** (major, rule 3, Video trend caption and corresponding claim-table entry): “Mainly because round-bitcoin amounts have become much rarer than ten years ago” describes what drove the long-run change in the measured gap. It does not explain why people chose amounts or fully explain the 2024–25 crossover, when both shares moved.  
  Fix: Over ten years, most of the change in the gap came from bitcoin rounding fading; the final 2024–25 step came from both sides. The bitcoin test is a fixed sat step, which grew stricter for small outputs as the price rose; its effect is untested.
- **F4** (major, rule 2, Video size caption and corresponding claim-table entry): “Far more often round in bitcoin than in dollars, at 10.9% against 0.4%” is accurate at the 10,000-sat threshold, but the standalone caption does not name that threshold or explain that the grid works differently for small and large outputs.  
  Fix: About 11% of large simple outputs are exact multiples of 10,000 sats, such as 0.25 or 1.5 BTC, against 0.4% round in dollars. Most are round in neither. Small outputs can fall below the 10,000-sat grid, large ones never do, and the chain can't tell savings from payments or moves between accounts. So we don't read this as evidence of pricing either way.
- **F5** (major, rule 5, Video alt, trend chart): “2014 to 2026” does not say that 2026 is partial. The social copy says “2026 so far,” but the chart description should carry that qualification on its own.  
  Fix: 2014 to 2026 (2026 partial; data through December 9, 2026).
- **F6** (major, rule 5, Video alt, size chart): “3.9% round in dollars” omits the chance correction, and “5.6% of 1,000 sats” can be read as a fraction of a sat amount rather than a share of outputs. The later triples rely on the reader inferring the series order.  
  Fix: Share round in dollars (net of chance) and share that are multiples of 10,000 or 1,000 sats.
- **F7** (note, rule 5, Video, both charts): The alt says “2 charts from the study, each with its published caption,” but does not establish that a source credit is visible on each chart in the rendered video.  
  Fix: Does anyone price in bitcoin? https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/
- **F8** (major, rule 9, Bluesky part 1 and X part 1): Both versions end at “multiples of 1,000 sats.” Only the YouTube description links to the original study.  
  Fix: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/
- **F9** (minor, rule 7, Bluesky part 1, X part 1, and YouTube part 1): All three versions repeat “Among outputs worth under $100 in simple transactions…” verbatim. The observation is substantive, but the platform versions do not offer distinct evidence from the study.  
  Fix: Small outputs (under $100) in simple transactions, 2025: 3.9% were round in dollars and 2.0% were round to 10,000 sats. Counted down to 1,000 sats, 5.6% were round in bitcoin.
- **F10** (minor, rule 8, YouTube part 1): The description moves from “It does not exceed the share that are multiples of 1,000 sats” straight to “The full study.” It states the comparison but leaves the evidence and long-run interpretation to the video rather than giving them in the description before the caveat and link.  
  Fix: Less than before: the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26. Most of the long-run change comes from round-bitcoin amounts fading.
- **F11** (major, rule 10, Video title, title card, and chart sequence): Flag for human approval: pairing “Does anyone price in bitcoin?” with rounding charts and no explicit pricing caveat can make a descriptive result look like an answer about what people price in. The untested effect of the fixed sat step also matters when interpreting both charts.  
  Fix: No result here shows that goods or services are priced in dollars, or in bitcoin. How much of the decline and the size pattern the fixed step explains, and whether a round $50 is a price or a purchase of $50 of bitcoin.

# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-narrated

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.04.

The headline matches the approved short answer, keeps both sat thresholds, and does not turn output rounding into a claim about prices or payments. Add the missing measurement qualifications to the description and verify the narration and chart cards against the published study before approval.

## Findings

- **F1** (major, rule 2, YouTube part 1, opening claim and claim table): “Among outputs worth under $100 in simple transactions” matches the approved short answer, but the standalone description does not state which outputs enter the denominator. In particular, outputs below 1,000 sats are excluded, which matters when comparing exact sat multiples.  
  Fix: After the opening claim, add the study's unit: “transaction outputs of 1,000 sats or more (not OP_RETURN, not coinbase)”.
- **F2** (major, rule 2, YouTube part 1, caveats): The description gives the fixed-sat-step limitation but omits the corresponding limitation on the dollar measure. “Net of chance” does not account for dollar-round outputs missed when the price moves within a day. The published calm-day check preserves the 2025 crossover.  
  Fix: Add: “Daily closing prices miss some dollar-round amounts on volatile days; the calm-day check keeps the 2025 crossover.”
- **F3** (major, rule 2, YouTube part 1, caveats): “We count outputs, not payments, and change is included” does not say that change cannot be separated. The published page explains that it could shift either share.  
  Fix: Use: “Outputs, not payments: change outputs are included and cannot be separated.”
- **F4** (minor, rule 0, YouTube part 1, description order): The description moves from the comparative finding straight to “The study's text, read by an AI-generated voice,” before giving the measured shares or explaining what drove the long-run change.  
  Fix: After the opening claim, add: “Small outputs (under $100) in simple transactions, 2025: 3.9% were round in dollars and 2.0% were round to 10,000 sats. Counted down to 1,000 sats, 5.6% were round in bitcoin.” Then add: “Most of the long-run change comes from round-bitcoin amounts fading.” Move the narration note below the study link.
- **F5** (note, rule 2, YouTube part 1, opening date range): “2026 so far” is accurate as published, but in a scheduled video it can be read as data through the upload date rather than the study's fixed cutoff.  
  Fix: Replace “2026 so far” with “2026 (partial)” and add “with data through December 9, 2026.”
- **F6** (major, rule 5, Video, chart cards): The alt text says the video shows “the study's charts,” but the chart cards are not supplied. The alt text does not establish that the displayed charts retain their sources, units, date ranges and meaningful captions.  
  Fix: Check both cards before approval. Retain the published captions and source labels, use shares in percent, and retain “2014 to 2026” for the trend chart and “2025” for the size chart.

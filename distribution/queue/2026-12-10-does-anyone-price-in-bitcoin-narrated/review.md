# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-narrated

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

The headline matches the approved short answer and preserves both sat thresholds and the distinction between rounding and pricing. Revise the description to specify which outputs were counted, restore the dollar-detection caveat, and avoid calling the narration the full study; hold video approval until the narration and charts are checked.

## Findings

- **F1** (critical, rule 1, YouTube part 1, narration description): “The full study” overstates what the video contains: the next sentence says “Tables and code are left out,” and the published text refers readers to layer 2 for tables and further checks.  
  Fix: Replace “The full study” with “The study.” Keep “Tables and code are left out; the page is the authoritative version.”
- **F2** (major, rule 2, YouTube part 1, opening result): “Among outputs worth under $100 in simple transactions” matches the short answer, but the standalone description leaves the denominator underspecified. In particular, outputs below 1,000 sats are excluded from the comparison, not counted as failing either sat test.  
  Fix: Add the approved scope: “transaction outputs of 1,000 sats or more (not OP_RETURN, not coinbase)” and “simple transactions (one or two outputs, not a consolidation), by dollar size at the daily close.”
- **F3** (major, rule 2, YouTube part 1, caveats): “The bitcoin test is a fixed sat step” gives the mechanical limitation on the bitcoin side but leaves out the corresponding dollar-detection limitation and the check that addresses it.  
  Fix: Add: “Daily closing prices miss some dollar-round amounts on volatile days; the calm-day check keeps the 2025 crossover.”
- **F4** (major, rule 2, YouTube part 1, caveats): “We count outputs, not payments, and change is included” does not say that change cannot be separated and can shift either share. Inclusion alone does not convey the resulting uncertainty in the comparison.  
  Fix: Use the page’s wording: “Change can land in the bitcoin count, near a round dollar figure, or in the background band, so it could shift either share. This data can't separate it.”
- **F5** (major, rule 10, Video and video alt): The claims that “every word is the published text, approved by a human editor” and that the video shows “the study's charts” cannot be checked without the transcript, approval record and chart frames. A change to a spoken qualification or a missing chart label could materially change the interpretation.  
  Fix: Before approval, compare the narration and subtitles with version 1.0 and confirm human sign-off. Check that the charts retain their published captions, percentage-share units, source labels, and date ranges: 2014 to 2026 for the trend chart and 2025 for the output-size chart.
- **F6** (minor, rule 0, YouTube part 1, description order): The description moves from “Among outputs worth under $100” straight to “The full study, read by an AI-generated voice.” The production note interrupts the house order, and the description gives the comparison without the published figures or the interpretation of the long-run change.  
  Fix: Move the narration note below the study link. After the opening, add: “Small outputs (under $100) in simple transactions, 2025: 3.9% were round in dollars and 2.0% were round to 10,000 sats. Counted down to 1,000 sats, 5.6% were round in bitcoin.” Then add “Most of the long-run change comes from round-bitcoin amounts fading” before the caveats.
- **F7** (note, rule 2, YouTube part 1, opening result): “2026 so far” correctly signals a partial year, but on the scheduled publication date it can read as current through that date rather than through the study’s fixed cutoff.  
  Fix: Add “with data through December 9, 2026.”

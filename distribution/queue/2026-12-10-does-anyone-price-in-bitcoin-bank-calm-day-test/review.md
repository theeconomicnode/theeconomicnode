# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-calm-day-test

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.02 (one call shared by 6 posts on the same source).

Hold for the population correction. The calm-day result and the four volatility-band figures match the study, but the post needs to distinguish the calm-day test from the chart's calmest band.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt): “Outputs [worth] under $100 in simple transactions” gives the results a broader denominator than the study used. The 1,000-sat minimum matters here: outputs below it were not counted, and cannot be multiples of either bitcoin step.  
  Fix: Specify “eligible” outputs and restore “of 1,000 sats or more” wherever the population is stated.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): “From 2025” gives the correct crossover date under the rule, but does not distinguish the lasting lead from earlier calm-day leads. It also leaves the end of the measured period unstated.  
  Fix: Use “the rule we set in advance dates the lasting lead to 2025” and “2026 figures are partial: to December 9 (to December 8 for calm days).”
- **F3** (major, rule 3, Bluesky, Nostr and X part 1, read with the chart): The chart's “Under 2%” band can be mistaken for the “calm days” used in the dating test. The 5.5% figure describes the calmest band, not the full calm-day group. X's “Those days differ in activity, not only detection” is supported, but the check does not separate the two effects.  
  Fix: Distinguish “Price moved under 2% (calmest days)” from “A calm day here is one when bitcoin's daily high and low ... were within about 3% of each other.” On X, retain “it can't separate detection from changes in the mix of activity.”
- **F4** (major, rule 10, Bluesky and Nostr part 1): “By our advance rule” is accurate about dating the crossover. Have a human check that readers won't take it to mean the frozen amendment named simple transactions as the primary calm-day population. The code chose that group before the run; the amendment named all shapes combined.  
  Fix: If retaining the protocol reference, make the distinction explicit: “The amendment names all shapes combined ... Our code used simple transactions as primary. ... Both give 2025 and class C1.”
- **F5** (major, rule 2, X part 1): “Dollars lead 10,000-sat rounding” is expressly limited to one step, but X drops the companion result that explains how narrow the lead is. The post also doesn't say what the calm-day check leaves unresolved.  
  Fix: Add “At 1,000 sats bitcoin rounding still leads,” qualified by “all days.” If discussing what the check resolves, retain “The fixed-step effect remains untested.”
- **F6** (major, rule 5, Bluesky, Nostr and X image alt): “5.5% round in dollars” does not identify the dollar series as a net estimate in the chart description, and the supplied description gives no source credit. The figures, percentage units and 2025 date range otherwise match.  
  Fix: Label the dollar series “round in dollars (net of chance)” and retain “Source: The Economic Node, calm-day check of December 10, 2026. Daily high and low from Kraken XBTUSD.”
- **F7** (minor, rule 9, X image alt): The “Bar chart for 2025” alt text indicates an image is planned for a text-only X version.  
  Fix: Keep the comparison in the X text and remove the image and its alt text.

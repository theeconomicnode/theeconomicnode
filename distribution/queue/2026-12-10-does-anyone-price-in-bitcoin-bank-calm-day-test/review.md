# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-calm-day-test

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.09.

No publication blocker. The figures and crossover year match the study, but the copy should distinguish the all-days 1,000-sat result from the calm-day check and make clear what the volatility comparison cannot show.

## Findings

- **F1** (major, rule 2, Bluesky and Nostr part 1): “Not 1,000-sat multiples” follows “on calm days too”, leaving it unclear whether the finer comparison was also tested on calm days. The published calm-day table compares dollars with 10,000-sat multiples; the reported 1,000-sat test pools all days.  
  Fix: Replace the fragment with “On all days, the estimated share that are round in dollars (net of chance) does not exceed the share that are multiples of 1,000 sats.”
- **F2** (major, rule 2, Bluesky and Nostr part 1 and chart alt text): “2025–early Dec 2026” is accurate but obscures the two cutoffs. The text also leaves “calm days” undefined next to a chart whose calmest band is under 2%, whereas the main calm-day check uses about 3%.  
  Fix: Specify “daily range within about 3%” for the calm-day check and “2026 figures are partial: to December 9 (to December 8 for calm days).” Keep the chart labelled 2025.
- **F3** (major, rule 10, Bluesky and Nostr part 1): Flag “our advance rule dates the lasting lead to 2025” for human review. The dating rule was set in advance, but the frozen amendment named all shapes combined as the calm-day population. The code's choice to use simple transactions as primary was logged before the run but was not in the frozen text. Both populations give 2025.  
  Fix: Use the result without the protocol shorthand: “Since 2025, dollars lead on all days and on calm days.” Keep the stated population and 10,000-sat comparator.
- **F4** (major, rule 2, Bluesky and Nostr part 1): “On calm days too” reports the robustness check accurately, but the check addresses missed dollar rounding, not whether the fixed 10,000-sat test grew mechanically stricter for small outputs.  
  Fix: Add “The bitcoin test is a fixed step of 10,000 sats. The fixed-step effect remains untested.”
- **F5** (major, rule 3, X part 1): “Those days carry different activity, not only different detection” echoes the article, but the text gives only the dollar percentages before drawing that interpretation. The evidence for a difference in activity is that the bitcoin-round share also rose; the check cannot separate the two effects.  
  Fix: Use “The bitcoin share also rose somewhat on volatile days, from 1.9% to 2.8%,” and “it can't separate detection from changes in the mix of activity.”
- **F6** (minor, rule 0, Bluesky, Nostr and X part 1): The opening “Outputs of 1,000+ sats under $100 in simple transactions” stacks unexplained terms. “Dollar-round sums … top” and “at 1,000 sats, bitcoin still leads” also make readers infer that the study compares shares and that 1,000 sats is a rounding step, not an exact output amount.  
  Fix: Use the study's glosses “a coin that a transaction creates” and “a sat is a hundred-millionth of a bitcoin”, and name the measured shares. For X, use “5.6% of the same outputs were round in bitcoin”, counting “1,000-sat amounts too”, against “3.9% round in dollars” in 2025.
- **F7** (minor, rule 0, X image attachment): The “Bar chart for 2025” image alt indicates an attachment on a channel that is text only by house rule.  
  Fix: Remove the image and alt text. Keep the published percentages in the post text.

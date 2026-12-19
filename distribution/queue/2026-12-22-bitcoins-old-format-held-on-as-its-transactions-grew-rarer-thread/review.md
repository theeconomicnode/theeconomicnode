# Outside review of 2026-12-22-bitcoins-old-format-held-on-as-its-transactions-grew-rarer-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Do not publish yet. Both findings need their measured transaction population restored, and the pooled share and inferred change need clearer qualification.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Transactions paying from the original kind of address” presents the 94.7% share as applying more broadly than the study measured. It covers transactions paying only from old-format addresses and creating exactly two outputs.  
  Fix: Specify transactions paying only from old-format addresses that create exactly two separate amounts.
- **F2** (critical, rule 4, Bluesky, Nostr and X, part 1): “94.7% of the time in 2019 to 2020 and in 2023 to 2026” can read as the share in each period. It is the combined share across both periods, with busier years counting for more.  
  Fix: Say “94.7% across both tested periods together,” and specify that 2026 covers January to November.
- **F3** (critical, rule 2, Bluesky, Nostr and X, parts 1 and 3): “Where the change could be identified” and “where the change could be identified” present the labels as known. The study inferred change using a round-amount rule; the labels are not certain, and the direction of any bias is unknown.  
  Fix: Say the change was inferred from a round amount, an informed guess rather than a certainty.
- **F4** (critical, rule 2, Bluesky, Nostr and X, part 2): “Transactions paying from the original kind of address” and the weekly counts omit that these are two-output transactions paying only from old-format addresses where change was identified. The figures are not counts of all transactions paying from old-format addresses.  
  Fix: Say: “We identified about 69,400 such two-output transactions a week in 2019 to 2020 and about 8,800 in 2023 to 2025.” Retain the paying-only-from-old-format and inferred-change qualifications.
- **F5** (major, rule 5, Bluesky, Nostr and X, parts 1 and 2 image alt text): The descriptions list “2017” and “2026” without explaining that those years are partial. Part 2 uses “2026*” without explaining the asterisk.  
  Fix: Identify 2017 as January to September and 2026 as January to November in the chart descriptions or accompanying captions.
- **F6** (minor, rule 0, Bluesky, Nostr and X, thread): The thread contrasts persistence with falling counts but omits why the format question matters: a cheaper format had arrived.  
  Fix: Add: “In 2017 Bitcoin gained a cheaper address format: coins kept there cost less in fees to spend later. Nobody was forced to switch.”
- **F7** (minor, rule 0, X, parts 1 and 2): The X versions include image alt text, indicating images, but the house rule makes X posts text only.  
  Fix: Remove the images and their alt text from X.

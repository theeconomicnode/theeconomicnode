# Outside review of 2026-12-22-bitcoins-old-format-held-on-as-its-transactions-grew-rarer-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

Block publication: the thread overstates the scope of both figures and treats inferred payment and change labels as certain. The opening also uses an unexplained technical term.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Bitcoin transactions with two outputs … sent their change back to that kind 94.7% of the time” presents the share as applying to all such transactions. It applies only to the subset where change could be inferred. The qualification in part 3 comes after the standalone opening.  
  Fix: Say: “Of the change we could identify in these transactions, 94.7% went back to the original kind of address. That share comes from the 6 to 10% of transactions where we could infer the change.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 2): “We identified about 69,400 Bitcoin transactions a week … with two outputs” does not make clear that the counts cover only transactions with inferred change. It can be read as the count of all old-format two-output transactions.  
  Fix: Say the counts are for transactions “with identified change,” inferred from a round amount.
- **F3** (critical, rule 1, Bluesky, Nostr and X, parts 1 and 2): “Two outputs (the payment and its change)” treats both labels as certain. Two outputs can also be two payments or a transfer to oneself, and the round-amount rule cannot exclude those cases.  
  Fix: Describe two outputs as “two separate amounts” and say change is an informed guess, not a certainty.
- **F4** (critical, rule 0, Bluesky, Nostr and X, part 1): “Outputs” is research terminology without a plain explanation. The parenthetical describes presumed roles rather than explaining what outputs are; “change” is also not explained.  
  Fix: Say: “two outputs (separate amounts recorded in the transaction)” and explain change as “the leftover returned to the payer.”
- **F5** (major, rule 10, Bluesky, Nostr and X, part 1): The combined 94.7% figure is dominated by busier years. The thread does not explain that weighting, although the annual chart shows the separate results.  
  Fix: Add: “Busier years count for more in that combined figure”; the 2026 share was 89.1%.
- **F6** (major, rule 10, Bluesky, Nostr and X, parts 2–3): The thread reports the fall in transactions but does not explicitly state the study’s qualification that fewer transactions do not necessarily mean fewer users. Seeing address kinds rather than people does not make that distinction explicit.  
  Fix: Add: “Fewer transactions does not mean fewer users.”
- **F7** (minor, rule 0, Bluesky, Nostr and X, thread): The thread gives the findings but does not explain why the address-format comparison matters.  
  Fix: Add that in 2017 Bitcoin gained a cheaper address format, but nobody was forced to switch.
- **F8** (minor, rule 9, X, parts 1 and 2): The X version includes image alt text for two charts, although X posts are text only by house rule.  
  Fix: Remove the charts and their alt text from the X version.

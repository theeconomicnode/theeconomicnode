# Outside review of 2026-12-24-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.05.

Publication is blocked by two definitions that change the scope of the findings. The thread also needs a clearer explanation of what the comparison does and does not show.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “Quiet: fees low against the month before” misstates the classification. A quiet day could have a typical rate almost 1.5 times the previous 30-day average, not necessarily a lower rate.  
  Fix: Replace with: “Quiet means the day's typical rate was less than 1.5 times the average of the previous 30 days' typical rates.”
- **F2** (critical, rule 2, Bluesky, Nostr and X part 2): “Paid at least ten times the typical rate about twice as often” omits a second condition. The reported ratio is for fees at least ten times the typical rate and at least 10 sats per unit of space above it.  
  Fix: Add: “and at least 10 sats per unit of space above the typical rate.”
- **F3** (major, rule 10, Bluesky, Nostr and X part 1): “Allowing for how spread out its fees were” does not convey that the cutoff can be higher when fees are more spread out, potentially lowering the measured share. The study did not run a comparison using a common cutoff.  
  Fix: Add: “A wider spread can raise the cutoff and lower the measured share; a comparison using the same cutoff was not run.”
- **F4** (minor, rule 0, Bluesky, Nostr and X thread): The thread gives findings but no interpretation or reason why they matter, and does not say that the chain cannot show why a fee was chosen.  
  Fix: Add: “A fixed fee setting can be ordinary on a busy day but many times the going rate on a quiet one. The chain records fees, not reasons.”
- **F5** (minor, rule 0, Bluesky, Nostr and X part 3): “Transactions an approximate rule flags as data such as images” makes the transactions themselves sound like data, rather than transactions recording data.  
  Fix: Replace with: “transactions an approximate rule flags as recording data such as images.”
- **F6** (minor, rule 9, X part 1 image): The X version includes image alt text, indicating an image attachment; X posts are text only by house rule.  
  Fix: Remove the image from the X version.

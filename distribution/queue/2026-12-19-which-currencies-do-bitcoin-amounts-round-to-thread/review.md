# Outside review of 2026-12-19-which-currencies-do-bitcoin-amounts-round-to-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.1-terra, 2026-12-19, about $0.04.

The main figures match the study. Add context to the currency comparison and clarify the population behind the 97% figure.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, parts 1–2 and part 1 image alt): The comparison and the yuan's “0.15%” are given without saying that the yuan result cannot be distinguished from chance. No yen or pound pattern was detected either; small patterns can be missed.  
  Fix: Add: “The euro shows a faint pattern. No yen, pound or yuan pattern was detected, though small ones can be missed.”
- **F2** (major, rule 10, Bluesky, Nostr and X, part 2): “For other currencies we first set aside amounts round in dollars or bitcoin” leaves out that this adjustment can move their estimates either way, which matters to the comparison.  
  Fix: Add: “This can move their figures up or down.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 3): After parts 1 and 2 discuss amounts under $10,000, “97% of the extra round-dollar amounts were under $3,000” does not explicitly reset the population. The 97% refers to extra amounts across the size ranges, including those above $10,000.  
  Fix: Write: “Across the size ranges, 97% of the extra round-dollar amounts were under $3,000.”
- **F4** (minor, rule 0, Bluesky, Nostr and X, thread): The thread reports the rounding pattern but does not plainly explain what it is a clue to.  
  Fix: Add: “Round dollar amounts are a clue to the unit an amount was set in, not proof.”
- **F5** (minor, rule 9, X, parts 1 and 3): The X version lists image alt text for two charts, but X posts are text only under the house rule.  
  Fix: Remove the chart attachments and their alt text from X.

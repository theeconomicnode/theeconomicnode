# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-14, about $0.02 (one call shared by 5 posts on the same source).

No publication blocker. The thread preserves the measured population, figures and main caveats; its closing should make clear that the second scan was not an independent test on new data, or leave the scan details to the study.

## Findings

- **F1** (major, rule 10, Bluesky, Nostr and X part 5): “We wrote our predictions down and timestamped them on Bitcoin before the second scan's outputs were opened, then ran the tests once” is accurate. On its own it omits that the first scan had already explored the same blockchain and suggested the predictions. The second scan was not a held-out confirmation.  
  Fix: Prefer leaving the timing detail to the study. If it stays, add “The first scan suggested the predictions, the second tested them” and describe the result as “a pre-specified check on previously explored data.”
- **F2** (major, rule 3, Bluesky, Nostr and X parts 1 and 4): “Is bitcoin becoming the money people count in?” is a fair question, and the post calls rounding “one clue.” But the closing caveat addresses prices alone, leaving the question of what currency people think in less clearly bounded than it is in the study.  
  Fix: Use the source's qualification in part 4: “Rounding doesn't identify prices, the currency anyone thinks in, or a monetary stage.”
- **F3** (major, rule 1, Claim table, finding_sentence row): The row labels “When people send small amounts of bitcoin…” as an exact quote from `study.json`'s `finding_sentence`. That field begins “Small bitcoin payments are now more often round in dollars…” The quoted wording is supported by `key_chart.caption`, which the next row already cites.  
  Fix: Remove the duplicate `finding_sentence` row and retain the correctly attributed `key_chart.caption` row.
- **F4** (minor, rule 0, Bluesky, Nostr and X parts 2–3): “Outputs,” “sats” and “a fixed sat step” are used without immediate explanation. “Count 1,000-sat amounts too” also relies on readers carrying over “multiples” from the preceding sentence.  
  Fix: Gloss an output as “a coin that a transaction creates” and a sat as “a hundred-millionth of a bitcoin,” and say “multiples of 1,000 sats.”

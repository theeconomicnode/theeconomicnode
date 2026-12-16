# Outside review of 2026-12-29-bitcoins-six-confirmation-bunching-shrank-to-a-seventh-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 9 posts on the same source).

Hold for two scope corrections: the early figures are net of the comparison measure, and the 2026 chart value covers only January to November. The thread otherwise preserves the baseline sensitivity and the limits on what the chain can show.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1): “Were spent 21 to 30 percentage points more often than the ages around them predict” presents the numbers as the raw excess over neighbouring ages. The published range is for the excess after subtracting the same measure at comparison ages.  
  Fix: Add “after subtracting the same measure at ages no rule of thumb points to, in every year”.
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1 image alt): The chart description gives “2026 +1.6” in a series “by year” as if it covered the same full-year period as the other values. It covers January to November and was not a tested year.  
  Fix: Add “2026 covers January to November only” and identify it as “shown for context”.
- **F3** (major, rule 5, Bluesky, Nostr and X part 1 image alt): “Dot-and-interval chart by year, points” lists the dot values but does not say what they measure, what the intervals represent, or who produced the chart.  
  Fix: Add “Extra spends of coins aged six to seven blocks, in points above what neighbouring ages predict, net of the same measure at other ages, by year”. Identify the “95% month-block bootstrap interval”, note that “2015 has no W interval”, and add “Source: The Economic Node.”
- **F4** (minor, rule 0, Bluesky, Nostr and X part 1 opening): “Wait for six confirmations” assumes a newcomer knows what a confirmation means, and “coins” can be read as whole bitcoins rather than pieces that can be spent separately.  
  Fix: Add “once a payment is six blocks deep, roughly an hour, it is often treated as settled” and “a coin here is a separately spendable piece of bitcoin”.
- **F5** (minor, rule 0, X part 1 image): The supplied “image alt” indicates an attachment, but the house X version is text only.  
  Fix: Remove the image and its alt text from X; keep the corrected result in the thread text.

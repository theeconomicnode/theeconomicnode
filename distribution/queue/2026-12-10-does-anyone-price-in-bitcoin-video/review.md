# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-video

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

Revise before publication. The YouTube headline finding and the chart figures match the study, but the short posts drop material qualifications, X omits the study link, and the video captions need to keep the distinction between output rounding and human behaviour clear.

## Findings

- **F1** (major, rule 2, Bluesky part 1 and X part 1): “Small bitcoin outputs, 2025: more often round in dollars” leaves out the under-$100 cutoff, the restriction to simple transactions, and the fact that the dollar share is estimated net of chance.  
  Fix: Use “Small outputs (under $100) in simple transactions, 2025: 3.9% round in dollars (net of chance), 2.0% round to 10,000 sats, 5.6% round to 1,000 sats.” Keep the caveat about what is priced in.
- **F2** (major, rule 9, X part 1): The post ends at “not what anything is priced in” without a link to the original study.  
  Fix: Add https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/ after the caveat.
- **F3** (minor, rule 7, Bluesky part 1 and X part 1): “Small bitcoin outputs, 2025” introduces identical copy on both platforms; the study link is the only difference.  
  Fix: Keep the 2025 comparison on Bluesky. On X, use “Small outputs (under $100) in simple transactions: the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26 (2026 partial).” Keep the caveat and study link.
- **F4** (note, rule 0, YouTube part 1, opening paragraph): “Exceeds the share” gives the direction of the comparison, but the description moves straight to the caveats without giving the measured shares or saying what drove most of the long-run change.  
  Fix: After the opening comparison, add “Small outputs (under $100) in simple transactions, 2025: 3.9% were round in dollars and 2.0% were round to 10,000 sats. Counted down to 1,000 sats, 5.6% were round in bitcoin. Most of the long-run change comes from round-bitcoin amounts fading.”
- **F5** (major, rule 2, YouTube part 1, caveat paragraph): “The bitcoin test is a fixed sat step” preserves the caveat on the bitcoin side, but the description omits the corresponding dollar-detection limitation and the result of the calm-day check.  
  Fix: Add “Daily closing prices miss some dollar-round amounts on volatile days; the calm-day check keeps the 2025 crossover.”
- **F6** (major, rule 2, YouTube part 1, caveat paragraph): “Change is included” does not say that the study cannot separate change or that change could shift either share.  
  Fix: Use “Outputs, not payments: change outputs are included and cannot be separated.”
- **F7** (note, rule 0, YouTube part 1, study link): “Reviews” is supported and does not claim peer review, but it leaves the nature of the reviews unstated.  
  Fix: Specify “AI review” rather than “reviews.”
- **F8** (critical, rule 0, YouTube part 1, footer): “CC BY 4.0” asserts a license that neither the supplied page text nor study.json establishes.  
  Fix: Remove “CC BY 4.0.”
- **F9** (major, rule 5, Video alt text, line chart): “2014 to 2026” matches the published alt text but does not tell a standalone reader that the final year is partial.  
  Fix: Add “2026 partial” to the date range.
- **F10** (major, rule 5, Video alt text, bar chart): “3.9% round in dollars” follows the published alt text but leaves out that the dollar series is net of chance. The two larger bands then give percentages without repeating the measure labels.  
  Fix: Label the series in order: “share round in dollars (net of chance) and share that are multiples of 10,000 or 1,000 sats.”
- **F11** (major, rule 10, Video and claim table, line-chart caption): “When people send small amounts of bitcoin” is verbatim from the study, but as a standalone video caption it can turn a count of outputs, including change, into a claim about amounts people chose to send. Flag that reading for human approval.  
  Fix: Use “Among outputs worth under $100 in simple transactions, in 2025 and 2026 so far, the estimated share that are round in dollars (net of chance) exceeds the share that are exact multiples of 10,000 sats. It does not exceed the share that are multiples of 1,000 sats. Most of the long-run change comes from round-bitcoin amounts fading.”
- **F12** (major, rule 10, Video and claim table, bar-chart caption): “Far more often round in bitcoin than in dollars, at 10.9% against 0.4%” is a published caption, but the standalone comparison does not name the 10,000-sat measure or explain why the fixed grid matters when comparing size bands. Flag any behavioural reading of the size pattern for human approval.  
  Fix: Use “Large outputs (over $10,000) in simple transactions, 2025: 10.9% are exact multiples of 10,000 sats, against 0.4% round in dollars (net of chance). Small outputs can fall below the 10,000-sat grid, large ones never do.”
- **F13** (note, rule 5, Video, both charts): “2 charts from the study, each with its published caption” identifies their origin in the alt text but does not show whether the rendered charts retain a visible source credit, units, date ranges, and meaningful captions.  
  Fix: Confirm those elements in the rendered video. If the source credit is missing, use “Does anyone price in bitcoin?” and “Data from our own full node,” with the study URL.

# Outside review of 2026-12-22-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-video

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 8 posts on the same source).

Block until the three results in the descriptions and the comparisons in the video alt are properly scoped. Restore the cut-off chart description and check the captions in the finished video.

## Findings

- **F1** (critical, rule 2, Bluesky, X and YouTube part 1; video alt; claim table): “Fees far above the day's typical rate were 2.32 times as common” and the equivalent “about twice as common” on the title card read as results for all fees. The comparison uses spread-scaled outliers among eligible confirmed transactions, not the discovery sample or transactions caught by the inscription rule.  
  Fix: Use “Spread-scaled outliers … were 2.32 times as common on calm days as on spike days, 2022 to December 6, 2026” and specify “non-inscription, non-coinbase transactions” “outside the 1-in-100 discovery sample”.
- **F2** (critical, rule 2, Bluesky, X and YouTube part 1; video alt title card and dot chart; claim table): “Legacy P2PKH sends paid them 1.99 times as often as native SegWit sends” and “older address types paid them twice as often” expand the result beyond one-input transactions with one or two outputs, and beyond the specific P2PKH/P2WPKH comparison. “Paid them” also treats the two outlier rules as if they were the same.  
  Fix: Specify “one-input transactions with one or two outputs” from “P2PKH” and “P2WPKH”. Add “The two comparisons use slightly different yardsticks for ‘far above’”.
- **F3** (critical, rule 2, Bluesky, X and YouTube part 1; claim table): “Calm-day fees came to about $107 million above the typical rate, 5% of all fees” leaves out which fees contribute to the numerator and what the benchmark does not show. The figure is only the portion above the typical-rate benchmark from far-above-typical fees, not a finding about all calm-day fees or what senders could have saved.  
  Fix: Specify “dollars paid above the day's typical rate by far-above-typical fees on quiet days”, against “all fees on all days (inscriptions included)”. Add “That is a benchmark, not a saving anyone was offered.”
- **F4** (major, rule 2, Bluesky, X and YouTube part 1): “Calm days” is undefined. The page classifies days relative to the previous month; it does not establish that these days were cheap by an absolute standard.  
  Fix: Add “Here, quiet means fees were low compared with the month before.”
- **F5** (major, rule 5, Video alt and chart captions): The alt promises “3 charts from the study, each with its published caption” but ends at “32.5% of quiet-day m”. It omits the third chart's full measure and second bar, the study source for the charts, and the periods for the dot and bar charts.  
  Fix: Restore “Quiet-day money paid above the typical rate, 2022 to December 6, 2026: share in fees with a fixed-looking mark, and share in the 20 most repeated fees”, with “4.1%” for the pairs fixed from the discovery sample. Retain each published caption, “Source: The Economic Node”, the exact date range and “Prices: daily USD close (Bitview)” for the dollar chart.
- **F6** (major, rule 3, Video alt, fee-marks chart; claim table): The chart description stops at the percentage and the claim table stops at “one of those marks”. Neither carries the distinction between a fixed-looking mark and a fee caused by a fixed setting.  
  Fix: Add “That is the share carrying a mark, not the share caused by fixed settings: ordinary fee estimates are often rounded and can leave the same marks”.
- **F7** (minor, rule 0, Bluesky, X and YouTube part 1): “Legacy P2PKH” and “native SegWit” introduce technical labels without explaining what makes them relevant to the comparison.  
  Fix: Introduce “the oldest common kind of address” and “a newer kind”, then give P2PKH and P2WPKH in parentheses.

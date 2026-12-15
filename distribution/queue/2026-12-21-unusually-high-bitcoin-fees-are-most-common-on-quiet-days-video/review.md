# Outside review of 2026-12-21-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-video

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 7 posts on the same source).

Block as written. The figures are in the source, but the short answer and title-card finding omit material limits on the comparisons, and the fee-total sentence does not identify the measured numerator. The supplied video alt is also incomplete.

## Findings

- **F1** (critical, rule 2, Bluesky, X and YouTube part 1; video title-card finding and ratio-chart alt): “Fees far above the day's typical rate were 2.32 times as common” and the title card's “about twice as common” do not delimit the population. The ratio compares shares of eligible confirmed transactions, excluding transactions flagged by the inscription rule and the exploration sample, not all Bitcoin transactions or fees.  
  Fix: Lead with “the share of transactions paying far above the day's typical rate” and state that only confirmed transactions were seen and that “transactions that record inscriptions” and the “1-in-100 sample” were left out.
- **F2** (critical, rule 2, Bluesky, X and YouTube part 1; video title-card finding and ratio-chart alt): “Legacy P2PKH sends paid them 1.99 times as often as native SegWit sends” and “older address types paid them twice as often” generalise beyond the measured comparison. The ratio is for one input and one or two outputs, with first-input P2PKH compared specifically with P2WPKH, not all native SegWit sends or all older address types.  
  Fix: Use “transactions that spend one coin and create one or two outputs” and identify “the script type of the transaction's first input: P2PKH (legacy pay-to-public-key-hash) or P2WPKH (native SegWit)”.
- **F3** (critical, rule 2, Bluesky, X and YouTube part 1): “Calm-day fees came to about $107 million above the typical rate” reads as the excess across all fees on calm days. It is the above-benchmark portion of eligible far-above-typical fees only.  
  Fix: Use “on quiet days these fees came to about $106.6 million above the typical rate” with “these fees” referring to eligible “far-above-typical fees”; specify “all fees on all days (inscriptions included)” for the 5% denominator.
- **F4** (major, rule 2, Bluesky, X and YouTube part 1; video title-card finding): The opening findings give “calm days” or “quiet days” without the study period or the relative definition. Quiet does not mean cheap in absolute terms or establish that blocks had spare room.  
  Fix: Add “2022 to December 6, 2026” and “Here, quiet means fees were low compared with the month before.”
- **F5** (major, rule 3, Bluesky, X and YouTube part 1): The dollar finding is followed by no caveat about what the benchmark means. Readers are not told that the lower rate was not shown to buy the same confirmation speed.  
  Fix: Add “That is a benchmark, not a saving anyone was offered” before the study link where there is one.
- **F6** (major, rule 5, Video alt, ratio and dollar charts): The alt says the charts have their “published caption” but supplies abbreviated chart descriptions. It omits the ratio chart's date range and explanation of the different outlier rules, the chart source credits, and the dollar chart's price credit and all-days denominator.  
  Fix: Restore the published captions and “Source: The Economic Node” for both charts. Add “2022 to December 6, 2026” and “The two comparisons use slightly different yardsticks for ‘far above’” for the ratios, and “Prices: daily USD close (Bitview)” and “every fee paid in the year, on all days, including inscriptions” for the dollar chart.
- **F7** (major, rule 5, Video alt, fee-pattern chart): The description cuts off at “32.5% of quiet-day m”. It leaves the denominator incomplete and omits the second bar, source and date range. “Whole sat-per-byte rates” also loses the virtual-size unit and the near-match tolerance.  
  Fix: Restore the full chart description, including “2022 to December 6, 2026”, “Source: The Economic Node”, “an exact multiple of 1,000 sats”, “a fee within 2 sats of a whole number times the vsize” and “the 20 fee-and-size combinations that repeated most often in our exploratory sample”.
- **F8** (minor, rule 0, YouTube part 1, study-link sentence and sign-off): “With its frozen protocol, data, code and reviews” foregrounds process in a finding description. The sign-off embeds “understanding Bitcoin's economy, one finding at a time” instead of giving the unchanged promise line.  
  Fix: Keep “The full study” and its link. Set the promise as its own line: “Understanding Bitcoin's economy, one finding at a time.”

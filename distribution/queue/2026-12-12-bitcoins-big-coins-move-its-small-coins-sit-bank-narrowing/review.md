# Outside review of 2026-12-12-bitcoins-big-coins-move-its-small-coins-sit-bank-narrowing

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.06.

Hold publication until the post identifies the population behind the narrowing result. The rounded ratios and chart values are supported, but they describe the construction check, not all Bitcoin spends in those periods.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt; claim table): “Same mix of transaction kinds” states how the ages were adjusted, but not which transactions were measured. The unqualified comparisons read as covering all spends in the stated bands and periods. The construction check used non-coinbase transactions outside the exploration sample.  
  Fix: Qualify the figures with the methods wording: “on every non-coinbase transaction outside the 1-in-100 exploration sample”.
- **F2** (major, rule 10, Bluesky, Nostr and X part 1 and image alt): “About 2.0 times” and “The smallest coins were still the oldest when spent” are supported for the same-mix comparison. For human review: the recent result went the other way within one-coin sends, a useful qualification if readers might take the adjusted pattern to hold within individual transaction kinds.  
  Fix: For context, add: “In 2023–2025, within one-coin sends, small coins were no longer older than large ones when spent (0.78 times).”
- **F3** (major, rule 2, Bluesky, Nostr and X part 1): “Age at spending” names the measure correctly, but the post stops at the ratio and leaves out the distinction between on-chain spending and what holders do. A transfer between two wallets of the same service counts as spending.  
  Fix: After the figures, add: “This check measures age at spending, not turnover, and it still can't say who holds the coins.”
- **F4** (major, rule 5, Bluesky, Nostr and X part 1 image alt): The alt text beginning “Mean age at spending by coin size” gives a meaningful description, units and both date ranges, but no chart attribution. The Bluesky and Nostr links identify the study, not the specific check behind this chart.  
  Fix: For any chart retained, carry over its source line: “Source: The Economic Node, construction check of December 12, 2026.”
- **F5** (minor, rule 5, Bluesky, Nostr and X part 1 image alt): “1,000-10,000 sats” follows the approved chart shorthand, but can be read as including 10,000 sats and looks inconsistent with the exact band in the post text.  
  Fix: Use the methods label “1,000–9,999 sats”.
- **F6** (minor, rule 7, Bluesky and Nostr part 1): Both versions repeat “Value-weighted age at spending, same mix of transaction kinds” and the rest of the post verbatim.  
  Fix: Lead one version with “Since 2023, large coins are spent older” and use the chart’s day figures to show what changed.
- **F7** (minor, rule 9, X part 1 image alt): The supplied X version includes a chart attachment, indicated by “image alt”, although the house format for X is text only.  
  Fix: Remove the chart and alt text from X; retain the finding in the post text.
- **F8** (minor, rule 0, X part 1 opening): “The size gap has narrowed” sounds as though the gap in coin sizes changed. The next sentence makes clear that it was the age gap.  
  Fix: Use “the gap between the smallest and largest coins fell to about 2 times” after identifying the measure as age at spending.
- **F9** (minor, rule 0, Bluesky, Nostr and X part 1): “Value-weighted age at spending” and “coins of 1,000-9,999 sats” ask a newcomer to understand the measure and two Bitcoin terms without a gloss.  
  Fix: Use “mean age of coins when spent, weighted by value”. Explain that “each transaction creates new amounts, called outputs, and each is used up whole when it is spent” and that “a sat is a hundred-millionth of a bitcoin”.

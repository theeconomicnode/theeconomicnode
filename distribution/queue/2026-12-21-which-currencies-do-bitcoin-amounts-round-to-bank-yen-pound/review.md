# Outside review of 2026-12-21-which-currencies-do-bitcoin-amounts-round-to-bank-yen-pound

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 8 posts on the same source).

The ranking and the non-detection are supported. Preserve the distinction between foreign-exchange turnover and what the on-chain test could detect, and complete the chart context.

## Findings

- **F1** (major, rule 2, All platforms, part 1): “The third and fourth most traded currencies in the world. Yet neither…” drops the date and attribution of the ranking and leaves the comparison open to being read as a test of trading or use. The study uses turnover as context, not as a benchmark for the rounding test.  
  Fix: Restore “(Bank for International Settlements, 2025)” and add “Trading volume and rounding in Bitcoin amounts measure different things, so the comparison is context, not a test.”
- **F2** (minor, rule 0, All platforms, part 1): “In any period or size we tested” properly limits the null result but does not tell readers when the study ran.  
  Fix: Add the study's period, “2020 to November 2026”, to the non-detection sentence.
- **F3** (major, rule 5, Bluesky and Nostr, part 1 chart and alt text): “Dot chart of four currencies' round-amount excess, each with 16 placebo dots” gives values but leaves out the chart's under-$10,000 scope, time period and source. The body discusses the broader set of periods and sizes, so it does not supply this chart's scope.  
  Fix: Add “under $10,000, 2023 to November 2026” and “Source: The Economic Node.” Use “16 made-up exchange rates” and keep the published values and percent units.
- **F4** (minor, rule 9, X, part 1 image alt): A “Dot chart” is supplied for a text-only X version.  
  Fix: Remove the chart from the X version and retain the non-detection in the text.

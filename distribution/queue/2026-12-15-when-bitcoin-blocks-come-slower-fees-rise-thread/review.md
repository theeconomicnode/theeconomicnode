# Outside review of 2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 6 posts on the same source).

The estimates and unresolved results match the study. Describe the faster-block result as a tendency and make clear that the cheap-end percentages refer to fee rates at points in each block's space.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1, faster-block result): “Faster blocks, cheaper fees” and “When they came faster, fees fell” compress an estimated tendency into a categorical-sounding result.  
  Fix: Use “When they came faster, fees tended to fall.”
- **F2** (minor, rule 0, Bluesky, Nostr and X part 1, pace): “Blocks came 10% slower” does not itself distinguish 10% fewer blocks per day from 10% longer intervals between blocks.  
  Fix: Use “10% slower (10% fewer a day).”
- **F3** (major, rule 2, Bluesky, Nostr and X part 2, cheap- and dear-end estimates): “The cheapest transactions moved most” followed by “79% higher” and “16%” leaves the measured quantity and the market cutoffs implicit. The estimates describe proportional changes in block fee-rate percentiles, not changes in what individual transactions or users paid.  
  Fix: Identify “the fee rate paid for the cheapest tenth of each block's space” and “the fee rate for the dearest tenth.” Use “about 79% higher” and “about 16% higher.”
- **F4** (minor, rule 0, Bluesky and Nostr part 2, caveat): “Behaviour, not intentions” is terse enough that a standalone reader may not know whose intentions are at issue or what the result leaves open.  
  Fix: Use “This cannot say what any miner intended, and it does not rule out that individual pools hold back space.”
- **F5** (major, rule 5, Bluesky and Nostr part 1 chart and alt text): “Change in blocks per day across, change in the median fee rate up” does not identify the log-change scale. “Fitted slope -2.9” does not explain that the fit allows for bitcoin price moves. The supplied chart text also omits the source.  
  Fix: Identify the axes as “consecutive-period log changes.” Add “The line is the fitted relationship after allowing for the bitcoin price” and “Source: The Economic Node, per-block statistics from our own full node; difficulty periods 2016–2024 (eligible pairs only).” Retain “Faster blocks, cheaper fees” as the chart caption.
- **F6** (minor, rule 0, X part 1 image alt): The “Scatter” alt text indicates an image attachment in a text-only X version.  
  Fix: Remove the image and its alt text from X.

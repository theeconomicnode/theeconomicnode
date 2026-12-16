# Outside review of 2026-12-17-when-bitcoin-blocks-come-slower-fees-rise-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 6 posts on the same source).

Block publication: part 2 turns a percentage change in fees per unit of space at two points in the market into a claim about what the cheapest and priciest transactions paid. The thread and chart alt also need plain definitions.

## Findings

- **F1** (critical, rule 0, Bluesky, Nostr and X part 1): “144 blocks a day”, “mining power joins or leaves” and “block space” assume the reader knows what is being added, what determines the pace and what the fee buys.  
  Fix: Explain that blocks are batches of Bitcoin transactions with limited room. Say “Bitcoin aims for 144 blocks a day, but they come faster when more computing power is used to find them, and slower when miners switch off.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): “When blocks came 10% slower” follows the 144-a-day target, so it can sound like a comparison with that target. The estimate compares consecutive periods. “When blocks came faster, fees fell” also sounds more uniform than the observed tendency.  
  Fix: Use “10% fewer blocks a day than in the previous roughly two-week period” and “When blocks came faster, the typical fee per unit of room tended to fall.”
- **F3** (critical, rule 2, Bluesky, Nostr and X part 2): “The cheapest transactions were hit hardest: about 79% higher fees ... against about 16% for the priciest” reads as a rise in fees paid by those transactions. The study measures percentage changes in fees per unit of space at the cheap and dear ends of each block. A larger percentage need not mean a larger increase in the amount paid, and the mix of included transactions can change without anyone raising a bid.  
  Fix: Say “When there were 10% fewer blocks a day, the fee per unit of room was about 79% higher at the cheapest tenth of each block’s space, compared with about 16% at the dearest tenth. That is a larger percentage rise, not necessarily a larger rise in total fees paid.”
- **F4** (critical, rule 0, Bluesky, Nostr and X part 3): “A few big mining pools make this stronger” neither explains what pools are nor specifies that the test asks whether the price relationship is stronger when a few pools find most blocks.  
  Fix: Say “We couldn’t tell whether this link was stronger when blocks were full or when a few groups of miners working together found most of the blocks. It shows how the price of room moved, not what any miner intended.”
- **F5** (critical, rule 0, Bluesky, Nostr and X part 1 image alt): “Scatter of 241 pairs of consecutive difficulty periods”, “median fee rate” and “fitted slope -2.9” leave the reader to decode the dots, the price measure and the line.  
  Fix: Say “Each of the 241 dots compares one roughly two-week stretch with the one before it, from 2016 to 2024. Across the chart is the change in blocks per day; up is the change in the typical fee per unit of room. The line slopes down: 1% more blocks a day went with about a 2.9% lower typical fee per unit of room, after allowing for bitcoin price moves.”
- **F6** (major, rule 5, Bluesky and Nostr part 1 chart): “Change in blocks per day across, change in the median fee rate up” does not identify the axis changes as proportional rather than raw differences. The supplied chart text also omits the source and does not establish that the published caption is retained.  
  Fix: Keep “Faster blocks, cheaper fees”, 2016–2024, the proportional-change units for both axes, and the source credit to The Economic Node’s own per-block data on or with the chart.
- **F7** (minor, rule 0, X part 1 image): The X version includes an image alt entry, but the house X version is text only.  
  Fix: Remove the chart and its alt from X.

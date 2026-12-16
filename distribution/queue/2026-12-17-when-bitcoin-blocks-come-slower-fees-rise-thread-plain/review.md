# Outside review of 2026-12-17-when-bitcoin-blocks-come-slower-fees-rise-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.03 (one call shared by 4 posts on the same source).

Hold for a scope correction in part 2. The 79% and 16% estimates compare two points in the fee market across periods, not fee increases within each individual block.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 2): “The cheapest end of each block was hit hardest” and “79% higher for the cheapest tenth of it” read as a finding about each block or all fees in its cheapest tenth. The study compared typical rates across blocks at the boundary of the cheapest and priciest tenths of space, not the fees paid by every transaction in either group.  
  Fix: Write “When 10% fewer blocks came per day, the typical fee per unit of space at the edge of the cheapest tenth of block space was about 79% higher. At the edge of the priciest tenth, it was about 16% higher.”
- **F2** (major, rule 2, Bluesky, Nostr and X, parts 1 and 3): “When blocks came faster, fees fell” is more categorical than the article’s “fees tended to fall”. It also drops “per unit of block space”, as does “It shows how fees moved” in part 3. The study did not measure what people paid in total.  
  Fix: Use “When blocks came faster, fees per unit of space tended to fall” and “It shows how fees per unit of space moved, not what miners intended.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1): “When blocks came 10% slower … even allowing for bitcoin’s price” leaves the comparison window implicit and could be read as allowing for the price level rather than price moves.  
  Fix: Write “From 2016 to 2024, when 10% fewer blocks came per day than in the previous two-week period, the typical fee per unit of block space was about 36% higher, allowing for bitcoin price moves.”
- **F4** (major, rule 5, Bluesky and Nostr, part 1 scatter chart): “Change in blocks per day across, change in the median fee rate up” names the variables but does not show the plotted units of change or give the data credit. The description also leaves out that the fitted line allows for bitcoin price moves.  
  Fix: Keep the plotted units on both axes and retain the published caption and credit, including that the line allows for bitcoin price moves and the data come from The Economic Node’s own full node.
- **F5** (minor, rule 0, X, part 1 image): The “Scatter of 241 pairs” is listed as an image attachment for a text-only X version.  
  Fix: Remove the image and its alt text from X; keep the finding and its period in the text.

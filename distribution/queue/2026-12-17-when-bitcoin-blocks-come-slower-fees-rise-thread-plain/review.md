# Outside review of 2026-12-17-when-bitcoin-blocks-come-slower-fees-rise-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.06.

No publication blocker in the wording: the thread opens plainly, uses the published figures and keeps the two unresolved questions unresolved. Clarify what the percentages compare, carry over the limit on what explains the pattern, and check the chart presentation.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “When blocks came 10% slower” leaves the comparison unstated. The study compared successive two-week periods; it did not measure a 10% shortfall against the target of 144 blocks a day mentioned in part 2. “Allowing for bitcoin’s price” is also less precise than allowing for price moves.  
  Fix: “We compared 241 pairs of consecutive two-week periods from 2016 to 2024. When 10% fewer blocks came per day than in the period before, the typical fee per unit of block space was about 36% higher, allowing for bitcoin price moves.”
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1): “When blocks came faster, it was lower” drops the qualification that this was a tendency, not what happened in every comparison.  
  Fix: “When blocks came faster, fees per unit of block space tended to fall.”
- **F3** (minor, rule 0, Bluesky, Nostr and X, part 2): “About 79% higher; for the dearest tenth, about 16%” relies on the reader carrying the 10% slowdown over from part 1, across a sentence about the 144-block target.  
  Fix: Start the comparison with “For blocks coming 10% slower” to make clear that both estimates refer to the same slowdown.
- **F4** (major, rule 10, Bluesky, Nostr and X, part 3): “It shows how fees moved, not what miners intended” preserves the limit on intentions but leaves out why the two unresolved tests matter: the observed pattern does not distinguish ordinary competition from pools holding back space.  
  Fix: After the sentence about fuller blocks and mining pools, add: “Ordinary competition fits the broad pattern, but our tests could not separate it from deliberate restriction.” Keep the separate point about intentions.
- **F5** (major, rule 5, Bluesky and Nostr, part 1 chart): The supplied alt text, “Scatter of 241 pairs of consecutive difficulty periods, 2016 to 2024,” gives the date range and describes the pattern. The supplied material does not show the chart credit, the fee-rate units or a visible caption. The alt text also does not say that the line allows for bitcoin price moves.  
  Fix: If these are not already on the image, retain “Faster blocks, cheaper fees,” the 2016–2024 date range, the axis units, and “Source: The Economic Node, per-block statistics from our own full node.” Add: “The line is the fitted relationship after allowing for the bitcoin price.”
- **F6** (minor, rule 0, X, part 1 image): The supplied “Scatter of 241 pairs” alt text indicates an image attachment, but the X version is text only by house rule.  
  Fix: Remove the image and its alt text from the X version.

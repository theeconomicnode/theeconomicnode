# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

Revise before publishing. The figures match the study, but all three bodies omit the simple-transaction scope and the finer bitcoin measure that changes the under-$100 result; the size contrast also needs the study’s fixed-step caveat.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “Small and large bitcoin outputs” leaves both comparisons sounding like results for all outputs. The quoted results are for outputs in simple transactions. “Now” also leaves the under-$100 period unstated, while “in 2025” dates only the over-$10,000 comparison.  
  Fix: Put “outputs in simple transactions” in the body. For the under-$100 comparison, use “in 2025 and 2026 so far,” or use “2025” for both comparisons to match the size chart.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1): “Over $10,000 it flips” leaves the reader to infer that “10.9% were round in bitcoin” means the same 10,000-sat test, and can make the small-output dollar lead sound independent of the test. At 1,000 sats, bitcoin rounding still leads under $100. The Bluesky and Nostr alt text gives that figure, but neither body does; X has no chart.  
  Fix: Use “exact multiples of 10,000 sats” for the 10.9% figure and put “At multiples of 1,000 sats, bitcoin does” immediately after “At multiples of 10,000 sats (0.0001 BTC), dollars lead among small outputs.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1; Bluesky and Nostr image alt): “Dollar-round amounts,” “0.4% round in dollars” and “3.9% round in dollars” leave out that the dollar shares are estimates net of chance, whereas the sat shares count exact multiples.  
  Fix: Label the dollar measure “round in dollars (net of chance)” in the text and chart description.
- **F4** (major, rule 10, Bluesky, Nostr and X, part 1): “Small and large bitcoin outputs tell different stories” and “it flips” make the size contrast the main takeaway without the qualification that the test itself can produce part of that contrast. X’s “not its reason” is accurate but does not identify this measurement limitation. How much the fixed step explains remains untested; the framing needs human approval if that caveat is omitted.  
  Fix: Add “Small outputs can fall below the 10,000-sat grid, large ones never do” and “how much of that comes from the measure itself is open.”
- **F5** (major, rule 2, Bluesky and Nostr, part 1): The post goes straight from “10.9% were round in bitcoin against 0.4% round in dollars” to the link. It drops the claim table’s “most round in neither” and the study’s distinction between measured rounding and what the outputs represent.  
  Fix: Before the link, add “Most are round in neither. The data show the difference in rounding, not its reason: they can’t tell savings, payments or moves between accounts apart.”
- **F6** (note, rule 2, X, part 1): “The chain shows the difference, not its reason” retains the caveat, but the body omits the claim table’s context that neither type of rounding is common among large outputs.  
  Fix: Add “Most are round in neither.”
- **F7** (major, rule 5, Bluesky and Nostr, part 1 image alt): “Bar chart for 2025, simple transactions, by output size” retains the year and the values, but does not give the chart source or explicitly identify the percent denominator and the daily-close basis for the size groups. The rendered chart was not supplied, so this is a gap in the supplied description, not a confirmed omission from the artwork.  
  Fix: Use “Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close” and retain “Source: The Economic Node, main run. Calendar year 2025; 154.5 million outputs in simple transactions.”
- **F8** (minor, rule 7, Bluesky and Nostr, part 1): The two versions repeat the same copy verbatim, from “Small and large bitcoin outputs tell different stories” through the study link.  
  Fix: Give one version a distinct lead from the study: “Only under $100 do dollars beat the 10,000-sat measure.” Follow it with “At multiples of 1,000 sats, bitcoin does” in the context of the small-output comparison.

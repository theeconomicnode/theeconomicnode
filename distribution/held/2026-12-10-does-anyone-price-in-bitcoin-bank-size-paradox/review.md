# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.04 (one call shared by 3 posts on the same source).

Block publication until the copy identifies the eligible outputs, names the exact rounding measures and restores the 1,000-sat qualification. The figures themselves match the published size chart.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt): “Bitcoin amounts in simple transactions” and “Bar chart for 2025, simple transactions, by output size” leave the under-$100 figures reading as shares of all outputs in that size band. The study excludes outputs below 1,000 sats from the denominator.  
  Fix: Identify the population as “transaction outputs of 1,000 sats or more (not OP_RETURN, not coinbase)” in simple transactions.
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1, under-$100 comparison): “Round in dollars now edge out … round in bitcoin (like 0.0001 BTC)” omits the chance adjustment on the dollar share and treats 0.0001 BTC as an example. The lead reverses at the finer 1,000-sat level.  
  Fix: Use “the estimated share that are round in dollars (net of chance) exceeds the share that are exact multiples of 10,000 sats. It does not exceed the share that are multiples of 1,000 sats.”
- **F3** (critical, rule 2, Bluesky, Nostr and X part 1, over-$10,000 comparison): “10.9% were round in bitcoin” does not identify the 10,000-sat measure. The large-output share at 1,000 sats was 12.2%. On Bluesky and Nostr, the trailing “beyond chance” can also read as applying to both shares, although only the dollar figure is adjusted.  
  Fix: Use “10.9% were round to 10,000 sats against 0.4% round in dollars (net of chance).”
- **F4** (critical, rule 5, Bluesky, Nostr and X part 1 image alt): “3.9% round in dollars” labels a net estimate as though it were the raw share of outputs meeting the dollar test. The same unqualified label carries through the other size bands.  
  Fix: Label the dollar series “round in dollars (net of chance).”
- **F5** (major, rule 2, Bluesky, Nostr and X part 1, under-$100 comparison): “Now” leaves the observation period unspecified. The January 2027 post reports data from 2025 and partial 2026, not a 2027 measurement.  
  Fix: Replace “now” with “in 2025 and 2026 so far” and specify “2026 to December 9.”
- **F6** (major, rule 10, Bluesky, Nostr and X part 1, size contrast): The juxtaposition of “under $100” and “over $10,000” omits a limitation specific to the contrast: some small outputs cannot pass the fixed 10,000-sat test. X’s “not its reason” is accurate but does not identify that measurement issue.  
  Fix: Add “Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts.”
- **F7** (major, rule 5, Bluesky, Nostr and X part 1 image alt): “Bar chart for 2025, simple transactions, by output size” gives the year and introduces the data, but the supplied chart copy omits the source and the caption’s takeaway.  
  Fix: Retain “Source: The Economic Node, main run. Calendar year 2025; 154.5 million outputs in simple transactions” and “Large outputs are round in bitcoin more often; small ones lean to dollars.”
- **F8** (minor, rule 0, Claim table, first support quotation): The quotation attributed to “In 30 seconds” starts “Large outputs (over $10,000),” but that section starts “Large amounts sent (over $10,000).” The result is supported; the quotation is not exact.  
  Fix: Use “Large amounts sent (over $10,000) in simple transactions, 2025” in the quotation.
- **F9** (minor, rule 7, Bluesky and Nostr part 1): Both versions run the same “Bitcoin amounts in simple transactions” copy and size comparison verbatim.  
  Fix: Lead one version with “Large outputs (over $10,000) in simple transactions, 2025” and the other with “outputs worth under $100 in simple transactions,” retaining the exact measures in both.
- **F10** (minor, rule 0, X part 1 image alt): The “Bar chart for 2025” alt text suggests an image attachment. If intended for publication on X, that conflicts with the text-only format.  
  Fix: Keep the chart on Bluesky and Nostr and put the published size comparison in the X text.

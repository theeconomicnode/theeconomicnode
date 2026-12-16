# Outside review of 2026-12-22-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 7 posts on the same source).

Block as written. The 2.3-times estimate and the illustrative fee setting are supported, but the lead broadens the transaction population and the chart alt leaves the address comparison unqualified.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt): “On Bitcoin, transactions” and “Bitcoin transactions” present the 2.3-times estimate as a network-wide result. The test used confirmed non-coinbase transactions outside the exploration sample and excluded transactions flagged by the study's inscription rule.  
  Fix: State that “we see only transactions that were confirmed” and that the comparison left out “transactions that record inscriptions” using “a technical rule that approximates them”, as well as the “1-in-100 sample”.
- **F2** (critical, rule 2, Bluesky, Nostr and X image alt): “Older vs newer address type” attaches 1.99 and 0.87 to address types generally. Both ratios are for the first-input address type among transactions spending one coin and creating one or two outputs.  
  Fix: Qualify both address rows with “transactions that spend one coin and create one or two outputs” and specify the “script type of the transaction's first input”.
- **F3** (major, rule 5, Bluesky, Nostr and X image alt): The alt lists the ratios and intervals but not the source, exact date range or caption explaining that the two comparisons use different definitions of “far above”. Without that explanation, the dots look like results under one common cutoff.  
  Fix: Add “Source: The Economic Node” and “2022 to December 6, 2026”; restore “the quiet-versus-spike comparison allows for how spread out each day's fees were (busy days vary more), and the address comparison uses a fixed ten-times rule”.
- **F4** (minor, rule 0, Bluesky, Nostr and X part 2): “40 sats per unit” does not explain sats or what the unit measures.  
  Fix: Use “sats, hundred-millionths of a bitcoin, per unit of space”.
- **F5** (minor, rule 0, X image attachment): The supplied X image alt indicates a chart attachment; the house specifies text-only X posts.  
  Fix: Remove the X chart attachment and keep the corrected finding in the post text.

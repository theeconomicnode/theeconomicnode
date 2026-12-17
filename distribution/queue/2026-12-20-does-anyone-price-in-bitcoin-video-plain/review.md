# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-video-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

Hold for revision. The 2025 figures, their ordering and the caveat about pricing match the study, but the opening does not explain what the three shares measure, and the stated population omits two study exclusions.

## Findings

- **F1** (critical, rule 8, Bluesky part 1, X part 1, YouTube opening paragraph): The opening says "the dollar share was above the 10,000-sat share but below the 1,000-sat share" before explaining what any of those shares count. The first part of each thread leaves the reader to infer that this is a comparison of rounding tests, not of currencies used.  
  Fix: Name the measures in the opening: "After subtracting the share expected to look round in dollars by chance, the share round in dollars was higher than the share in exact multiples of 10,000 sats, but lower than the share in exact multiples of 1,000 sats."
- **F2** (critical, rule 2, Bluesky part 1, X part 1, YouTube opening paragraph, video alt text and claim table): "From transactions making 1 or 2 pieces (not combining 3+ into 1)" and the claim table's "outputs of 1,000 sats or more under $100 in simple transactions" read as complete population definitions. The study also excludes outputs from the transactions that record mining rewards and outputs marked OP_RETURN. The trend-chart description additionally omits the 1,000-sat minimum.  
  Fix: Say the percentages are for the pieces the study counted on the blockchain. In the count definition, add: "We left out pieces from transactions that record mining rewards and entries marked OP_RETURN, which cannot be spent." Add "of at least 1,000 sats" to the trend-chart description.
- **F3** (major, rule 3, Bluesky part 2, X part 2, YouTube methods paragraph): "We count amounts … then subtract the share" mixes a count with a percentage, and "the bitcoin shares are direct counts" describes percentages as counts. The distinction is that the dollar share is an estimate after a subtraction, while the bitcoin shares are percentages calculated without that subtraction.  
  Fix: Use "For dollars, we take the share of pieces within 1% of one of the study's round dollar figures, then subtract the share expected by chance. For bitcoin, we report the share that are exact multiples, without subtracting anything for chance."
- **F4** (major, rule 10, Bluesky part 3, X part 3, YouTube results paragraph): "Amounts below 10,000 sats can't pass the 10,000-sat test" gives the mechanical limit but leaves its implication unstated: the comparison can partly reflect how the test is built. The study does not establish how much this affects the result.  
  Fix: After that sentence, add: "Part of the difference may come from how the bitcoin test works. How much, this data can't say."
- **F5** (major, rule 5, Video alt text, 2014–2026 line chart): The description says the bitcoin shares "fall" but omits two useful qualifications from the study's chart caption: small amounts carrying data may inflate the 2023 bitcoin shares, and the chart scale stretches small numbers.  
  Fix: Add: "Small pieces carrying data on the blockchain may inflate the bitcoin shares in 2023. The scale stretches small numbers so all three lines stay visible."
- **F6** (minor, rule 0, Bluesky part 2, X part 2, YouTube methods paragraph): "Including change" relies on the reader knowing what change means in a bitcoin transaction.  
  Fix: Use "including bitcoin sent back to the sender as change."

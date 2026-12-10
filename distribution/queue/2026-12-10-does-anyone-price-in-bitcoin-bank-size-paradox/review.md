# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.07.

The public versions use the approved figures and retain the simple-transaction scope. No publication blocker in the public copy, but clarify the net dollar estimate, give X the 1,000-sat result, and flag the fixed-step caveat before publication.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1; Bluesky and Nostr image alt): “Dollar-round amounts” and “0.4% round in dollars” (X: “0.4% in dollars”) leave out that the dollar share is an estimate net of chance, while the sat shares count exact multiples. The figures are correct, but the wording makes the measures sound more alike than they are.  
  Fix: Use “round in dollars (net of chance)” and “exact multiples of 10,000 sats.”
- **F2** (major, rule 2, X part 1): “Under $100, dollar-round amounts now edge out 10,000-sat ones” correctly limits the comparison to 10,000 sats, but omits the result that reverses the ordering at 1,000 sats. The study reports that result beside the headline comparison. The Bluesky and Nostr alt text already gives both figures.  
  Fix: “At 1,000 sats, bitcoin rounding still leads.”
- **F3** (major, rule 10, Bluesky, Nostr and X part 1): “Over $10,000 it flips” accurately describes the measured pattern. Flag for human approval that part of the contrast may come from the test itself: small outputs can fall below the fixed 10,000-sat grid, but large ones do not. Bluesky and Nostr give no caveat, and X’s “The chain shows the difference, not its reason” does not identify this measurement issue.  
  Fix: “Part of this pattern may come from how the bitcoin test works: it is easier to pass for large amounts.”
- **F4** (major, rule 5, Bluesky and Nostr chart and image alt): “Bar chart for 2025, simple transactions, by output size” gives the year and the alt lists percentages, but neither the supplied alt nor the copy names the chart’s source and run. The study link does not replace chart attribution.  
  Fix: “Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close. Source: The Economic Node, main run. Calendar year 2025; 154.5 million outputs in simple transactions.”
- **F5** (major, rule 2, Claim table, first and second claims): The claim fields “Over $10,000, in 2025, 10.9% round in bitcoin” and “Under $100, dollar-round amounts now edge out 10,000-sat ones” are less precise than the public copy. Neither field names simple transactions, the first does not specify the 10,000-sat measure, and the second support summary drops “so far” from the 2026 result.  
  Fix: “Large outputs (over $10,000) in simple transactions, 2025”: “10.9%” were “exact multiples of 10,000 sats” against “0.4% round in dollars.” For the small-output claim, use “Among outputs worth under $100 in simple transactions, in 2025 and 2026 so far.”
- **F6** (minor, rule 7, Bluesky and Nostr part 1): Both versions use identical copy, from “In simple transactions, small and large outputs differ” through the study link.  
  Fix: Lead one version with “Only under $100 do dollars beat the 10,000-sat measure.” Lead the other with “Large outputs are round in bitcoin more often.”

# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-calm-day-test

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-12, about $0.03 (one call shared by 3 posts on the same source).

No publication blocker. The figures match the study, but the copy should distinguish the calm-day test from the chart’s volatility bands and make clear what the check does not establish.

## Findings

- **F1** (major, rule 2, Bluesky and Nostr part 1; claim table): “On calm days too” and “dates the lasting lead to 2025” give the right result, but leave the test window and the meaning of “calm” implicit. The formal check uses a daily range of about 3%, not the chart’s under-2% band, and the 2026 result is partial.  
  Fix: Use “in 2025 and 2026 so far” and define calm days as those when “bitcoin’s daily high and low were within about 3% of each other”. If giving the cutoffs, use December 9 for all days and December 8 for calm days.
- **F2** (major, rule 3, X part 1): “Those days carry different activity, not only different detection” reflects the page’s interpretation, but the text gives only the two dollar shares. The evidence for a different mix of activity is the rise in bitcoin rounding; the check does not tell how much of the dollar gap comes from either explanation.  
  Fix: Add “The bitcoin share also rose somewhat on volatile days, from 1.9% to 2.8%” and qualify the dollar comparison with “it fits the detection effect, but it can’t separate detection from changes in the mix of activity.”
- **F3** (major, rule 2, Bluesky, Nostr and X part 1): The comparison of “dollar-round amounts” and “10,000-sat multiples”, or of the dollar shares across volatility bands, is a comparison of rounding measures. The copy does not say that checking calmer days leaves the fixed-step effect unresolved or that rounding does not identify prices.  
  Fix: Add “The fixed-step effect remains untested” where the crossover is discussed, and use “These numbers describe how amounts are written, not what anything is priced in.”
- **F4** (major, rule 10, Bluesky and Nostr part 1; claim table): “Our advance rule” is supported for the dating rule. Flag for human approval if the phrase is retained next to the simple-transaction result: it can sound as though the amendment named simple transactions as the primary population, when that choice was logged in code before the run but was not in the frozen text.  
  Fix: Keep the result rather than the process: “Since 2025, dollars lead on all days and on calm days.” If discussing the two populations, state “Both give 2025 and class C1.”
- **F5** (minor, rule 0, Bluesky, Nostr and X part 1): “At 1,000 sats, bitcoin leads on all days” compresses two different ideas: multiples of 1,000 sats, not outputs of exactly that size; and all days pooled, not a lead on every individual day.  
  Fix: Refer to the “all-days share” and say “At multiples of 1,000 sats, bitcoin” rounding leads.
- **F6** (minor, rule 0, Bluesky and Nostr part 1): “Outputs of 1,000+ sats under $100 in simple transactions” leads with unexplained terms, and the body gives the rule before showing any measured share. The chart carries the numerical evidence.  
  Fix: Bring the finding into the text: “In 2025 it was 5.5% on the calmest days and 1.2% on the most volatile.” Where terms first appear, use “an output (a coin that a transaction creates)” and “one sat is a hundred-millionth of a bitcoin.”
- **F7** (minor, rule 0, X part 1 image alt): The supplied “Bar chart for 2025” alt text indicates a chart for a version that should be text only.  
  Fix: Keep the X version text only, with the relevant comparison in the body.

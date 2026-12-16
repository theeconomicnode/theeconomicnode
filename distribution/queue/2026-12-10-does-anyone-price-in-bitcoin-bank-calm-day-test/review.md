# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-calm-day-test

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.08.

Hold the Bluesky and Nostr versions until the dollar lead is bounded to 2025 and the observed part of 2026. The X figures and all three alt-text figures match the study; the main remaining issue is distinguishing the measured rounding pattern from what might explain it.

## Findings

- **F1** (critical, rule 2, Bluesky and Nostr part 1; claim table, first claim): “Dollar-round amounts (net of chance) beat 10,000-sat multiples, on calm days too” gives an open-ended result. “Dates the lasting lead to 2025” supplies a start but not the observation limit: the lead held in calendar 2025 and in partial 2026, with calm-day data only to December 8.  
  Fix: Bound the claim to “in 2025 and 2026 so far” and specify “to December 8 for calm days”.
- **F2** (major, rule 3, Bluesky and Nostr part 1 and image alt): “On calm days too” sits beside a chart whose first band is “Under 2%”. That band is the calmest group in the 2025 chart, not the main calm-day definition used to date the crossover. The chart shows one year's volatility split, not the annual evidence for the lasting lead.  
  Fix: Define the calm-day check as “daily range within about 3%” and distinguish it from the chart's “Price moved under 2% (calmest days)” band.
- **F3** (major, rule 10, Bluesky and Nostr part 1; claim table, first claim): “Our advance rule dates the lasting lead to 2025” is supported for the dating rule. Flag for human review if it stays beside the simple-transaction population: the amendment named all shapes as the primary calm-day population, while the code used simple transactions as primary. That choice was logged before the run, and both populations gave 2025.  
  Fix: If retaining the advance-rule wording, add: “Our code used simple transactions as primary. That choice was committed and logged before the run, but it isn't in the frozen text. Both give 2025 and class C1.”
- **F4** (major, rule 2, Bluesky, Nostr and X part 1; claim table, first claim): “At 1,000 sats” can be read as referring to outputs of exactly 1,000 sats, especially after the 1,000-sat eligibility floor. “On all days” can also sound like a result for every individual day. The finer comparison counts exact multiples of 1,000 sats across the pooled days in each year.  
  Fix: On X, use “Counted down to 1,000 sats, 5.6% were round in bitcoin” after the 2025 finding. On Bluesky and Nostr, use “It does not exceed the share that are multiples of 1,000 sats” after the dated all-days comparison.
- **F5** (major, rule 3, X part 1; claim table, second claim): “Those days carry different activity, not only different detection” is supported by the source, but the text jumps from the dollar figures to that interpretation without stating the change in the bitcoin share that supports it. The check cannot separate the two effects.  
  Fix: Add “The bitcoin share also rose somewhat on volatile days, from 1.9% to 2.8%” and “it can't separate detection from changes in the mix of activity.”
- **F6** (major, rule 2, Bluesky, Nostr and X part 1): “Dollar-round amounts … beat” and “bitcoin … leads” describe rounding measures, not which currency people actually price in. None of the versions states that limitation. The calm-day comparison also leaves unanswered how much of the result the fixed 10,000-sat step explains.  
  Fix: Add “These numbers describe how amounts are written, not what anything is priced in.” Where presenting the calm-day check as a robustness result, add “The fixed-step effect remains untested.”
- **F7** (minor, rule 0, Bluesky, Nostr and X part 1): “Outputs of 1,000+ sats under $100 in simple transactions” opens with three technical terms before giving a newcomer a way into the finding.  
  Fix: Use the source's short glosses at first mention: “an output (a coin that a transaction creates)”, “one sat is a hundred-millionth of a bitcoin”, and “simple transactions (one or two outputs, not a consolidation)”.
- **F8** (minor, rule 7, Bluesky and Nostr part 1): The versions beginning “Outputs of 1,000+ sats” duplicate each other verbatim, including the link and chart copy.  
  Fix: Give one version the volatility finding as its lead: “On calm days the dollar share is much higher: in 2025 it was 5.5% on the calmest days and 1.2% on the most volatile.” Retain the measured population and study link.
- **F9** (minor, rule 0, X part 1 image alt): “Bar chart for 2025” identifies an image attachment on a text-only platform version.  
  Fix: Remove the attachment and its alt text. Keep the published 2025 figures in the post text.

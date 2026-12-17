# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-calm-day-test

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.04 (one call shared by 3 posts on the same source).

Block publication until the post names the counted outputs and limits the dollar lead to the 10,000-sat comparison. The 2025 volatility-band figures are supported.

## Findings

- **F1** (critical, rule 2, Bluesky and Nostr part 1): “More are round in dollars than round in bitcoin (like 0.0001 BTC)” makes 10,000 sats sound like an example rather than the cutoff that determines the result. The dollar share does not exceed the 1,000-sat share.  
  Fix: Use “the estimated share that are round in dollars (net of chance) exceeds the share that are exact multiples of 10,000 sats. It does not exceed the share that are multiples of 1,000 sats.”
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1): “Small bitcoin amounts (under $100, simple transactions)” leaves the denominator open to all amounts under $100. The figures count eligible transaction outputs of at least 1,000 sats, not all amounts or payments. The minimum appears in the alt text but not in the standalone copy.  
  Fix: Use “outputs of 1,000 sats or more” and retain “under $100” and “in simple transactions” in the post text.
- **F3** (major, rule 2, Bluesky and Nostr part 1): “Calm-price days” is undefined, and “Data to early Dec 2026” does not distinguish the all-days cutoff from the calm-day cutoff. The chart’s under-2% band is the calmest band, not the main calm-day definition.  
  Fix: Specify “daily range within about 3%” and “2026 figures are partial: to December 9 (to December 8 for calm days).”
- **F4** (major, rule 3, X part 1): “Calm and wild days carry different activity” is supported by the change in bitcoin rounding, but the text gives only the dollar figures. Those figures alone cannot separate differences in detection from differences in activity.  
  Fix: Use “The bitcoin share also rose somewhat on volatile days, from 1.9% to 2.8%” and “it can't separate detection from changes in the mix of activity.”
- **F5** (major, rule 10, Claim table, first claim): “At 1,000 sats bitcoin still leads” follows a claim about both all days and calm days, so it can be read as applying to both. The cited 1,000-sat results are for all days; the supplied calm-day comparison is with 10,000-sat multiples.  
  Fix: Specify “on all days” for “at 1,000 sats bitcoin still leads.”
- **F6** (minor, rule 7, Bluesky and Nostr part 1): The two versions repeat “Small bitcoin amounts … That held on calm-price days too” verbatim.  
  Fix: Give one version the chart’s finding: “On calm days the dollar share is much higher: in 2025 it was 5.5% on the calmest days and 1.2% on the most volatile.”
- **F7** (minor, rule 0, X part 1 image alt): “Bar chart for 2025” is listed as X image alt. If the chart is intended as an X attachment, it conflicts with the text-only format.  
  Fix: Keep the chart on Bluesky and Nostr and use the published figures in the X text.

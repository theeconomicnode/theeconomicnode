# Outside review of 2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-construction

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.07.

Do not publish as written. The rounded 14-to-5 comparison is supported, but all three versions omit the construction check’s transaction scope, and Bluesky and Nostr omit the value weighting that defines the result.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1; claim table): “Coins … were about 14 times older” and the claim table’s “shrinks the age gap from about 14 times to about 5” present the ratios without the population restriction. Both ratios come from the construction check on non-coinbase transactions outside the 1-in-100 exploration sample, not from all coins spent in 2014–2025.  
  Fix: Qualify both ratios with “non-coinbase transactions outside the 1-in-100 exploration sample”.
- **F2** (critical, rule 2, Bluesky and Nostr part 1; claim table): “Coins … were about 14 times older when spent” and “the age gap” omit that the comparison is between value-weighted means. The unqualified wording can be read as a simple average over coins, which is a different measure reported elsewhere on the page. X retains the value weighting.  
  Fix: Identify the measure for both ratios as “value-weighted mean age at spending”.
- **F3** (major, rule 4, Bluesky, Nostr and X part 1): “1,000 to 10,000 sats” repeats the article’s shorthand, but the construction check’s exact upper endpoint is 9,999 sats. A 10,000-sat output starts the next band.  
  Fix: Use “1,000–9,999 sats”.
- **F4** (major, rule 10, Bluesky, Nostr and X part 1): “Above the factor of 2” is accurate for the pooled 2014–2025 result. Flag for human approval whether to add the recent-period comparison: the pooled result does not show that the adjusted gap stayed above 2 in 2023–2025.  
  Fix: If adding recent-period context, use “The construction-adjusted age gap narrowed from 9.63 times in 2014–2022 to 1.98 times in 2023–2025.”
- **F5** (minor, rule 0, Bluesky, Nostr and X part 1): “About 5” leaves the unit implicit, and “the factor of 2 set in advance” does not tell a newcomer why that benchmark matters.  
  Fix: Say “the age gap” shrinks to “about 5 times”, and describe the factor of 2 as “the smallest gap that matters”.
- **F6** (minor, rule 0, Bluesky, Nostr and X part 1): “Coins” and “sats” are not explained on first use. A newcomer may read “coin” as a whole bitcoin rather than a piece created and used up by transactions.  
  Fix: Gloss a coin as “a separate piece of bitcoin” and a sat as “a hundred-millionth of a bitcoin”.

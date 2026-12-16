# Outside review of 2026-12-22-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 8 posts on the same source).

Block until the 2.3× result is tied to the transactions the study measured and the chart's address comparison is scoped. The fee-setting example is supported and is not presented as a proven cause.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt; claim table): “Bitcoin transactions paying far more than the day's typical fee for their size were about 2.3 times as common” presents the result for Bitcoin transactions generally. The study observes confirmed transactions and excludes the discovery sample and transactions caught by the inscription rule.  
  Fix: Scope the result to “non-inscription, non-coinbase transactions” “outside the 1-in-100 discovery sample”, and keep “about 2.3 times as common on quiet days as on fee-spike days”.
- **F2** (critical, rule 2, Bluesky, Nostr and X image alt): “Older vs newer address type on quiet days: 1.99 times” and the corresponding rising-day ratio do not state the transaction-shape restriction. The ratios are not results for all sends from the two types.  
  Fix: Qualify both address comparisons with “transactions that spend one coin and create one or two outputs”.
- **F3** (major, rule 5, Bluesky, Nostr and X chart description): “Dot chart with 95% interval lines” supplies the estimates and intervals but omits the source, exact coverage and the distinction between the two definitions of a far-above-typical fee.  
  Fix: Retain “Source: The Economic Node” and “2022 to December 6, 2026”. Add “The two comparisons use slightly different yardsticks for ‘far above’”.
- **F4** (minor, rule 0, Bluesky, Nostr and X part 2): “40 sats per unit” introduces both the currency subdivision and the size unit without explaining either.  
  Fix: Introduce “sats, hundred-millionths of a bitcoin, per unit of space”.
- **F5** (minor, rule 0, X image alt): “Dot chart” is supplied as alt text for X, whose version is text only.  
  Fix: If an attachment is queued for X, omit the attachment and its alt text there.

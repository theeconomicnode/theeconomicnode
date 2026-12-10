# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.07.

Hold publication until the result text and chart descriptions state which outputs were counted. The reported percentages match the study, but the current wording gives them a broader denominator than the study used.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 2; Bluesky and Nostr part 2 image alt): “Outputs under $100 in simple transactions” presents the shares as applying to all such outputs. The study counted only outputs of at least 1,000 sats, excluded OP_RETURN and coinbase outputs, and used days with a closing price. The minimum matters in particular for interpreting the 1,000-sat share.  
  Fix: Small outputs (under $100 at the daily close) in simple transactions. Outputs of 1,000 sats or more (excluding OP_RETURN and coinbase outputs, on days with a price).
- **F2** (major, rule 3, Bluesky, Nostr and X part 2): “3.9% were round in dollars (net of chance)” gives the adjustment but reads like a count of outputs identified as dollar-round, alongside two exact counts. The dollar share is a net estimate; the sat shares are raw.  
  Fix: The estimated share that are round in dollars (net of chance) was 3.9%. The dollar figure is net of a chance background while the bitcoin figure is raw.
- **F3** (major, rule 2, Bluesky, Nostr and X part 3): “The bitcoin test is a fixed sat step, which grew stricter for small outputs” does not say which step, after part 2 introduced two. The study identifies a below-grid exclusion at 10,000 sats, not at 1,000 sats.  
  Fix: The bitcoin test is a fixed step of 10,000 sats. The fixed-step effect remains untested.
- **F4** (major, rule 3, Bluesky, Nostr and X parts 1 and 4): The opener asks whether bitcoin is becoming “the money people count in,” but the closing caveat only says the study cannot tell “what anything is priced in.” The study also cannot identify which currency people had in mind or establish a monetary stage.  
  Fix: Rounding doesn't identify prices, the currency anyone thinks in, or a monetary stage.
- **F5** (major, rule 5, Bluesky and Nostr part 2 image alt and accompanying text): “Source: The Economic Node, own full node” identifies the blockchain data but not the published run or the daily price input. The description says dollars are “above the 10,000-sat line in 2025 and 2026” without giving the other half of the comparison for that same period; the accompanying text gives it for 2025 only.  
  Fix: Source: The Economic Node, main run of December 10, 2026. Price: Bitview's daily US dollar closing price. In 2025 and 2026 so far, the estimated share that are round in dollars (net of chance) exceeds the share that are exact multiples of 10,000 sats. It does not exceed the share that are multiples of 1,000 sats.
- **F6** (major, rule 2, Bluesky, Nostr and X part 5): “Before the second scan's outputs were opened, then ran the tests once” accurately gives the order, but leaves out that the first scan suggested the predictions and that the second scan was not an independent sample.  
  Fix: The first scan's exploratory results were already known, and the protocol discloses them: the first scan suggested the predictions, the second tested them. The scan that tested our predictions re-read the same blockchain as the earlier scan that suggested them, so it isn't an independent sample.
- **F7** (major, rule 10, Bluesky, Nostr and X part 5 and scheduled publication): The post is scheduled for 14:45 UTC. The source records the main tests at 11:16 UTC but the calm-day check at 14:51 UTC. “Then ran the tests once” is supported for the main run; confirm that the scheduled post and linked materials do not imply the later check is already complete.  
  Fix: The tests ran once, unchanged, on December 10 at 11:16 UTC.
- **F8** (minor, rule 7, Bluesky, Nostr and X thread text): All three versions repeat the same opening and thread copy, including “Is bitcoin becoming the money people count in?” The X version differs only by the house-required removal of the link and image.  
  Fix: Round bitcoin amounts have faded among small outputs. Less than before: the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26.

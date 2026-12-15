# Outside review of 2026-12-21-unusually-high-bitcoin-fees-are-most-common-on-quiet-days-bank-fee-marks

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.02 (one call shared by 7 posts on the same source).

Block as written. The 32.5% figure and the distinction between a mark and a cause are supported, but the post broadens the dollars counted and changes how both chart groups are defined.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt): “Money paid above the typical rate on quiet days” reads as all dollars above the benchmark. The 32.5% and 4.1% shares use only the above-benchmark portion of far-above-typical fees in the eligible transactions.  
  Fix: Specify “dollars paid above the day's typical rate by far-above-typical fees on quiet days”; state that inscriptions and the 1-in-100 exploration sample were left out.
- **F2** (critical, rule 2, Bluesky, Nostr and X part 1 and image alt): “Round sat amounts or whole sat-per-unit rates” and “whole sat-per-byte rates” do not identify the measured groups. Round means an exact multiple of 1,000 sats, and the whole-rate category includes near matches on virtual size, not just exactly whole rates per byte.  
  Fix: Use “an exact multiple of 1,000 sats” or “a fee within 2 sats of a whole number times the vsize”; gloss vsize as “virtual size in vbytes”.
- **F3** (critical, rule 2, Bluesky, Nostr and X image alt): “The 20 most repeated fee and size pairs” reads as the top 20 in the data being charted. The 4.1% is for exact pairs selected among quiet-day outliers in the exploratory sample and frozen before the confirmation run.  
  Fix: Use “the 20 fee-and-size combinations that repeated most often in our exploratory sample”, “fixed in advance”.
- **F4** (major, rule 3, Bluesky and Nostr part 1): “A mark, not a cause” avoids a causal claim but does not explain why the marks cannot identify a fixed setting. The X copy does.  
  Fix: Add “ordinary fee estimates are often rounded and can leave the same marks”.
- **F5** (major, rule 5, Bluesky, Nostr and X image alt): “Two 100% bars” gives the layout, but the supplied alt omits the date range and source credit. It also does not explain that the groups can overlap.  
  Fix: Add “2022 to December 6, 2026”, “Source: The Economic Node” and “The two groups overlap, so the bars are separate views, not parts of one total.”
- **F6** (minor, rule 0, Bluesky, Nostr and X part 1): “Sat” is not explained for a reader new to Bitcoin fees.  
  Fix: Gloss “sats” as “hundred-millionths of a bitcoin”.
- **F7** (minor, rule 0, X image attachment): The supplied X image alt indicates a chart attachment; the house specifies text-only X posts.  
  Fix: Remove the X chart attachment and keep the corrected finding in the post text.

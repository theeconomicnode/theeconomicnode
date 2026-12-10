# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.05.

Hold publication until both image alt texts restore the study’s eligibility exclusions. The figures and pricing caveat are supported; the remaining edits clarify how the shares were measured.

## Findings

- **F1** (critical, rule 2, Bluesky and Nostr, part 1 image alt): “Among outputs of 1,000 sats or more worth under $100 in simple transactions” gives the figures a broader scope than the study measured: it leaves OP_RETURN and coinbase outputs in the stated population. The accompanying post text correctly excludes both.  
  Fix: After “1,000 sats or more,” insert “(not OP_RETURN, not coinbase)” in both alt texts.
- **F2** (major, rule 2, Bluesky, Nostr and X, part 1; Bluesky and Nostr, part 1 image alt): “Averaged 21.5% in 2015–19 and 6.7% in 2022–26” is accurate but leaves open whether the study averaged yearly shares or pooled all outputs within each period.  
  Fix: Add: “The period figure is the mean of the yearly shares.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 1; Bluesky and Nostr, part 1 image alt): “Worth under $100” gives the correct size class but does not specify when the dollar value was measured.  
  Fix: Use “worth under $100 at the daily close.”
- **F4** (minor, rule 0, Bluesky, Nostr and X, part 1; Bluesky and Nostr, part 1 image alt): “Round to 1,000 sats” is the study’s shorthand, but on its own it can read as rounding amounts to the nearest 1,000 sats rather than counting exact multiples.  
  Fix: Use “the share that are exact multiples of 1,000 sats.”

# SYNTHETIC TEST STUDY — NOT REAL DATA
# Test protocol: Are weekend outputs rounder in dollars?

Version 1.0 · frozen (synthetic, for testing the review workflow only)

## Definitions
- Data: blocks 877,000 to 930,000 (calendar year 2025, UTC).
- Unit: one transaction output. Excluded: coinbase, OP_RETURN, outputs under 1,000 sats.
- Weekend: Saturday and Sunday in UTC. Weekday: Monday to Friday in UTC.
- Dollar-round share: (near - background / 2) / n, where near is within +-1% of 1, 2, 2.5 or 5 x 10^k dollars and background is 3-5% away.
- Bitcoin-round share (descriptive only, no test): btc_round / n, where btc_round is an exact multiple of 10,000 sats.
- Small class: outputs worth under $100.

## Test
- W1: in 2025, small class, the weekend dollar-round share exceeds the weekday share by at least 0.5 percentage points.
- If W1 fails, the article reports no weekend effect.

## Fixed in advance
- No other thresholds, years or size classes may be substituted after results are seen.

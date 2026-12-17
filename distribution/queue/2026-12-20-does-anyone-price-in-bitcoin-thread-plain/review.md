# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.08.

Hold for a rewrite of the opening: each first part gives 3.9% without saying it measures amounts near round dollar figures. The figures are supported, and the thread correctly distinguishes pieces of bitcoin from payments and rounding from pricing.

## Findings

- **F1** (critical, rule 8, Bluesky, Nostr and X, part 1): “The dollar share was 3.9%” does not say what the percentage measures. A reader could take it to mean the share of amounts set in dollars. Part 3 explains the rounding test, but the first part must make sense on its own.  
  Fix: Say “the estimated share near a round dollar amount was 3.9%, after subtracting the share we’d expect to land that close by chance.”
- **F2** (major, rule 2, Bluesky, Nostr and X, parts 1 and 3): Part 1 says “worth under $100”, but part 3 mentions the closing price only for the rounding test. The study also used that price to decide which pieces fell under $100.  
  Fix: Say “worth under $100 at the day’s closing bitcoin price” in part 1.
- **F3** (major, rule 3, Bluesky, Nostr and X, part 3): “The dollar share counts amounts within 1%” describes the initial count, not the reported estimate. Part 1 mentions the subtraction, but part 3 should make the contrast with the direct bitcoin counts explicit.  
  Fix: Say “For dollars, we start with the share within 1% of the study’s round dollar figures, then subtract the share expected that close by chance. The bitcoin shares are direct counts, with nothing subtracted.”
- **F4** (major, rule 2, Bluesky, Nostr and X, parts 2–3): “Pieces below 10,000 sats can't pass the 10,000-sat test” gives the limitation on the bitcoin side. The thread explains the use of “each day's closing bitcoin price” but not that this can miss dollar rounding when the price moves during the day.  
  Fix: Add “Using the closing price can miss amounts chosen in round dollars when bitcoin’s price moves during the day.”
- **F5** (minor, rule 0, Bluesky, Nostr and X, part 2): “2.0% divided evenly by 10,000 sats and 5.6% by 1,000 sats” gives both figures but leaves readers to work out the main result: which measure leads depends on how round a bitcoin amount has to be.  
  Fix: After the figures, say “Dollars lead at 10,000 sats, but bitcoin leads at 1,000 sats.”
- **F6** (minor, rule 7, Bluesky, Nostr and X, full threads): All three versions use the same six-part thread, starting “Among pieces of bitcoin worth under $100” and ending with the sat definition. The only variation is the study link on Bluesky and Nostr.  
  Fix: Vary the emphasis across versions using the same published evidence: lead one with the 2025 comparison and another with how the result changes between the 10,000-sat and 1,000-sat tests.
- **F7** (note, rule 2, Claim table): “Lightning not visible” is broader than the study’s caveat. Part 5 of the public copy already makes the distinction correctly.  
  Fix: Use “Individual Lightning payments aren’t visible on the blockchain; the transactions that fund or settle them are.”

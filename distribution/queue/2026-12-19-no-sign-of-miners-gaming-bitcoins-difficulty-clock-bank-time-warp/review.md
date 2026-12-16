# Outside review of 2026-12-19-no-sign-of-miners-gaming-bitcoins-difficulty-clock-bank-time-warp

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 7 posts on the same source).

The distinction between the proposed fix and the study's observational question is supported. Specify what the two-hour allowance is relative to and make clear that the proposal targets the attack, not the miners.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1): “Up to two hours ahead” omits the reference clock. Placing that allowance next to the proposed fix also leaves unclear whether the ordinary allowance would survive the fix.  
  Fix: Use “Bitcoin's rules let a miner date a block up to two hours ahead of the network's clock.” Add “An ordinary two-hour push of one block would still be allowed.”
- **F2** (minor, rule 0, Bluesky, Nostr and X part 1): “A majority attack” on Bluesky and Nostr leaves the kind of majority unstated. X explains computing power but says the proposal “targets miners”, rather than the attack.  
  Fix: Use “The fix is aimed at the time-warp attack by miners with most of the computing power”.
- **F3** (minor, rule 0, Bluesky, Nostr and X part 1): “Our study measures how the network actually behaved” states the study's remit without saying what it found.  
  Fix: Follow the distinction with “The final block's timestamp was, on average, 74 seconds later than expected (95% interval: 18–132 seconds).” Retain “not evidence of coordinated manipulation.”

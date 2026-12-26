# Protocol P159: #159 "Who would post-quantum signatures price out?" (research note)

Frozen with utxo_hist.py, pay_hist.py and study159.py (hashes in the manifest). Written December 9, 2026, by Claude (research lead), before any coin-set or payment-size data for this study was examined. Design: gates/study-159/03-dossier.md.

**Question.** If every spend needed a post-quantum signature, what share of coins and of supply would become uneconomic to move, by coin size, and what would a standard payment cost relative to its value, by payment size?

**Data (all aggregates, produced on the founder's PC).**
- Snapshot A: Bitcoin Core `dumptxoutset` at the tip on the day it runs (height and block hash recorded), reduced by utxo_hist.py to counts and value by output type and value band (20 bands per decade). The dump file never leaves the PC and is deleted after reduction.
- Snapshot B (confirmation): a second dump at least 1,000 blocks later (the next weekly refresh), reduced the same way.
- Payments: pay_hist.py over the 52,560 blocks (about 12 months) ending at snapshot A's height; outputs by shape and band (change included).
- Self-checks before use: coins parsed equal the header count; total value within 1 sat of `gettxoutsetinfo` total_amount at the same height (printed by the PC command).
- BTC price at snapshot A: the daily close of that day (price_close.json), used only to define the "$100" line.

**Scenarios (fixed).** Input sizes in vB: Taproot 57.5; SHRINCS stateful first signature (draft BIP, 548 B) 193.0; SHRINCS stateless fallback (5,777 B) 1,499.75; Falcon-512 435.25; ML-DSA-44 977.5; SLH-DSA-128s 2,015.5; SLH-DSA-128f 4,323.5. Fee rates 1, 5, 20, 100 sat/vB. A coin is **dust** if spending costs at least its value, **costly** if at least 10%. Within a band, coins are taken as log-uniform. Standard payment: 10.5 vB overhead + one input + two 43-vB outputs.

**Outputs.** The stranding table (share of coins and of supply, and the share newly uneconomic relative to Taproot at the same fee rate) for every scheme × fee rate × threshold; today's dust share at each coin's own output type; the same table excluding coins of 1,000 sats or less; the equivalent Taproot fee rate of each scheme; payment fee shares by size decade, share of simple outputs paying 1% or more, and the median fee share for simple outputs under $100.

**Expectations, reported whichever way they fall (dossier section 8).**
- E1: SHRINCS stateful at 5 sat/vB, newly dust: headline "small effect" if both shares are under 1%; supply named if the supply share is 0.1% or more; otherwise "count, not value".
- E2: ML-DSA's newly costly coin share at least 5× SHRINCS stateful's at every fee rate.
- E3: SHRINCS stateless strands at least as many coins as Falcon at every fee rate.
- E4: at 5 sat/vB, median fee share of simple outputs under $100 is at least 1% under ML-DSA and under 1% under SHRINCS stateful.

**Confirmation.** (1) Snapshot B: every cell within ±10% relative or ±0.05 percentage points of snapshot A, else the note reports both and calls the result snapshot-sensitive. (2) An independent reimplementation by a fresh agent from this protocol and the histograms; differences beyond rounding are resolved and logged before drafting.

**Validated before freezing** on a synthetic dump (coins and value reproduced exactly), a mock node (pay_hist.py) and synthetic histograms (study159.py).

**Wording.** Coins are not owners; "priced out" is a cost statement, not a prediction; static fee rates understate congestion; scheme sizes may change with the January 2027 drafts, in which case a dated revision follows. Labelled research note.

**Freshness.** Snapshot B is itself within a week of publication; if publication slips beyond a week, the next weekly snapshot replaces B as the reported "data through" and A–B tolerance is rechecked.

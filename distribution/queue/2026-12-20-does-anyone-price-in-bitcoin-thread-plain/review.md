# Outside review of 2026-12-20-does-anyone-price-in-bitcoin-thread-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.09.

Block publication until the opening states what was counted and when, and makes clear that the dollar comparison subtracts amounts expected by chance. The three 2025 figures match the study, but the thread also overstates which data-carrying entries were excluded.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “Small bitcoin amounts are more often round in dollars” reads as a general finding. The first part stands alone without saying that the result is for pieces of bitcoin created by eligible blockchain transactions, or that the comparison applies in 2025 and in 2026 through December 9. Parts 2 and 3 supply scope the opening lacks.  
  Fix: Limit the opening to the sample and year used in the thread: “In 2025, among the pieces of bitcoin worth under $100 we counted on the blockchain …” Keep the 1,000-sat minimum and the one- or two-piece transaction rule in the sample description.
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1): “But not more than in 1,000-sat steps” is true only after subtracting the dollar share expected by chance. In 2025 the unadjusted dollar share was 7.452%, above the 5.61% at 1,000 sats; the adjusted dollar share was 3.940%, below it. Part 3 explains the subtraction, but the opening does not.  
  Fix: Say in the opening: “After subtracting the share expected by chance, round dollar amounts were more common than exact multiples of 10,000 sats, but less common than exact multiples of 1,000 sats.” In part 3, identify 3.9% as the adjusted estimate, not the share observed within 1%.
- **F3** (critical, rule 1, Bluesky, Nostr and X, part 2): “We also left out … entries that carry data” implies that all data-carrying entries were removed. The study excluded entries marked OP_RETURN, but could not separate other pieces carrying data, such as inscriptions. Those may inflate the 10,000-sat line in 2023.  
  Fix: Say: “We left out mining reward transactions and entries marked to record data rather than be spent. We couldn't separate other pieces carrying data, such as images stored on the blockchain.”
- **F4** (major, rule 2, Bluesky, Nostr and X, parts 1 and 3): The direct comparison between “within 1% of a round dollar figure” and “round to 10,000 sats” leaves out an important difference between the tests: pieces below 10,000 sats cannot pass the bitcoin test at all. The study does not know how much this explains.  
  Fix: Call the sat results “exact multiples” and add: “Amounts below 10,000 sats can't pass that test at all. How much that affects the comparison is unknown.”
- **F5** (major, rule 2, Bluesky, Nostr and X, part 1): “We also count change … and can't see Lightning or prices” compresses distinct limits. Change is included but cannot be separated from other amounts. Individual Lightning and custodial payments are not visible on the blockchain, and the study uses bitcoin closing prices without observing what goods or services cost.  
  Fix: Say: “We count pieces of bitcoin, not payments, and can't separate change. Payments over Lightning or inside custodial accounts aren't visible one by one on the blockchain. The amounts don't show what goods or services cost.”
- **F6** (major, rule 5, Bluesky and Nostr, part 2 chart and alt text): The alt text supplies the percentage shares and date range, but “Source: The Economic Node, own full node” does not retain the published chart's run date. The supplied post text also gives no visible caption explaining the long-run change.  
  Fix: Retain “Source: The Economic Node, main run of December 10, 2026” and use the published caption point: “Most of the long-run change comes from round-bitcoin amounts fading.”
- **F7** (minor, rule 9, X, part 2 image): The “Line chart” alt text indicates an image in the X version, which the house brief specifies is text only.  
  Fix: Remove the image and its alt text from X. Keep the numerical comparison in part 3.
- **F8** (note, rule 4, Claim table, support): “Launch thread (reviewed)” is not the published source for the figures or caveats, even though the study supports them.  
  Fix: Cite tests T2 and T3 for the figures, and cite “What we can't tell” and “What this establishes, and what it doesn't” for the limits.

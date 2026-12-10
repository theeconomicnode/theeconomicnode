# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.08.

The public threads report the approved figures, give both sat thresholds, and preserve the distinction between output rounding and pricing. No wording blocks publication, but clarify what the second scan tested and verify the release timing before the thread goes live.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 5): “Before the second scan's outputs were opened, then ran the tests once” gives the correct sequence but leaves out that the first scan's exploratory results were already known and that the second scan reread the same blockchain. Readers could mistake the confirmation for a test on fresh data.  
  Fix: Add: “The scan that tested our predictions re-read the same blockchain as the earlier scan that suggested them, so it isn't an independent sample.”
- **F2** (major, rule 10, Bluesky, Nostr and X, part 5 and scheduled release): “Then ran the tests once” could include the calm-day check. The source records that check at 14:51 UTC, six minutes after the scheduled post. The main confirmation tests ran at 11:16 UTC, so their completion is not in doubt.  
  Fix: Limit the completion statement to “Confirmation tests on the second scan.”
- **F3** (major, rule 2, Bluesky, Nostr and X, part 3): “The bitcoin test is a fixed sat step, which grew stricter for small outputs” is ambiguous after part 2 reports two sat thresholds. The mechanical exclusion described on the page is specific to the 10,000-sat grid; every counted output is already at least 1,000 sats.  
  Fix: Use “The bitcoin test is a fixed step of 10,000 sats” and “The fixed-step effect remains untested.”
- **F4** (major, rule 3, Bluesky, Nostr and X, part 2): “3.9% were round in dollars (net of chance)” keeps the chance qualification, but “were” can still sound like a count of identified outputs. The dollar share is an estimate after subtraction; the sat shares are raw counts divided by the eligible output count.  
  Fix: Use “the estimated share that are round in dollars (net of chance)” for the 3.9% figure.
- **F5** (major, rule 10, Claim table, opening figures row and repeated finding-sentence and chart-caption rows): “Outputs under $100” leaves the 1,000-sat minimum to a later row, and “When people send small amounts of bitcoin” is broader than the measured population if reused on its own. The public copy restores the scope; the claim labels should carry it too.  
  Fix: Use “transaction outputs of 1,000 sats or more” and “outputs worth under $100 in simple transactions” in the claim labels.
- **F6** (minor, rule 0, Bluesky, Nostr and X, part 2): “Count 1,000-sat amounts too” can be read as adding only outputs of exactly 1,000 sats, rather than counting exact multiples of 1,000 sats.  
  Fix: Use “also counts multiples of 1,000 sats.”
- **F7** (minor, rule 7, Bluesky, Nostr and X, parts 1–5): All three threads repeat the same copy, from “Is bitcoin becoming the money people count in?” to “then ran the tests once.” The required omission of the link on X is the only text difference.  
  Fix: Give one version a different observation using the approved result: “Less than before: the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26.”

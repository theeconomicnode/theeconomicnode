# PF19 protocol: Do miners work around the difficulty clock?

Status: FROZEN, approved by the founder December 14, 2026, 21:37Z (section 7 wording corrected at his request). Territory: Emergence and coordination.

## 1. Question and why it matters
Every 2,016 blocks (about two weeks) Bitcoin resets its mining difficulty from how long those blocks took. If miners
collectively slowed down near the end of a period, the next period's difficulty would fall and every miner would earn
more blocks for the same machines. No single miner gains by being the one who slows down: the saving is shared by all,
the cost (lost blocks) is private. It is a textbook public good, and a test of whether thousands of anonymous,
competing producers coordinate tacitly when a shared rule gives them a reason to. A second, cheaper lever exists: the
period's last block sets the clock the reset reads, and its timestamp can legally be set up to two hours ahead (the
"time-warp" weakness that the proposed Consensus Cleanup soft fork, BIP 54, would close). We ask whether either lever
has been used, across all of bitcoin's history, and how large an effect the data can rule out.

## 2. Prior work (stage A check, Dec 14, 2026; search: difficulty adjustment withholding, smart mining, time-warp,
mining gaps, epoch end hash rate)
- Goren and Spiegelman (2019), "Mind the Mining" (arXiv 1902.03899): theory; miners can raise profit by switching off
  for part of each period to lower difficulty ("smart mining").
- Kim and Seo (2024), "Mind the Gap in the Mining Game" (arXiv 2606.03153): game theory of intentional mining gaps;
  their Bitcoin check (2022-2023, whole-period block times) finds no strategic gaps; no period-boundary test.
- BIP 54 Consensus Cleanup (2025-26): fixes the time-warp timestamp weakness; motivates H2.
- Bitcoin Cash 2017 emergency difficulty rule: miners visibly gamed a different difficulty rule by switching chains
  (context only; different rule, not tested here).
Disposition: extend. No published test of hash slowing or timestamp pushing at Bitcoin's period boundaries over the whole
chain was found. A search record is not proof that none exists.

## 3. Data
data/p020/blockstats-979892/blocks.csv.gz: every block 1-979,892 from our node (height, header time), collected for the
block-supply study (collect020.py 0aac518a…, combine020.py be8d2409…). Periods e = height // 2016; used: 16-485
(periods 0-15 had difficulty stuck at its floor; 486 is incomplete). Split set before any look
(explore/pF19/00-split.md, commit 8e80d8a): odd periods = exploration (done, section 8), even periods = confirmation
(235 periods), opened once by frozen studyf19.py through run_gate.py.

## 4. Measures (exact definitions in studyf19.py)
- H1, slowing near the reset: each period's 2,016 intervals in 14 one-day windows of 144. End excess = log time of the
  last window minus a straight-line trend from the five windows before it (removes hash-rate growth); placebo = the same
  for window 6 from windows 1-5. D1 = end excess minus placebo; mean over periods.
- H2, pushing the last timestamp forward: shift of the last block's timestamp, ((gap into it) - (gap out of it, scaled
  for the new difficulty))/2, minus the same quantity averaged over the period's other blocks. Mean over periods, seconds.
- Intervals: percentile bootstrap over periods, 10,000 resamples, seed 19.

## 5. Hypotheses, smallest meaningful effects and detection capability
| | Smallest economically meaningful effect | Why | Detectable (80% power) |
|---|---|---|---|
| H1 | last day 5% slower than trend (D1 = ln 1.05) | lowers the next difficulty ~0.36%: ~0.36% more blocks for every miner for two weeks | 3.2% (from exploration spread) |
| H2 | 600 s forward on average | one block's worth of clock; below that the lever is noise against 2-hour timestamp leeway | 78 s |
Outcome per hypothesis: supported = estimate >= threshold and lower bound > 0; ruled out = upper bound < threshold;
otherwise inconclusive. Both tests are confirmatory; no other confirmatory claim.

## 6. Descriptive (no outcome labels)
By era (before 2013 CPU/GPU, 2013-2017, 2018-2021, 2022-2026); the last 12 blocks (~2 hours) vs the rest of the last
day; the phase profile (each one-day window's distance from the period's straight-line trend, averaged).

## 7. What each outcome teaches
- Ruled out (both): the results provide evidence against economically meaningful, systematic coordination around the
  difficulty clock. They do not rule out isolated manipulation or effects below the pre-registered thresholds. Each
  "ruled out" excludes the specified economically meaningful average effect (a 5% slower last day; a 600 s average
  timestamp push), not every possible form of strategic mining behaviour; it reads as evidence against that effect,
  not merely "no effect detected", because the test can detect effects well below that size.
- Supported: tacit coordination on a shared rule, with its size per era.
- Inconclusive: report the interval; no claim.

## 8. Exploration (odd periods, 235; disclosed, not evidence)
H1 -0.8% (95% -3.0% to +1.5%); H2 -48 s (-103 to +5). Phase profile flat (every window within 1.1% of trend). Era
means H1 -4.9% to +2.0%; H2 -12 to -120 s. Both would read "ruled out".

## 9. Limits
Header timestamps can be off by up to about two hours (one-day windows average this out; H2 measures it directly).
Block times are random: hash rate is inferred, not observed. The trend line assumes smooth hash-rate change within a
week; price crashes, outages and seasonal shutdowns add noise in both directions, equally at end and placebo windows on
average. We see the network, not individual miners: a slowdown by some miners offset by others cannot be seen. Pool
concentration over time is not tested here (possible follow-up).

## 10. Code and checks
studyf19.py (standard library), test_studyf19.py (synthetic chains: no effect -> both ruled out; 10% slower last day ->
H1 supported; 1,800 s pushed timestamp -> H2 supported; all pass). Frozen with this file in a protocol manifest stamped
on Bitcoin; run only through tools/stamp/run_gate.py once the stamp is attested.

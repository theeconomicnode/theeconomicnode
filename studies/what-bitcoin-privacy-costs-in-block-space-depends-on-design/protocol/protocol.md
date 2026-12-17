# P048 protocol: the cost of privacy-associated transaction designs (#48 privacy-price)

Frozen protocol (rev 2, Dec 15, 2026). History: draft explore/p048/12 (rev 1 after the founder's review of 21:17Z);
rev 2 after his review of 21:21Z ("approve with two pre-freeze amendments"): the exploratory H3 share ratio measured
(section 3, H3), H1's pooled weighting and bytes-per-output formula written out (section 3, H1), the synthetic tests
checked against the final definitions (section 6), and the frozen file set named (section 9). No threshold was changed.

## 1. Question and what is measured
Central (cost): how much block space and fee does each equal-output transaction design use, relative to an ordinary
payment? Separate empirical finding (composition): did larger equal-output constructions become more common in 2024,
and were they mainly Taproot-dominant? Units are transaction SHAPES classified by the frozen rules (T1w Whirlpool-like,
T1b Wasabi-2-like, T1j JoinMarket-like with three separate series, T1a, T2), never wallets, services, operators or
people. Intent is not observable: the study measures the costs of privacy-associated shapes, not the price any user
paid for privacy, and not that every classified transaction sought privacy.

## 2. Data: held-out confirmation, not a replication
Every non-coinbase transaction outside the 1-in-100 discovery sample (int(txid[-8:], 16) mod 100 = 0 skipped and
counted), from our own node, blocks 336,000 to 980,300 (January 2015 to December 15, 2026; the end fixed at the freeze,
a few blocks below the tip of the day), as the explorations. Calendar months and years are UTC, by block header time.
The discovery sample saw the same periods (1 in 100); the confirmation reads the other 99 from the same chain, periods
and economic environment. It tests whether the exploratory classification and patterns generalise beyond the sample
that shaped them; it is HELD-OUT confirmation, never called a replication or an independent market or period, and the
page says so. Comparison base: base_simple (1-2 inputs, 1-2 outputs, passing the non-inscription rule of q048_03: no
input with a Taproot script-path spend, no 330- or 546-sat Taproot output) of the same year = one plain payment.
The 2015 start is context for T1j's early era; tiers have different active windows (section 3) and the page never
implies every design existed, or was equally observable, across the whole period.

## 3. Hypotheses and decision rules (intervals: 95% month-block bootstrap, 2,000 replicates, seed fixed at freeze)
Cost ratio (allocation A), written out (rev 2). For tier X and calendar year y:
  vbpe(X, y) = sum of vsize over X's transactions in y / sum of their equal outputs in y (equal outputs = the outputs at
               the transaction's most common output value, OP_RETURN excluded; vsize in virtual bytes, as the node reports)
  vbpp(y)    = sum of vsize over base_simple transactions in y / number of base_simple transactions in y (one plain
               payment = the category AVERAGE of 1-2 input, 1-2 output transactions passing the non-inscription rule,
               not any single transaction)
  R(X)       = sum over active years y of n(X, y) * vbpe(X, y) / vbpp(y), divided by the sum of n(X, y)
               (n(X, y) = X's transactions in y: each year weighted by its transactions; a year with none has no weight).
Active years: T1w 2019-2024, T1j 10,000-sat-floor series 2019-2026, T1b 2022-2026 (2026 = January 1 to block 980,300).
Intervals: month-block bootstrap. In each of 2,000 replicates, every calendar year's months are drawn with replacement
(as many draws as the year has months in the data); all of R(T1w), R(T1j), R(T1b), H3 and H4 are recomputed from the
SAME draw (tier and base_simple sums both come from the drawn months); 95% percentile intervals; numpy default_rng,
seed 48048.
- **H1 Designs differ substantially in cost (allocation A).** Let [Lw, Uw], [Lj, Uj], [Lb, Ub] be the intervals for T1w,
  T1j (10k floor) and T1b.
  SUPPORTED if Uw < 1.0 and Lb > 3.0 and Uw < Lj and Uj < Lb (the WHOLE T1j interval lies above the whole T1w interval
  and below the whole T1b interval).
  CONTRADICTED only if the ordering is reversed with separated intervals: Lw > Uj, or Lj > Ub, or Lw > Ub.
  INCONCLUSIVE otherwise, including any overlap: overlapping intervals do not show that two designs cost the same
  (no equivalence test is made).
  (Exploration, by year: T1w 0.43-0.71; T1j 10k-floor 1.18-1.82 in 2019-26; T1b 6.3-8.0. Pooled by the formula above
  on the exploration's monthly table, which blanks months below 10: T1w 0.56, T1j 1.29, T1b 7.02.)
- **H3 Larger equal-output constructions became more prevalent in 2024 (relative, not absolute).** Population (founder,
  Dec 15, 21:53Z: numerator and denominator describe the SAME eligible population): transactions passing the
  non-inscription rule of section 2. Share = T1j with equal value above 10,000 sats that pass the rule / ALL
  non-coinbase transactions that pass the rule, per year. Statistic: share 2024 / share 2022. SUPPORTED if the lower
  bound is at least 2.0; CONTRADICTED if the upper bound is below 1.5; otherwise inconclusive. Thresholds unchanged
  from rev 1. Sensitivities, no decision, each labelled as what it is:
  - same population, denominator restricted to transactions with at least 3 inputs and at least 3 non-OP_RETURN
    outputs (shapes that could form an equal-output construction);
  - DIFFERENT POPULATION (B, rev 1 as drafted): all T1j above 10,000 sats, inscription-like included / non-inscription
    transactions plus those T1j (and the same with the >= 3 x 3 denominator);
  - DIFFERENT POPULATION (C): all T1j above 10,000 sats / all non-coinbase transactions.
  Why (exploration, q048_08, measured before the freeze): 690 of the 1,167 sample T1j above 10,000 sats in 2024 (59%)
  fail the non-inscription rule (2022: fewer than 10 of 143). Exploratory share ratios 2024/2022: primary about 2.0
  ((1,167 - 690) / (1,562,004 - 690) over 143 / 930,505 = 1.99), B 4.9, C 3.9, B with the 3 x 3 denominator 6.6. The
  primary value sits on the support line; that is not a reason to pick another population, and the held-out test
  decides. If the result is inconclusive it is reported as inconclusive; the population is never switched after the
  result is seen.
  Descriptive: the absolute counts in both populations. Read as a change in the prevalence of this shape, never as
  more JoinMarket use, more demand for privacy, or migration.
- **H4 The 2024 constructions were mainly Taproot-dominant.** A transaction is Taproot-dominant when the most common
  input script type among its inputs, counted by NUMBER of inputs, is Taproot key or script path (witness_v1_taproot);
  a tie between types goes to the type of the earliest input in the transaction's input order (the q048_07 rule,
  unchanged). Population: the same as H3's primary (T1j above 10,000 sats passing the non-inscription rule; "the 2024
  constructions" of H3). Statistic: Taproot-dominant share of those in 2024. Reported with it, no decision: the share
  in the inclusive population (rev 1's population, exploration 71%), which the inscription-like matches dominate.
  SUPPORTED if the lower bound is at
  least 50%; CONTRADICTED if the upper bound is below 30%; otherwise inconclusive. Sensitivities (reported, no
  decision): strict majority (more than half of the inputs Taproot), and value-weighted (more than half of input value
  in Taproot inputs); mixed-input transactions counted under each rule. Reported with it, read with caution: the
  share before 2023 (exploration 0%); Taproot only became available in November 2021, so its rise is partly mechanical
  and is not evidence of migration or of a change in demand for privacy.
- (H2 of the first draft is withdrawn as a hypothesis: allocation conventions are alternative ways to split the same
  bytes, not independent phenomena. See section 5.)

## 4. Smallest meaningful effects and detection capability
- Cost: 0.2 plain payments of block space is the smallest meaningful difference between designs. Expected held-out
  counts per active year (sample x 99): T1w about 68,000-172,000 in 2020-2023, T1b about 5,000-17,000, T1j above 10k
  about 14,000-115,000; counting noise is far below 0.2, so month-to-month variation (the month-block bootstrap) and
  classification (section 6) are the binding uncertainties.
- H3: a doubling of the share is the smallest meaningful rise; below 1.5x a rise is ruled out.
- H4: half is the line for "mainly"; below 30% means not mainly.

## 5. Descriptive reporting (no decision rules)
- Allocations A, B and C side by side for every tier and year, with what each measures: A = bytes per mixed output;
  B = bytes per input or output (how compact the construction is); C = bytes beyond same-shape ordinary transactions.
  The page explains why they differ (for Wasabi-2-like shapes, many inputs per mixed output, partly consolidation
  inside the mix: exploration A 6.3-8.0, B 0.81-0.87, C +2.7 to +3.4) and never leads with the most striking one.
- Fee cost in basis points of equal-output value per tier and year; fee-rate premium over comparable shapes.
- Monthly T1j above 10k by Taproot-dominant vs other, 2022-2026. The non-Taproot step in May 2024 (exploration: 10-25 a
  month to April 2024, 22-51 May-November 2024) is chronology only: compatible with migration after the April 2024
  enforcement action, but cannot identify it.
- The three T1j series side by side, never merged: original (q048_03, any equal value), token-sensitive (equal value
  above 1,000 sats, the q048_06 threshold below which the token artefact sits) and the 10,000-sat floor (q048_05). The
  scan keeps T1j by equal-value class (up to 1,000 / 1,001-5,000 / 5,001-10,000 / above 10,000 sats), so all three and
  the 5,000-sat q048_06 threshold can be shown.

## 6. Classifier robustness (founder, Dec 15)
Synthetic test suite (test_p048.py, part of the frozen set; it must pass before the scan starts, and the runner runs it
first). Rev 2 checked every expected class below against the frozen rules as written; where rev 1's wording described
a case differently from what the frozen rules do, the wording is corrected here and the RULES are unchanged:
- Boundaries. T1w: 5x5 at each pool value (T1w); pool value +-1 sat with inputs of different ages (T1j, not T1w);
  4 inputs x 5 (no tier); 5 inputs x 6 outputs with a round change (T2). T1a: k = 10 at 8,000,000 and 12,000,000 (T1a);
  k = 9 at 8,000,000 (T2); 7,999,999 and 12,000,001 (T1j); inputs < k (no tier). T1b: 50 inputs x 50 outputs with 25
  denominated (T1b), 24 (no tier); 49 inputs (no tier); 49 outputs (no tier: T1b needs at least 50 outputs). T1j:
  k = 3 and 20 (T1j); k = 2 (no tier); k = 21 (T2); equal value 10,000 or any multiple of 10,000 (not T1j); 10,001
  (T1j, inside the 10k-floor series); outputs k and 2k+1 (T1j), 2k+2 (no tier); inputs < k (no tier); OP_RETURN
  outputs not counted. T1j's input condition is at least two DIFFERENT INPUT AGES (`len({i[1] for i in ins}) >= 2`,
  i[1] = age in blocks), not two input script types as rev 1 put it: all inputs of one age -> not T1j. T2: round value,
  k = 4 (no tier), k = 5 (T2). x_postage: 1,000 sats with inputs of one age (x_postage), 1,001 (T2); 330- and 546-sat
  Taproot outputs with inputs of one age (x_postage). x_onecoin: 10 equal round outputs from 10 inputs of one age and
  type. T1j value classes: 1,000 / 1,001 / 5,000 / 5,001 / 10,000 / 10,001 sats at the class edges.
- Ordinary look-alikes: a batch of 10 equal round amounts from one input (no tier); the same batch from two inputs of
  two types (no tier: fewer inputs than equal outputs, and a round value); 3 equal NON-round amounts from 3 inputs of
  different ages (T1j: what the rule does catch); a consolidation of 30 inputs into 1 or 2 outputs (no tier); an
  inscription mint of 5 equal 330-sat Taproot outputs from inputs of one age (x_postage); the same mint, or an airdrop
  of 20 equal 600-sat outputs, from inputs of DIFFERENT ages (T1j, value class up to 1,000 sats: inside the original
  T1j series only, outside the token-sensitive and 10k-floor series; rev 1 said x_postage, which the frozen rules do
  not do because T1j is tested before x_postage); the airdrop from one input (no tier); a batch with all-distinct
  amounts (no tier).
- Also tested: the Taproot-dominance flags (plurality with ties to the first input's type, strict count majority,
  value majority), the non-inscription rule, the H3 denominators (a T1j above 10,000 sats that fails the
  non-inscription rule stays in D), the aggregation of one record into each table, the analysis end to end on a
  synthetic chain with known answers (A = 0.5 / 1.5 / 7.0, H3 = 4, H4 = 1: all three supported), the decision rules at
  their edges, and the validator's checks.
Classification-sensitivity report (computed in the same run, reported with H1, H3 and H4; never replaces them):
(a) drop transactions whose equal value is a multiple of 100,000 sats (service-like round batches);
(b) require at least two input script types for every tier; (c) the original and token-sensitive T1j series in place
of the 10k floor. For each, the page states whether each hypothesis's class changes.

## 7. Competing explanations
Services' equal-output batches mimicking privacy shapes (section 6 a, and the round-value split); token or inscription
constructions (x_postage, the 10k floor, the original T1j series shown); growth in overall activity (H3's share).

## 8. Propositions kept apart (founder, Dec 14)
| Larger equal-output activity increased in 2024 | H3 tests the relative version; counts descriptive |
| It represents additional JoinMarket usage | Not tested; not testable here |
| It represents migration following enforcement | Not tested; chronology only (section 5) |
Central claim if the results hold (founder's wording, Dec 15): "Equal-output Bitcoin transaction designs differ
substantially in their block-space and fee costs. Changes in observable privacy-associated transaction shapes,
meanwhile, cannot automatically be interpreted as changes in demand for privacy or migration between services."

## 9. Mechanics
One scan of the held-out data on the PC (restartable parts; aggregates only, no txids, addresses or single
transactions leave it). Validation before the analysis (validate_p048.py): parts complete, blocks per part, the
identity scanned + sample + coinbase = block transactions, discovery-sample share 0.9-1.1%, node reconciliation
(getblockstats) for the first part, and yearly counts within 0.5x-2x of 99 x the discovery-sample counts for every
(year, group) with at least 100 sample transactions (sample_expect.csv, taken from the q048_03 and q048_05 outputs,
which blank months below 10, so the expected counts are slightly low); a wider gap stops the analysis and is
documented.
Frozen set (hashed in protocols/MANIFEST-P048.txt, timestamped on Bitcoin before the scan's results are analysed):
this protocol, scan_p048.py, validate_p048.py, studyp048.py, test_p048.py, sample_expect.csv, pc/p048-run.sh. Before
the freeze, q048_10 ran the scan's record classifier over the discovery sample to check it against the exploration outputs
(section 10). The analysis runs once, after the manifest's timestamp is attested, imports
only the standard library and numpy, and its output is published unchanged. After the run the only decision is whether
the evidence supports publication; no exploratory questions are added.

## 10. Check against the exploration records (rev 1; rev 2 additions at the end)
- Tier rules: tier() in q048_03 (sha ccb4402b..., explore/p048/11) is the primary classification; the scan copies it
  unchanged. T1j 10k floor = q048_05's line `val > 10_000` (sha 7aa720b4...). Token-sensitive series = q048_06
  (8e5b9d1d...). Input-type rule = q048_07 (8054a409...): most common input type by count,
  `Counter(i[2] for i in ins).most_common(1)`, Taproot if witness_v1_taproot.
- Non-inscription rule for base_simple and the H3 denominator: q048_03 lines 61-62 (Taproot script-path input or
  330/546-sat Taproot output excluded).
- Numbers quoted: H1 exploration values from explore/p048/06 (T1w, T1b) and 08 (T1j 10k 1.2-1.8x); H3 counts from 08
  (143 -> 1,167); H4 71% from 10; non-Taproot monthly step from 10; allocations from 06. Plain-payment growth 2022-24
  (about 1.9x) from q048_03 cost.csv base_simple counts (736,761 -> 1,367,299).
- Rev 1 had not seen the H3 share (estimate 8.2 / 1.9 = 4.3). Rev 2: measured by q048_08 (section 3, H3), which found
  the inscription-like majority among 2024 matches; the founder then fixed the population (21:53Z).
- Rev 2: q048_10 ran the final scan classifier (scan_p048.add_record) and analysis tables over the discovery sample;
  its yearly counts and the primary H3 counts were compared with q048_03, q048_05 and q048_08 before the freeze
  (gates/study-48/q048_10-equivalence.md).

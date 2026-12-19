# P013 protocol: do recurring payment-like Bitcoin amounts follow the dollar? (#13 dollar-or-bitcoin)

Frozen text: rev 1 of explore/p013/09, approved for freeze by the founder on Dec 15, 2026, 22:25Z (card "Freeze rev 1").
Section 10 (frozen files and settings) was added at the freeze and changes nothing above it.

Rev 1, Dec 15, 2026, after the founder's review (22:23Z, "amend first"): (1) the research object named as what is
measured (recurring receiving-script output series; "payment-like amounts" in plain text), (2) H2 renamed to the
endpoint comparison it tests, (3) the 1.0-point threshold marked as a pre-registered research judgement, kept apart
from the MDE. Method, sensitivities, held-out half, replicates and all decision thresholds unchanged.

Draft, Dec 15, 2026, after the founder's stage B assessment (22:20Z: accept the differentiation; base primary, four
amendments as pre-stated sensitivities, held-out confirmation, 2,000 replicates, MDE and smallest meaningful effect
before any confirmation result, and a definition of successful confirmation that does not rest on significance alone).
Built from SPEC.md, 04 (baseline repair), 06 (amendments and reading rules), 07 (first look), 08 (stage B). On approval
the method below becomes protocols/p013/ with frozen code (the collector with the half rule flipped, the series013c/d
analysis with the confirmation settings), tests and a runner, hashed in a manifest timestamped on Bitcoin before the
held-out half is collected.

## 1. Question and object
Did recurring payment-like amounts on the chain increasingly follow the dollar value, rather than hold their amount in sats,
through bitcoin price moves, from 2011 to 2026, and how does this differ with the size and direction of the move?
Object (technical description): RECURRING RECEIVING-SCRIPT OUTPUT SERIES, the recurring outputs received by one
script (SPEC.md rules: >= 7 days between counted outputs, at least four counted outputs). In plain text: "payment-like
amounts". The protocol does not establish that each output is an economic payment, and no text says it is. Series,
not people, firms or payrolls. A series that tracks the dollar may be a service,
an automated system, a merchant or an exchange process. Dollar tracking does not establish that anyone thinks in
dollars, that bitcoin is or is not a unit of account, or that any person reset an amount. Search not exhaustive: no
claim to be first (08).

## 2. Data: held-out confirmation
Exploration used the series whose plain SHA-256 of the script has an EVEN first byte (collect013.py; q013_c01 and
q013_c02). Confirmation uses the ODD half, never collected or read before: the unchanged collector with only the half
rule flipped (odd), a fresh ephemeral salt, blocks 1 to 980,300 (fixed at the freeze). Same chain, same periods:
held-out confirmation, never called a replication or an independent sample. Prices: the same daily close file as the
exploration (data/prices/price_close.json), hashed in the manifest.

## 3. Method (unchanged from exploration)
Pairs, eligibility and the nine specifications as series013b/c; primary specification d02 (sats 0.5%, dollars 2%,
move 20%). Chance baseline: the series013c stratified permutation (calendar year x series-age bucket x gap bucket x
move bucket), 100 permutations, fixed seed. Excess = observed share of move pairs minus the per-pair placebo mean,
in percentage points of move pairs; dollar side (sats change held, price change swapped) and sats side (dollar change
held). Uncertainty: series-cluster bootstrap (Poisson weights on series), **2,000 replicates** (exploration 200), fixed
seed; 95% percentile intervals. Periods 2011-15, 2016-20, 2021-23, 2024-26 (2026 to the fixed end height).
Permutation quantiles (placebo variation) and bootstrap intervals (sampling uncertainty) are reported apart and never
treated as interchangeable. 0.82 attenuation is never used as a correction factor; excesses are lower bounds.

## 4. Hypotheses and decision rules (base design; intervals = bootstrap 95%)
Smallest economically meaningful effect (SME): **1.0 point** of dollar excess (accepted by the founder, 22:23Z). This is a
PRE-REGISTERED RESEARCH JUDGEMENT, not an empirically established economic threshold: TEN has decided, before seeing
the held-out data, that a smaller effect would not be important enough to support the study's main claim. It is a
different judgement from the MDE (section 7: what the design can detect statistically, about 0.25 points). The page
states both and keeps them apart. Reasoning for the value: at 1 point, dollar-tracking
exceeds chance in one move pair in a hundred, against a fixed-sats excess of 18-43 points in the same pairs; below
that the dollar side would be a footnote to a sats-held population, whatever its significance. Fixed with the manifest.
- **H1 Dollar tracking in the latest period.** Dollar excess 2024-26. SUPPORTED if the lower bound is at least 1.0;
  CONTRADICTED if the upper bound is below 0.5 (half the SME: a meaningful effect ruled out); otherwise
  INCONCLUSIVE. (Exploration: 5.77 [5.59, 5.94].)
- **H2 Dollar excess was higher in 2024-26 than in 2011-15.** Dollar excess 2024-26 minus 2011-15, the same bootstrap
  draw. It is an endpoint comparison: it does not test whether the increase was continuous or monotonic.
  SUPPORTED if the lower bound is at least 1.0; CONTRADICTED if the upper bound is below 0.5; otherwise
  INCONCLUSIVE. Reported with it, no decision: the four period estimates and whether they rise in order.
  (Exploration: 5.63.)
- **H3 Holding in sats declined.** Sats excess 2011-15 minus 2024-26. SME 5 points (a quarter of the 2024-26 sats
  excess in exploration). SUPPORTED if the lower bound is at least 5; CONTRADICTED if the upper bound is below 2.5;
  otherwise INCONCLUSIVE. Reading rule (06): the sats side means "did not follow the dollar value", including
  price-blind amounts; never "priced in bitcoin". (Exploration: 24.2.)
- **Secondary, descriptive with intervals, no decision (07's observation):** among 2024-26 move pairs, the share that
  re-set to neither pattern at 100%+ moves minus at 20-30% moves, separately for up and down moves; and the share
  that tracked the dollar at 20-30% minus at 100%+ moves. Raw shares, not excess over the placebo; worded as "re-sets
  were more common after large moves", never as the cause. "Rises with move size" is stated only if both directions'
  intervals exclude 0.

## 5. What counts as a successful confirmation (founder, 22:20Z)
Statistical detection alone never decides; the SME and the size relative to the exploration do.
| Result | Reading and what the page may say |
|---|---|
| H1 and H2 supported; 2024-26 point estimate at least half the exploratory (>= 2.9) | **Confirmed.** The page reports the HELD-OUT numbers only. |
| H1 and H2 supported, but the 2024-26 point estimate below 2.9 | **Confirmed but materially smaller than the exploration.** Held-out numbers lead; the page states the shrinkage in the finding sentence's qualification and in the methods; no exploratory number is used as the headline. |
| Exactly one of H1, H2 supported | **Partly confirmed.** The supported part only, with the other stated as not established. |
| H1 inconclusive (lower bound under 1.0, upper at least 0.5) | **Not confirmed at a meaningful size.** Reported as such, even if the interval excludes 0: detectable is not meaningful. |
| H1 contradicted | **Contradicted.** Negative result; ledger N entry; the exploration is reported as not generalising. |
H3 is reported under its own rule and never rescues H1 or H2. If the held-out result is weaker, the design is not
changed and no specification is swapped after the result is seen.

## 6. Pre-stated sensitivities (reported for H1-H3; never replace the base)
month strata; finemove (move size x direction); inseries (swaps within the same series); permutation count and seed
(base20: 20 permutations, the exploratory seed). Reading rules fixed in 06: variants are compared by DIRECTION and
period ORDERING, never by level (finer strata attenuate). If inseries removes the 2024-26 dollar excess (interval
covers 0), the result rests on differences between series and the interpretation is revisited before publication; if
finemove concentrates it in the largest moves, report price-triggered re-sets. Either is reported, never redesigned
away. Thin strata counts reported per variant.

## 7. Detection capability (MDE)
The odd half has about the same number of series as the even half (the split is a hash bit). Exploration interval
half-widths at 200 replicates: 2024-26 dollar excess about 0.18 points (standard error about 0.09); the 2024-26 minus
2011-15 difference about 0.2. MDE at 80% power and 5% two-sided is about 2.8 standard errors: **about 0.25 points** for
H1 and **about 0.3** for H2, far below the SME of 1.0. H3: sats-excess standard errors about 0.15-0.25 points, MDE about
0.7, below its SME of 5. Counting noise is therefore not the binding uncertainty; the placebo design, strata
thinness and series dependence are (section 6). The run recomputes the MDE from the held-out bootstrap and reports it.
The MDE says what the design can detect; the SME (section 4) says what TEN judges large enough to matter. A result
above the MDE but below the SME is detectable, not meaningful (section 5).

## 8. Competing explanations and limits (page wording)
- Series are not users: services, automated systems, merchants or exchange operations may produce them.
- Dollar tracking is not dollar thinking; an automated peg (Christin 2012 documents one for marketplace prices) would
  read the same.
- Price-blind re-setting reads as sats-held (04, test v); the sats side is never "priced in bitcoin".
- Cohort pattern (new series carry the rise) is a pre-stated secondary description, overlapping address type and
  wallet generation; no causal claim.
- Not first: the search was not exhaustive (08).

## 9. Mechanics
Collection of the odd half on the PC (aggregates and keyed series records stay on the PC; nothing that identifies a
script leaves it). Validation before analysis: collection counters complete, series counts per year within 0.7x-1.4x
of the even half's (the split is random), placebo strata diagnostics present. The analysis runs once after the
manifest's timestamp is attested (tools/stamp/run_gate.py), imports only the standard library and numpy, and its
output is published unchanged. No mechanism essay or interpretation writing until confirmation (founder, 22:17Z).

## 10. Frozen files and settings (added at the freeze)
Hashed in protocols/MANIFEST-P013.txt, timestamped on Bitcoin before the analysis runs:
- P013-protocol.md (this text).
- collect013_odd.py: explore/p013/code/collect013.py with one change, the kept half (odd first byte of the plain
  SHA-256 of the script); fresh ephemeral salt; deleted with every keyed record after the run.
- series013c.py, series013d.py: unchanged copies of the exploration code (series, pairs, eligibility, d02, strata,
  variants).
- studyp013.py: the confirmation analysis. Permutation seeds base 13115, month 13116, finemove 13117, inseries 13118
  (100 each); base20 = 20 permutations at the exploratory seed 13013. Bootstrap: series-cluster Poisson(1) weights,
  2,000 replicates drawn in chunks of 100 from one generator, seed 13114, the same draws for every variant, H1-H3
  and the secondary reset contrasts. MDE reported as 2.8 bootstrap standard errors.
- expected_even.csv: the explored even half's series and move pairs per period (q013_c02 base rows), for the
  validation gate (0.7x-1.4x), checked before any outcome is computed.
- price_close.json: the exploration's daily close file (data/prices/price_close.json, unchanged copy).
- test_p013.py: synthetic tests (collector half rule; decision rules and success classes at their edges; validation
  gate; a sats-early / dollar-late population gives H1-H3 supported and "confirmed"; a population with no
  denomination gives neither H1 nor H2). Run by the runner before collecting.
- pc/p013-confirm-run.sh (unit econ-p013conf): tests, collection, attestation wait, one gated analysis run, push of the
  aggregates to gates/study-13/p013-run/, deletion of the salt and keyed records.

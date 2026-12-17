# P008b: #8 confirmation of fee proportionality, its two mechanisms, and the small-class composition (frozen Dec 13, 2026)

Design follows the founder's decisions of Dec 13, 2026 01:58Z on session 2 (explore/p008/02-session-02-decomposition.md): report both mechanisms as separate claims; the data-excluded small-transaction series is primary for 2023-26, raw beside it; one confirmation run on the full chain after the PC queue (#20, #16 rescan, #13); the rising fee-rate component stays a next question. Revision r2 applies the founder's five amendments of Dec 13, 2026 02:05Z (H1 robustness on intervals; denominator rules for both mechanism ratios, called contribution shares; two H3 prevalence measures; a real-data preflight; disclosures kept); thresholds unchanged. Revision r3 adds the H2b qualification (founder 02:08Z, conditional approval); no new hypothesis, threshold or test. Transactions, not people. A pattern is not a purpose. Nothing here identifies an address, a transaction or an operator.

## Claims under test (kept apart)
- **Aggregate relationship (H1):** "Bitcoin transaction fees exhibit substantially weaker proportionality to transferred value than value-based payment pricing would imply." It is NOT a claim that fees are independent of value, nor that the fee market deliberately ignores value.
- **Mechanisms (H2a, H2b), separate claims:** confirming H1 does not confirm either mechanism, and a mechanism outcome does not change H1.
  - H2a (typical transaction): most of the small positive elasticity comes from fee rate (sat/vB), not size.
  - H2b (average fee gap): transaction size (vbytes) accounts for most of the gap in average fee between large and small transactions.
  - These answer different questions and are not alternatives; neither is presented as the explanation of the other.
- **Composition (H3):** data-carrying patterns materially change the recent small (< $100) class.

## What is and is not new to us
- **Seen in exploration:** the 1-in-100 discovery sample (q008_01) gave per-year elasticities, size/rate splits and class compositions for 2012 to Dec 8, 2026. So the hypotheses are not blind.
- **Confirmation data:** every non-coinbase transaction NOT in that sample (txid rule `int(txid[-8:],16) % 100 == 0` excluded), about 99% of transactions, same years. This removes sampling luck, fixes every definition and rule in advance, and adds intervals and the robustness grid. It is NOT a test on a new period: a random 1% sample of the same years is expected to resemble the rest. The only genuinely held-out test would be a later period (see "Prospective check").

## Data (collected by the PC, frozen code)
`p008b_scan.py`: blocks 445,500 to tip minus 6 (fixed once at the run), per UTC day, aggregates only:
- cells by day x kind x value class: count, value sats, fee sats, vbytes, inputs, outputs, zero-fee count;
- log-log moments by day x kind (fee > 0 only) for y = ln fee, ln vbytes, ln sat/vB against x = ln value sats (primary), ln largest qualifying output (sensitivity) and ln value USD (sensitivity).
Analysis window: 2017-01-01 to the last Sunday before the run. Days without a USD close in data/prices/price_close.json are skipped and counted.

## Definitions (frozen; same as #8 and q008_01)
- **Value:** sum of outputs of 1,000 sats or more that are not OP_RETURN, change included (on-chain value moved, not the payment amount). Transactions with no such output are excluded. Sensitivity: largest qualifying output only (a rough way to set change aside).
- **Value class** at the day's close: v0 <$1, v1 $1-10, v2 $10-100, v3 $100-1k, v4 $1k-10k, v5 $10k-100k, v6 $100k-1M, v7 >= $1M. Small = v0-v2 (< $100); large = v5-v7 (>= $10k).
- **Kind** (first match): inscription (taproot script-path input, or a 330/546-sat taproot output); op_return (any OP_RETURN output, which includes Runes, Omni, timestamps and other uses and cannot be split here); batch (>= 10 outputs); consolidation (1 output from >= 3 inputs); plain (<= 2 inputs and <= 2 outputs); unclassified.
- **Data-carrying** = inscription or op_return. **Data-excluded series (exd)** drops these kinds from numerator and denominator. Inscription COMMIT transactions look plain, so the data-excluded set is a classification, not an identification of payments. The remaining transactions are never called confirmed payments.
- **Elasticity:** within-year OLS slope of ln fee on ln value (fee > 0). Because ln fee = ln vbytes + ln sat/vB, b_fee = b_vsize + b_rate exactly.

## Hypotheses and decision rules (fixed now)
Test years: each calendar year from 2017 with at least 90 days in the window. Intervals: 95% percentile intervals from a circular moving-block bootstrap of days within each year (blocks of 7 days, 1,000 resamples, seed 8).
- **H1 (aggregate, primary):** b_fee (all kinds, x = value sats) < 0.5 in every test year. Year status: supported if the upper bound < 0.5; not supported if the lower bound >= 0.5; otherwise unresolved. Outcome: supported if every year is supported; not supported if any year is not supported; otherwise unresolved.
- **H1 robustness (same interval rule):** the six variants (all kinds / data-excluded, each with x = value sats / largest qualifying output / value USD) are each bootstrapped like the primary. **Robust** only if every variant has an upper bound < 0.5 in every test year. If that fails but every variant's point estimate is < 0.5 in every year, the label is **sensitivity-consistent (point estimates only)**, never "robust". Otherwise **not robust**. Every variant's year-by-year estimate and interval is reported.
- **Contribution shares, not physical shares.** Both mechanism tests divide one component of a log decomposition by the total. A component can be negative or exceed the total, so a contribution share can fall below 0 or above 1. They are reported as contribution shares.
- **Denominator rules (both H2a and H2b):** (a) a bootstrap draw whose denominator is zero or negative has no defined share: it is kept, ranked below every defined value, and counted; it is never set to zero or dropped; (b) if the point denominator is zero or negative, the share is undefined and the mechanism outcome is unresolved; (c) if the denominator's own 95% interval reaches zero or below, the mechanism cannot be supported through the ratio test (at most unresolved), whatever the ratio's interval; (d) the numerator, the other component and the denominator are always reported with their intervals.
- **H2a (typical-transaction mechanism):** rate contribution share = mean over test years of b_rate / mean over test years of b_fee (years weighted equally; all kinds, x = value sats). "Mostly fee rate" supported if the lower bound >= 0.5 (subject to the denominator rules); not supported (size carries most) if the upper bound < 0.5; otherwise unresolved. Also reported: the number of years with b_rate > b_vsize, and every year's split.
- **H2b (average-gap mechanism):** size contribution share = mean over test years of ln(large/small mean vbytes) / mean over test years of ln(large/small mean fee in sats). Data-excluded series primary (founder decision 2), all-kinds series reported beside it. "Mostly size" supported if the lower bound >= 0.5 (subject to the denominator rules); not supported if the upper bound < 0.5; otherwise unresolved. A resample in which a class is empty counts as an undefined draw.
  - **Qualification (not an exact decomposition):** the size contribution share is an operational comparison of the logarithmic gap in mean size with the logarithmic gap in mean fee. It is not an exact accounting decomposition of average fees: mean(vbytes x sat/vB) is not mean(vbytes) x mean(sat/vB) in general, because size and fee rate vary together. Differences in fee rates, and the relationship between size and fee rate within each class, make up the remaining gap. The complement (1 minus the size share) is NOT reported or interpreted as an exact fee-rate contribution. (H2a is different: ln fee = ln vbytes + ln sat/vB holds for every transaction, so its within-year slope split is exact.)
- **H3 (composition):** in every test year from 2024, raw small-transaction share minus data-excluded small-transaction share >= 10 percentage points. Year status: supported if the lower bound >= 0.10; not supported if the upper bound < 0.10; otherwise unresolved. Outcome combined as for H1.
  - **What H3 measures:** the raw share is small transactions / all transactions; the data-excluded share is non-data small transactions / all non-data transactions. These are two classification universes with different denominators, so the difference is how much the reported small-transaction share changes under the exclusion rule. It is NOT the percentage of all transactions that are data-carrying small transactions.
  - **Two descriptive measures reported every year with intervals (not tested):** data-carrying transactions as a percentage of the raw small class; data-carrying small transactions as a percentage of all transactions. These separate the classification effect from the prevalence of data-carrying activity. The 10-point bar is unchanged.

## Frozen descriptive series (every year 2017 on, both raw and data-excluded side by side)
Small-class share of transactions, of fees (sats) and of value; mean fee per transaction by class; large/small fee, vbytes and rate ratios; every elasticity variant and its size/rate split. For 2023-26 the data-excluded series is the principal small-transaction measure on the page; raw is shown beside it.

## Materiality bars and detection capability (rule of Dec 11)
- **H1, 0.5:** at 0.5, a transfer 100 times larger pays 10 times the fee rather than 100 times: halfway, on a log scale, between a flat fee per transaction (0) and fully value-based pricing (1). Below it, "substantially weaker than proportional" is a fair description; above it, fees would be closer to value-based than to flat. The bar comes from that meaning, not from the exploratory values.
- **H2a and H2b, 0.5:** "most" means more than half.
- **H3, 10 points:** smaller than the 2023 to 2024 jump in the raw small share (16 points), so a difference this size changes the reading of whether small transfers grew.
- **Detection:** these are population figures with hundreds of thousands of transactions a day. Bootstrap intervals reflect day-to-day variation only and will be narrow (synthetic test: about +/-0.003 on yearly elasticities with only 60 transactions a day). So outcomes will almost always resolve. The real uncertainty is definitional (change counted as value, pattern rules), which is why the robustness grid and the raw/data-excluded pairs are reported in full.
- **Disclosure (to be kept on the page):** P008b is not a blind pre-registered experiment and not an independent temporal replication. The confirmation data are the ~99% complement of the discovery sample over the same years: a near-census of that history that removes sampling uncertainty, not evidence that the relationship will persist. The 2027 prospective check is the genuine held-out test. The bars were written after session 2's point estimates were seen (yearly b_fee 0.08-0.32 for 2017-26; rate share about 0.7 of the equal-weighted elasticity; size share of the average gap 0.42-1.0 by year; raw minus data-excluded small share 22, 13 and 31 points in 2024, 2025 and 2026). 2025 sits close to the H3 bar, so H3 could come out unresolved or not supported for 2025; that would be reported as it falls. They follow from what would change the reading, and the page will say they were not set blind. No bar was moved to fit those values: H1's bar is well above every exploratory year, and H2's bars are the plain meaning of "most".

## Real-data preflight (before the one analysis run)
After collection and before `study008b.py`, `preflight008b.py` runs structural checks only. It computes no elasticity, share, ratio or outcome, so it cannot influence the result. Checks:
1. Block coverage: contiguous 2,000-block parts from 445,500 to the fixed end height, each ending where expected.
2. Date coverage: every day from 2017-01-01 to the end day has blocks; days without a USD close are listed, and more than 2% of days without one stops the run.
3. Kinds and value classes: every aggregate key is one of the six kinds and eight classes, with the right width; no negative sums.
4. Reconciliation: in each part, transactions in the cells equal transactions counted; in each day and kind, log-moment transactions equal count minus zero-fee count.
5. Raw versus data-excluded: raw total = data-carrying + data-excluded = transactions counted.
6. Fee identity: sum ln fee = sum ln vbytes + sum ln sat/vB, and the same for every cross-product with value (relative error under 1e-6).
7. Code: the installed scan, preflight and analysis files match the frozen manifest, checked at the start and again just before the preflight.
If any check fails, the runner stops, pushes the preflight report to `gates/study-08/p008b-run/preflight-failed/`, and the one-time analysis does NOT run (it has not been used). This is quality assurance, not discovery.

## Failure and reporting conditions
- Every outcome is reported, including not supported and unresolved, with the year-by-year table.
- If H1 is not supported or unresolved, the central sentence is not used; the page reports the measured elasticities instead.
- If H2a or H2b is not supported, that mechanism is reported as not confirmed; the other mechanism and H1 stand or fall on their own.
- If H3 is not supported, the raw series becomes primary again and the page says the composition change was not material.
- 2017-2022 H2b and H3 figures are descriptive context; H3 is tested only from 2024.
- No new outcome categories, thresholds or subsets after the run; anything further is labelled exploratory.

## Outside the test (next questions, founder Dec 13)
- Why higher-value transactions pay slightly higher fee rates, and whether this varies across fee-market regimes (urgency, wallet defaults, exchange batching are hypotheses, not findings).
- The limits of identifying economic payments from transaction patterns.

## Prospective check (not part of this run; founder decision later)
The same frozen code on 2027 blocks, as the only genuinely held-out test.

## Caveats fixed in advance
- Value includes change; on-chain value moved is not the payment amount.
- Patterns are not purposes; OP_RETURN mixes many uses.
- Fee-zero transactions are outside the log-log moments (counted in the cells).
- 2026 ends at the run's last Sunday.
- Transactions, never people.

## Run
`pc/p008b-run.sh` (installed as /usr/local/sbin/econ-p008b) waits for #20, the #16 rescan and #13 to finish and push, checks the installed code against the manifest, collects (restartable), re-checks the code, runs the preflight, then runs `study008b.py` ONCE and pushes `gates/study-08/p008b-run/` (results008b.json, preflight008b.json, RUN.json). Tested on synthetic data only (`test_p008b_synthetic.py`: all four hypotheses computed, sample exclusion checked, preflight passes on clean parts and stops on a corrupted copy, and a near-zero denominator gives "unresolved", not "supported").

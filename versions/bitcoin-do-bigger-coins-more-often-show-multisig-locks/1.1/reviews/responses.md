# F96: responses to the outside reviews and a human editor's result reviews (December 20, 2026)

Reviews, unedited: outside-editorial-openai-2026-12-20.md (editorial, on preview v1) and outside-methods-openai-2026-12-20.md
(methods, on preview v1). Page versions: v2 (e1 and a human editor's result reviews of 11:13Z and 11:18Z), v3 (r1). No frozen
result was rerun or changed; every change is wording, disclosure or a bound computed from the frozen output.

## Human editor result reviews (11:13Z, 11:18Z; internal record)
1. Class C prominent: in "In 30 seconds" (4th bullet) and "How sure are we?". Applied.
2. Taproot bound leads the limits: first paragraph of "What we can't tell"; own section and page-only chart. Applied.
3. Dollar-band H2 contradiction beside the bitcoin result: section moved directly after the bitcoin-band result, and in the 2nd bullet. Applied.
4. H2 narrow (no plateau): "not proof of a flat level: a fall also passes". Applied.
5. 23.7x never read as a stronger pattern: stated in the results section and in the over-time section. Applied.
6. Secondary finding, changing observability: own section "The visible share of multi-key locks fell over time". Applied.
- Declined automatically (VOICE/EVIDENCE-WORDS and the frozen wording rule, protocol section 7): the suggested title "Do People Buy More Security as Their Bitcoin Stake Grows?" ("the security people buy" is barred) and "security preferences" wording.

## Editorial review e1 (11 findings, all applied)
1. Headline, opening, first use: new headline "Bitcoin: do bigger coins more often need several keys?" (Bitcoin first); cheque-signature analogy for authorization; coin, key, spend defined at first use. Applied.
2. Result twice before mechanism: dek no longer states the result; bullets each name Bitcoin and the population; 2023-25 bullet says hidden locks could erase the gap. Applied.
3. Plateau wording: "stopped rising / leveled off / then no higher" removed everywhere; 0.1-1 treated as a comparison group. Applied.
4. Taproot section: leads with what changes for the reader; ceiling is a what-if covering only the single-signature route; no claim about where hidden use occurred. Applied.
5. Two questions named early (bitcoin grouping, dollar grouping); dollar section leads with its result. Applied.
6. Decision rules, holdout mechanics and resampling detail moved toward layer 2; layer 1 keeps the 2020-22 contrast. Applied.
7. First-use language (fingerprint, signature, 2-of-2, payment channels, "newer blocks"). Applied.
8. Pooled spends: precise per group; layer 2 states input-level banding and denominators. Applied.
9. "What it means": concrete point about what the record can and cannot show; unsupported wallet-offer premise removed. Applied.
10. Chart copy: titles name the single-coin scope; subtitles and captions stand alone; coin value distinguished from amount paid; Taproot chart page-only at release. Applied.
11. Links at point of mention (code, protocol, validation, manifest, cross-reference). Applied.

## Methods review r1 (13 findings)
1. Seed: confirmed; frozen code seeds era k with 20261219 + k. Disclosed as a deviation in the technical summary (draws only; definitions, data and point estimates unaffected). Not rerun (human editor: no further analysis); original run kept.
2. Classifier (critical): confirmed that the scan-2 classifier tags m-of-n opcode patterns, counts 1-of-n and bare multisig as "other m-of-n", and does not read OP_CHECKSIGADD. Disclosed in layer 2 as classifier labels, not verified key requirements; bound from the frozen output: without the whole "other" category the low-end ratios are 4.11, 5.72, 24.4 (vs 4.23, 5.78, 23.66), so no result depends on it. A validated re-classification is a separately identified correction, not proposed now. Layer 1 notes that the 2023-25 revealed share may be slightly low.
3. Gate evidence: validation checks 5-7 (discovery share by band and era, query reproduction incl. qf96_02/03, per-year counts and checksum) are now cited in layer 2; the full validation output is published with the package. Earlier eras' Taproot bound stated (ceiling leaves 2017-22 in place). Cell sizes table already on the page.
4. 2-of-2 sensitivity: confirmed numerator-only; page now says "not counting detected 2-of-2 as multi-key", and layer 2 states the convention.
5. Arithmetic and over time: figures match; over-time text corrected (relative vs percentage-point falls; compared 2017-19 with 2023-25, where every size fell).
6. Plateau and breakpoint claims: removed; FAQ says the study can't say whether bigger holders lock coins more carefully.
7. Taproot ceiling: scoped to key-path spends; the reversal is of the point estimate (0.86, interval 0.65-1.17: insufficient evidence), stated in layers 1 and 2; "truth lies between" removed.
8. Unit and pooled spends: coin value defined; pooled results are input-level; 10+ group "below the doubling", not "no rise"; visibility claim qualified ("for most coins").
9. Competing explanations: change outputs, consolidation, fee-driven coin selection and format age added; service-practice claims made conditional.
10. Missing prevouts and caches: disclosed in layer 2 (validation counts complete; inputs' previous outputs not checked separately).
11. Population and dates: "about 99 in 100 transactions", exact UTC dates, 28-day overlapping blocks of UTC days; block heights (about 214,563 to 928,332, by block time, Bitview lookup) added; audit-trail row narrowed to charts and their tables.
12. Dollar bands: reported as a check that decides nothing on its own; price reassignment explained; no claim about what anyone prices in.
13. P2WSH and value-weighted: P2WSH low-end ratios 1.27/2.35/3.50 stated (earlier "close to 1" wrong, corrected); value-weighted n_inputs = satoshis and its 2017-19 H2 insufficient, stated; contribution claim confined to the works read.

# Corrections after review: bootstrap seed rerun and missing-prevout audit

## Human editor review of preview v3 (12:42Z)
Publication direction approved; final approval withheld on two blocking items:
1. The bootstrap seed differs from the frozen protocol. Establish whether it is a genuine deviation; if so, rerun with
   the exact seed, compare every decisive H1/H2 interval and label, record deviation and correction, keep both outputs.
2. Classifier wording: the study measures classified multisig script patterns revealed when coins are spent, not verified
   multi-key authorisation. Change the terminology and explain the classifier in the main article.
Also: Taproot qualifier in the finding; "For you" scoped to the BTC-band observed share; classifier limit in layer 1;
less weight on the 100+ BTC band's single figures.

## 1. Seed
- Assessment: GENUINE deviation. Protocol section 3 names one seed, 20261219. Frozen study_f96.py passes SEED + k
  (k = era position 0..3) to era_tests, so 2013-16 used the stated seed and the decisive eras used 20261220..20261222.
- Correction: tools/pF95_96/rerun_seed_f96.py (research PR 539; sha256 c071dbe9...) imports the frozen module unchanged
  and passes SEED for every era. Run 12:49Z Dec 20 through the run gate (manifest MANIFEST-PF95-PF96-RUN.txt,
  block 980731), logged in gates/RUN-GATE-LOG.csv.
- Outputs (both kept): gates/study-F95-F96/results_f96.json (first run), results_f96_seed_exact.json (rerun),
  seed_comparison_f96.json (every label, ratio and interval).
- Result: 96 labels compared, 0 changed; 0 point estimates changed. Largest interval endpoint shift 0.70 (pp,
  P2WSH-only sensitivity 2020-22); largest in decisive primary H1/H2 intervals 0.27 (2023-25 H1 upper 28.13 -> 28.40).
  Primary H1 ratio intervals now 3.43-5.01, 5.22-6.34, 19.96-28.40. H2 largest simultaneous upper bounds 1.38, 1.11, 1.14.
- The page now reports the rerun and states the deviation and correction in layer 2.

## 2. Classifier wording (v4)
- "multi-key lock" -> "multisig lock" throughout page, charts and captions; defined in the lede as a lock written for
  several keys; layer 1 says the count reads the lock's pattern, does not check how many keys signed, includes rare
  1-of-n patterns, and that 2-of-2/2-of-3-only barely changes results (4.11, 5.72, 24.4 vs 4.23, 5.78, 23.66).
- Title "Bitcoin: do bigger coins more often show multisig locks?" (56 chars; "need several keys" overstated the
  measure). Slug bitcoin-do-bigger-coins-more-often-show-multisig-locks.
- Finding (30 words) adds "hidden locks could erase the 2023-25 gap" and drops the H2 clause.
- "For you" says the share is what spending showed in the BTC-band grouping, not a finding about holders' choices.
- 100+ BTC: single percentages removed from the H2 paragraph; page says it gives them little weight.
- "Bitcoin coins" removed (human editor terminology decision, Dec 20 12:41Z).
Declined: none.

## Human editor review of v4 (13:35Z): conditional approval; v5
- A. Audit trail: the table and timeline now show the original run and the corrective rerun as two entries, each
  linked to the materials data section (original output; corrected output and seed_comparison_f96.json).
- B. Cheque paragraph: now "consistent with stricter sign-off appearing more often on some larger coins ... can't tell
  whether it reflects individual holders, services, wallet design or the mechanics of moving coins".
- C/D: title and dollar-band statement kept as they were.
- 3. Missing prevout: tools/pF95_96/audit_prevout_f96.py (research PR 541, sha 50ec8956...), run 13:4xZ;
  output gates/study-F95-F96/prevout_audit_f96.json. 0 untyped (missing-prevout) inputs among ~3.16 billion held-out
  inputs 2013-2025; H1 unchanged with them left out. Zero-value typed inputs (genuine zero-value coins, counted per key, so
  this is a lower count): 28,864 in 2013-16, 1 in 2017-19, 0 after. Page layer 2 says so.

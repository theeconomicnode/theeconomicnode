# Why Bitcoin fees cost more on small transactions: our response to every review finding

Each review is reproduced unedited in this folder. Fixed means the page or package changed; rejected gives the reason; limitation means it is stated on the page. AI review, not peer review. No finding changed the frozen result ("regressive in every year", 14 of 14).

## Technical-artefact review and AI red team

The artefact review (artefact-review-2026-12-10.md) lists each artefact with its effect and the page wording it requires; all are on the page as limitations (inscriptions, gambling, change, truncation, batching). The red team (red-team-2026-12-10.md) gives each objection with its answer and the page change in the same file.

## Study #8: responses to outside AI reviews (round 1)

Reviews: reviews/results/study-08-r1/review.md (methods brief, gpt-6.2-sol, $0.08) and reviews/results/study-08-e1/review.md (editorial three-reader brief, $0.03). AI review, not peer review. Each finding: fixed / partly fixed / rejected (reason) / limitation.

### Methods review (13 findings; verdict "only in narrower form")
1. Population rules. **Fixed.** Checked against econ_scan.py (lines 224–255): non-coinbase (coinbase has no fee field), fee may be zero, priced day, at least one output of 1,000 sats or more (OP_RETURN excluded); value truncated per transaction to whole dollars (a transaction under $1 adds count, not dollars); 1% boundary inclusive (bisect_right). Same population as P08 and COMMON; no deviation. Counts excluded at each step are not in the frozen output; the published daily table lets anyone count them.
2. Spike audit and freshness. **Partly fixed.** Rule and months stated; the month-selection table (mean fee, counts, spacing) will be published in the package from the released daily table, labelled descriptive. Freshness: the annual test ends with 2025; the weekly refresh adds December 2026 blocks only, so the latest-year ratio is unchanged and the ±25% hold is met (stated on page).
3. Arithmetic. **Fixed:** minimum 22.4% (2012); ratio range 454×–8,259×, 11 of 14 above 1,000×; note that event changes are computed before rounding; exact zeros shown as "0 (none)".
4. April 2021. **Fixed:** reported as a 97.4-point gap (96.2 before), "at least 97% of small transactions"; "barely noticed" removed.
5. Claims beyond evidence. **Fixed:** tax labelled an analogy; regressive defined by transaction value; removed "people with the least to move", causal batching/Lightning claims, "timing matters more than anything", "fees irrelevant".
6. Fee mechanism and events. **Fixed:** fee = price per unit of space × space; postage analogy made conditional; spike months described as the rule-selected costliest months, three comparisons not a rule; Taproot window noted without attributing a share; "few cents"/"quiet" claims removed or reframed ("lower-fee year" rests on the published fee rate).
7. Terminology. **Fixed:** "recorded value" of qualifying outputs; batch classification by total; exchange charges invisible; three classes described as our published aggregation.
8. Alternative explanations. **Partly fixed / limitation.** Inscription and gambling contributions now "unmeasured"; wallet coin selection and fee habits added. New exploratory checks by weight, fee rate or shape would need data beyond the frozen output; not added before publication (no new cuts on confirmation data). Listed as a limitation.
9. Code and reproducibility. **Will be fixed in the package** (frozen scanner, study script, daily table with hashes, rebuild script with byte-for-byte check), as for study #1. Not part of the bundle by design.
10. Internal consistency. **Fixed:** annual window 2012–2025 everywhere, scan and event cutoffs stated separately; class bounds "under $100 / $100 to under $10,000 / $10,000 or more"; chart start labelled a display choice; "at least 1%" throughout; chart headline limited to the three months.
11. Comparability of estimands. **Fixed:** pooled fee rate vs per-transaction share explained; 7.7% labelled pooled; numerical truncation estimate and ordering guarantees removed; change effect stated as ambiguous.
12. Benchmarks. **Fixed:** remittance figure removed; debit example labelled as the regulated interchange cap on merchants (21 cents + 0.05% + 1-cent fraud adjustment, Federal Reserve 2011), "not a like-for-like comparison".
13. Intervals, coverage, privacy, novelty. **Fixed:** bootstrap described (days resampled within windows, months held fixed, no dependence allowance, indicative only); on-chain coverage limit added; privacy answer distinguishes the scan from released aggregates; novelty bounded to "among the work we reviewed".

### Editorial review (9 findings)
1. Tax framing; move technical summary. **Partly fixed:** analogy and definition added in the lede and status box; alternative titles offered to the founder. **Rejected** moving the technical summary to layer 2: study #1's approved page structure (the benchmark) keeps it collapsed in layer 1.
2. Postage analogy condition. **Fixed.**
3. Key limit beside the first comparison. **Fixed:** in "In plain language"; the batch example used once in full; repeats trimmed.
4. Share vs pooled rate; spike wording. **Fixed.**
5. Overreaching implications. **Fixed** (see methods 5).
6. Card/remittance. **Fixed** (see methods 12).
7. Change and ordering claims; three classes. **Fixed** (see methods 7, 11).
8. Dates and boundaries. **Fixed** (see methods 10).
9. Materials links and hashes. **Will be fixed in the package** (links resolve at publication).

Items 9 (methods) and 9 (editorial), "will be fixed in the package": fixed. The package holds the frozen analysis script, the daily table with its hash, the protocol, manifest and proof, and a rebuild script whose outputs are checked byte for byte in CI. The month-selection table (methods 2) is outputs/months.csv.

## Outside AI review, round 2 (challenger; openai-round2-2026-12-10.md)

The founder approved publication after round 1 with one required change, the title ("Fees as a regressive tax" became "Why Bitcoin fees weigh more on small transactions", so the tax analogy left the page; on December 11, before publication, the founder shortened it to "Why Bitcoin fees cost more on small transactions"), and no further broad editorial pass. We read round 2 for errors of fact and for anything that overstates the evidence, and fixed those with wording changes; nothing changed a number or the result.

1. Population in the scope line. **Fixed:** the metadata line in layer 2 now states the qualifying-output rule. The scanner (econ_scan.py) is not in this package; its SHA-256 is in study.json and the rule is quoted in data/README.md. Exclusion tallies: **limitation**, the daily table counts only included transactions.
2. Spike selection and freshness. **Fixed:** outputs/months.csv ranks every candidate month (counts, fees, mean fee, rank, selected, the partial December 2026). Freshness: the data run to December 8, 2026, past the last complete week (ending December 6) before publication, so COMMON rule 6 needed no refresh; the annual test ends with 2025.
3. "22–31% in 2012–16". **Fixed:** "between 22% and 32%" (32.2% in 2013). Rounded zeros: the chart table notes that values under 0.01% show as 0.00% and exact zeros as "0 (none)".
4. April 2021. No change needed (gap and lower bound kept).
5. Headline and implications. **Partly fixed:** batching and second layers are now "often presented as ways around that cost; this note doesn't measure what they cost"; "incidence of a payment system's price … on every transaction" replaced by "the fee paid relative to recorded value … on every eligible on-chain transaction". The headline stays as approved by the founder; the lede and limitations say it is a pattern in transactions, not what individual people pay.
6. Fee mechanism and event narrative. **Fixed:** space depends "mainly" on inputs and outputs "and of what type"; "the direction was never in doubt" replaced; "busy years", "before fee markets got crowded" and "the costliest periods made it larger" replaced by measured descriptions; "the burden moves with demand" now says the fee level changes with demand for space.
7. Value and batching. **Fixed:** a batch "is classed by its total value"; "recorded value" in the measured sentences.
8. Composition claims. **Fixed:** "often with one small output" removed; gambling and December 2023 inscriptions stated without size claims ("not measured here"); "nearly as high" replaced by the shares (76.8% and 75.9% against 85.7%); other unmeasured influences listed in layer 2.
9. Code and reproducibility. **Fixed** in the package (see above).
10. Coverage and boundaries. **Fixed:** "every eligible transaction from 2012 to 2025"; class bounds "$10,000 or more" everywhere; the metadata line separates the annual range, event windows and candidate-month cutoff. The finding sentence now reads "in every year from 2012 to 2025" instead of "always".
11. Units and rounding. **Fixed:** the definitions state the fee conversion (thousandths of a dollar, truncated per transaction) and the value truncation; the truncation effect is stated as unmeasured, without "somewhat".
12. Debit example. **Fixed:** the fraud adjustment is "for banks that qualify"; kept as context, labelled not like-for-like.
13. Novelty and privacy. **Fixed:** novelty tied to "eligible transactions in 2012–2025" and the work we reviewed; privacy answer limited to what is published (daily totals by size class).

Freshness block: none, by design. The annual test ends with 2025 and the event comparisons with November 2022, so the weekly refresh cannot change a published number; the release check warning is expected.

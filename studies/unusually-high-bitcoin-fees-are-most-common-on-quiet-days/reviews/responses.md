# Responses to the reviews of "Unusually high Bitcoin fees are most common on quiet days"

December 14, 2026. Reviews: our technical-artefact review, our AI red team, and the outside methods and editorial AI reviews (OpenAI). AI review is not peer review. Checks after the run cannot change the research outcome, which comes from the frozen analysis run once.

## Technical-artefact review

- **A1–A3 integrity, sample, window.** Confirmed; no change needed.
- **A4 counts read.** Fixed: the page says the transactions were read from block 711,000 onward, which includes late 2021 for the 30-day reference.
- **A5 few spike days.** Limitation: 46 spike days; the month bootstrap carries the uncertainty (H1 interval 1.68 to 3.26). Stated in layer 2.
- **A6 rebuild.** Done: code/rebuild.py rebuilds every table and chart from the run output, byte for byte.
- **A7 day-level aggregates.** Done (December 14): the month table (months068.json) reproduces every test, interval, label, table and chart exactly from published files (code/from_months.py); a disclosure-controlled granular file is published for exploration and does not reproduce the figures (data/README.md).
- **A8 per-bin rules.** Limitation, stated in layer 2 (documented in the protocol before the run).
- **A9 day-relative measure.** Fixed: layer 1 and layer 2 say the comparison is relative to each day's own market and that this is the pattern described, not changed behaviour.
- **A10 H3 base rate.** Fixed: layer 1 calls the marks a clue, not proof, and says whole-number rates are common in ordinary fees; layer 2 gives the base rate and chance-match rate.
- **A11 H4.** Fixed: "the chain cannot show how many different senders stand behind them".
- **A12, A13 secondary and yearly H2.** Fixed: consolidation reversal and the 1.15 to 5.14 swing are on the page.
- **A14, A15 descriptive share and mean.** Fixed: share described as of all fees; "average", never "typical", for the per-transaction amount.
- **A16 without top-20.** Reported in layer 2 and the robustness table.
- **A17 power, A18 multiple tests.** Disclosed in layer 2.

## AI red team

R1, R3–R10 and R12 required wording; all applied (see the table in the red-team file). R2 and R11 needed no change.

## Outside editorial review (OpenAI), December 14, 2026

Full text: outside-editorial-openai-2026-12-14.md, unedited.

- **E1 top does not stand alone.** Applied: the lede now asks when senders pay far more than others for the same space; "In 30 seconds" explains what is twice as frequent (the share of transactions), what the dollar sum is measured against (the day's typical rate for the same size), that the 5% is of all fees on all days, and puts "what the chain cannot show" beside the money and the marks. The benchmark is called "the day's typical rate", not "going rate", throughout.
- **E2 mechanism too late.** Applied: "How a Bitcoin fee is set" now comes before the first chart and explains that size, not value, sets the price; layer 1 says "unit of space" instead of "byte" (vbytes in layer 2); miners' choice described as an incentive, not a strict queue; "almost any fee gets in" replaced by "a low fee usually gets in, though never with a guarantee".
- **E3 scope and measurement.** Applied: "quiet" defined as quiet relative to the previous month, not cheap or proof of spare room; the 2.32 described as a frequency comparison that says nothing about dollar totals; the chart note says the two comparisons use different yardsticks; panic overbidding framed as a competing explanation. Heading now "Quiet days, not fee spikes".
- **E4 uncertainty.** Applied: intervals explained as "the range of values consistent with the data"; the rising-day estimate described as compatible with equal rates, not evidence of equality, in the chart note, "In 30 seconds" and the prose; the yearly swings "could come from a few large senders, though the data cannot show who".
- **E5 benchmark sounds like a saving.** Applied at the first dollar figure, in "In 30 seconds" and "The surprising part": a benchmark, not an available saving; "confirmed" glossed as included in a block; denominator is all fees on all days, including transactions left out of the tests; 2026 is not a full year, and its share is a larger share of a smaller total.
- **E6 clue vs attribution.** Applied: the 32.5% is "the share carrying a mark, not the share caused by fixed settings"; ordinary estimates can leave the marks and unmarked fees can still be fixed; whole-rate rule described as "within a couple of sats", not exact; selection mechanics of the 20 pairs left to layer 2.
- **E7 vocabulary.** Applied: "coin" explained at first use; P2PKH/P2WPKH names, construction categories and the shape chart moved to layer 2; layer 1 keeps the consolidation reversal and says an address type identifies neither sender nor software age or quality.
- **E8 central limitation.** Applied: "What it means" presents a mechanism consistent with the findings and says it does not prove failed price signals, persistent settings or poor rationing; "a deliberate policy and a fixed setting are not alternatives" added; the FAQ no longer promises next-block certainty; repeated caveats cut. The four counterargument labels stay: they are our standard structure for every study.
- **E9 audit details in the investigation.** Applied: cutoffs, day counts, exploration checks and "all four tests met their rules" moved to layer 2; layer 1 keeps the comparison logic and exclusions; inscriptions glossed and the rule described as an approximation; the origin question is separated from the finding ("fees above a benchmark are not a measured cost of irreversibility").
- **E10 traceability.** Applied: the robustness line now says which checks were rerun without the 20 pairs (H1, H3, H2 pooled and interval; yearly H2 not rerun; H4 does not apply); the bin-level excess calculation is distinguished from the per-transaction concept; the prior-work comparison states the covered population and calls the inscription rule a measurement choice. H4's rule cell already reads "point < 10%"; no change.
- **E11 materials and voice.** Applied: the data entry now names the month table as the primary reproducibility dataset; "the founder" removed from page copy. The closing recap was cut. The unpublished collector is stated in the materials (its hash is in the manifest).
- **E12 inline links.** Applied: "Source: The Economic Node" credits link to the data; the future-studies mention links to the research page. Protocol, manifest, proof and code are linked by name in the materials section.

## Outside methods review (OpenAI), December 14, 2026

Full text: outside-methods-openai-2026-12-14.md, unedited. The reviewer read the page before the editorial changes; several wording findings were already fixed by those.

- **M1 H2 contrast, code vs text.** Disclosed in layer 2: the code requires the lower bound above zero, the protocol says "excludes zero"; the interval is above zero, so the outcome is the same either way. Frozen files unchanged.
- **M2 without-pairs check.** Fixed: described as an H1–H3 sensitivity with unchanged daily benchmarks; full H2 rule marked unevaluated; H4 called zero by construction, not a robustness result (also in the robustness table).
- **M3 design v3 deliverables.** Disclosed: P068 governed; v3 items not carried into P068 were superseded at the freeze and are not reported as prespecified.
- **M4 arithmetic.** Confirmed the reviewer's totals; layer 2 now gives $106,644,951, $2,085,304,396, 5.11% and $14.62, and the exploration bound is corrected to "within 8% (largest 2023, 7.2%)".
- **M5 "most common".** Checked: descriptively, quiet 1.45% > rising 1.18% > spike 0.63% of transactions meet the spread-scaled rule, so the headline's ordering holds; layer 1 and layer 2 now give all three shares and say only quiet vs spike was tested. "Exactly when the market was cheapest" removed; "quiet" is defined relative to the previous month, not spare capacity.
- **M6 population and inference.** Fixed: "one-coin transactions" with one or two outputs (payment, change or self-transfer); positive contrast distinguished from the inconclusive rising-day ratio; sender and "most used type" inferences removed.
- **M7 causal implications.** Fixed (with the editorial round): H3 is "the share carrying a mark"; H4 is limited to the 20 pairs chosen by exploratory frequency and does not rule out other concentration.
- **M8 benchmark, guarantees, fee-setting, discovery recap.** Fixed: benchmark, not avoidable cost; no guarantees; fee-setting claim softened ("often set by software"); economic incidence not claimed; discovery recap narrowed to its proxies (burn proxy, previous-month medians, RBF signalling) and labelled exploratory.
- **M9 terminology.** Fixed in layer 1 (input/output counts, first-input type, "unit of space"); shape names kept as labels in layer 2 with sat/vB.
- **M10 alternative explanations.** Added to the counterargument and limits: rounding estimators, service conventions, composition shifts, size/construction, linked-transaction (package) incentives, relay-policy and fee-bumping changes. Not tested.
- **M11 UTC coverage.** Checked: day = UTC date of header time; all 1,801 dates present once with complete warm-up; the merged-by-day rerun equals the original run exactly, so no reopened day changed the output. Stated in layer 2.
- **M12 prices and bootstrap.** Checked: every included day has a positive close; all 1,000 resamples defined for every estimate. Stated in layer 2.
- **M13 internal consistency.** Fixed: H2 rule cell carries the contrast condition; rising and contrast rows marked "component of H2" in the page table and tests.csv; whole-rate tolerance (within 2 sats) in the pattern chart note; fee denominator described as all fees outside the exploration sample, inscriptions included.
- **M14 comparability.** Disclosed: spread scaling does not equalise tail shares; no tied p90/p10 days; the 26% vs 33% comparison is no longer called over-representation (robustness row now "not tested"). The fiat comparison is not on the page.
- **M15 limits.** Added: power inputs (64 discovery months simulating 60-month histories), spike days in 14 months with a leave-one-month-out range of 2.07 to 2.48 (post hoc), bootstrap reading, inscription proxy and confirmed-only limits. The month table now reproduces every result; the collector stays unpublished (machine details), specified in the protocol.

None of these changes a test outcome or the one-sentence finding.

## Internal full read (Claude), December 28, 2026, before release

A read of every text in the package against the protocol, code and data. Every published number was recomputed and matched, except one count in the data notes. No test, outcome, title or finding sentence changed. Corrected before release:

- **T1 scope of the dollar share.** The 16.8% counts only the part above typical of fees at least ten times the typical rate. The discovery sentence, the chart titles and captions, the open questions and the layer 2 text now say so.
- **T2 fee marks.** The 32.5% is 14.2% from round amounts and 18.3% from whole-number rates; the chart and its caption name both and no longer call either a fixed setting.
- **T3 two rules.** Layer 2 now says that the quiet-against-spike comparison uses the spread-scaled rule and that the ten-times rule is for the address and money figures. The key chart, its alt text and the first summary point say that "far above" there means above even that day's high fees.
- **T4 withheld groups.** They hold about 3% of transactions (21,227,646 of 653,805,964); the notes said 5%.
- **T5 each year on its own.** Reported from the month table: 1.51 (2022), 4.10 (2023), 3.37 (2024), 1.23 (2026); no fee-spike day in 2025. Without 2023 and 2024 the pooled ratio is 1.65. The robustness row now reads "weakens".
- **T6 address types.** One older type is compared with one newer type; plurals and "oldest kind" corrected to the oldest common kind.
- **T7 units and day labels.** Groups of transactions are called groups, not sizes; fee-spike days are not called busy or congested.
- **T8 exploration ratio.** 3.0 includes inscriptions; 2.72, the protocol's figure, leaves them out as the test does. The page gives both.

## Outside methods review of the wording changes (OpenAI), December 28, 2026

The reviewer saw the changed texts, the tests table and the by-year table, not the whole package. No critical finding. Its verdict, "only in narrower form", describes the scope the finding sentence and its limit already state: a share of transactions under a day-specific rule, with no reason given for any fee. Findings numbered as in the review.

- **O1 complete ten-times rule.** Fixed in the chart notes and the bank's address claim, which now add "10 sats per unit above it". The one-sentence texts keep "at least ten times", which every counted fee met; the first summary and the methods give both conditions.
- **O2 robustness rows.** Fixed. The exploration check is now described as changing both the rule and the population. The yearly figures are labelled descriptive, and the influence claim is backed by a recalculation: without 2023 and 2024 the pooled ratio is 1.65 (post hoc, from months068.json).
- **O3 outcome labels.** No change: "supported" and "threshold met" stay apart in the tests table, and the yearly comparison is marked as made after the run.
- **O4 fee denominator.** No change to the short texts. Layer 2 defines the denominator (all fees outside the exploration sample, inscriptions included), the dollar conversion and the partial year.
- **O5 withheld groups.** Fixed: the data notes give the count and its denominator. The withheld-group rule was already there.
- **O6 plain wording of the quiet-day rule.** The literature comparison now gives the excluded share (18.9%). An unmeasured claim about what most people expect was cut from a draft video description. The plain "far above even that day's high fees" stays, with the exact rule in the methods.
- **O7 explanations.** "Recognizable fixed fee patterns" now reads "one of two fee marks". The counterargument already lists urgency, rounding, fixed settings and transaction mix as open explanations.
- **O8 fee marks.** The two components are $15,158,274 (round amounts) and $19,549,163 (whole-number rates) of $106,644,951, from months068.json; the order of classification and the two-sat tolerance are in the methods. The alt text now says the 20 pairs came from an earlier sample.
- **O9 address charts.** "Destinations" corrected to coins created. The one-coin chart's note already states "creating one or two"; the methods name both address types and the first-input rule.
- **O10 ratios chart.** Fixed: its alt text now describes the three ratios and their ranges.
- **O11 rebuild.** Checked: a clean rebuild matches every output file byte for byte, the cards were redrawn and viewed, and no page or post points to a removed card.

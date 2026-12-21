# AI context: "Is anyone cheating Bitcoin's rules to earn more? We checked" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; for every study published so far, the data had already been explored; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: Is anyone cheating Bitcoin's rules to earn more? We checked
- Publisher: The Economic Node, an independent research project. Version 1.0, published 2026-12-17.
- Research question: Across Bitcoin difficulty periods 16 to 485 (December 30, 2009 to December 12, 2026), do blocks come measurably slower on the last day before a difficulty reset than the trend predicts, and is the last block's timestamp pushed forward, by at least the smallest economically meaningful amounts set in advance (5% slower; 600 seconds)?
- Finding in one sentence: In 235 two-week periods since 2009, we found no sign miners together made the next period's mining easier: blocks did not meaningfully slow, and recorded times were barely pushed.
- Short answer: No economically meaningful, systematic coordination: the last day before a reset was 1.6% slower than trend (95% interval −0.7% to +3.9%, bar 5%), and the last timestamp 74 s later than expected (18 to 132 s, bar 600 s).
- Research outcome: H1 ruled out; H2 ruled out
- Claim type: descriptive
- Population: Even-numbered difficulty periods 16 to 484 (235 periods, blocks 32,256 to 979,776); odd periods used for exploration
- Period: 2009-12-30 to 2026-12-12 (difficulty periods 16 to 485)
- Measurement: difficulty periods (2,016 blocks); block header times
- What it does not show: It cannot rule out isolated manipulation by one miner or pool, or effects below the bars we set in advance.
- What it adds to earlier work (as stated by the study): Among the work we reviewed, we found no test of slowing or timestamp pushing at Bitcoin's difficulty resets on chain data; this study adds one for every eligible reset from December 30, 2009 to December 12, 2026, with the smallest meaningful effects fixed in advance.
- Key number: Within 2%. The temptation is shared and repeats every two weeks, yet across 470 periods since December 2009 the last day before the reset was, on average, within 2% of its trend in both halves of the data (−0.8% in one, +1.6% in the other).

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test PF19 H1]: Last-day excess minus placebo 0.0155 (1.56% slower; 95% interval -0.0074 to 0.0386) over 235 even periods; upper bound below ln 1.05. (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#finding-F1)
- F2 [confirmatory; observation; supported; test PF19 H2]: Last-timestamp shift 73.7 s (95% interval 18.3 to 131.9); upper bound below 600 s; lower bound above 0. (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#finding-F2)
- N1 [confirmatory; classification; supported; test PF19 decision rules]: Research outcome: H1 ruled out; H2 ruled out (evidence against the specified economically meaningful average effects). (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#finding-N1)
- I1 [interpretive; interpretation; unresolved; test reading of F1, F2]: No economically meaningful, systematic coordination around the difficulty clock; whether offsetting behaviour by individual pools hides smaller or isolated effects is unresolved. (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#finding-I1)

## Limitations (state them when they change the reading)

- Network-wide averages: a slowdown or timestamp push by some miners offset by others cannot be seen; pools are not identified.
- Isolated manipulation and effects below the pre-registered thresholds (5% slower last day; 600 s timestamp push) are not ruled out.
- Computing power is inferred from random block times, not observed; outages, price crashes and seasonal shutdowns add noise.
- Header timestamps can be off by up to about two hours, and errors at the two ends of a window need not cancel; H2 is a gap contrast, not a measured clock change.
- Intervals resample periods as independent units; serial dependence is not modelled, so true uncertainty may be somewhat wider.
- The timestamp shift is statistically distinguishable from zero in the confirmation half (74 s, 18 to 132) but not in the exploration half (-48 s); its source is unknown.
- Era figures are descriptive, single-half and without intervals; one era (2018 to 2021) averages above 5% on the H1 measure in the tested half but not in the exploration half.
- A majority-hashrate time-warp attack, which BIP 54 addresses, is outside what this study tests.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- Do individual mining pools time their blocks or timestamps differently around the two-weekly reset, in ways the network-wide average hides? (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#q-difficulty-clock-pools)
- What produces the small forward shift in the last timestamp of a period: mining software, pool clocks, or something else? (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#q-difficulty-clock-small-shift)

## Measures (the study's definitions)

- Last-day slowdown before a difficulty reset: For one difficulty period: ln of the time its last 144 block intervals took, minus a straight line through the five previous one-day windows (in logs) evaluated at the last window; minus the same quantity for window 7 from windows 2 to 6 (placebo). (https://theeconomicnode.com/methods/measures/#difficulty-reset-last-day-excess)
- Forward shift of the last timestamp before a difficulty reset: For one difficulty period with last block h: ((t_h − t_{h−1}) − (t_{h+1} − t_h) ÷ r) ÷ 2, r the retarget ratio from the consensus rule; minus the same unscaled quantity averaged over the period's other blocks. (https://theeconomicnode.com/methods/measures/#difficulty-reset-timestamp-shift)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#s-what-this-means-for-you)
- Chart: "No meaningful slowdown before the reset. How much slower or faster blocks came on each day of the two-week period than the period's own trend, averaged over the 235 tested periods (every other period, December 2009 to November 2026)" (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#chart-phase)
- Section: The surprising part (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#s-the-surprising-part)
- Chart: "In every era, recorded times were pushed far less than would matter. How far each period's last recorded block time was pushed forward on average, in seconds, by era. The dashed line is 600 seconds, the smallest push we had set in advance as one that would matter" (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#chart-eras)
- Section: The strongest counterargument (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#s-the-strongest-counterargument)
- Section: How we measured, in short (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#s-how-we-measured-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#s-questions)
- Section: Possible connections (untested)

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#findings)
- Section: Definitions
- Section: What we tested, before looking
- Section: Full results
- Table: table under "Full results" (columns: Test (set in advance), Half, Estimate, 95% interval, Threshold, Detectable (80% power), Result)
- Section: By era (descriptive)
- Table: table under "By era (descriptive)" (columns: Era, Half, Periods, Last day vs trend (H1 mean), Timestamp shift (H2 mean, s), Last 12 blocks)
- Section: What we checked after the run
- Section: Why miners might be tempted (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#background)
- Section: Two ways to lean on the clock (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#how-we-measured)
- Chart: "Both tests land well short of the bar. Each estimate as a share of the smallest effect we set in advance as worth reporting; 100% would mean an effect that matters" (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#chart-thresholds)
- Section: No meaningful slowdown before the reset (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#slowdown-in-full)
- Section: A small push in the clock (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#clock-in-full)
- Section: Chart notes in full (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#chart-notes)
- Section: The strongest counterargument, in full (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#counterargument-in-full)
- Section: What it means, in full (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#interpretation)
- Section: All the limits (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#limits)
- Section: Where this came from (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#where-this-came-from)
- Section: What survives the alternatives (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#what-survives)
- Table: table under "What survives the alternatives" (columns: Finding, Alternative, Result, What it showed)
- Section: What this adds to earlier work
- Table: table under "What this adds to earlier work" (columns: Source, Data and period, What it found, How this study compares)

Layer 3: research materials (collapsed on the page):
- Section: Audit trail: how this was checked
- Table: table under "Audit trail: how this was checked"
- Section: Measures used (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/protocol/protocol.md, timestamped 2026-12-14T21:38Z
- outputs/eras.csv: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/outputs/eras.csv
- outputs/periods.csv: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/outputs/periods.csv
- outputs/phase.csv: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/outputs/phase.csv
- outputs/tests.csv: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/outputs/tests.csv
- Facts file (machine-readable): https://theeconomicnode.com/data/no-sign-of-miners-gaming-bitcoins-difficulty-clock/facts.json
- Data (CC0): https://theeconomicnode.com/data/no-sign-of-miners-gaming-bitcoins-difficulty-clock/v1/index.json
- Every file in the study package: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/

## Citing

The Economic Node (2026). Is anyone cheating Bitcoin's rules to earn more? We checked (version 1.0). https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/ https://doi.org/10.5281/zenodo.25328529

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.0 of the study; if the page shows a newer version, the page wins.

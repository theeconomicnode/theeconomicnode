# AI context: "Bitcoin sometimes ran slow. Did its fees go up when it did?" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/

## Say it like this

- Finding: From 2016 to 2024, fee rates were higher in periods when Bitcoin made fewer blocks a day, and the cheap end of the fee market rose most.
- Keep with it: We cannot show that no miners hold space back. If one group did, these totals might not show it.

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; for every study published so far, the data had already been explored; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: Bitcoin sometimes ran slow. Did its fees go up when it did?
- Publisher: The Economic Node, an independent research project. Version 1.1, published 2026-12-15.
- Research question: Between consecutive Bitcoin difficulty periods in 2016–2024, how does the change in block-space fee rates (10th, 50th and 90th percentiles) relate to the change in blocks per day, controlling for the bitcoin price return, and does the response strengthen with block fullness or with mining-pool concentration as a capacity-restriction explanation predicts?
- Finding in one sentence: From 2016 to 2024, slower blocks went with higher fees, and the lowest fees rose the most.
- Short answer: From 2016 to 2024, when blocks (Bitcoin's batches of transactions) came a tenth less often, the typical fee for getting included was about a third higher. We could not settle why.
- Research outcome: P020 (same-history frozen analysis, frozen by internal commit 3c2e386 at 13:30:39Z Dec 13, 2026, run 13:31:46Z; Bitcoin timestamp submitted 17:01:47Z, after the run): H1 supported (median slope -2.89, -3.62 to -1.82); H1b supported (p10 − p90 -4.10, -5.11 to -2.53); H2 unresolved (fullness -49%, -144% to +14%); H3 unresolved (lower bound +44%, -13% to +148%, unresolved; upper bound +28%, +12% to +199%, opposite direction).
- Claim type: associational
- Population: every complete difficulty period from block 1 to 979,892; 241 consecutive-period pairs in 2016–2024; 26 pairs in 2025–26 reported descriptively
- Period: 2016–2024 (test window); 2025–26 descriptive (fee floor)
- Measurement: complete 2,016-block difficulty periods; blocks per day; period median of each block's 10th, 50th and 90th percentile fee rate (sats per virtual byte, all transactions); consecutive-period log changes
- What it does not show: We cannot show that no miners hold space back. If one group did, these totals might not show it.
- What it adds to earlier work (as stated by the study): Vitalik Buterin (2018) used slowdowns in block production to estimate how demand for block space responds to price, from two episodes in 2017. Lehar and Parlour argue that miners can hold back space to raise fees. This study measures the supply–fee relationship over the eligible two-week pairs from 2016 to 2024, at three points of the fee market, and tests one operational prediction of capacity restriction, a stronger response when pool concentration is higher, under two assignment scenarios, which left that question unresolved.
- Key number: +36%. From 2016 to 2024, when blocks came 10% slower, the typical (median) fee rate was about 36% higher, with a range of 21% to 46%.

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test P020 H1]: In 2016–2024, the median block fee rate moved -2.89 log points per log point of blocks per day between consecutive difficulty periods (-3.62 to -1.82), controlling for the price return. (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#finding-F1)
- F2 [confirmatory; observation; supported; test P020 H1b]: The response was stronger at the 10th percentile (-5.53) than at the 90th (-1.44); difference -4.10 (-5.11 to -2.53). (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#finding-F2)
- N1 [confirmatory; classification; unresolved; test P020 H2]: Fuller minus slacker periods' slope as a share of the median slope: -49% (-144% to +14%). (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#finding-N1)
- N2 [confirmatory; classification; unresolved; test P020 H3]: Change in slope over the concentration interquartile range, share of slope: lower bound +44% (-13% to +148%), upper bound +28% (+12% to +199%, opposite to the restriction prediction); overall unresolved under the rule fixed in advance. (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#finding-N2)

## Limitations (state them when they change the reading)

- Fee rates, not people: block percentile fee rates over all transactions, not what any user paid or why.
- Associational: block supply is set by mining, which also responds to the bitcoin price; the price return is controlled, other common influences are not ruled out.
- Not blind and not held out: the point estimates were seen in exploration on the same blocks before the test was frozen; the materiality bars were also set after exploration. Only a planned 2027 check would be out of sample; it has not been run.
- No multiplicity adjustment: each hypothesis is judged on its own 95% interval.
- Fullness also tracks demand, and the fullness result reverses sign under a 3,990,000-WU definition; the fullness direction is not a finding.
- Pool concentration comes from self-written coinbase tags, counted two ways for untagged blocks (assignment scenarios, not true bounds), and rises over time, so it is confounded with era and the 2023–24 fee floor.
- Nothing here measures intentions; it does not rule out capacity restriction by any individual pool.
- 2025–26: fees near the floor, a near-zero and uncertain median response; reported separately, outside the primary test.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- Tested on the periods of 2027, which nobody has seen yet, do fees still rise when blocks come slower? (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#q-supply-fee-2027)
- When fees sit at the floor (the lowest rate seen), how much block space goes unused, and what do the transactions above it offer? (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#q-fee-floor-unused-space)
- Do fees rise while blocks are left partly empty, once the passage of time is allowed for? (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#q-fees-with-partly-empty-blocks)

## Measures (the study's definitions)

- Blocks per day in a difficulty period: For a complete 2,016-block difficulty period: 2,015 block intervals divided by the span in days from the first to the last block's timestamp. (https://theeconomicnode.com/methods/measures/#blocks-per-day-period)
- Period fee-rate percentile (median over blocks): For a difficulty period and percentile q in {10, 50, 90}: the median, over the period's blocks with at least two transactions, of each block's q-th percentile fee rate over all its transactions (getblockstats). (https://theeconomicnode.com/methods/measures/#period-fee-rate-percentile)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#s-what-this-means-for-you)
- Chart: "When Bitcoin ran 10% slower, its typical fee was about 36% higher. Transactions wait for the next block, a batch of transactions. When blocks came slower, the usual fee was higher." (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#chart-ends)
- Section: The surprising part (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#s-the-surprising-part)
- Chart: "Bitcoin's typical fee rose in 78 of 124 two-week periods when it ran slower. Each dot compares two weeks of Bitcoin with the two weeks before, 2016–2024" (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#chart-scatter)
- Section: The strongest counterargument (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#s-the-strongest-counterargument)
- Section: How we measured, in short (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#s-how-we-measured-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#s-questions)
- Section: Related research
- Section: Possible connections (untested)

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary methods and principal results (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#findings)
- Section: The test, fixed before it was run
- Table: table under "The test, fixed before it was run" (columns: Hypothesis and rule (fixed in advance), Estimate (95% interval), Decision)
- Section: The three slopes, and how they become the article's percentages (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#slopes)
- Table: table under "The three slopes, and how they become the article's percentages" (columns: Fee rate, Slope b, Standard error (HC1), 95% bootstrap interval, Pairs, Fee rate with 10% fewer blocks a day)
- Section: Sensitivities (reported; never used to change a class)
- Section: Definitions and rules
- Section: Data source and extraction (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#data-source)
- Section: A market where supply changes: how we measured (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#how-we-measured)
- Chart: "Bitcoin's blocks per day rose and fell between two-week periods. Blocks, the batches of transactions Bitcoin adds about every ten minutes, per day in each two-week period, 2016–2024" (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#chart-supply)
- Section: The cheapest transactions moved most (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#three-points)
- Section: Two questions the data did not settle (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#open-questions)
- Chart: "Fuller Bitcoin blocks did not clearly raise fees more. Blocks are Bitcoin's batches of transactions. Fuller ones did not clearly mean higher fees." (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#chart-open)
- Section: After 2024: a fee floor (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#fee-floor)
- Section: Chart notes in full (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#chart-notes)
- Section: What it means, in full (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#interpretation)
- Section: All four limits (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#limits)
- Section: What changed in our understanding (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#what-changed)
- Section: What survives the alternatives (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#what-survives)
- Table: table under "What survives the alternatives" (columns: Finding, Alternative, Result, What it showed)
- Section: What this adds to earlier work
- Table: table under "What this adds to earlier work" (columns: Source, Data and period, What it found, How this study compares)

Layer 3: research materials (collapsed on the page):
- Section: Data and code (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#data-and-code)
- Section: What was set in advance (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#set-in-advance)
- Section: How this was checked (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#how-checked)
- Table: table under "How this was checked"
- Section: Measures used (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/protocol/protocol.md
- outputs/pairs.csv: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/outputs/pairs.csv
- outputs/series.json: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/outputs/series.json
- Facts file (machine-readable): https://theeconomicnode.com/data/when-bitcoin-blocks-come-slower-fees-rise/facts.json
- Data (CC0): https://theeconomicnode.com/data/when-bitcoin-blocks-come-slower-fees-rise/v1/index.json
- Every file in the study package: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/materials/

## Citing

The Economic Node (2026). Bitcoin sometimes ran slow. Did its fees go up when it did? (version 1.1). https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/ https://doi.org/10.5281/zenodo.25473541

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.1 of the study; if the page shows a newer version, the page wins.

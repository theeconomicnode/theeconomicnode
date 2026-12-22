# AI context: "Is anything priced in bitcoin, or is it all dollars?" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/

## Say it like this

- Finding: Small amounts recorded on Bitcoin's network are now more often round in dollars than in bitcoin's main round units, mainly because round-bitcoin amounts have become much rarer.
- Keep with it: No result here shows that goods or services are priced in dollars, or in bitcoin.

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; for every study published so far, the data had already been explored; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: Is anything priced in bitcoin, or is it all dollars?
- Publisher: The Economic Node, an independent research project. Version 1.3, published 2026-12-10.
- Research question: Among small on-chain outputs, are amounts now more often round in dollars than round in bitcoin, and has bitcoin rounding declined?
- Finding in one sentence: Small amounts recorded on Bitcoin's network are now more often round in dollars than in bitcoin's main round units, mainly because round-bitcoin amounts have become much rarer.
- Short answer: Among outputs worth under $100 in simple transactions, in 2025 and 2026 so far, the estimated share that are round in dollars (net of chance) exceeds the share that are exact multiples of 10,000 sats. It does not exceed the share that are multiples of 1,000 sats.
- Research outcome: Predictions held, narrower: pre-specified check on previously explored data (protocol class: confirmed, narrower)
- Claim type: descriptive
- Population: outputs in simple transactions (one or two outputs, not a consolidation), by dollar size at the daily close; batch and other shapes reported
- Period: 2010-08-16 to 2026-12-09 (blocks 0 to 979,414; 2026 partial)
- Measurement: transaction outputs of 1,000 sats or more (not OP_RETURN, not coinbase), share round in dollars (net of chance) and share that are multiples of 10,000 or 1,000 sats
- What it does not show: No result here shows that goods or services are priced in dollars, or in bitcoin.
- What it adds to earlier work (as stated by the study): Among the work we read, none counts amounts that are round in dollars and round in bitcoin side by side on the same on-chain outputs, by size, across Bitcoin's whole history.
- Key number: 21.5% → 6.7%. Less than before: the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26.

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test T2]: Among small outputs (under $100) in simple transactions in 2025, 3.9% were round in dollars (net of chance) and 2.0% were round to 10,000 sats. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-F1)
- N1 [confirmatory; observation; supported; test T3]: Counted down to 1,000 sats, 5.6% of the same outputs were round in bitcoin, so bitcoin rounding still leads at that finer level. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-N1)
- F2 [confirmatory; observation; supported; test T5]: The share of small simple outputs round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-F2)
- F3 [confirmatory; observation; supported; test A1]: The decline holds without the July–September 2015 spam months and when the comparison starts in 2016. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-F3)
- F4 [confirmatory; observation; supported; test T6]: Among large outputs (over $10,000) in simple transactions in 2025, 10.9% were round to 10,000 sats against 0.4% round in dollars. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-F4)
- I4 [confirmatory; inference; supported; test A2]: The lasting dollar lead starts in 2025 on all days and on calm days alike; on calm days dollars were also ahead in 2020–22, and 2023–24 were tied. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-I4)
- F6 [confirmatory; classification; supported; test outcome table]: Research outcome: predictions held, narrower (the protocol's class "confirmed, narrower"; a pre-specified check on previously explored data). The dollar lead holds against 10,000-sat rounding, not against 1,000-sat rounding. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-F6)
- I1 [interpretive; interpretation; supported]: Small on-chain outputs are round in dollars more often than in bitcoin, consistent with amounts chosen in dollars; this is not evidence of prices set in dollars. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-I1)
- I3 [interpretive; interpretation; unresolved]: The bitcoin rounding of large outputs is consistent with custody, exchange and treasury movements, not evidence of pricing; the data cannot tell these apart. (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#finding-I3)

## Limitations (state them when they change the reading)

- No result here shows that goods or services are priced in dollars, or in bitcoin.
- Outputs, not payments: change outputs are included and cannot be separated.
- The bitcoin test is a fixed sat step, which grew stricter for small outputs as the price rose; its effect is untested.
- At 1,000 sats, bitcoin rounding still leads; the dollar lead holds only at 10,000 sats.
- Daily closing prices miss some dollar-round amounts on volatile days; the calm-day check keeps the 2025 crossover.
- Lightning and custodial payments are not visible one by one on the chain.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- Does a bitcoin rounding test that scales with the amount tell the same story? (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#q-scaling-rounding-test)
- Do recurring payments stay fixed in dollars or in sats? (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#q-recurring-payments-unit)

## Measures (the study's definitions)

- Round in dollars, net of chance: Share of counted outputs within ±1% (log-symmetric) of 1, 2, 2.5 or 5 × 10ⁿ dollars at the day's closing price, from $0.50, minus half the share in the bands 3–5% away (which are about twice as wide). A net estimate of amounts written in round dollars beyond chance, not a count of identified outputs. Outputs under $0.50 are never tagged but stay in the denominator. (https://theeconomicnode.com/methods/measures/#round-usd-net)
- Round in bitcoin (10,000 sats): Share of counted outputs whose amount is an exact multiple of 10,000 sats. Outputs below 10,000 sats cannot pass. (https://theeconomicnode.com/methods/measures/#round-sats-10k)
- Round in bitcoin (1,000 sats): Share of counted outputs whose amount is an exact multiple of 1,000 sats. (https://theeconomicnode.com/methods/measures/#round-sats-1k)
- Size class of an output (dollars): A single output's dollar value at the day's closing price: small under $100, mid $100 to $10,000, large over $10,000. (https://theeconomicnode.com/methods/measures/#size-class-output-usd)
- Calm day: A UTC day on which the natural log of the Kraken XBTUSD daily high over the daily low is 0.03 or less, so the price moved about 3% or less during the day. (https://theeconomicnode.com/methods/measures/#calm-day)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#s-what-this-means-for-you)
- Chart: "Round bitcoin amounts became much rarer among small amounts. Share of small outputs (under $100) in simple transactions that are a round amount, by year, 2014–2026 (2026 to December 9)" (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#chart-time)
- Section: The surprising part (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#s-the-surprising-part)
- Chart: "Large bitcoin amounts are more often round in bitcoin than in dollars. Share of outputs in simple transactions that are round in each currency, 2025, by size at the daily close" (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#chart-size)
- Section: The strongest counterargument (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#s-the-strongest-counterargument)
- Section: How we measured, in short (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#s-how-we-measured-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#s-questions)
- Section: Related research

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary methods and principal results (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#findings)
- Section: Definitions
- Table: table under "Definitions"
- Section: Data source and extraction (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#data-source)
- Section: Can the two measures be compared?
- Section: How uncertain is this?
- Table: table under "How uncertain is this?" (columns: Year, Near band, Chance bands, Net (reported))
- Section: What we tested, before looking
- Table: table under "What we tested, before looking" (columns: Test, Prediction, Result)
- Section: Does volatility explain the crossover?
- Table: table under "Does volatility explain the crossover?" (columns: Year, Calm days, Round in dollars, Round to 10,000 sats, 95% interval, dollars minus bitcoin (points), Which leads, Bitcoin share, calm / all days)
- Section: How sensitive is the decline?
- Table: table under "How sensitive is the decline?" (columns: Check, What changes, Early, 2022–26)
- Section: What we checked after the run
- Section: What we measured, and how (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#how-we-measured)
- Section: The decline and its checks (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#decline-checks)
- Section: The strongest counterargument, in full (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#counterargument)
- Chart: "Round-dollar bitcoin amounts show up most on calm price days. Share of small outputs (under $100) in simple transactions that are round in each currency, 2025, by how far the price moved between the day's high and low" (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#chart-calm)
- Section: The dollar lead, year by year (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#lead-by-year)
- Chart: "Since 2025, round dollars lead round bitcoin among small amounts. Share of small outputs (under $100) in simple transactions that are round in dollars (net of chance), minus the share that are exact multiples of 10,000 sats, in percentage points, 2018–2026" (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#chart-gap)
- Section: Chart notes in full (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#chart-notes)
- Section: What it means, in full (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#interpretation)
- Section: All seven limits (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#limits)
- Section: What changed in our understanding (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#what-changed)
- Section: What survives the alternatives (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#what-survives)
- Table: table under "What survives the alternatives" (columns: Finding, Alternative, Result, What it showed)
- Section: What this adds to earlier work
- Table: table under "What this adds to earlier work" (columns: Source, Data and period, What it found, How this study compares)

Layer 3: research materials (collapsed on the page):
- Section: Data and code (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#data-and-code)
- Section: What was set in advance (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#set-in-advance)
- Section: How this was checked (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#how-checked)
- Table: table under "How this was checked"
- Section: Measures used (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/protocol/protocol.md, timestamped 2026-12-09T15:59Z
- Amendment to the protocol: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/protocol/amendment-A1-A2.md
- outputs/calm.csv: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/calm.csv
- outputs/gap.csv: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/gap.csv
- outputs/sensitivity.csv: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/sensitivity.csv
- outputs/size.csv: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/size.csv
- outputs/tests.json: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/tests.json
- outputs/tests.md: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/tests.md
- outputs/trend.csv: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/trend.csv
- outputs/yearly.csv: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/yearly.csv
- Facts file (machine-readable): https://theeconomicnode.com/data/does-anyone-price-in-bitcoin/facts.json
- Data (CC0): https://theeconomicnode.com/data/does-anyone-price-in-bitcoin/v1/index.json
- Every file in the study package: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/materials/

## Citing

The Economic Node (2026). Is anything priced in bitcoin, or is it all dollars? (version 1.3). https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/ https://doi.org/10.5281/zenodo.25476632

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.3 of the study; if the page shows a newer version, the page wins.

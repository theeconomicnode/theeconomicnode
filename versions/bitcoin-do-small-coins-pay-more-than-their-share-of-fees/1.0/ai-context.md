# AI context: "On Bitcoin, small coins carry far more fees than value" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/

## Say it like this

- Finding: On Bitcoin in five tested years, 2018–25, the share of fees assigned to coins under 0.01 bitcoin was about 60 to 140 times their share of bitcoin held.
- Keep with it: Coins are not owners, and a fee belongs to a transaction, so this does not show who paid.

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; for every study published so far, the data had already been explored; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: On Bitcoin, small coins carry far more fees than value
- Publisher: The Economic Node, an independent research project. Version 1.0, published 2026-12-24.
- Research question: From 2015 to December 20, 2026, when each Bitcoin transaction fee is split by value across the coins the transaction spends, how does the share of fees assigned to coins under 0.01 bitcoin compare with their share of all bitcoin held, and does the ratio stay above a fixed bar in five years chosen in advance?
- Finding in one sentence: On Bitcoin in five tested years, 2018–25, the share of fees assigned to coins under 0.01 bitcoin was about 60 to 140 times their share of bitcoin held.
- Short answer: In five years tested in advance (2018, 2020, 2022, 2024, 2025), Bitcoin fees split by value assigned coins under 0.01 bitcoin about 60 to 140 times their share of bitcoin held. Coins are not owners, so this does not show who paid.
- Research outcome: Supported
- Claim type: descriptive
- Population: Every block from 0 to 980,955 (block time to December 20, 2026), read once by a frozen full-chain pass from our own node; tests in five years chosen in advance
- Period: 2015-01-01 to 2026-12-20
- Measurement: Coins (spent transaction outputs), by value band, with each fee split across the coins its transaction spends in proportion to value; one ratio per calendar year
- What it does not show: who owns the small coins, or who bore the fees.
- What it adds to earlier work (as stated by the study): In the work we read, we found no comparison of the fees assigned to coins of each size with the bitcoin those coins held, measured across every block of each year.
- Key number: 60 to 140 times. On Bitcoin in five tested years, 2018–25, the share of fees assigned to coins under 0.01 bitcoin was about 60 to 140 times their share of bitcoin held.

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test PF113 primary years]: In each of the five years chosen in advance (2018, 2020, 2022, 2024, 2025), the share of fees assigned to coins under 0.01 bitcoin was 62.6, 70.9, 81.4, 112.6, 139.6 times their share of bitcoin held, against a bar of 3. (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#finding-F1)
- F2 [confirmatory; observation; supported; test PF113 descriptive]: Between the 2018 and 2025 endpoints the ratio rose from about 63 to about 140, a comparison of two chosen years, not a measured trend. (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#finding-F2)

## Limitations (state them when they change the reading)

- A coin is not a person: exchanges, payment services and large holders also create and spend small coins, so the study cannot say whose money paid any fee.
- A fee belongs to a transaction, not to a coin; splitting by value (or equally) shows where fees were assigned, not who bore them.
- The fee side counts coins as they are spent and the holding side counts coins as they sit, so the gap partly reflects how often small coins move; it is not a fee bill per person or per bitcoin owned.
- The study does not explain the gap: coin selection, batching, fee timing and transaction types were not isolated.
- A fixed line at 0.01 bitcoin stood for very different amounts of money in 2015 and 2025, so years are not comparisons of equivalent small transfers.
- Only the fee part of miners' pay is covered; who bears the cost of newly created bitcoin is not measured.
- The interval is a block-concentration sensitivity interval, not a sampling interval: the pass reads the whole population.
- Evidence status: the test was set after exploring a 1-in-100 sample, and the final pass read the whole record, that sample included; it is a full count checked against a rule set in advance, not a test on unseen data.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- On Bitcoin, how many fees on small coins come from one payment that pays many receivers at once? (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#q-fee-share-services)
- As the new bitcoin issued to miners keeps shrinking, does the share of fees assigned to small coins rise or fall? (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#q-fee-share-subsidy-shrinks)

## Measures (the study's definitions)

- Fee share to held share, by coin size: For each calendar year: the share of the year's transaction fees assigned to coins under 0.01 bitcoin, divided by those coins' time-weighted share of all bitcoin held. Each transaction's fee is split across the coins it spends in proportion to their value; held value is counted at the end of every block of the year and averaged over the year's blocks. (https://theeconomicnode.com/methods/measures/#fee-share-to-held-share-ratio-by-coin-size)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#s-what-this-means-for-you)
- Chart: "On Bitcoin, small coins carry far more fees than value. On Bitcoin, coins under 0.01 bitcoin: top, part of all fees; bottom, part of all value; each year 2015 to Dec 20, 2026" (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#chart-panels)
- Section: The surprising part (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#s-the-surprising-part)
- Chart: "Fees were a small part of what Bitcoin paid its miners, 2015 to 2026. Fees as a share of everything miners claimed (fees plus new bitcoin), 2015 to Dec 20, 2026" (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#chart-feeshare)
- Section: The strongest counterargument (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#s-the-strongest-counterargument)
- Section: How we measured, in short (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#s-how-we-measured-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#s-questions)
- Section: Related research

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#findings)
- Section: Definitions and full results
- Section: Data source and extraction (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#data-source)
- Table: table under "Data source and extraction" (columns: Year, Held share (time-weighted), Fee share (assigned), R, Block-concentration interval (5th, 50th, 95th), Eligible, Rule)
- Table: table under "Data source and extraction" (columns: Year, R, (a) equal split, (b) immature coinbase out, (c) edge 0.001 BTC, (c) edge 0.1 BTC, (d) year-end holdings, (e) top 1% blocks out)
- Section: What was fixed before the run
- Section: What we counted (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#how-we-measured)
- Section: Both shares on one scale
- Chart: "On Bitcoin, small coins carry far more fees than value. On Bitcoin, coins under 0.01 bitcoin: part of all fees, and part of all value, each year 2015 to Dec 20, 2026" (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#chart-shares)
- Section: Small coins were assigned tens of times their share
- Section: Why the size edge matters less than it seems
- Section: What we can't tell (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#limits)
- Section: What this adds to earlier work (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#what-this-adds)
- Table: table under "What this adds to earlier work" (columns: Source, Data and period, What it found, How this study compares)

Layer 3: research materials (collapsed on the page):
- Section: Data and code
- Section: What was set in advance
- Section: How this was checked
- Table: table under "How this was checked"
- Section: Measures used (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/protocol/protocol.md, timestamped 2026-12-17T00:00Z
- outputs/shares.csv: https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/outputs/shares.csv
- Facts file (machine-readable): https://theeconomicnode.com/data/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/facts.json
- Data (CC0): https://theeconomicnode.com/data/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/v1/index.json
- Every file in the study package: https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/materials/

## Citing

The Economic Node (2026). On Bitcoin, small coins carry far more fees than value (version 1.0). https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/ https://doi.org/10.5281/zenodo.25601649

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.0 of the study; if the page shows a newer version, the page wins.

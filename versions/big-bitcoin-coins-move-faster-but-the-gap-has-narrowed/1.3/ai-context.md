# AI context: "In 2014–25, big coins were spent more, but less so lately" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

## Say it like this

- Finding: Lately the difference has shrunk, but over twelve years Bitcoin's big coins were spent more often than its small coins, for equal amounts of bitcoin.
- Keep with it: This is about coins, not people, and coin movement includes transfers between one owner's own wallets.

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; for every study published so far, the data had already been explored; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: In 2014–25, big coins were spent more, but less so lately
- Publisher: The Economic Node, an independent research project. Version 1.3, published 2026-12-14.
- Research question: Does turnover (bitcoin spent per year relative to average stock) rise with output size on Bitcoin, and did the size-turnover relationship change across 2014–19, 2020–22 and 2023–25?
- Finding in one sentence: Lately the difference has shrunk, but over twelve years Bitcoin's big coins were spent more often than its small coins, for equal amounts of bitcoin.
- Short answer: Over twelve years, coins of 100 or more bitcoin were spent about 39 times as often as the smallest, bitcoin for bitcoin. The gap was much smaller lately. Moves between your own wallets count.
- Research outcome: P009c: H1 supported, H2 supported, H3 not supported, H4 supported (descriptive); P09: H1 and H2 not supported (opposite signs); P009b: gradient survives construction
- Claim type: descriptive
- Population: every output created and spent from block 0 to 979,414 (stock rebuilt from genesis); tests on bands b1–b8, flows 2014–2025, 2026 to December 8 held out
- Period: flows 2014-01-01 to 2025-12-31 in three periods (2014–19, 2020–22, 2023–25); 2026-01-01 to 2026-12-08 held out
- Measurement: transaction outputs of 1,000 sats or more, by size band in sats (b1 1,000–9,999 … b8 100 BTC or more); value and count turnover, mean age at spending
- What it does not show: This is about coins, not people, and coin movement includes transfers between one owner's own wallets.
- What it adds to earlier work (as stated by the study): Among the work we reviewed, we found no measurement of turnover by coin size relative to each size's stock from 2014 to 2025. This study adds one for those years. It shows that the size gap narrowed sharply in 2023–25. It also bounds how much of the 2020–22 peak rests on the very largest coins.
- Key number: 54× → 6.5×. drawing one line through all eight sizes, bitcoin in the largest coins was spent about 54 times as often, for the amount held, as in the smallest in 2014–19, 38 times in 2020–22 and 6.5 times in 2023–25.

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test P09 (frozen Dec 9, 2026)]: Value turnover 2014–2025 rose with output size, from 1.14 a year (1,000–9,999 sats) to 44.7 a year (100 BTC or more), Spearman ρ +1.00 across eight bands. (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F1)
- F2 [confirmatory; observation; supported; test P09 (frozen Dec 9, 2026)]: Mean age at spending fell with size, from 96 days to 7–8 days for 10 BTC or more (ρ −0.98). (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F2)
- N1 [confirmatory; classification; supported; test P09 (frozen Dec 9, 2026)]: Both frozen predictions (turnover falls with size; age rises with size) are not supported. (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-N1)
- F3 [exploratory; observation; qualified; test year-by-year check after the run]: In every year the smallest band had the lowest turnover and the largest band exceeded it; the order was strictly increasing only in 2016, 2017 and 2019 (exploratory). (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F3)
- F4 [confirmatory; observation; supported; test P009b H1, H2 (frozen Dec 12, 2026)]: Holding the mix of transaction kinds fixed, coins of 1,000–9,999 sats were 4.78 times older when spent than coins of 100 BTC or more (95% interval 3.91–5.99; unadjusted 13.9), and 4.40 times within simple one-input sends (2.89–7.16), 2014–2025. (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F4)
- F5 [confirmatory; observation; supported; test P009b H3 (frozen Dec 12, 2026)]: The construction-adjusted age gap narrowed from 9.63 times in 2014–2022 to 1.98 times in 2023–2025 (ratio 0.21, 95% interval 0.15–0.30). (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F5)
- I1 [interpretive; interpretation; qualified; test P009b informs it; no cause identified; holders not identifiable]: Service transfers, change, coin selection and fees are possible mechanisms, none tested for turnover. Standardizing for transaction kinds (P009b) shrinks the age-at-spending gap from 13.9 to 4.78 times but does not identify a cause; holders cannot be identified. (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-I1)
- F6 [confirmatory; observation; supported; test P009c H1 (frozen Dec 12, 2026)]: Turnover b8 ÷ b1 over 2014–2025 was 39.1 (27.0–56.5, month bootstrap), Spearman ρ 1.00 across eight bands. (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F6)
- F7 [confirmatory; observation; supported; test P009c H2]: The fitted top-to-bottom turnover ratio was 53.9 (2014–19), 38.5 (2020–22) and 6.5 (2023–25); max ÷ min 8.3 (5.9–11.3). (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F7)
- F8 [confirmatory; observation; supported; test P009c H3 (frozen Dec 12, 2026); the observation is established, the hypothesis H3 was NOT supported under the written decision rule; the frozen output's wrong "supported" label is corrected in a separate file, not a rerun]: Coins created at 10,000 BTC or more made up 54% of 100+ BTC spent value in 2020–22 (coin-weighted mean age 0.7 days); removing them cuts the 2020–22 level of 100+ BTC turnover by at most 47% (a limit on that level, not on how much of the rise over 2014–19 they caused) (daily-grid check 47.2%), below the 50% bar, and the data set no floor on the cut (H3 not supported). (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F8)
- F9 [confirmatory; observation; supported; test P009c H4 (descriptive check on held-out 2026)]: 100+ BTC turnover in 2026 to December 8, at a yearly rate, was 18.0, against 74.4 (2020–22) and 16.8 (2023–25). (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#finding-F9)

## Limitations (state them when they change the reading)

- This is about coins, not people: turnover counts coin movement, including transfers between one owner's own wallets and change, and the chain doesn't show who holds what.
- Holdings are end-of-day totals: coins created and spent in one day raise turnover, and long-unmoved or lost coins lower it, so the net effect on the gap is not established.
- Turnover is bitcoin spent per year relative to average stock, not how often any coin moves.
- Bootstrap intervals describe sensitivity to particular months, not population sampling uncertainty; the periods are historical stretches, not independent samples.
- Stock of coins created at 10,000 BTC or more is known only within bounds, so H3 is decided by the most favorable bound.
- 2026 runs to December 8 and is a descriptive check, not proof of a permanent change.
- Bands are in sats; their dollar value rose about 200-fold between 2014 and 2025.
- Outputs under 1,000 sats are excluded by a rule set in advance; payments made off Bitcoin's main record, such as on Lightning, don't appear one by one.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- Why did so much more bitcoin settle into coins of 0.001 to 1 BTC after 2020? (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#q-middle-coin-stock-growth)
- Did the smallest coins speed up after 2022 because fee conditions let them move, or because of how they were created? (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#q-small-coins-speed-up-2023)

## Measures (the study's definitions)

- Value turnover by output size band: For an output size band in sats, the sats spent from the band over a period divided by the number of years, over the mean of the band's yearly average daily stock in sats (stock = cumulative sats created minus spent in the band, rebuilt from the first block). (https://theeconomicnode.com/methods/measures/#value-turnover-by-band)
- Count turnover by output size band: As value turnover by output size band, with numbers of outputs instead of sats: outputs used up per year over the mean of the band's yearly average daily number of unspent outputs. (https://theeconomicnode.com/methods/measures/#count-turnover-by-band)
- Mean age at spending: For outputs used up in a period, the mean of (spending block height minus creating block height), each output weighted equally, divided by 144 blocks per day. (https://theeconomicnode.com/methods/measures/#age-at-spending)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#s-what-this-means-for-you)
- Chart: "Big coins were spent more than small, but the gap shrank. Times as often the biggest coins were spent as the smallest, estimated across eight sizes" (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#chart-gap)
- Section: The surprising part (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#s-the-surprising-part)
- Chart: "In 2026 to December 8, big coins were spent as often as lately. Times a year coins of 100 or more bitcoin were spent, per bitcoin held, in four periods" (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#chart-heldout)
- Section: The strongest counterargument (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#s-the-strongest-counterargument)
- Section: How we measured, in short (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#s-how-we-measured-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#s-questions)
- Section: Related research

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary methods and principal results (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#findings)
- Section: Turnover by period
- Table: table under "Turnover by period" (columns: Coin size, 2014–19, 2020–22, 2023–25, 2026 (to Dec 8), Mean age at spending 2014–19 / 2020–22 / 2023–25)
- Chart: "The gap in how often big and small coins were spent narrowed by 2023–25. How many times a year bitcoin was spent, for eight groups of coins from small to big" (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#chart-eras)
- Section: The gap measured two ways (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#gap-two-ways)
- Table: table under "The gap measured two ways" (columns: Period, Months, Turnover, 100+ BTC, Turnover, 1k–10k sats, Largest ÷ smallest (two bands), Fitted ratio (all eight bands, tested))
- Section: The period test, fixed before it was run
- Table: table under "The period test, fixed before it was run" (columns: Test (fixed in advance), Result, Verdict)
- Section: Definitions
- Section: Data source and extraction (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#data-source)
- Section: The original test, fixed before it was run
- Section: Full results by band
- Table: table under "Full results by band" (columns: Coin size, Value turnover per year, Count turnover per year, Mean age at spending)
- Section: By year (value turnover)
- Table: table under "By year (value turnover)" (columns: Year, 1k–10k sats, 10k–100k sats, 0.001–0.01 BTC, 0.01–0.1 BTC, 0.1–1 BTC, 1–10 BTC, 10–100 BTC, 100+ BTC)
- Section: Construction check
- Table: table under "Construction check" (columns: Test (fixed in advance), Result, Verdict)
- Section: How we measured: coins, sizes and how often each is spent (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#how-we-measured)
- Section: A strong size gap, year after year (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#year-by-year)
- Chart: "Big coins were spent most often in 8 of 12 years. Times a year each coin size was spent per bitcoin held, 2014 to 2025, darker meaning more often" (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#chart-heatmap)
- Section: How the gap narrowed, period by period (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#narrowing)
- Section: What happened in 2020–22 (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#busy-period)
- Chart: "In 2020–22, over half of spending from large Bitcoin coins came from giant coins. The very largest coins as a share of everything large coins spent, counting coins not people" (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#chart-largest)
- Section: What changed afterwards (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#after-2022)
- Chart: "On Bitcoin, big coins were spent 44 times a year, then 17 times. Times a year each size of coin was spent, per bitcoin held, across three periods" (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#chart-slope)
- Section: What 2026 tells us (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#held-out-year)
- Section: Chart notes in full (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#chart-notes)
- Section: Other explanations, in full (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#alternatives)
- Table: table under "Other explanations, in full" (columns: Other explanation for the narrowing, Tested here?, What it would change)
- Section: What it means (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#interpretation)
- Section: All four limits (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#limits)
- Section: What changed in our understanding (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#what-changed)
- Section: What survives the alternatives (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#what-survives)
- Table: table under "What survives the alternatives" (columns: Finding, Alternative, Result, What it showed)
- Section: What this adds to earlier work

Layer 3: research materials (collapsed on the page):
- Section: Data and code (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#data-and-code)
- Section: What was set in advance (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#set-in-advance)
- Section: How this was checked (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#how-checked)
- Table: table under "How this was checked"
- Section: Measures used (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/protocol/protocol.md, timestamped 2026-12-09T21:51Z
- outputs/bands.csv: https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/outputs/bands.csv
- outputs/eras.csv: https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/outputs/eras.csv
- outputs/tests.json: https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/outputs/tests.json
- outputs/unspent.csv: https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/outputs/unspent.csv
- outputs/yearly.csv: https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/outputs/yearly.csv
- Facts file (machine-readable): https://theeconomicnode.com/data/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/facts.json
- Data (CC0): https://theeconomicnode.com/data/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/v1/index.json
- Every file in the study package: https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/

## Citing

The Economic Node (2026). In 2014–25, big coins were spent more, but less so lately (version 1.3). https://theeconomicnode.com/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/ https://doi.org/10.5281/zenodo.25599696

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.3 of the study; if the page shows a newer version, the page wins.

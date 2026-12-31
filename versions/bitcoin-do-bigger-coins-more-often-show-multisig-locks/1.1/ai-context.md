# AI context: "Do bigger Bitcoin coins have locks with more keys?" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/

## Say it like this

- Finding: On Bitcoin from 2017 to 2025, mid-sized coins (0.1 to 1 bitcoin) spent alone showed a several-key lock more than four times as often as tiny coins (under 0.01 bitcoin).
- Keep with it: A newer format may hide some locks in 2023–25, and a coin's size is not anyone's wealth.

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: Do bigger Bitcoin coins have locks with more keys?
- Publisher: The Economic Node, an independent research project. Version 1.1, published 2026-12-22, updated 2026-12-28.
- Research question: From 2013 to December 17, 2025, how did the share of single-coin spends on Bitcoin showing a multisig pattern differ by the coin's size in bitcoin, did it rise from the smallest size band to 0.1–1 bitcoin, did it rise further above that, and does the pattern hold when coins are grouped by dollar value?
- Finding in one sentence: On Bitcoin, mid-sized coins spent alone showed a lock naming several keys over four times as often as tiny ones in 2017–25; some may be hidden.
- Short answer: From 2017 to 2025, mid-sized Bitcoin coins spent alone showed a lock naming several keys over four times as often as tiny ones. Some locks on a newer coin type may be hidden.
- Research outcome: Consistent across eras
- Claim type: descriptive
- Population: Every input of every non-coinbase transaction outside the 1-in-100 discovery sample (about 99 in 100 transactions), 2013-01-01 to 2025-12-17; primary population: single-input spends
- Period: 2013-01-01 to 2025-12-17
- Measurement: Inputs of single-input transactions (spends of one coin), by coin size band and period
- What it does not show: A coin's size is not anyone's wealth, and its lock is not a measure of how safe it was.
- What it adds to earlier work (as stated by the study): In the work we read, we found no comparison of multisig patterns across amount bands that allows for the newer hidden format.
- Key number: Four times: mid vs tiny. On Bitcoin, mid-sized coins spent alone showed a lock naming several keys over four times as often as tiny ones in 2017–25; some may be hidden.

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test PF96 H1]: Single-coin spends of 0.1–1 bitcoin showed multisig locks 4.23 times as often as coins under 0.01 bitcoin in 2017–19 (95% interval 3.43 to 5.01), 5.78 in 2020–22 (5.22 to 6.34) and 23.66 in 2023–25 (19.96 to 28.40); the 2023–25 result does not survive the Taproot what-if. (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#finding-F1)
- F2 [confirmatory; observation; qualified; test PF96 H2]: Grouped by bitcoin size, bands above 0.1–1 bitcoin showed no rise of 50% or more in 2017–19, 2020–22 or 2023–25 (2013–16 was not settled); grouped by dollar value, the share kept rising in 2020–25. (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#finding-F2)
- F3 [confirmatory; observation; supported; test PF96 descriptive (secondary)]: The visible share fell at every size from 2017–19 to 2023–25, steepest in relative terms for coins under 0.01 bitcoin (5.0% to 0.5%); this is not a measured fall in multisig use. (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#finding-F3)

## Limitations (state them when they change the reading)

- A newer coin type can hide a several-key lock, so the true share may be higher.
- We read the lock's setup, not the keys that signed, and we may miss one kind of lock.
- Grouped by size in bitcoin, bigger coins showed no big further rise. Grouped by dollar value, the picture differs, so we report both.
- Coins are not people. A coin is not someone's savings, and a spend is not a purchase, so services and wallets could explain the pattern.
- Taproot can make a multisig spend look like a one-key spend. In a what-if where every one-key Taproot spend hid a lock, the 2023–25 climb from tiny coins reverses as a point estimate (not a statistical reversal); for 2017–22 the what-if leaves it in place.
- The classifier reads each lock's written pattern, not how many keys actually signed; it also counts 1-of-n patterns and misses one Taproot script form.
- Only coins spent in the period are in the data; coins that never move are not counted.
- Evidence class C: exploration saw a 1-in-100 sample of every year, so the held-out run is sampling validation, not a test on later years.
- The 100 bitcoin or more band has few spends; its single figures carry little weight.
- Seed deviation: the frozen code seeded each era with 20261219 + k; a rerun with the protocol seed changed no label or point estimate.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- After a well-publicized Bitcoin theft or wallet flaw, do more coins of a given size get moved into multisig locks, and does the change last? (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#q-multisig-after-thefts)
- How much of the size pattern in Bitcoin multisig locks comes from exchanges and other services that hold coins for many people? (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#q-multisig-services-share)

## Measures (the study's definitions)

- Revealed multisig share by coin size: For each period and coin-size band: the share of inputs of single-input (one-coin) transactions whose revealed spending script is classified as multisig (2-of-2, 2-of-3 or other m-of-n patterns) by the frozen spend classifier. Bands by the input's value in bitcoin: under 0.01, 0.01–0.1, 0.1–1, 1–10, 10–100, 100+. Count-weighted. (https://theeconomicnode.com/methods/measures/#revealed-multisig-share-by-coin-size)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#s-what-this-means-for-you)
- Chart: "Few tiny Bitcoin coins spent alone showed a lock naming several keys. Percent of Bitcoin coins spent alone that showed a lock naming several keys, by coin size" (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#chart-gap)
- Section: The surprising part (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#s-the-surprising-part)
- Chart: "Up to $100,000, Bitcoin coins worth more dollars more often showed several-key locks in 2020–25. Of every 100 Bitcoin coins spent alone, how many showed a lock naming several keys, by the coin's dollar value" (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#chart-dollars)
- Section: The strongest counterargument (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#s-the-strongest-counterargument)
- Section: How we measured, in short (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#s-how-we-measured-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#s-questions)
- Section: See how our studies connect.

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#findings)
- Section: Data source and extraction (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#data-source)
- Section: Definitions and full results
- Table: table under "Definitions and full results" (columns: Coin size (bitcoin), 2013–16, 2017–19, 2020–22, 2023–25)
- Table: table under "Definitions and full results" (columns: Coin size (bitcoin), 2013–16, 2017–19, 2020–22, 2023–25)
- Table: table under "Definitions and full results" (columns: Period, Under 0.01, 0.1–1, Difference, percentage points (95% interval), Ratio (95% interval), Label)
- Table: table under "Definitions and full results" (columns: Period, 1–10 vs 0.1–1 (simultaneous 95% interval), 10–100 vs 0.1–1 (simultaneous 95% interval), 100+ vs 0.1–1 (simultaneous 95% interval), Label)
- Table: table under "Definitions and full results" (columns: Coin size (bitcoin), 2020–22: 2-of-2, 2020–22: 2-of-3, 2020–22: other)
- Table: table under "Definitions and full results" (columns: Check (decides nothing), 2013–16, 2017–19, 2020–22, 2023–25)
- Section: What was fixed before the run
- Section: What we counted (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#how-we-measured)
- Section: Multisig locks showed more than four times as often on coins of 0.1 to 1 bitcoin
- Section: Bigger coins showed no big further climb
- Chart: "From 2017 to 2025, tiny Bitcoin coins spent alone showed a lock naming several keys least often. Percent of Bitcoin coins spent alone that showed a lock naming several keys, by coin size" (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#chart-bands)
- Section: Grouped by dollar value, the climb carried on to $10,000–100,000 in 2020–25
- Section: A newer format hides some locks, most of all in 2023–25
- Chart: "A newer format could hide several-key locks on small Bitcoin coins in 2023–25. Percent of Bitcoin coins spent alone that showed a lock naming several keys, by coin size" (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#chart-taproot)
- Section: The visible share of multisig locks fell over time
- Section: Spends of several coins at once look different
- Section: What it means
- Section: How sure are we?
- Section: What we can't tell (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#limits)
- Section: The article's short wording, in full (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#article-in-full)
- Section: What this adds to earlier work (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#what-this-adds)
- Table: table under "What this adds to earlier work" (columns: Source, Data and period, What it found, How this study compares)

Layer 3: research materials (collapsed on the page):
- Section: Data and code (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#data-and-code)
- Section: What was set in advance (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#set-in-advance)
- Section: How this was checked (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#how-checked)
- Table: table under "How this was checked"
- Section: Measures used (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/protocol/protocol.md, timestamped 2026-12-19T01:07Z
- outputs/bands.csv: https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/outputs/bands.csv
- outputs/dollars.csv: https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/outputs/dollars.csv
- outputs/taproot.csv: https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/outputs/taproot.csv
- Facts file (machine-readable): https://theeconomicnode.com/data/bitcoin-do-bigger-coins-more-often-show-multisig-locks/facts.json
- Data (CC0): https://theeconomicnode.com/data/bitcoin-do-bigger-coins-more-often-show-multisig-locks/v1/index.json
- Every file in the study package: https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/materials/

## Citing

The Economic Node (2026). Do bigger Bitcoin coins have locks with more keys? (version 1.1). https://theeconomicnode.com/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/ https://doi.org/10.5281/zenodo.25706040

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.1 of the study; if the page shows a newer version, the page wins.

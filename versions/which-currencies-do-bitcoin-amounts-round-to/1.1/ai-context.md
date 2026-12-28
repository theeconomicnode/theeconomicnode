# AI context: "Do Bitcoin amounts match round dollar figures, like $50?" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/

## Say it like this

- Finding: Under $10,000, Bitcoin amounts since 2020 land on round dollar figures more than on amounts beside them; round euro, yen, pound and yuan figures are far less common.
- Keep with it: In Bitcoin's record, round dollar amounts are a clue, not proof: not who set them, where anyone lives, or whether software chose the dollar.

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; for every study published so far, the data had already been explored; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: Do Bitcoin amounts match round dollar figures, like $50?
- Publisher: The Economic Node, an independent research project. Version 1.1, published 2026-12-19.
- Research question: Which national currencies leave round-number signatures in Bitcoin output amounts, 2020 to November 2026, measured against chance and against placebo currencies, and how does the dollar's signature vary with the size of the amount?
- Finding in one sentence: Under $10,000, Bitcoin amounts since 2020 land on round dollar figures more than on amounts beside them; round euro, yen, pound and yuan figures are far less common.
- Short answer: Round dollar figures were far more common than round euro, yen, pound or yuan figures. The dollar gap was about 2.7 in every 100 amounts. This shows amounts, not reasons.
- Research outcome: Confirmed: dollar-led, concentrated in small amounts
- Claim type: descriptive
- Population: every transaction in blocks 610,000 to 979,414 outside the 1-in-100 discovery sample (1,005,929,363 in range, 995,869,608 read); numerators binned by the round amount's dollar value, denominators by each output's own dollar value
- Period: 2020-01-01 to 2026-11-30 (2,526 days, 83 months)
- Measurement: transaction outputs of 1,000 sats or more (not OP_RETURN); net excess, in percentage points of eligible outputs, within ±1% (log-symmetric) of round amounts (1, 2, 2.5 or 5 times a power of ten) in a currency at the day's close and ECB rate, against a mask-aware baseline from the 3–5% bands
- What it does not show: These are amounts. We cannot tell who chose them.
- What it adds to earlier work (as stated by the study): Among the work we reviewed, we found no test of round amounts in several national currencies, at daily exchange rates, on Bitcoin amounts, with invented comparison exchange rates; this study adds one for 2020 to 2026, separating each currency from dollar-round amounts.
- Key number: 2.7%. We found the dollar, clearly: out of every 100 amounts under $10,000, about 2.7 more sat on a round dollar figure, like $50, than the amounts just above and below it would give.

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test P006 H1 (frozen Dec 10, 2026)]: Under $10,000, 2020 to November 2026, the round-dollar excess was 2.72 percentage points of outputs (95% interval 2.57 to 2.88). (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#finding-F1)
- F2 [confirmatory; observation; supported; test P006 H2]: The dollar excess exceeded the signed sum of the euro, yen, pound and yuan excesses by 2.48 points (2.27 to 2.68); the euro was 0.22 (pooled, including the uninterpretable 2020–22), the yuan 0.06, the yen 0.00 and the pound −0.04. (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#finding-F2)
- F3 [confirmatory; observation; supported; test P006 H3]: The dollar excess was 2.81% for round amounts under $3,000 and 0.04% from $30,000 up (difference 2.77 points, 2.59 to 2.94); the two are rates within their size bins. (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#finding-F3)
- F5 [exploratory; observation; supported; test bin counts from the daily aggregates; not one of the tests set in advance]: Descriptive: 97% of the dollar's near-minus-expected count (55.4 of 57.1 million) is in the under-$3,000 bin; this is a share of the aggregate estimated excess, not a rate and not a count of identifiable outputs. (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#finding-F5)
- N1 [confirmatory; classification; supported; test P006 decision rule (Holm 5%)]: Research outcome: confirmed (H1, H2 and H3 pass, Holm 5%). (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#finding-N1)
- F4 [confirmatory; observation; supported; test P006 pre-specified secondary (signature rule, 16 placebo rates); descriptive, no correction for multiple cells, not one of the three tests that set the outcome]: Descriptive secondary: the euro under $10,000 in 2023–26 was 0.19 points (0.12 to 0.27), above all 16 placebo currencies and the 0.1-point floor; no yen, pound or yuan cell met the rule. (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#finding-F4)
- I1 [interpretive; interpretation; unresolved; test reading of F1 to F4]: Round dollar amounts are consistent with amounts set in dollars; whether that reflects people's unit of account or the dollar defaults of wallets and payment services is not resolved. (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#finding-I1)

## Limitations (state them when they change the reading)

- These are outputs, not payments or people: change and transfers between one owner's wallets count, and small outputs are not necessarily spending.
- Round in a currency is a clue to the unit an amount may have been set in, not where the sender lives or what they think in; wallet and service defaults may set the unit.
- Chance is estimated from amounts 3–5% from each round number, which assumes amounts are spread smoothly at that scale.
- Conversion at the daily close and stale rates can move amounts into or out of the bands; the error need not be equal across currencies.
- For currencies other than the dollar, outputs near round dollar amounts and multiples of 0.001 BTC are set aside from their counts but not from their denominators, which can move their estimates either way (the net direction is not established), most of all when a rate sits near a round ratio to the dollar. The ranking compares these estimates; it is not a ranking of how much each currency is used.
- Detection power differs by currency and period (about 0.2 to 0.3 percentage points in exploration); non-detection is not proof of absence. Only five currencies and on-chain amounts are covered.
- H2 compares the dollar with the signed sum of four currencies, not each pairwise; H3 compares the extreme size bins only. The euro result for 2023–26 is a descriptive secondary; the euro in 2020–22 is not interpreted because the method leaves a known artefact there.
- Exchange rates are ECB reference rates, carried over weekends and holidays; the protocol's limits line said "no weekend days". A weekdays-only check gives H1 2.54 points and all three tests still pass.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- Do round dollar amounts follow the dollar's exchange-rate swings, for example growing when the dollar strengthens? (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#q-round-dollar-fx-swings)
- How much of the dollar signature comes from payment services that convert dollar invoices into bitcoin? (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#q-dollar-invoice-services-share)

## Measures (the study's definitions)

- Round in a currency, net of chance (mask-aware): For a currency and size bins, the sum over UTC days and round amounts (1, 2, 2.5 or 5 × 10ⁿ units at the day's closing bitcoin price and ECB reference rate) of outputs within ±1% (log-symmetric) of the round amount minus the expected count (outputs in the bands 3–5% either side times the ratio of usable near to background widths), divided by all eligible outputs (at least 1,000 sats, not OP_RETURN) in the same bins. For currencies other than the US dollar, outputs within 5% of a round dollar amount and multiples of 0.001 BTC are set aside first and the bands masked to match. (https://theeconomicnode.com/methods/measures/#round-currency-net-masked)
- Size bin of a round amount (dollars): The dollar value of the round amount at the day's close: under $3,000; $3,000 to $10,000; $10,000 to $30,000; $30,000 or more. Denominators use the same bins applied to each output's own dollar value. (https://theeconomicnode.com/methods/measures/#round-amount-size-bin-usd)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#s-what-this-means-for-you)
- Chart: "Round dollar amounts, like $50, turn up far more than round euro ones. More round amounts than luck would give, by currency, 2023 to Nov 2026" (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#chart-currencies)
- Section: The surprising part (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#s-the-surprising-part)
- Chart: "Round dollar amounts, like $50, were mostly small ones, under $3,000. More round dollar amounts than luck would give, by size of amount, 2020 to Nov 2026" (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#chart-sizes)
- Section: The strongest counterargument (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#s-the-strongest-counterargument)
- Section: How we counted, in short (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#s-how-we-counted-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#s-questions)
- Section: Related research
- Section: Possible connections (untested)

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#findings)
- Section: Definitions
- Section: Data source and extraction (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#data-source)
- Section: What we tested, before looking
- Section: Full results
- Table: table under "Full results" (columns: Test (set in advance), Estimate, points, 95% interval, One-sided p, Holm 5%)
- Section: Each currency by period and size
- Table: table under "Each currency by period and size" (columns: Currency, Period, Size, Excess, points, 95% interval, Range of 16 placebos, Placebos as large, Reading)
- Section: What we checked after the run
- Section: Why round amounts reveal a unit, and how we counted (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#how-we-counted)
- Section: The other four currencies against invented exchange rates (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#made-up-rates)
- Chart: "Round euro amounts stood out more than any of 16 made-up currencies we tried. More round amounts than luck would give, large dots for currencies, small dots for invented rates, 2023 to Nov 2026" (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#chart-placebos)
- Section: The dollar pattern, year by year (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#by-year)
- Chart: "Round dollar amounts, like $50, were common in Bitcoin each year. Amounts at round dollar figures against nearby amounts, by year, 2020 to 2026" (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#chart-years)
- Section: Chart notes in full (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#chart-notes)
- Section: What it means, in full (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#interpretation)
- Section: All six limits (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#limits)
- Section: What changed in our understanding (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#what-changed)
- Section: What survives the alternatives (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#what-survives)
- Table: table under "What survives the alternatives" (columns: Finding, Alternative, Result, What it showed)
- Section: What this adds to earlier work
- Table: table under "What this adds to earlier work" (columns: Source, Data and period, What it found, How this study compares)

Layer 3: research materials (collapsed on the page):
- Section: Data and code (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#data-and-code)
- Section: What was set in advance (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#set-in-advance)
- Section: How this was checked (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#how-checked)
- Table: table under "How this was checked"
- Section: Measures used (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/protocol/protocol.md, timestamped 2026-12-11T01:27Z
- outputs/by_year.csv: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/by_year.csv
- outputs/currencies.csv: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/currencies.csv
- outputs/currencies_2023_26.csv: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/currencies_2023_26.csv
- outputs/placebos_2023_26.csv: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/placebos_2023_26.csv
- outputs/tests.json: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/tests.json
- outputs/usd_by_size.csv: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/usd_by_size.csv
- Facts file (machine-readable): https://theeconomicnode.com/data/which-currencies-do-bitcoin-amounts-round-to/facts.json
- Every file in the study package: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/materials/

## Citing

The Economic Node (2026). Do Bitcoin amounts match round dollar figures, like $50? (version 1.1). https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/ https://doi.org/10.5281/zenodo.25474897

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.1 of the study; if the page shows a newer version, the page wins.

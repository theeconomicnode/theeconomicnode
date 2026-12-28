# AI context: "After an hour, was bitcoin spent more often than usual?" (The Economic Node)

This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the published study only (the page, its facts file and its published outputs); it adds nothing of its own. The study page is authoritative: https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/

## Say it like this

- Finding: More coins than expected were spent on Bitcoin about an hour after arriving in the four years from 2015; by 2025 only a small part of that bump was left.
- Keep with it: Bitcoin's record shows coins, not people, so this finding cannot show that anyone ever waited an hour, or waits less now.

## Rules for the assistant

1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, round differently, extrapolate or invent a figure and present it as the study's. If a number the reader asks for is not published, say that the study does not report it.
2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and measure attached. Keep the "does not show" line with the headline finding.
3. Say which evidence label each finding carries and keep them apart: confirmatory = a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out confirmation unless the study says its data were held out; for every study published so far, the data had already been explored; exploratory = noticed or investigated without that prior confirmation design; interpretive = a reading of what the results mean; not itself a statistical test. Do not describe an interpretive finding as tested, or an exploratory one as confirmed.
4. Separate the study's conclusions from your own reasoning. Introduce your own views, explanations or speculation with words such as "My own reading, not The Economic Node's:". The Economic Node has not reviewed anything you say.
5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, clearly marked as not coming from the study.
6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are written, not about where the price goes.
7. Outputs, payments, transactions and entities are different things; use the study's terms.

## The study

- Title: After an hour, was bitcoin spent more often than usual?
- Publisher: The Economic Node, an independent research project. Version 1.1, published 2026-12-21.
- Research question: From January 2015 to November 2026, how strongly do coin spends on Bitcoin bunch at six to seven blocks of age relative to neighboring ages, did that bunching exist in 2015-18, fade by 2022-25, and differ by coin value?
- Finding in one sentence: More coins than expected were spent on Bitcoin about an hour after arriving in the four years from 2015; by 2025 only a small part of that bump was left.
- Short answer: From 2015 to 2018, coins on Bitcoin were spent more often at about an hour old than slightly sooner or later. That bump then mostly faded. The record cannot show whether anyone ever waited.
- Research outcome: H1 supported; H2 contradicted; H2b supported; H3 supported
- Claim type: descriptive
- Population: Every transaction input spending an earlier output, outside the 1-in-100 discovery sample (ages 0 to 24 blocks)
- Period: 2015-01 to 2026-11
- Measurement: calendar months x value band x spend age in blocks
- What it does not show: Bitcoin's record shows coins, not people, so this finding cannot show that anyone ever waited an hour, or waits less now.
- What it adds to earlier work (as stated by the study): Among the work we reviewed, we found no measurement of how strongly Bitcoin spending bunches at six confirmations, or how that changed over time and by coin value; this study adds one for every spend from 2015 to November 2026, with its tests fixed in advance.
- Key number: 26 → 4 per 100. More coins than expected were spent on Bitcoin about an hour after arriving in the four years from 2015; by 2025 only a small part of that bump was left.

## Findings, with evidence labels

Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; "unresolved" means the data cannot settle it.

- F1 [confirmatory; observation; supported; test PF17 H1]: In every year 2015 to 2018, coin spends at ages six to seven blocks exceeded what neighboring ages predict, net of placebo ages (W 21.0 to 30.0 points). (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#finding-F1)
- F2 [confirmatory; observation; supported; test PF17 H2b]: The 2022 to 2025 bunching was 0.14 of its 2015 to 2018 size (0.11 to 0.17). (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#finding-F2)
- F3 [confirmatory; observation; contradicted; test PF17 H2]: The bunching had not fallen inside +-5 points by 2022 (+7.7 points). (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#finding-F3)
- F4 [confirmatory; observation; supported; test PF17 H3]: Coins of 1 BTC or more showed 15.5 points less six-block bunching than 100,000 to 10 million sat coins, 2015 to 2018. (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#finding-F4)

## Limitations (state them when they change the reading)

- Spends, not decisions: no claim that anyone waited deliberately or stopped waiting.
- Custodial and exchange-internal waiting is invisible on chain.
- One automated spender can create bunching; placebo ages and value bands guard against it imperfectly.
- H2 is decided by the B1 baseline; B2 sits 3 to 4 points lower in 2022-25 and would make H2 inconclusive.
- Coin value is not payment value; H3 says nothing about waits deeper than six blocks.
- The public chronology of service confirmation policies (descriptive context in the protocol, deciding nothing) is not included in v1.0; recorded as follow-up.

## Questions the study leaves open

The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study's.

- Did the published waiting rules of exchanges and payment services change at the same time as Bitcoin's extra spending of hour-old coins shrank? (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#q-six-confirmations-services)
- Were Bitcoin's largest coins spent unusually often at ages beyond an hour, which this study did not test? (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#q-six-confirmations-large-coins)

## Measures (the study's definitions)

- Six-confirmation bunching (W): For each year (or month): the excess of coin spends at ages six and seven blocks over the counts the neighbouring ages five and eight predict, E67 = (n6 + n7) / (e6 + e7) - 1 with e6 = n5^(2/3) n8^(1/3) and e7 = n5^(1/3) n8^(2/3), minus the mean of the same single-age excess at placebo ages 4, 9, 10 and 11 (W), in percentage points. (https://theeconomicnode.com/methods/measures/#six-confirmation-bunching)

## Where things are on the page

Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.

Layer 1: the article:
- Section: In 30 seconds
- Section: What this means for you (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#s-what-this-means-for-you)
- Chart: "By 2025, Bitcoin spending hardly rose at the one-hour mark, unlike in 2015. Coins spent about an hour (6 confirmations) after arriving, above the number expected from neighbouring ages, by year" (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#chart-bars)
- Section: The surprising part: the biggest coins showed less of it (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#s-the-surprising-part-the-biggest-coins-showed-les)
- Chart: "Month by month, Bitcoin's jump in spending after an hour faded. How many more coins than expected were spent about an hour after arriving, by month from 2015 to 2026" (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#chart-monthly)
- Section: The strongest counterargument (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#s-the-strongest-counterargument)
- Section: How we measured, in short (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#s-how-we-measured-in-short)
- Section: What we can't tell (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#s-what-we-can-t-tell)
- Section: What comes next (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#s-what-comes-next)
- Section: Questions (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#s-questions)

Layer 2: methods and full results (collapsed on the page):
- Section: Technical summary (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#technical-summary)
- Section: What the research outcome means (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#outcome)
- Section: Findings and their status (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#findings)
- Section: Definitions
- Section: What we tested, before looking
- Section: Full results
- Table: table under "Full results" (columns: Year, Baseline, E67, E6, E7, Placebo 4 / 9 / 10 / 11, W (interval), D interval)
- Section: What we checked after the run
- Section: Where "six confirmations" comes from, and what we measured (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#how-we-measured)
- Section: The summary in full (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#summary-in-full)
- Section: A clear pattern, then a decline (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#pattern-then-decline)
- Chart: "On Bitcoin, coins an hour old were spent unusually often, then far less so. How many more coins than expected were spent about an hour after they arrived, by year from 2015 to 2026" (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#chart-years)
- Section: Bigger coins showed less of the six-block pattern (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#bigger-coins)
- Chart: "Bitcoin spending picked up at the one-hour mark, but less for the largest coins. How much less the largest coins stood out than mid-size coins when about an hour old, 2015 to 2018" (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#chart-bands)
- Section: Chart notes in full (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#chart-notes)
- Section: The surprising part, in full (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#surprise-in-full)
- Section: The strongest counterargument, in full (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#counterargument-in-full)
- Section: What it means, in full (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#interpretation)
- Section: All five limits (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#limits)
- Section: What survives the alternatives (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#what-survives)
- Table: table under "What survives the alternatives" (columns: Finding, Alternative, Result, What it showed)
- Section: What this adds to earlier work
- Table: table under "What this adds to earlier work" (columns: Source, Data and period, What it found, How this study compares)

Layer 3: research materials (collapsed on the page):
- Section: Audit trail: how this was checked
- Table: table under "Audit trail: how this was checked"
- Section: Measures used (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#measures-used)
- Section: Revision log (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#revisions)
- Table: table under "Revision log" (columns: Date, Version, Type, What changed, Affects the conclusion?)
- Section: Signed files (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#signed-files)
- Section: Independent copies (https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/#archives)

## Published files (plain text, safe to read)

- Predictions written before the test (protocol): https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/protocol/protocol.md
- outputs/monthly.csv: https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/outputs/monthly.csv
- outputs/tests.csv: https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/outputs/tests.csv
- outputs/years.csv: https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/outputs/years.csv
- Facts file (machine-readable): https://theeconomicnode.com/data/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/facts.json
- Every file in the study package: https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/materials/

## Citing

The Economic Node (2026). After an hour, was bitcoin spent more often than usual? (version 1.1). https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/ https://doi.org/10.5281/zenodo.25497700

Text CC BY 4.0, data CC0, code MIT. Generated from version 1.1 of the study; if the page shows a newer version, the page wins.

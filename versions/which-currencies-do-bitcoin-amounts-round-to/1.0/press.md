# Dollars, euros or yen: which shows up most in Bitcoin?: reuse package

Study by The Economic Node, version 1.0, published 2026-12-19.

## The finding

About 2.7 in every 100 Bitcoin amounts under $10,000 are round in US dollars beyond chance, mostly under $3,000; the euro, yuan, yen and pound leave little or no trace.

## The chart

![Bitcoin amounts round in each currency: horizontal bar chart of the extra share of outputs on round amounts under $10,000, 2023 to November 2026: US dollar 2.57%, euro 0.19%, yuan 0.15%, yen −0.01%, pound −0.09% (no excess).](https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/currencies-2023-26.svg)

Under $10,000, 2023 to November 2026, round US dollar amounts show an excess in Bitcoin outputs, beyond chance, about 13 times the euro's; the yuan's is within the range of made-up exchange rates and the yen and pound show none.

Embeddable version with credit and source: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/currencies-2023-26.svg (snippet: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/currencies-2023-26-embed.txt)

## What it means

The question: Which national currencies leave round-number signatures in Bitcoin output amounts, 2020 to November 2026, measured against chance and against placebo currencies, and how does the dollar's signature vary with the size of the amount?

Mostly the US dollar. Under $10,000, about 2.7 in every 100 amounts were round in dollars beyond chance, far more than in the euro, yuan, yen or pound, and almost all were under $3,000. The euro shows a faint pattern in 2023 to 2026; no yen, pound or yuan pattern was found.

## What it doesn't show

Round dollar amounts are a clue to the unit an amount was set in, not proof. They don't show where the sender lives, what they think in, or whether a person or software chose the dollar.

## What was measured

unit: transaction outputs of 1,000 sats or more (not OP_RETURN); net excess, in percentage points of eligible outputs, within ±1% (log-symmetric) of round amounts (1, 2, 2.5 or 5 times a power of ten) in a currency at the day's close and ECB rate, against a mask-aware baseline from the 3–5% bands; population: every transaction in blocks 610,000 to 979,414 outside the 1-in-100 discovery sample (1,005,929,363 in range, 995,869,608 read); numerators binned by the round amount's dollar value, denominators by each output's own dollar value; period: 2020-01-01 to 2026-11-30 (2,526 days, 83 months).

## The study and its data

- Full study, with methods and every limitation: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/
- Code: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/code/rebuild.py
- Protocol, timestamped before the test: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/protocol/protocol.md

## Embed the finding

A static card of the key number, with its caveat and credit (version 1.0; it never changes):

- Image: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/finding-v1.0.svg
- HTML snippet: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/finding-v1.0-embed.txt

## Badge for a repository that uses this data

Markdown:

    [![Data: The Economic Node](https://theeconomicnode.com/badge/which-currencies-do-bitcoin-amounts-round-to-v1.0.svg)](https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/)

HTML:

    <a href="https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/"><img src="https://theeconomicnode.com/badge/which-currencies-do-bitcoin-amounts-round-to-v1.0.svg" alt="Data: The Economic Node" height="20"></a>

## Reuse and credit

Text and charts: CC BY 4.0. Data: CC0 1.0. Code: MIT. Quote, republish, teach or adapt freely with credit.

Suggested credit: The Economic Node (2026). Dollars, euros or yen: which shows up most in Bitcoin? (version 1.0). https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/ https://doi.org/10.5281/zenodo.25417745

Please keep the "what this does not show" line with the finding, and link the full study.

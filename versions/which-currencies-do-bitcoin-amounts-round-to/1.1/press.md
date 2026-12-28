# Do Bitcoin amounts match round dollar figures, like $50?: reuse package

Study by The Economic Node, version 1.1, published 2026-12-19.

## The finding

Under $10,000, Bitcoin amounts since 2020 land on round dollar figures more than on amounts beside them; round euro, yen, pound and yuan figures are far less common.

## The chart

![Bar chart, 2023 to November 2026. Round dollar amounts ran 2.57 in every 100 above nearby amounts, euro 0.19, yuan 0.15 (too small to be sure), yen −0.01 and pound −0.09, meaning no extra at all. Bitcoin amounts under $10,000 only.](https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/outputs/currencies-2023-26.svg)

Since 2023, the dollar's extra round amounts in Bitcoin were about 13 times the euro's, and the yen and pound had no extra round amounts at all.

Embeddable version with credit and source: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/currencies-2023-26.svg (snippet: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/currencies-2023-26-embed.txt)

## What it means

The question: Which national currencies leave round-number signatures in Bitcoin output amounts, 2020 to November 2026, measured against chance and against placebo currencies, and how does the dollar's signature vary with the size of the amount?

Round dollar figures were far more common than round euro, yen, pound or yuan figures. The dollar gap was about 2.7 in every 100 amounts. This shows amounts, not reasons.

## What it doesn't show

These are amounts. We cannot tell who chose them.

## What was measured

unit: transaction outputs of 1,000 sats or more (not OP_RETURN); net excess, in percentage points of eligible outputs, within ±1% (log-symmetric) of round amounts (1, 2, 2.5 or 5 times a power of ten) in a currency at the day's close and ECB rate, against a mask-aware baseline from the 3–5% bands; population: every transaction in blocks 610,000 to 979,414 outside the 1-in-100 discovery sample (1,005,929,363 in range, 995,869,608 read); numerators binned by the round amount's dollar value, denominators by each output's own dollar value; period: 2020-01-01 to 2026-11-30 (2,526 days, 83 months).

## The study and its data

- Full study, with methods and every limitation: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/
- Code: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/code/rebuild.py
- Protocol, timestamped before the test: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/protocol/protocol.md

## Embed the finding

A static card of the key number, with its caveat and credit (version 1.1; it never changes):

- Image: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/finding-v1.1.svg
- HTML snippet: https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/embed/finding-v1.1-embed.txt

## Badge for a repository that uses this data

Markdown:

    [![Data: The Economic Node](https://theeconomicnode.com/badge/which-currencies-do-bitcoin-amounts-round-to-v1.1.svg)](https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/)

HTML:

    <a href="https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/"><img src="https://theeconomicnode.com/badge/which-currencies-do-bitcoin-amounts-round-to-v1.1.svg" alt="Data: The Economic Node" height="20"></a>

## Reuse and credit

Text and charts: CC BY 4.0. Data: CC0 1.0. Code: MIT. Quote, republish, teach or adapt freely with credit.

Suggested credit: The Economic Node (2026). Do Bitcoin amounts match round dollar figures, like $50? (version 1.1). https://theeconomicnode.com/research/which-currencies-do-bitcoin-amounts-round-to/ https://doi.org/10.5281/zenodo.25474897

Please keep the "what this does not show" line with the finding, and link the full study.

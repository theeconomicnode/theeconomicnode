# Bitcoin sometimes ran slow. Did its fees go up when it did?: reuse package

Study by The Economic Node, version 1.1, published 2026-12-15.

## The finding

From 2016 to 2024, slower blocks went with higher fees, and the lowest fees rose the most.

## The chart

![Bitcoin block supply and fee rates: bar chart of how much higher the fee rate was in two-week periods with 10% fewer blocks a day, 2016 to 2024, each with its 95% interval: cheap end +79% (46% to 104%), middle, the typical fee rate, +36% (21% to 46%), dear end +16% (8% to 24%).](https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/outputs/ends.svg)

With 10% fewer Bitcoin blocks a day, the typical fee rate was about 36% higher

Embeddable version with credit and source: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/embed/ends.svg (snippet: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/embed/ends-embed.txt)

## What it means

The question: Between consecutive Bitcoin difficulty periods in 2016–2024, how does the change in block-space fee rates (10th, 50th and 90th percentiles) relate to the change in blocks per day, controlling for the bitcoin price return, and does the response strengthen with block fullness or with mining-pool concentration as a capacity-restriction explanation predicts?

From 2016 to 2024, when blocks (Bitcoin's batches of transactions) came a tenth less often, the typical fee for getting included was about a third higher. We could not settle why.

## What it doesn't show

We cannot show that no miners hold space back. If one group did, these totals might not show it.

## What was measured

unit: complete 2,016-block difficulty periods; blocks per day; period median of each block's 10th, 50th and 90th percentile fee rate (sats per virtual byte, all transactions); consecutive-period log changes; population: every complete difficulty period from block 1 to 979,892; 241 consecutive-period pairs in 2016–2024; 26 pairs in 2025–26 reported descriptively; period: 2016–2024 (test window); 2025–26 descriptive (fee floor).

## The study and its data

- Full study, with methods and every limitation: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/
- Data (CC0 1.0): https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/data/periods020.csv
- Code: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/code/rebuild.py
- Protocol, timestamped before the test: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/protocol/protocol.md

## Embed the finding

A static card of the key number, with its caveat and credit (version 1.1; it never changes):

- Image: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/embed/finding-v1.1.svg
- HTML snippet: https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/embed/finding-v1.1-embed.txt

## Badge for a repository that uses this data

Markdown:

    [![Data: The Economic Node](https://theeconomicnode.com/badge/when-bitcoin-blocks-come-slower-fees-rise-v1.1.svg)](https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/)

HTML:

    <a href="https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/"><img src="https://theeconomicnode.com/badge/when-bitcoin-blocks-come-slower-fees-rise-v1.1.svg" alt="Data: The Economic Node" height="20"></a>

Facts file (the finding, population, period, measure and caveat, word for word): https://theeconomicnode.com/data/when-bitcoin-blocks-come-slower-fees-rise/facts.json

## Reuse and credit

Text and charts: CC BY 4.0. Data: CC0 1.0. Code: MIT. Quote, republish, teach or adapt freely with credit.

Suggested credit: The Economic Node (2026). Bitcoin sometimes ran slow. Did its fees go up when it did? (version 1.1). https://theeconomicnode.com/research/when-bitcoin-blocks-come-slower-fees-rise/ https://doi.org/10.5281/zenodo.25473541

Please keep the "what this does not show" line with the finding, and link the full study.

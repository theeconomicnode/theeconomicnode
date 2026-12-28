# Bitcoin's miners could slow it down together. Did they?: reuse package

Study by The Economic Node, version 1.1, published 2026-12-17.

## The finding

In 235 of Bitcoin's two-week periods, the network-wide average showed no pattern in block times, or in the times written on blocks, big enough to matter.

## The chart

![Blocks (Bitcoin's batches of payments) slowed a little at the end of each two-week period: on average, day 14 ran 1.4% slower than usual, the slowest of the 14 days. The dashed line only gives a sense of size.](https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/outputs/phase.svg)

Averaged over the tested periods, Bitcoin's blocks ran 1.4% slower than usual on each two-week period's last day. The dashed 5% line is for scale.

Embeddable version with credit and source: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/phase.svg (snippet: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/phase-embed.txt)

## What it means

The question: In the 235 even-numbered Bitcoin difficulty periods 16 to 484 (December 30, 2009 to November 27, 2026), do blocks come measurably slower on the last day before a difficulty reset than the trend predicts, and is the last block's timestamp pushed forward, by at least the smallest economically meaningful amounts set in advance (5% slower; 600 seconds)?

Bitcoin resets its mining pace every two weeks. In 235 of these stretches, we found no slowdown or late timestamps big enough to matter, on average.

## What it doesn't show

It cannot rule out one miner or group of miners acting alone. It also cannot rule out effects smaller than the size we decided in advance would matter.

## What was measured

unit: difficulty periods (2,016 blocks); block header times; population: Even-numbered difficulty periods 16 to 484 (235 periods, blocks 32,256 to 977,759, closed by block 977,760; December 30, 2009 to November 27, 2026); odd periods used for exploration; period: 2009-12-30 to 2026-12-12 (difficulty periods 16 to 485).

## The study and its data

- Full study, with methods and every limitation: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/
- Data (CC0 1.0): https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/data/periods-f19.csv
- Code: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/code/rebuild.py
- Protocol, timestamped before the test: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/protocol/protocol.md

## Embed the finding

A static card of the key number, with its caveat and credit (version 1.1; it never changes):

- Image: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/finding-v1.1.svg
- HTML snippet: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/finding-v1.1-embed.txt

## Badge for a repository that uses this data

Markdown:

    [![Data: The Economic Node](https://theeconomicnode.com/badge/no-sign-of-miners-gaming-bitcoins-difficulty-clock-v1.1.svg)](https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/)

HTML:

    <a href="https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/"><img src="https://theeconomicnode.com/badge/no-sign-of-miners-gaming-bitcoins-difficulty-clock-v1.1.svg" alt="Data: The Economic Node" height="20"></a>

Facts file (the finding, population, period, measure and caveat, word for word): https://theeconomicnode.com/data/no-sign-of-miners-gaming-bitcoins-difficulty-clock/facts.json

## Reuse and credit

Text and charts: CC BY 4.0. Data: CC0 1.0. Code: MIT. Quote, republish, teach or adapt freely with credit.

Suggested credit: The Economic Node (2026). Bitcoin's miners could slow it down together. Did they? (version 1.1). https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/ https://doi.org/10.5281/zenodo.25475286

Please keep the "what this does not show" line with the finding, and link the full study.

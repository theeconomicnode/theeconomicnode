# Is anyone cheating Bitcoin's rules to earn more? We checked: reuse package

Study by The Economic Node, version 1.0, published 2026-12-17.

## The finding

In 235 two-week periods since 2009, we found no sign miners together made the next period's mining easier: blocks did not meaningfully slow, and recorded times were barely pushed.

## The chart

![Bitcoin difficulty resets: line chart of how much slower or faster each of the 14 days of a difficulty period came than the period trend, averaged over 235 periods: day 1 +1.2%, day 2 -0.3%, day 3 -0.1%, day 4 +1.0%, day 5 -0.4%, day 6 -0.7%, day 7 -0.6%, day 8 -0.4%, day 9 -0.5%, day 10 +0.0%, day 11 -0.1%, day 12 +0.1%, day 13 -0.3%, day 14 +1.4%. A dashed line marks 5% slower.](https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/outputs/phase.svg)

Across 235 two-week periods since 2009, Bitcoin blocks came at an even pace on every day of the period, within about 1.5% of its trend, the last day before a difficulty reset included.

Embeddable version with credit and source: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/phase.svg (snippet: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/phase-embed.txt)

## What it means

The question: Across Bitcoin difficulty periods 16 to 485 (December 30, 2009 to December 12, 2026), do blocks come measurably slower on the last day before a difficulty reset than the trend predicts, and is the last block's timestamp pushed forward, by at least the smallest economically meaningful amounts set in advance (5% slower; 600 seconds)?

No economically meaningful, systematic coordination: the last day before a reset was 1.6% slower than trend (95% interval −0.7% to +3.9%, bar 5%), and the last timestamp 74 s later than expected (18 to 132 s, bar 600 s).

## What it doesn't show

It cannot rule out isolated manipulation by one miner or pool, or effects below the bars we set in advance.

## What was measured

unit: difficulty periods (2,016 blocks); block header times; population: Even-numbered difficulty periods 16 to 484 (235 periods, blocks 32,256 to 979,776); odd periods used for exploration; period: 2009-12-30 to 2026-12-12 (difficulty periods 16 to 485).

## The study and its data

- Full study, with methods and every limitation: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/
- Data (CC0 1.0): https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/data/periods-f19.csv
- Code: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/code/rebuild.py
- Protocol, timestamped before the test: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/protocol/protocol.md

## Embed the finding

A static card of the key number, with its caveat and credit (version 1.0; it never changes):

- Image: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/finding-v1.0.svg
- HTML snippet: https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/embed/finding-v1.0-embed.txt

## Badge for a repository that uses this data

Markdown:

    [![Data: The Economic Node](https://theeconomicnode.com/badge/no-sign-of-miners-gaming-bitcoins-difficulty-clock-v1.0.svg)](https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/)

HTML:

    <a href="https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/"><img src="https://theeconomicnode.com/badge/no-sign-of-miners-gaming-bitcoins-difficulty-clock-v1.0.svg" alt="Data: The Economic Node" height="20"></a>

Facts file (the finding, population, period, measure and caveat, word for word): https://theeconomicnode.com/data/no-sign-of-miners-gaming-bitcoins-difficulty-clock/facts.json

## Reuse and credit

Text and charts: CC BY 4.0. Data: CC0 1.0. Code: MIT. Quote, republish, teach or adapt freely with credit.

Suggested credit: The Economic Node (2026). Is anyone cheating Bitcoin's rules to earn more? We checked (version 1.0). https://theeconomicnode.com/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/ https://doi.org/10.5281/zenodo.25328529

Please keep the "what this does not show" line with the finding, and link the full study.

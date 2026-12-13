# Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed: reuse package

Study by The Economic Node, version 2.1, published 2026-12-13.

## The finding

Small bitcoin coins from 1,000 sats to under 0.01 BTC are spent more often than coins of the same age were in 2013–16; bitcoin as a whole is spent less often than it used to be, but we cannot yet say how much of that is simply because the coins are older.

## The chart

![Line chart of the count residual by coin size, 2014 to 2026: coins under 0.01 BTC above zero from 2018, about +0.18 in 2023–25; larger coins near or below zero.](https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/outputs/count.svg)

Small coins are spent more often than coins of the same age used to be

Embeddable version with credit and source: https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/embed/count.svg (snippet: https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/embed/count-embed.txt)

## What it means

The question: For Bitcoin's existing stock of outputs at each quarter start, how much of the fall in value-weighted spending velocity between 2016–17 and 2023–25 does the changing age mix predict at 2013–16 age-specific rates, does velocity at a fixed age mix fall materially, and are outputs of a given age spent more often by count, concentrated in outputs under 0.01 BTC?

Small coins, yes: of coins existing at a quarter's start (1,000 sats or more), those under 0.01 BTC were spent more often in 2023–25 than same-age coins in 2013–16, about one extra spend a year per five or six. Spending from existing bitcoin slowed; how much is ageing is open.

## What this does not show

Ours follows only the coins that exist at the start of each three-month period and leaves out coins created during it.

## What was measured

unit: transaction outputs of 1,000 sats or more existing at each calendar-quarter start; value-weighted (sats) and count-weighted spending velocity per year; age bands from creation; size classes under 0.01 BTC, 0.01 to under 1 BTC, 1 BTC or more; population: every output created from block 0 to 979,718 (December 11, 2026), stock rebuilt from genesis at each quarter start with creation bins split exactly at quarter starts; outputs created during a quarter excluded from that quarter; period: quarters 2012 to 2026; base 2013–16; early window 2016–17; late window 2023–25; 2020–22 reported; 2026 to December 11 descriptive.

## The study and its data

- Full study, with methods and every limitation: https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/
- Data (CC0 1.0): https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/data/quarter_age_size.csv
- Data (CC0 1.0): https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/data/quarter_age_size_loader_corrected.csv
- Code: https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/code/rebuild.py
- Protocol, timestamped before the test: https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/protocol/protocol.md

## Embed the finding

A static card of the key number, with its caveat and credit (version 2.1; it never changes):

- Image: https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/embed/finding-v2.1.svg
- HTML snippet: https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/embed/finding-v2.1-embed.txt

## Badge for a repository that uses this data

Markdown:

    [![Data: The Economic Node](https://theeconomicnode.com/badge/small-bitcoin-coins-are-spent-more-often-v2.1.svg)](https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/)

HTML:

    <a href="https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/"><img src="https://theeconomicnode.com/badge/small-bitcoin-coins-are-spent-more-often-v2.1.svg" alt="Data: The Economic Node" height="20"></a>

Facts file (the finding, population, period, measure and caveat, word for word): https://theeconomicnode.com/data/small-bitcoin-coins-are-spent-more-often/facts.json

## Reuse and credit

Text and charts: CC BY 4.0. Data: CC0 1.0. Code: MIT. Quote, republish, teach or adapt freely with credit.

Suggested credit: The Economic Node (2026). Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed (version 2.1). https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/

Please keep the "what this does not show" line with the finding, and link the full study.

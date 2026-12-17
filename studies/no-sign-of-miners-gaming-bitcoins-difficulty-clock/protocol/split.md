# F19 "Do miners work around the difficulty clock?": data split (written before any F19 look at the data)

Dec 14, 2026, 21:2xZ. Founder approved fast-tracking F19 (21:20Z).

Data: data/p020/blockstats-979892/blocks.csv.gz (every block 1-979,892: height, header time, median time past,
fees, pool tag), collected for #20 by collect020.py/combine020.py (hashes in its RUN.json). #20's frozen analysis
opened this file for fee and block-supply tests; nothing about position inside a difficulty period was examined.

Difficulty period (epoch) e = height // 2016; complete periods 0-485 (period 486 is incomplete and unused).

- EXPLORATION half: odd-numbered periods only (e = 1, 3, 5, ...). Exploration code reads only those periods.
- CONFIRMATION half: even-numbered periods (e = 0, 2, 4, ...), opened once, by the frozen F19 code only.

Neighbouring blocks across a period boundary (the last block of period e and the first block of e+1) belong to
period e for the boundary-timestamp measure, so the halves do not share a boundary.

# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f49e875d009c13145fc71327621d88d7850ed2a7581e285d73f0b945845ebccb`; 14033 tokens in, 5737 out; about $0.09.

Segments reviewed this round: [137, 298, 317, 358, 361, 366, 380, 425, 429, 453] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between the amount of bitcoin moved and the rate at which it moved, as well as the limits on what the records can establish.

## Findings

- **F1** (major, segment 137): “创建时为 10,000 BTC 及以上的币的界限” can make the bounds sound like the cutoff defining the coin group. The English first identifies the group by its value at creation, then says where the bounds for that group came from.  
  Proposed fix: 针对创建时金额为 10,000 BTC 或以上的币，相关界限来自另一次全链扫描（至区块 979,718）。该扫描将创建时间归入相应的 1,000 区块区间，将花费时间记到月份。
- **F2** (major, segment 317): “资金周转率” reads as a financial-accounting ratio. In this passage, “velocity” refers to how fast coins circulate on the blockchains studied.  
  Proposed fix: 在通过聚类识别出的主体中，较富有的主体的币流转得更快。
- **F3** (major, segment 361): In this standalone alt text, “花费（即移出）” does not say that the bitcoin was moved on the chain and can suggest it was taken out of the system. “图中比较的是一份份独立记录的比特币” also makes it sound as though the bars compare individual coins rather than periods.  
  Proposed fix: 三根柱比较三个时期。2020–22 年，大额币被花费（即在比特币链上转移）所涉及的比特币总量中，一半以上来自金额最大的那一档；另外两个时期的比例低得多。这里说的币是一份份单独记录的比特币，不是人。
- **F4** (major, segment 366): In this standalone alt text, “花费（即移出）” does not say that the bitcoin was moved on the chain and can suggest it was taken out of the system. “图中比较的是一份份独立记录的比特币” also makes it sound as though the bars compare individual coins rather than periods.  
  Proposed fix: 三根柱比较三个时期。2020–22 年，大额币被花费（即在比特币链上转移）所涉及的比特币总量中，一半以上来自金额最大的那一档；另外两个时期的比例低得多。这里说的币是一份份单独记录的比特币，不是人。
- **F5** (critical, segment 380): “无法为降幅设定下限” sounds like the researchers could not choose a lower threshold, rather than that the records cannot establish a lower bound. “有些币所含的比特币在几小时内就再次移动” also shifts the observed event from coins being re-spent to the bitcoin they contain moving again.  
  Proposed fix: 我们的记录也无法确定降幅的下限。有些币在几小时内就再次被花费，而记录的时间精度只有周和月，因此很难据此确定这些币所含的比特币存量。
- **F6** (major, segment 380): “全部大额币所花费的比特币” makes the coins the agents doing the spending. The statistic concerns bitcoin spent from coins in the 100 BTC or more group.  
  Proposed fix: 所以，从 100 BTC 及以上的币中花费的比特币，有一半以上来自这些超大额币，但数据不足以认定它们占该时期花费率的至少一半。
- **F7** (critical, segment 425): “持有的币枚数较多” commits to a count of separate coins. The English “holding more coins” is ambiguous between count and amount, and the related description in segment 317 refers to wealth, not a count of coins.  
  Proposed fix: 在估算得出的实体中，持币较多的实体转移这些币的速度较快。
- **F8** (critical, segment 425): “审视比特币的整个历史” implies complete coverage of Bitcoin's history. “Across its history” describes a view across historical periods without explicitly claiming complete coverage; the measurement period stated in segment 429 is 2014 to 2025.  
  Proposed fix: 那项研究关注的是持有者，而不是币的金额大小；我们的研究则从币的金额大小这一角度，考察比特币历史上的不同时期。
- **F9** (critical, segment 429): “在我们审阅的研究中” limits the search to studies, while “the work we reviewed” is broader. “以每档花费的比特币量除以该档币所含的比特币量” also adds an exact calculation where the English only specifies that spending is measured relative to the amount of bitcoin in each size group.  
  Proposed fix: 在我们查阅的资料中，没有发现针对 2014 至 2025 年各金额档的这类测量：相对于每档币所含的比特币量，这些币被花费的速率有多高。本研究补上了这几年间的这项测量。
- **F10** (critical, segment 429): “花费频率差距” can be read as a gap in how often spending events occur, without accounting for how much bitcoin each group contains. The finding concerns the spending rate just defined relative to that amount.  
  Proposed fix: 结果显示，大额币与小额币之间的花费率差距在 2023–25 年大幅缩小。

## Could not verify

- Whether the required first-use glosses for “coinbase”, “币”, “花费” and “链” appear in the omitted parts of the page, or whether segment 137 is the first use of “coinbase”.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 98 can be published as part of the labelled translation without changes.

None.

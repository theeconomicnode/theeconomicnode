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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 14, 15, 16, 43, 73, 272, 319, 322, 332, 353, 383] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

仅在完成下列修正后可作为标注译文发布。几处译文没有明确说明倍数衡量的是按比特币量计算的花费频率，而不是单枚币被花费的次数；另有一处没有说清研究未检验的究竟是什么。

- **F11** (major, segment 2): 独立展示时，“大额比特币币”难以辨认所指，“花费”也容易被理解为付款，而不是交易记录中的移动。  
  Proposed fix: 在比特币交易记录中，大额币（单独记录的一份大额比特币）是否比小额币更常被花费（即移动，不一定是支付）？在 2014 年至 2025 年间，确实如此。但据我们估计，两者的花费频率之比从 2014–19 年的 54 倍降至 2023–25 年的 6.5 倍。
- **F12** (major, segment 14): “币是尚未被花费的比特币”没有说明一枚币是一份单独记录的比特币，读者可能把“币”理解为整个币种或一整枚比特币。  
  Proposed fix: <b>大额币被花费（即移动）的频率高得多。</b>一枚币是单独记录的一份尚未被花费的比特币。
- **F13** (critical, segment 16): “按同等数量的比特币计算，它们每年被花费约 18 次”没有明确 18 的分母，容易被读成每枚大额币一年被花费约 18 次。原文衡量的是被花费的比特币量相对于该档币所含比特币量的年化频率。  
  Proposed fix: 截至 12 月 8 日，按年折算，大额币中被花费的比特币量约为该档币所含比特币量的 18 倍，接近 2023–25 年的频率。
- **F14** (major, segment 43): “比特币大额币被花费”单独展示时，容易被理解为用比特币进行大额支付，而不是金额较大的币在交易记录中被移动。  
  Proposed fix: 2026 年截至 12 月 8 日，比特币中金额较大的币被花费（即移动）的频率低于 2020–22 年
- **F15** (major, segment 73): “币中包含的比特币增长了这么多”没有明确增长的是这一组币所含的比特币总量。作为独立问题，“比特币增长”也容易被读成价格上涨。  
  Proposed fix: 为什么在 2016 年至 2025 年间，单枚金额在 0.001 至 1 BTC 之间的币，合计所含的比特币量增加了这么多？
- **F16** (major, segment 272): “用一条线贯穿全部八种大小”容易被读成一条线穿过八个观测点，而不是用八个大小档拟合一条线。  
  Proposed fix: 用全部八个大小档拟合一条线来估计，并按各档币所含的比特币量计算，最大额币被花费的频率在 2014–19 年约为最小额币的 54 倍，2020–22 年为 38 倍，2023–25 年为 6.5 倍。
- **F17** (critical, segment 272): “但无论如何 2023–25 年都小得多”没有说清变小的是什么：两种算法都显示这一时期的大额币与小额币的花费频率之比较低，而不是说两组币各自的花费频率都较低。  
  Proposed fix: 但无论用哪种方法，2023–25 年大额币与小额币的花费频率之比都低得多。
- **F18** (critical, segment 319): “少数几个反常的年份决定了大小差距的大小”把未检验的差距写成了币本身的大小差距；原文指不同金额档之间的花费频率差距有多大。  
  Proposed fix: 我们没有检验不同金额档之间的花费频率差距有多大，是否主要取决于少数几个异常年份。
- **F19** (major, segment 319): “有多旧”和“不再……更旧”容易让人想到磨损，而非一枚币从创建到被花费所经过的时间。“让每种大小具有相同的交易类型构成”也没有说清这是按相同构成进行的比较，而不是改变了实际交易。  
  Proposed fix: 将“另有一项检查……从约 14 倍缩小到约 5 倍”改为“另有一项检查考察的是币被花费时已存在多久，而不是被花费的频率。按相同的交易类型构成比较各金额档后，币龄差距从约 14 倍缩小到约 5 倍。”将“小额币被花费时不再比大额币更旧”改为“小额币被花费时的币龄不再比大额币长”。
- **F20** (critical, segment 322): “为每年 106.8 次”没有把峰值与分母明确连在一起，容易被读成单枚币或整组币被花费的次数。“另列 2026 年”在这段逐行逐列说明的替代文本中也可能被误读为另设一列。  
  Proposed fix: 热力图按每枚币所含的比特币量分组，每组一列。2014 年至 2025 年每年一行，另有一行显示 2026 年截至 12 月 8 日的数据。颜色越深，表示该组被花费（即移动）的比特币量相对于该组币所含的比特币量越大。每枚含 100 比特币及以上的一组在多数年份颜色最深，2022 年达到峰值：当年被花费的比特币量是该组币所含比特币量的 106.8 倍。
- **F21** (critical, segment 332): “为每年 106.8 次”没有把峰值与分母明确连在一起，容易被读成单枚币或整组币被花费的次数。“另列 2026 年”在这段逐行逐列说明的替代文本中也可能被误读为另设一列。  
  Proposed fix: 热力图按每枚币所含的比特币量分组，每组一列。2014 年至 2025 年每年一行，另有一行显示 2026 年截至 12 月 8 日的数据。颜色越深，表示该组被花费（即移动）的比特币量相对于该组币所含的比特币量越大。每枚含 100 比特币及以上的一组在多数年份颜色最深，2022 年达到峰值：当年被花费的比特币量是该组币所含比特币量的 106.8 倍。
- **F22** (major, segment 383): “到 2023–25 年则少得多”单独读时也可以指被花费的大额币枚数少得多。英文前后比较的是花费频率。  
  Proposed fix: 比特币中金额较大的币在 2020–22 年被花费（即移动）得更频繁，到 2023–25 年，花费频率已低得多

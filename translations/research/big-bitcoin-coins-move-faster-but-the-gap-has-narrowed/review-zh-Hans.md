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

Segments [2, 3, 14, 15, 16, 43, 73, 272, 316, 317, 319, 322, 332, 353, 361, 366, 380, 383, 425] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The changed segments need to distinguish turnover relative to the amount of bitcoin in a size band from repeated spending of individual coins, and keep the limits on what the study establishes explicit.

- **F11** (major, segment 2): “大额比特币币” is a malformed name for the subject, and “被花费” in this standalone description can be read as being used for purchases rather than moved on-chain.  
  Proposed fix: 2014 年至 2025 年，比特币的大额币比小额币更常被花费（即在链上移动）吗？是的。不过，据我们估计，大额币与小额币的花费频率之比从 2014–19 年的 54 倍降至 2023–25 年的 6.5 倍。
- **F12** (major, segment 14): “币是尚未被花费的比特币” defines unspent bitcoin in general but does not tell readers that one coin is one separate piece of bitcoin.  
  Proposed fix: Replace that sentence with “一枚币是一份单独记录、尚未被花费的比特币。”
- **F13** (critical, segment 16): “它们每年被花费约 18 次” can read as a count of repeat spends of the same coins. “按同等数量的比特币计算” does not clearly identify the denominator: the amount of bitcoin in the size band.  
  Proposed fix: 2026 年，大额币的周转率也较低。根据截至 12 月 8 日的数据，按年折算，大额币中被花费的比特币量约为该档币所含比特币量的 18 倍，接近 2023–25 年的周转率。
- **F14** (major, segment 43): Read on its own, “被花费的频率” can mean how often the coins were used for purchases. The comparison concerns on-chain movement.  
  Proposed fix: 2026 年截至 12 月 8 日，比特币大额币被花费（即在链上移动）的频率低于 2020–22 年
- **F15** (major, segment 73): “币中包含的比特币增长了这么多” does not explicitly say what grew. The question is about the amount of bitcoin in those coins, not its market value or the number of coins.  
  Proposed fix: 为什么从 2016 年到 2025 年，金额在 0.001 至 1 BTC 之间的币所含的比特币数额增长了这么多？
- **F16** (major, segment 272): “用一条线贯穿全部八种大小” sounds as though the line passes through all eight observations. The estimate comes from fitting one line to data from all eight size bands.  
  Proposed fix: Replace “用一条线贯穿全部八种大小来估计” with “用全部八个大小档的数据拟合一条线来估计”.
- **F17** (major, segment 316): “相对于各大小的存量” does not clearly say what the stock consists of, and “大小差距” can be read as a difference in coin sizes rather than a difference in turnover rates between size bands.  
  Proposed fix: 在我们查阅的研究中，没有发现覆盖 2014 年至 2025 年、按币的大小分档并以各档币所含的比特币量为基准计算周转率的测量。本研究补充了这段时期的测量。结果表明，大额币与小额币的周转率差距在 2023–25 年急剧缩小。
- **F18** (critical, segment 316): “限定了……峰值有多少取决于最大的那些币” can sound as though the study determined how much the largest coins were responsible for. It bounds how much the peak could fall when they are excluded.  
  Proposed fix: 它还给出了剔除最大额币后，2020–22 年的周转率峰值最多会下降多少。
- **F19** (major, segment 317): “较富有的主体的币流转得更快” can be read as a claim about the speed of the coins' transfers. The cited finding is that the wealthier clustered agents had higher turnover.  
  Proposed fix: After the Campajola, D'Errico and Tessone link, use “在另外四条区块链上发现，通过聚类识别出的主体中，较富有的主体周转率更高。”
- **F20** (critical, segment 319): “没有检验……决定了大小差距的大小” leaves the stated limitation attached to an apparent difference in coin sizes. What was not tested was whether a few unusual years drive the magnitude of the spending-frequency gap between size bands.  
  Proposed fix: 我们没有检验不同金额档之间的花费频率差距有多大，是否主要取决于少数几个异常年份。
- **F21** (major, segment 319): “有多旧” and “不再比大额币更旧” can suggest wear or condition. The check measures how long coins had existed when spent, not their condition or how often they were spent.  
  Proposed fix: Use “另一项检查衡量的是币被花费时的币龄，而不是被花费的频率。” and “2023–25 年，在最简单的单枚币发送中，小额币被花费时的币龄不再比大额币长（单一估计值，0.78）。”
- **F22** (critical, segment 322): “为每年 106.8 次” can be read as a count of repeated spends of each large coin, rather than the 2022 ratio of bitcoin spent to bitcoin in the band. “另列” also leaves it unclear that the partial 2026 period gets a row, not a column.  
  Proposed fix: 这张热力图按金额分档展示比特币的花费情况：每列为一档，2014 年至 2025 年每年一行，另有一行显示 2026 年截至 12 月 8 日的数据。颜色越深，表示被花费的比特币量相对于该档币所含的比特币量越高。最大一档（每枚含 100 比特币或更多）在多数年份颜色最深，2022 年达到峰值：当年被花费的比特币量为该档存量的 106.8 倍。
- **F23** (critical, segment 332): “为每年 106.8 次” can be read as a count of repeated spends of each large coin, rather than the 2022 ratio of bitcoin spent to bitcoin in the band. “另列” also leaves it unclear that the partial 2026 period gets a row, not a column.  
  Proposed fix: 这张热力图按金额分档展示比特币的花费情况：每列为一档，2014 年至 2025 年每年一行，另有一行显示 2026 年截至 12 月 8 日的数据。颜色越深，表示被花费的比特币量相对于该档币所含的比特币量越高。最大一档（每枚含 100 比特币或更多）在多数年份颜色最深，2022 年达到峰值：当年被花费的比特币量为该档存量的 106.8 倍。
- **F24** (major, segment 361): “超大额币” reads like an undefined category in standalone alt text, where the English simply refers to the very largest coins. “图中比较的是一份份……比特币” also suggests that the chart compares individual coins, when its bars compare shares across periods.  
  Proposed fix: 三根柱分别对应三个时期。2020–22 年，从大额币中花费（即在链上移动）的比特币有一半以上来自金额最大的那些币，另外两个时期的比例低得多。这里说的是币，也就是单独记录的一份份比特币，不是持有这些币的人。
- **F25** (major, segment 366): “超大额币” reads like an undefined category in standalone alt text, where the English simply refers to the very largest coins. “图中比较的是一份份……比特币” also suggests that the chart compares individual coins, when its bars compare shares across periods.  
  Proposed fix: 三根柱分别对应三个时期。2020–22 年，从大额币中花费（即在链上移动）的比特币有一半以上来自金额最大的那些币，另外两个时期的比例低得多。这里说的是币，也就是单独记录的一份份比特币，不是持有这些币的人。
- **F26** (critical, segment 380): “这些币在存量中占了多少” makes the limitation about their share of the stock. The English says that the week- and month-dated records make the amount of bitcoin in those coins hard to pin down.  
  Proposed fix: 我们的记录也无法确定降幅的下限：比特币可能在几小时内再次被花费，而记录只精确到周和月，因此很难据此确定这些币所含的比特币量。
- **F27** (major, segment 383): In a standalone heading, “被花费” can be read as use for purchases, and “则少得多” does not clearly say whether the frequency or the amount fell.  
  Proposed fix: 2020–22 年，比特币大额币被花费（即在链上移动）得更频繁；到 2023–25 年，花费频率低得多
- **F28** (critical, segment 425): “持币较多” can mean a larger balance rather than a greater number of coins, while “移动这些币的速度较快” can imply faster transfer execution rather than higher turnover.  
  Proposed fix: After the Campajola, D'Errico and Tessone citation, use “发现，在研究推定的实体中，持有的币枚数较多的实体，其币的周转率更高。”

## Minimal-diff review, 2027-01-01

Segments [435, 436] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segments 435 and 436 are faithful enough to publish as part of the labelled translation.

None.

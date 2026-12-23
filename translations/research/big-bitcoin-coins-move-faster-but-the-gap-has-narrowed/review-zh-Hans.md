# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `08503dc809c29b8c57ab5dee0d3958e9ad0f5abd7d959a7d4e0bc38e3db69a42`; 17888 tokens in, 8352 out; about $0.12.

Segments reviewed this round: [1, 2, 4, 11, 56, 62, 80, 83, 90, 106, 126, 134, 137, 138, 140, 143, 171, 181, 212, 231, 292, 298, 317, 321, 342, 358, 361, 366, 379, 380, 384, 394, 425, 429, 453, 454, 460] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to distinguish fitted ratios from observed ratios, preserve the scope of the spending-age and turnover findings, and avoid adding a dollar-based explanation or implying statistical significance where the English does not.

## Findings

- **F1** (major, segment 137): “交易构造检查” adds “transaction” to the check's name, making it sound like a check of how transactions are constructed. The fact that the check read transactions does not establish that this was its subject.  
  Proposed fix: Replace “交易构造检查” with “构造检查”.
- **F2** (major, segment 138): “交易构造检查” changes the name of the check whose frozen results were published by adding a transaction-specific scope absent from the English.  
  Proposed fix: Replace “交易构造检查” with “构造检查”.
- **F3** (major, segment 140): “交易构造检查” changes the name of the check whose underlying monthly aggregates were not published.  
  Proposed fix: Replace “交易构造检查” with “构造检查”.
- **F4** (critical, segment 231): “创建后不到一天就被花费” omits the repeat movement in “re-spent” and makes “within a day” strictly less than a day. This changes the description of the group for which the stock bound gives an impossible result.  
  Proposed fix: Replace “对于创建后不到一天就被花费的币” with “对于所含比特币在一天内再次移动的币”.
- **F5** (major, segment 231): “机器可读数值” says that the corrected values are numeric, but the correction concerns outcome and check labels, not numerical estimates.  
  Proposed fix: Replace “更正后的机器可读数值” with “更正后的机器可读字段值”.
- **F6** (critical, segment 292): “同一美元金额折合的比特币量会随价格变化” adds an equal-dollar-amount mechanism. The English lists price moves that shift amounts across fixed bitcoin bands as a possible explanation without specifying a dollar benchmark.  
  Proposed fix: 钱包的选币和找零默认设置、批量发送、合并（把许多小额币合成一枚币），以及使金额落入不同固定比特币金额档的价格变动，也都可能使差距收窄。其中有些改变花费量，有些改变各档币所含的比特币量，有些两者都改变；本研究没有检验其中任何一种解释。
- **F7** (major, segment 298): “交易构造检查” suggests a check of transaction construction, whereas this line identifies the check in connection with age at spending.  
  Proposed fix: Replace “（交易构造检查）” with “（构造检查）”.
- **F8** (critical, segment 317): “较富有的主体所持的币周转得更快” assigns the result to the coins held by those agents. The cited finding is about the velocity of the clustered agents, not about turnover measured for their individual coins.  
  Proposed fix: 在另外四条区块链上发现，在通过聚类划分的主体中，较富有的主体的资金周转率更高。
- **F9** (major, segment 342): “看到一种大小随时间的变化” tells the reader to look for changes in coin size down a column. The size band stays fixed; the values for that band change from year to year.  
  Proposed fix: 每个单元格显示一个金额档在某一年的数值。沿一行横向读，可以比较同一年各档的数值；沿一列向下读，可以看到同一档的花费频率如何随年份变化。
- **F10** (critical, segment 358): “这些币被花费时平均已存在 0.7 天” does not explicitly restrict the average to the coins that were spent, as “The ones that were spent” does.  
  Proposed fix: 在这些超大额币中，实际被花费的币在被花费时平均已存在 0.7 天。
- **F11** (major, segment 361): In standalone alt text, “花费” can be read as payment, and “按币统计” can suggest a count of coins. The bars show a share of the amount of bitcoin moved; the final sentence distinguishes coins from people.  
  Proposed fix: 三根柱比较三个时期：2020–22 年，从大额币中花费（即移出）的比特币有一半以上来自超大额币，另外两个时期的比例低得多。图中比较的是比特币的币，不是人。
- **F12** (major, segment 366): In standalone alt text, “花费” can be read as payment, and “按币统计” can suggest a count of coins. The bars show a share of the amount of bitcoin moved; the final sentence distinguishes coins from people.  
  Proposed fix: 三根柱比较三个时期：2020–22 年，从大额币中花费（即移出）的比特币有一半以上来自超大额币，另外两个时期的比例低得多。图中比较的是比特币的币，不是人。
- **F13** (critical, segment 380): “部分币创建后几小时内就被花费” drops the repeat movement in “re-spent within hours.” That repeat movement is part of the explanation for why the records cannot pin down the stock attributable to these coins.  
  Proposed fix: 有些币所含的比特币在几小时内就再次移动，而记录的时间精度只有周和月，很难据此确定这些币在存量中占了多少。
- **F14** (critical, segment 394): “根据全部八个金额档估算……花费频率之比” does not make clear that the two endpoint rates come from a fit. The figures could be mistaken for the separate, directly observed largest-to-smallest ratios.  
  Proposed fix: 对比特币的全部八个金额档进行拟合后，最大档与最小档的拟合花费频率之比依次为 54 倍、38 倍和 6.5 倍。
- **F15** (critical, segment 425): “持有币的枚数较多” resolves “holding more coins” as a count of separate pieces, which the English does not specify in describing the other study. “频率更高” also makes “moved them faster” specifically a finding about frequency.  
  Proposed fix: 发现，在根据数据推定的实体中，持有的币越多，所持币的周转速度就越快。
- **F16** (critical, segment 429): “按各档币所含的比特币量衡量” does not clearly identify the amount contained in each band as the denominator of that band's spending rate.  
  Proposed fix: 在我们审阅的研究中，没有发现对 2014 至 2025 年各金额档花费频率的这类测量：以各档币所含的比特币量为分母，计算各档的花费频率。
- **F17** (critical, segment 429): “显著缩小” can be read as a claim of statistical significance. “Narrowed sharply” describes the size of the narrowing, not its statistical significance.  
  Proposed fix: Replace “花费频率差距在 2023–25 年显著缩小” with “花费频率差距在 2023–25 年大幅缩小”.
- **F18** (major, segment 453): “交易构造检查（P009b）” adds a transaction-specific scope to the protocol label in the list of published materials.  
  Proposed fix: Replace “交易构造检查（P009b）” with “构造检查（P009b）”.
- **F19** (major, segment 454): “交易构造检查” adds a transaction-specific scope to the check covered by this timestamp disclosure.  
  Proposed fix: Replace “交易构造检查” with “构造检查”.
- **F20** (critical, segment 454): “在查看其结果之前” describes when results were viewed rather than the specific milestone the English names: when the run's output was opened. The distinction matters in a statement of what the timestamp proves.  
  Proposed fix: Replace “并在查看其结果之前加盖时间戳” with “并在打开该次运行的输出之前加盖时间戳”.
- **F21** (major, segment 460): “交易构造检查” adds a transaction-specific scope to the check identified in the run record.  
  Proposed fix: Replace “交易构造检查” with “构造检查”.
- **F22** (critical, segment 460): “研究人员尚未查看结果时” substitutes a statement about what researchers had seen for the recorded milestone that the run's output had not yet been opened.  
  Proposed fix: Replace “在该次运行仍在收集数据、研究人员尚未查看结果时，已在比特币上加盖时间戳” with “在该次运行仍在收集数据、其输出尚未打开时，已在比特币上加盖时间戳”.

## Could not verify

- Page-wide first-use glosses, including whether “coinbase” was explained before segment 137, cannot be verified from the excerpts.
- The approved Chinese title of the linked study in segment 90 was not supplied.
- The excerpts do not establish whether the full P009b protocol explicitly defines the construction check as a check of transaction construction.

# Translation review: /zh/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `afbfb211cf9317a9f212a97621ed6434a07d9baefaf3d7a33b8cb6d2e941439f`; 11922 tokens in, 5429 out; about $0.04.

## Verdict

仅在完成下列修正并补齐第 2 段的英文原文后，才可作为标明为译文的版本发布。现译文有几处会让读者误解币的金额、四倍多所比较的比例，以及多密钥锁能说明什么。

## Findings

- **F1** (major, segment 1): “较大的比特币币”既生硬，也没有说清“大”指金额；“币更常使用多重签名”把币写成了使用者，也让没读过正文的读者无法知道这里说的是怎样的锁。  
  Proposed fix: 在比特币中，金额较大的币（独立的一份比特币）更常带有列出多个签名密钥的锁吗？
- **F2** (critical, segment 2): “中等大小”没有说清分组依据是币的金额；“频率”容易读成单位时间内发生的次数。四倍多比较的是两组币中带有多密钥锁的比例。  
  Proposed fix: 2017 年至 2025 年，比特币中，金额中等的币（每枚都是独立的一份比特币）带有同时列出多个密钥的锁的比例，是极小额币中这一比例的四倍多。
- **F3** (critical, segment 2): 英文在“This counts”处中断。译文自行补全了“这是统计币而不是人”的意思，又加上“它不能说明安全性”；这段英文不足以核实这两处表述。  
  Proposed fix: 暂保留“这里统计的是……”，不要把后续内容作为已核实的译文发布；取得完整英文后再译完这一段。
- **F4** (major, segment 5): “较大的比特币币更常使用多重签名吗”没有说清“大”指金额，并把币写成了使用多重签名的主体。正文标题应与页面标题一致。  
  Proposed fix: 在比特币中，金额较大的币（独立的一份比特币）更常带有列出多个签名密钥的锁吗？
- **F5** (critical, segment 6): “一枚独立的比特币”容易被理解为整整 1 BTC；英文指一份独立的比特币，金额不限。  
  Proposed fix: 币是一份独立的、尚未被花费的比特币。
- **F6** (major, segment 6): 首次出现“花费”时没有释义，读者容易将它理解为购物或向他人付款。  
  Proposed fix: 在首次出现“花费”后加注：“（这里指转移，不一定是支付）”。
- **F7** (critical, segment 8): “出现……的频率，是不足 0.01 比特币的币的四倍多”没有把比较的两边都写成组内比例，可能被读成锁出现的次数与另一组币的枚数之比。  
  Proposed fix: 2017 年至 2025 年，在被单独花费的币中，金额为 0.1 至 1 比特币的币带有列出多个密钥的锁的比例，是金额不足 0.01 比特币的币中这一比例的四倍多。
- **F8** (major, segment 8): “每一笔单密钥花费”容易让人以为这里数的是一笔笔付款；“差距作为点估计会反转”也没有清楚表达反转的是两组差距的方向，且这只是在该假设下得到的点估计。  
  Proposed fix: 如果一种较新的币在每次以单密钥形式被花费时都隐藏着一把这样的锁，那么按点估计，2023 年至 2025 年两组差距的方向会反过来。
- **F9** (major, segment 9): “它没有确立什么”容易读成“这项研究什么也没有确立”，而不是引出这项研究未能支持的结论。  
  Proposed fix: 这项研究没有得出哪些结论？
- **F10** (major, segment 10): “一枚币的大小”容易让人想到物理大小；这里说的是一枚币所含的比特币数额，并指出这个数额不能代表任何人的财富。  
  Proposed fix: 一枚币所含的比特币数额并不代表任何人的财富。
- **F11** (critical, segment 10): “可能解释了这一规律”把一种尚未确定的解释写得像已经解释了某个规律；英文仅提出服务和钱包可能解释所观察到的现象。  
  Proposed fix: 币不是人：服务和钱包可能是出现这种现象的原因。
- **F12** (major, segment 12): “一幅带有日期的图景”像是说图上标了日期，未能传达观察只反映特定时期；“按比特币大小”也没有说明分组依据是每枚币所含的比特币数额，而不是其美元价值。  
  Proposed fix: 这反映的是特定时期内，不同金额的币在被花费时带有什么样的锁。所观察到的现象取决于如何分组：按每枚币所含的比特币数额，还是按其美元价值。
- **F13** (major, segment 13): 译名“较大的比特币币的锁有更多密钥吗？”没有说清“大”指币的金额。此处引用的研究标题问的是锁列出的密钥是否更多，不是这类锁是否更常见。  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [在比特币中，金额较大的币，其锁列出的密钥更多吗？]

## Could not verify

- 第 2 段英文在“This counts”处中断，无法核实该句如何结尾，也无法核实其后是否还有关于安全性的限制说明。

## Minimal-diff review, 2026-12-28

Segments [2, 6, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to make clear that coin size means the amount of bitcoin per coin, and the offer needs to distinguish the period to be studied from when the work would take place and identify the blockchain as the data source.

- **F14** (major, segment 2): “中等大小的比特币币” is hard to parse on its own and does not make clear that “mid-sized” refers to the amount of bitcoin in each coin. “出现……的频率” also leaves it unclear whether the comparison is between shares of coins or rates of occurrence over time.  
  Proposed fix: 2017 至 2025 年，按每枚币所含的比特币数额分组，带有指明多个密钥的锁的币，在中等金额组中的占比是极小金额组中的四倍多。
- **F15** (major, segment 13): “在另一个时期……检验” can mean running the test at a different time. The English asks about testing with data from a different period.  
  Proposed fix: 想换一个数据时段，或换一种数据分组方式，再做一次检验吗？
- **F16** (major, segment 14): “针对比特币公开区块链” makes the blockchain itself sound like the subject of every analysis, rather than the source of data used to investigate each question.  
  Proposed fix: 我们使用比特币公开区块链上的数据，每项分析只针对一个问题。

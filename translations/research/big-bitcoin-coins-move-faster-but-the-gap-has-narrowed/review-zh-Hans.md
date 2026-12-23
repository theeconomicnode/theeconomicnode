# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dddb363a090578c65252f6a5e5277e02726a426e5a341cf340ec0a3cf0f66527`; 51603 tokens in, 11534 out; about $0.22.

## Verdict

Only after the fixes below. The titles need to distinguish how often bitcoin moved from how much moved, and several chart and methods passages need to make clear what was measured, what was estimated, and what the evidence does not establish.

## Findings

- **F1** (critical, segment 1): “花得更多” can mean that a greater amount was spent, or that more was spent on purchases. The title is about how often the coins moved.  
  Proposed fix: 2014–25 年，比特币大额币被花费（即移动）得更频繁，但近来差距缩小了
- **F2** (major, segment 2): In the standalone description, “币的大小” can mean the size of a currency or a physical coin, and “周转快得多” can be read as shorter transfer times. The comparison is between movement frequencies for separate pieces of bitcoin, grouped by how much bitcoin they contain.  
  Proposed fix: 一枚币是单独的一份比特币。它所含的比特币量能否预测它移动的频率？2014–2025 年，大额币比小额币移动得频繁得多，但两者的移动频率之比从约 54 倍降到 2023–25 年的 6.5 倍。
- **F3** (critical, segment 4): “被花费得更多” can mean a greater amount rather than a higher frequency. The heading also omits “比特币”, which the glossary requires in headings that mention coins.  
  Proposed fix: 2014–25 年，比特币大额币被花费（即移动）得更频繁，但近来差距缩小了
- **F4** (major, segment 11): “最近这一差距已经缩小” opens the standalone finding with “这一差距” as if the reader had already been told which gap it is.  
  Proposed fix: <b>比特币大额币与小额币的花费频率差距近来缩小了，但把十二年合起来看，按等量比特币比较，大额币比小额币更常被花费（即移动）。</b>
- **F5** (major, segment 56): “不是人的行为” says the movements are not human actions. “Coins, not people” says that the chart measures coins rather than counting or identifying people.  
  Proposed fix: 来源：The Economic Node。图中统计的是币的移动，不是人员数据。
- **F6** (critical, segment 62): “每年 45 倍” labels the result as a yearly multiple rather than the annual turnover rate. The following segment separately explains the multiple of the average stock.  
  Proposed fix: 2014 至 2025 年间，按这一方法算出的周转率平均约为每年 45 次。
- **F7** (major, segment 80): “大户在花费” leaves the asset unnamed and can be read as large traders making purchases. The question is whether people holding large amounts of bitcoin are spending bitcoin.  
  Proposed fix: 这是否意味着持有大量比特币的人在花费比特币？
- **F8** (major, segment 83): “达不到我们设定为门槛的一半” can be read as missing half of the threshold. A reduction of one half is itself the threshold.  
  Proposed fix: 但如果剔除这些币，该组币被花费的频率最多会降低 47%，达不到我们设定的门槛，也就是降幅达到一半。因此，数据不足以认定那段时期的高周转率是由这些币支撑的。
- **F9** (major, segment 90): “频率比以前更高还是更低” specifies frequency, whereas the cited English title leaves “more or less” open to amount or frequency. The glossary also calls for square brackets around the translated title.  
  Proposed fix: <b>为以下研究提供背景：</b><a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [比特币现在比以前花费得更多还是更少？]。
- **F10** (major, segment 106): “八种币的大小之一” can be parsed as the size of one of eight kinds of coin. The bands are eight amount ranges for the same asset.  
  Proposed fix: “金额档”是按每枚币所含的比特币量划分的八个区间之一（b1 最小，b8 最大）。
- **F11** (major, segment 126): “图中统计的是币的移动，不是人的行为” adds a reference to a chart in a section about the study’s limitations and changes the distinction between coins and people into a claim that the movements are not human actions.  
  Proposed fix: <b>研究的是币，不是人。</b>
- **F12** (major, segment 134): “对每笔交易遍历一遍” describes traversing each transaction, rather than making one pass through the full set of transactions.  
  Proposed fix: <b>提取：</b>对所有交易做一次扫描。
- **F13** (major, segment 137): “构建检查” can be read as a software build check. It is the same check of transaction construction called “交易构造检查” in segment 274.  
  Proposed fix: 交易构造检查读取了区块 276,000–931,000 中、1/100 探索样本之外的每一笔非 coinbase 交易（1,251,096,310 笔交易）。
- **F14** (major, segment 138): “构建检查” does not identify the transaction-construction check. In the extraction section, “冻结输出” can also be mistaken for blockchain outputs rather than saved test results.  
  Proposed fix: <b>公布的内容：</b><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#data">按大小档划分的每日表格</a>，以及交易构造检查和分时期检验的冻结结果文件。公布的脚本可以根据每日表格重新运行最初的检验。
- **F15** (major, segment 140): “构建检查” leaves it unclear which analysis cannot be reproduced from the published files. The source refers to the transaction-construction check.  
  Proposed fix: <b>未公布的内容：</b>交易构造检查所依据的按月汇总数据，以及界限所依据的全链记录。这两项结果可以在冻结的结果文件中查阅，但无法根据已公布的文件重建。
- **F16** (major, segment 143): “逐枚累计……创建的币并扣除已花费的币” reads as a tally of coins. To obtain the daily bitcoin amount described in this sentence, the calculation sums the bitcoin contained in the coins.  
  Proposed fix: 一枚币永远不会换档。因此，从第一个区块起，逐档加总新创建的币所含的比特币量，再减去已花费的币所含的比特币量，就能得出每一天各档的币中共含有多少比特币。
- **F17** (major, segment 171): “比特币币” looks like a separate asset name or undefined technical term in the standalone alt text.  
  Proposed fix: 点图按每枚币所含的比特币量分为八组，比较各组在三个时期每年被花费（即移动）的频率。2023–25 年，大额币和小额币的移动频率比此前接近得多。
- **F18** (major, segment 181): “比特币币” looks like a separate asset name or undefined technical term in the standalone alt text.  
  Proposed fix: 点图按每枚币所含的比特币量分为八组，比较各组在三个时期每年被花费（即移动）的频率。2023–25 年，大额币和小额币的移动频率比此前接近得多。
- **F19** (critical, segment 212): “尽管最高档的周转率更高” refers to the observed turnover of the highest band. “Its top end” refers to the upper end of the fitted line.  
  Proposed fix: 所以，尽管这条拟合线在最大金额档一端的拟合值更高，整条线却更平缓。
- **F20** (critical, segment 231): “在同一天内创建并被花费” imposes a same-calendar-day condition. “Re-spent within a day” describes elapsed time after creation and does not exclude coins that cross a day boundary.  
  Proposed fix: 对于创建后不到一天就被花费的币，存量上界超过了 100 BTC 及以上的币的全部存量，从而得出不可能的负周转率；
- **F21** (major, segment 292): “价格变化可能使相关金额落入不同的档位” leaves the amounts unspecified and can imply that price changes move existing coins to another band. The mechanism concerns the bitcoin equivalent of a given dollar amount.  
  Proposed fix: 钱包的选币和找零默认设置、批量发送、合并（把许多小额币合成一枚），以及价格变化也可能使差距收窄：同一美元金额折合的比特币量会随价格变化，因而可能对应不同的固定比特币金额档。
- **F22** (major, segment 298): “构建检查” looks like a separate check of software construction, rather than the transaction-construction check that produced the 13.9 and 4.78 ratios.  
  Proposed fix: 已就被花费时的币龄做过检验（交易构造检查）：差距从 13.9 倍缩小到 4.78 倍，但仍然存在
- **F23** (major, segment 317): “资金周转率” can be read as a business or accounting measure of capital turnover. The cited result concerns the velocity of coins on the four blockchains, for agents grouped by clustering.  
  Proposed fix: <a href="https://arxiv.org/abs/2201.13416">Campajola、D'Errico 和 Tessone</a> 在另外四条区块链上发现，按聚类划分的主体中，较富有的主体所持的币周转得更快。
- **F24** (major, segment 321): “按该档币所含的每比特币计算” is malformed and does not clearly tell a standalone reader that the annual frequency is normalized by the amount of bitcoin in the band.  
  Proposed fix: 2014 至 2025 年，各金额档的币按所含的每一比特币折算的年花费（即移动）频率；颜色越深，频率越高
- **F25** (major, segment 342): “每深一级，大致表示快了相同的倍数” leaves “快” open to transaction speed and does not clearly say what is multiplied at each color step.  
  Proposed fix: 颜色每加深一级，花费频率大致乘以同一个倍数。
- **F26** (major, segment 358): “平均只存在了 0.7 天” adds “只”, which emphasizes the short duration beyond the source. “有多少” also leaves the unit unstated where the source distinguishes the number of coins from the amount of bitcoin.  
  Proposed fix: 这些币被花费时平均已存在 0.7 天。这是对每枚币等权计算的简单平均值，不能说明有多少枚币是在创建后一天内被花费的。
- **F27** (major, segment 361): “不是人的行为” implies that the movements are not actions by people. The source distinguishes the units being studied, not whether people act.  
  Proposed fix: 图中按币统计，不按人统计。
- **F28** (major, segment 366): “不是人的行为” changes a statement about the unit of analysis into a statement about human action.  
  Proposed fix: 图中按币统计，不按人统计。
- **F29** (major, segment 379): “不是人的行为” implies that the movements are not human actions. The source says the chart is about coins, not people.  
  Proposed fix: 来源：The Economic Node。图中按币统计，不按人统计。
- **F30** (critical, segment 380): “数据无法证实” recasts “the data cannot establish” as an absence of proof or confirmation. The source says the data are insufficient to make the stated determination.  
  Proposed fix: 所以，这些币占了该档所花费比特币的一半以上，但数据不足以认定：扣除这些币所对应的花费量和存量后，该时期的周转率会下降至少一半。
- **F31** (major, segment 384): “按该档币所含的每比特币计算” does not clearly express the per-bitcoin denominator in the standalone chart subtitle.  
  Proposed fix: 三个时期中，各金额档的币按所含的每一比特币折算的年花费（即移动）频率
- **F32** (major, segment 394): “最大与最小之间的差距，对全部八种大小拟合” does not say what differs and can be read as a comparison of coin amounts rather than spending frequencies.  
  Proposed fix: 根据全部八个金额档估算，比特币最大额币与最小额币的花费频率之比依次为 54 倍、38 倍和 6.5 倍。
- **F33** (critical, segment 425): “持币较多的实体的资金周转率更高” obscures the count of coins and substitutes generic capital turnover for how fast the estimated entities moved those coins.  
  Proposed fix: 一项针对另外四条区块链的相关研究（<a href="https://arxiv.org/abs/2201.13416">Campajola、D'Errico 和 Tessone</a>）发现，在根据数据推定的实体中，持有币的枚数较多的实体移动这些币的频率更高。
- **F34** (major, segment 429): “币相对于其持有量” can make the coins sound like holders, and “大小差距” can mean a difference in the sizes themselves. The study measures differences in spending frequency after normalizing by the bitcoin contained in each band.  
  Proposed fix: <b>本研究补充了什么：</b>在我们审阅的研究中，没有发现针对 2014 至 2025 年的数据，按各档币所含的比特币量衡量各档被花费的频率。本研究补上了这项测量。结果显示，大额币和小额币的花费频率差距在 2023–25 年显著缩小。本研究还给出了 2020–22 年峰值对超大额币依赖程度的界限。
- **F35** (major, segment 453): “构建检查（P009b）” makes the formal protocol list sound as if P009b checks a software build. The named test checks transaction construction.  
  Proposed fix: <b>协议：</b>最初的检验（P09）、交易构造检查（P009b）和分时期检验（P009c）及其清单和时间戳证明，见<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#protocol">协议文件夹</a>。
- **F36** (major, segment 454): “构建检查” obscures which check was frozen, and “其输出打开之前” does not clearly distinguish the check’s results from transaction outputs. The disclosure concerns when the researchers first opened the results.  
  Proposed fix: 交易构造检查在收集其数据之前由一次内部提交冻结，并在查看其结果之前加盖时间戳。
- **F37** (major, segment 460): “构建检查”和“其输出尚未打开” obscure which check was timestamped and what the team had not yet seen. The reference is to the transaction-construction check’s results.  
  Proposed fix: 交易构造检查在收集确认数据之前由一次内部提交（内部记录）冻结；在该次运行仍在收集数据、研究人员尚未查看结果时，已在比特币上加盖时间戳。该检查只运行了一次。

## Could not verify

- Segment 90: The cited page’s approved Chinese title was not supplied. The proposed wording preserves the English ambiguity without asserting that this is the linked page’s existing title.
- Segment 232: “Outside review” could attribute the post-run check to an external review or mean that the check fell outside the review’s scope. The supplied text does not settle which meaning is intended.
- Segment 456: The supplied text does not identify exactly what “its batch” refers to, so the specific meaning of “其批次” could not be verified.

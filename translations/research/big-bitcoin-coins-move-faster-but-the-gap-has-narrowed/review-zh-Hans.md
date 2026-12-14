# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `bb224043ca23f8c4d512b5219e133012232d0a846cc296c87f447cc4bfd60d13`; 32493 tokens in, 10607 out; about $0.09.

## Verdict

Only after the fixes below. The translation changes several publication-critical points: the unit named in the title, the direction and strength of some findings, what certain ratios measure, and what the held-out 2026 check establishes.

## Findings

- **F1** (major, segment 1): “大额比特币” can mean a large amount of bitcoin in general. The title compares individual coins by the amount in each coin, not large balances or transfers.  
  Proposed fix: 金额较大的比特币输出周转更快，但差距已缩小
- **F2** (major, segment 2): “币的大小” leaves out Bitcoin, and “在 2023–25 年差距从约 54 倍降到 6.5 倍” can put both values inside 2023–25. The 6.5-fold figure is the value for that period.  
  Proposed fix: 比特币输出的金额能预测其移动频率吗？2014–2025 年，大额输出的周转快得多，但差距已从约 54 倍缩小到 2023–25 年的 6.5 倍。
- **F3** (major, segment 4): “大额比特币” can mean a large amount of bitcoin in general rather than coins that individually contain more bitcoin.  
  Proposed fix: 金额较大的比特币输出周转更快，但差距已缩小
- **F4** (major, segment 11): “用一条线贯穿全部八个大小档” can imply a line that passes through all eight observed values. The reported comparisons come from fitting one line across the eight bands.  
  Proposed fix: 对全部八个金额档拟合一条直线后
- **F5** (critical, segment 12): “至今没有回升” says there has been no increase. The rate did edge up from 17 to 18; the finding is that it has not returned to the earlier high level.  
  Proposed fix: <b>迄今未回到此前的高位：</b>
- **F6** (major, segment 16): “移动越多” can mean that a greater quantity of bitcoin moves. Here the apparent rule concerns how often bitcoin moves.  
  Proposed fix: 表面上的规律：币的金额越大，移动越频繁
- **F7** (major, segment 17): “把每枚……币分为八个大小档” says each coin is divided into eight bands. Each coin is assigned to one of the eight bands.  
  Proposed fix: 因此，我们按金额把所有 1,000 sats 及以上的币归入八个档位，从 1,000–10,000 sats 到 100 BTC 及以上。
- **F8** (major, segment 18): “在平均一天中持有的比特币” can be read as holdings on a representative day rather than the mean of the daily holdings. That mean is the denominator.  
  Proposed fix: 用某个金额档一年中花费的比特币总量，除以该档的日均比特币持有量。
- **F9** (critical, segment 19): “按这个测量，并非如此。这正是……预测” makes the failed prediction appear to refer to “并非如此.” What the authors predicted was that larger coins would be less active.  
  Proposed fix: 从现金的使用情况推测，大额币可能不那么活跃。这是我们在查看数据前写下的预测。按这个指标，预测没有成立：币的金额越大，被花费得越频繁。
- **F10** (major, segment 21): “让所有大小档采用相同的交易类型构成” can suggest changing the transactions themselves. The separate check standardizes the comparison of spending ages to a common transaction mix.  
  Proposed fix: 另一项检验考察的是币被花费时的币龄，而不是花费频率。按相同的交易类型构成对各金额档进行标准化后，币龄之比从约 14 倍降至约 5 倍，仍高于我们事先设定的最低有意义差距（2 倍）。
- **F11** (critical, segment 50): “在 2022 年之前” excludes 2022. “Up to 2022” includes it, and the heatmap identifies 2022 as the peak for the largest band.  
  Proposed fix: 截至 2022 年，颜色最深的单元格，也就是周转最快的年份，集中在金额最大的几档。
- **F12** (critical, segment 52): “最高和最低时期之间的差距” does not identify what is being compared. The 6-to-11-fold figure compares the largest and smallest fitted size gaps across periods, not the periods’ turnover levels.  
  Proposed fix: 即使考虑到个别月份对这些估计值的影响，各时期拟合得到的大小档周转率之比中，最大值仍约为最小值的 6 到 11 倍。
- **F13** (major, segment 73): “刻度每一级都是倍增” can be read as saying the values double at each step. The scale progresses multiplicatively, not by doubling.  
  Proposed fix: 刻度按倍数而不是按固定差值递进：1、3、10、30、100。
- **F14** (major, segment 79): “花费的部分里，来自……的币所占的份额” leaves it unclear whether the share is of the number of coins or the amount of bitcoin spent. It is a share of the amount spent.  
  Proposed fix: 从 100 BTC 及以上的币中花费的比特币总量里，来自 10,000 BTC 及以上的币的比特币占比，以及这些超大额币被花费时的平均币龄
- **F15** (major, segment 94): “各币大小档彼此靠拢” can suggest that the amounts or band boundaries changed. It was the bands’ turnover rates that came closer together.  
  Proposed fix: 2022 年之后，各金额档的周转率彼此更接近了，而且这种变化并不限于大额档。
- **F16** (critical, segment 95): “趋于一致” suggests the rates were tending toward equality. The finding is that the gap narrowed, not that the rates were becoming equal.  
  Proposed fix: 大额币与小额币的周转差距缩小
- **F17** (major, segment 117): “刻度每一级都是倍增” can suggest that each step doubles the value. The English specifies a multiplicative scale, not a doubling scale.  
  Proposed fix: 刻度按倍数而不是按固定差值递进。
- **F18** (critical, segment 119): “持有量增长了约 2.7 到 4.6 倍” can mean the increase itself was 2.7 to 4.6 times the original holdings. The figures are the final holdings as multiples of the original holdings.  
  Proposed fix: 对于 0.001 至 1 BTC 的币，持有量增至原来的约 2.7 到 4.6 倍，这约占其周转放缓的一半或更多；0.01 至 1 BTC 的币的花费也下降了。
- **F19** (critical, segment 121): “与其说是重新检验这一规律，不如说是” leaves open that the check retested the pattern. The English says it checked for a return to the earlier high level rather than retesting the pattern. “与……相同” also turns “like 2023–25” into an assertion of equality.  
  Proposed fix: 这项检查很容易通过：2023–25 年的周转率已远低于门槛。因此，它表明这一档没有回到此前的活跃水平，并不是对这一规律的重新检验。最小的币仍为每年约 2 次，与 2023–25 年差不多。
- **F20** (major, segment 125): “保留数据” can mean data that were kept on file. The chart label identifies data that were held out from prior analysis.  
  Proposed fix: 2026 年（留出数据）
- **F21** (major, segment 128): “保留数据” does not distinguish data held out from prior analysis from data merely retained.  
  Proposed fix: 2026 年（留出数据）
- **F22** (critical, segment 136): “它说明了什么” presents a suggested interpretation as an established conclusion. “而任何人的花费频率都没有变化” can also read as a factual claim about people’s behavior, when it is a condition in one possible explanation.  
  Proposed fix: Replace “<b>它说明了什么：</b>” with “<b>这一结果提示什么：</b>” and replace “或者来自更多比特币沉淀到被持有的中等大小的币中，而任何人的花费频率都没有变化” with “也可能是因为更多比特币以中等金额的币被持有，即使没有任何人改变花费频率，也可能出现这种情况”。
- **F23** (major, segment 138): “估计持有更多币的实体” attaches the estimation to how many coins the entities held. The cited study estimated the entities themselves.  
  Proposed fix: 发现在根据数据推定的实体中，持有较多币的实体移动这些币的速度更快。
- **F24** (critical, segment 141): “界定了……在多大程度上依赖于” can imply that the study determined the extent of the contribution. The study established an upper bound, not a point estimate or a lower bound.  
  Proposed fix: 并为超大额币对 2020–22 年周转率峰值的贡献给出了上限。
- **F25** (critical, segment 154): “10,000 BTC 的币” reads as coins of exactly 10,000 BTC. The definite phrase in the English refers back to the group of coins of 10,000 BTC or more.  
  Proposed fix: 那么，10,000 BTC 及以上的币就不重要了吗？
- **F26** (major, segment 162): The cited study’s English title is omitted. The glossary requires the English title followed by the translation in square brackets when citing one of the project’s own pages.  
  Proposed fix: <b>为以下研究提供背景：</b><a href="/research/small-bitcoin-coins-are-spent-more-often/">Small coins move more, while bitcoin as a whole moves less [小额币周转更快，而比特币整体周转放缓]</a>。
- **F27** (critical, segment 177): “而不是从总体中抽样” contrasts the intervals with the act of sampling. The limitation is that these intervals are not measures of uncertainty from sampling a population.  
  Proposed fix: 这些区间反映估计值对特定月份的敏感程度，不反映从总体中抽样所产生的不确定性。
- **F28** (critical, segment 180): “2026 年截至12月8日的数据保留” can mean those data were retained. The coverage statement says they were held out.  
  Proposed fix: 检验针对 2014–2025 年 1,000 sats 及以上的档位；2026 年截至12月8日的数据单独留出
- **F29** (critical, segment 195): “100+ BTC 花费价值” can be read as the value of spends that totaled 100 BTC or more. The 54% denominator is all bitcoin spent from individual coins in the 100 BTC-or-more band.  
  Proposed fix: 2020–22 年，从 100 BTC 及以上的币中花费的比特币总量中，有 54% 来自创建时金额为 10,000 BTC 及以上的币（按币加权的平均币龄为 0.7 天）
- **F30** (critical, segment 225): “在各时期之间相差 ≥ 2” reads as an additive difference of at least 2. The pre-specified criterion is multiplicative: the lower 95% bound of the maximum fitted ratio divided by the minimum must be at least 2.  
  Proposed fix: H2 时期依赖性：各时期分别拟合最大档与最小档的周转率之比（将 b1–b8 的 ln 周转率拟合斜率乘以 7 后取 exp）；这些拟合比值的最大值除以最小值，其 95% 区间下界 ≥ 2
- **F31** (critical, segment 236): “外部审查” labels the post-run check as an external review. In context, “outside review” marks the check as outside the review, not as an externally conducted review.  
  Proposed fix: <b>运行后的界限检查（未纳入审查）：</b>
- **F32** (critical, segment 237): “对 100+ BTC 都给出 44.70，对最小档在 2014–2025 年都给出 1.14” attaches the period only to the smallest band. Both figures are for 2014–2025.  
  Proposed fix: 在 2014–2025 年，两种算法得出的周转率相同：100+ BTC 档为 44.70，最小档为 1.14。
- **F33** (major, segment 242): “脚本类型 nulldata” translates the Bitcoin technical term “script,” which the fixed glossary requires leaving unchanged.  
  Proposed fix: OP_RETURN 数据输出（script 类型为 nulldata，无论金额是多少）和零值输出不计入。
- **F34** (critical, segment 289): “在减弱” suggests an ongoing trend. This verdict supports weakening between the two specified periods, not continued weakening.  
  Proposed fix: 得到支持（币龄差距缩小）
- **F35** (critical, segment 292): “界定了……在多大程度上依赖于” can imply a determined extent. The study places an upper bound on the contribution of the very largest coins.  
  Proposed fix: 并为超大额币对 2020–22 年周转率峰值的贡献给出了上限。
- **F36** (major, segment 293): “自我搅动” does not convey “self-churn” and obscures how the cited source classifies rapid re-sends. “休眠度” also makes a time-based measure sound like a score.  
  Proposed fix: Use “并把约一小时内被再次发送的币视为同一方内部的反复调拨” for the self-churn clause. Replace “平均休眠度” and “休眠度和币龄序列” with “平均休眠时间” and “休眠时间和币龄序列,” respectively.
- **F37** (major, segment 308): “比特币时间戳随后加盖” can read as a completed step in the chronology. “To follow” marks the timestamp as still pending at this stage, distinct from the pre-run freeze by commit.  
  Proposed fix: 分时期检验 P009c 在运行前通过版本控制提交冻结（当时尚未在比特币上加盖时间戳）；仅运行一次
- **F38** (major, segment 313): “每项发现均已回应” can refer to the study’s research findings. The English refers to the findings raised in the outside AI review.  
  Proposed fix: 已完成（2026年12月10–11日）；本版本的外部 AI 审查（2026年12月12日）所提出的每一项问题均已回应。

## Could not verify

- Segment 166: The supplied text does not establish whether the link text is the destination page’s official title or descriptive link copy. If it is the title, the glossary requires retaining the English and adding the Chinese translation in square brackets.
- Segment 236: The context favors reading “outside review” as “not included in the review,” but the English phrase alone is ambiguous and does not identify a specific review.

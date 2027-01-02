# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4c70da2b0f3afdc2c96a7947ccc52343d35bdaacfabbc594394a6401be7004b8`; 13820 tokens in, 6570 out; about $0.09.

Segments reviewed this round: [87, 141, 164, 197, 235, 242, 245, 246, 248, 251, 252, 261, 263, 271, 274] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The alt text must preserve the inconclusive result, the chart labels must not introduce an estimation method, and the methods and discussion need the specific corrections listed below.

## Findings

- **F1** (major, segment 141): “上调已发出交易的手续费” suggests that fee-bumping always raises the original transaction’s own fee. The English also covers methods that raise the effective fee by adding a related transaction.  
  Proposed fix: 为加快交易确认而加费
- **F2** (critical, segment 141): “市场波动性或市场状态的变化” limits two uncontrolled factors to market volatility and market regimes. The English leaves both factors unqualified.  
  Proposed fix: 波动性或状态变化
- **F3** (major, segment 164): “重建从周期表运行，而不是从逐区块数据运行” obscures which data the rebuild uses as input, rather than where the process starts.  
  Proposed fix: 重建以周期表而非逐区块数据为输入；提取数据与构建周期表是两个分开的步骤。
- **F4** (major, segment 235): “可能提高了出价” reads as a conjecture that some senders already raised their bids. The English describes what senders might do under the conditions being discussed.  
  Proposed fix: 另一种可能是，有些发送者可能会提高出价，让自己的交易被纳入区块。
- **F5** (critical, segment 242): “不论……手续费都没有明显涨得更多” can read as a finding that neither condition produced a noticeably larger rise. “确定这一点” then points back to that negative finding. The English says the ranges leave it unclear whether fees rose more.  
  Proposed fix: 图中的点表示 2016–2024 年的估计值，线段表示我们有 95% 把握的范围。当比特币区块（每个区块是一批交易）更满，或大部分区块由少数大型矿工生成时，手续费是否涨得更多？图中没有哪个范围足以回答这个问题。
- **F6** (major, segment 245): “按集中度下界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（下限）
- **F7** (major, segment 246): “按集中度上界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（上限）
- **F8** (critical, segment 248): “不论……手续费都没有明显涨得更多” can read as a finding that neither condition produced a noticeably larger rise. “确定这一点” then points back to that negative finding. The English says the ranges leave it unclear whether fees rose more.  
  Proposed fix: 图中的点表示 2016–2024 年的估计值，线段表示我们有 95% 把握的范围。当比特币区块（每个区块是一批交易）更满，或大部分区块由少数大型矿工生成时，手续费是否涨得更多？图中没有哪个范围足以回答这个问题。
- **F9** (major, segment 251): “按集中度下界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（下限）
- **F10** (major, segment 252): “按集中度上界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（上限）
- **F11** (major, segment 261): “按集中度下界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（下限）
- **F12** (major, segment 263): “按集中度上界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（上限）
- **F13** (major, segment 271): “按冻结方案运行检验” specifically claims that the protocol was frozen. “The frozen run” identifies the analysis run without specifying that the protocol was what had been frozen.  
  Proposed fix: 原始计数是在按冻结版本完成那次分析后补充的，仅用于描述数据，并非新增检验。
- **F2@r3** (major, segment 136): “满载分组”和“固定的满载划分” can be read as referring only to full blocks, rather than a split by how full blocks were. “满载分组斜率相对差异的区间” also expands the source label “relative-fullness intervals” into a specific definition involving slope differences that the supplied text does not give.  
  Proposed fix: Use “按区块填充程度分组所得的点估计” for the point estimates of the split, “固定的区块填充程度分组” for the fixed split, and “相对填充程度（relative fullness）所对应的区间” for the interval label without expanding its definition.

## Could not verify

- Segment 197: “median slope” could mean the slope for the median fee rate or the median of several slope estimates. Segment 271 supports the first reading, which the translation uses, but the excerpts do not conclusively establish what the 2.9 refers to.
- Segments 245, 246, 251, 252, 261 and 263: the English labels do not identify the quantity to which the bounds apply. The excerpts cannot establish whether another chart label explains it.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation changes the meaning of some percentage comparisons, blurs what the study could determine, and makes several chart labels and descriptions harder to interpret on their own.

- **F15** (major, segment 2): The standalone description uses “大型矿池” where the English says “big mining groups” in plain language. A reader unfamiliar with Bitcoin may not know that this means groups of miners.  
  Proposed fix: 区块满载或大型矿工团体是否有影响，还没有确定。
- **F16** (critical, segment 14): “昂贵一端约高 16%” adds “about” to the 16% figure. This segment qualifies 79% but does not qualify 16%.  
  Proposed fix: 每日区块数少十分之一时，较低的手续费约高 79%，较高的手续费高 16%。
- **F17** (major, segment 15): “更多区块来自少数几个大型矿工团体” can mean a larger absolute number of blocks. The question is whether a larger share of the blocks came from those groups.  
  Proposed fix: 或者，少数几个大型矿工团体生成的区块占比更高时，手续费涨得更多吗？
- **F18** (major, segment 23): In the standalone chart title, “比特币处于中间位置的手续费” makes “middle” sound like a location rather than a level in the range of fees.  
  Proposed fix: 比特币每天生成的交易批次少 10% 时，处于中间水平的手续费约高 36%
- **F19** (major, segment 26): “便宜一端” does not clearly identify the 10% mark as the low end of the fee-rate distribution.  
  Proposed fix: 低费率端（10% 分界点）
- **F20** (major, segment 28): “昂贵一端” does not clearly identify the 90% mark as the high end of the fee-rate distribution.  
  Proposed fix: 高费率端（90% 分界点）
- **F21** (major, segment 31): “便宜一端” does not clearly identify the 10% mark as the low end of the fee-rate distribution.  
  Proposed fix: 低费率端（10% 分界点）
- **F22** (major, segment 33): “昂贵一端” does not clearly identify the 90% mark as the high end of the fee-rate distribution.  
  Proposed fix: 高费率端（90% 分界点）
- **F23** (major, segment 40): “便宜一端” does not clearly identify the 10% mark as the low end of the fee-rate distribution.  
  Proposed fix: 低费率端（10% 分界点）
- **F24** (major, segment 44): “昂贵一端” does not clearly identify the 90% mark as the high end of the fee-rate distribution.  
  Proposed fix: 高费率端（90% 分界点）
- **F25** (critical, segment 48): “昂贵的一端约为 16%” reads as a fee level of about 16%. The figure is how much higher fees were at that end.  
  Proposed fix: 按百分比看，较低的手续费变化大得多：每日区块数少 10% 时，较低的手续费约高 79%，而较高的手续费约高 16%。
- **F26** (major, segment 53): “周期越慢” can suggest that the periods themselves were longer. The dots farther right represent periods with fewer blocks per day.  
  Proposed fix: 图上的点越靠右，对应周期内每天生成的区块就越少。
- **F27** (major, segment 68): “周期越慢” can suggest that the periods themselves were longer. The dots farther right represent periods with fewer blocks per day.  
  Proposed fix: 图上的点越靠右，对应周期内每天生成的区块就越少。
- **F28** (critical, segment 120): “小额币承担的手续费远多于其价值” turns a comparison of shares into a claim that the fees exceed the coins’ own value. “承担” also casts the coins as bearing the cost.  
  Proposed fix:  [在比特币网络中，小额币对应的手续费占比远高于其价值占比]
- **F29** (major, segment 124): “最小的币” does not say that size means the amount of bitcoin in each coin, and “手续费率” departs from the fixed term “手续费费率”.  
  Proposed fix: 在 2023–25 年手续费费率接近最低水平时，所含比特币数额最小的那些币，是否比手续费较高时更常被转移？
- **F30** (critical, segment 124): The translated title omits “In 2014–25” and renders “were spent more” as “被花费得更多”, which can mean that a greater amount of bitcoin was spent rather than that the coins moved more often.  
  Proposed fix:  [2014–25 年，比特币中数额较大的币更常被花费，但近来差距缩小了]
- **F31** (critical, segment 125): “小于 0.01 BTC 的币” replaces outputs with coins, changing what the proposed test counts. “被花掉” can imply use or purchase rather than an on-chain move.  
  Proposed fix: 在考虑输出自创建以来的时间后，金额低于 0.01 BTC 的输出，在手续费费率最低的两周周期里是否更常被花费（即被转移，不一定是支付）？
- **F32** (major, segment 143): “2025–26 年为描述性” leaves unstated what was descriptive. The label distinguishes the years reported descriptively from the years included in the test.  
  Proposed fix: 检验窗口为 2016–2024 年；2025–26 年的数据仅作描述
- **F33** (major, segment 166): “周期值是其余区块的中位数” makes the blocks themselves sound like the values whose median is taken. The calculation takes the median of the corresponding fee-rate percentile values across the remaining blocks.  
  Proposed fix: 少于两笔交易的区块不纳入这些中位数的计算；对每个百分位，取其余区块相应手续费费率的中位数作为周期值。
- **F34** (critical, segment 230): “两周周期远高于和远低于这一数字” compares the periods themselves with 144. The comparison is between the observed daily block count in each period and the target of 144 blocks per day.  
  Proposed fix: 折线显示，2016 年至 2024 年实际观测到的两周周期中，有些周期的日均区块数远高于这一目标，有些则远低于这一目标。
- **F35** (critical, segment 232): “两周周期远高于和远低于这一数字” compares the periods themselves with 144. The comparison is between the observed daily block count in each period and the target of 144 blocks per day.  
  Proposed fix: 折线显示，2016 年至 2024 年实际观测到的两周周期中，有些周期的日均区块数远高于这一目标，有些则远低于这一目标。
- **F36** (major, segment 239): “合并后的估计” can suggest that separate annual estimates were combined. The check reruns the estimate on the data with one year omitted at a time.  
  Proposed fix: 这检验的是用各年数据一起得出的整体估计，并不是逐年估计。
- **F37** (critical, segment 249): “并没有明显涨得更多” can be read as a finding that any extra rise was small. The English says the evidence did not clearly show a greater rise. In this standalone title, “矿池占比更大” also leaves it unclear what share is being compared.  
  Proposed fix: 区块更满或大型矿工团体生成的区块占比更高时，没有明确迹象表明比特币手续费涨得更多
- **F38** (major, segment 250): “较慢周期” can suggest that the periods themselves were slower or longer. The chart compares fee increases during periods of slower block production with the usual increase.  
  Proposed fix: 2016–2024 年，比特币出块较慢时的手续费涨幅与通常涨幅有何不同（按百分比计）
- **F39** (critical, segment 251): “并没有明显涨得更多” can be read as saying the extra rise was small rather than that the evidence was unclear. “产出了更多区块” can also be read as a larger absolute count rather than a larger share.  
  Proposed fix: 图中的点及其附线显示估计值和数据无法排除的范围（2016–2024 年）：比特币出块较慢时，如果区块（成批的交易）更满，或少数大型矿工团体生成的区块占比更高，没有明确迹象表明手续费涨得更多。
- **F40** (critical, segment 257): “并没有明显涨得更多” can be read as saying the extra rise was small rather than that the evidence was unclear. “产出了更多区块” can also be read as a larger absolute count rather than a larger share.  
  Proposed fix: 图中的点及其附线显示估计值和数据无法排除的范围（2016–2024 年）：比特币出块较慢时，如果区块（成批的交易）更满，或少数大型矿工团体生成的区块占比更高，没有明确迹象表明手续费涨得更多。
- **F41** (major, segment 284): “交易需求” adds a qualifier to “demand” and can be read as demand to trade bitcoin rather than demand in the fee market. The parallel passage in segment 87 leaves “需求” unqualified.  
  Proposed fix: 某种同时影响挖矿和需求的因素，例如价格波动期间的活动骤增，也可能把两者联系起来。

## Minimal-diff review, 2027-01-01

Segments [121, 125, 252, 258, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish small amounts from small transactions, restore the cited study’s date range in Chinese, and distinguish a greater share of blocks from a greater number of blocks.

- **F42** (major, segment 121): “小额交易” changes “small amounts” into “small transactions.” The title asks what share of a small monetary amount the fee takes, not how fees relate to transaction size.  
  Proposed fix: [金额较小时，比特币手续费占其中多大比例？]
- **F43** (major, segment 125): “最小的币” does not say that the coins are pieces of bitcoin ranked by their amount; it can be read as referring to the smallest currencies. “手续费率” also departs from the fixed term “手续费费率.”  
  Proposed fix: 在手续费费率较低的时期，比特币网络中金额最小的那些币是否更常被转移？
- **F44** (critical, segment 125): The Chinese title in brackets omits “In 2014–25.” The dates remain in the English link text, but the Chinese rendering leaves the finding’s time scope unstated.  
  Proposed fix: [2014–25 年，比特币网络中金额较大的币更常被花费，但近来差距缩小了]
- **F45** (critical, segment 258): “少数大型矿池产出了更多区块” refers to a greater absolute number of blocks. “A few large mining groups made more of them” refers to those groups producing a greater share of the blocks, as the identical source sentence is rendered in segment 252.  
  Proposed fix: 或少数大型矿工团体生成的区块占比更高

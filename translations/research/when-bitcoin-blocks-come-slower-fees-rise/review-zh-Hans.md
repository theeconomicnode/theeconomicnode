# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `d2de24cd5d570799d8914121cf67a25c3c305850858f1cab652b36b11aed7ab3`; 23950 tokens in, 13308 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish block arrival rates from the speed of individual blocks, fee rates from total fees, and the two concentration scenarios from confidence-interval endpoints. It also overstates the concentration result in one passage and reverses the direction of a cited regression. Confirm the reading of the H3 decision rule in segment 163 before publication.

## Findings

- **F1** (major, segment 1): “比特币区块变慢” can be read as individual blocks taking longer to process. The title refers to blocks arriving less frequently.  
  Proposed fix: 比特币出块变慢时，手续费上涨
- **F2** (major, segment 2): “最便宜的一端” does not clearly identify the low-fee-rate end of the market. “区块满载和矿池集中度的作用：仍未解决” frames the open questions as unresolved causal effects rather than questions on which the evidence did not settle.  
  Proposed fix: 2016 年至 2024 年，比特币出块较慢时手续费费率上升，出块较快时下降，低费率端的变化最大。区块满载程度和矿池集中度：尚无定论。
- **F3** (major, segment 4): “比特币区块变慢” can refer to slower processing of individual blocks rather than slower block arrivals.  
  Proposed fix: 比特币出块变慢时，手续费上涨
- **F4** (major, segment 7): “最便宜的交易变化最大” makes the transactions themselves the thing that changed and does not say that the comparison is by fee rate.  
  Proposed fix: <b>2016 年至 2024 年，比特币出块比平时慢时，手续费费率上升；出块比平时快时，手续费费率下降。费率最低的交易所对应的费率变化最大。</b>
- **F5** (critical, segment 10): “区块慢了 10%（每天少 10%）” leaves the quantity in the parenthesis unnamed and can be read as a change in the time per block. The English expressly defines the change as 10% fewer blocks per day.  
  Proposed fix: 当出块速度降低 10%（即每日区块数减少 10%）时
- **F6** (major, segment 13): “保留区块空间” can mean reserving space for later use. The possibility not ruled out is that individual pools deliberately withhold capacity.  
  Proposed fix: <b>是行为，不是意图：</b>本研究无法说明任何矿工的意图，也不能排除个别矿池有意不提供部分区块空间的可能性。
- **F7** (critical, segment 18): “支付最高手续费的交易，即<b>手续费费率</b>” can be read as ranking transactions by total fees and grammatically equates the transactions with the fee rate. Miners mostly select by fee per unit of space.  
  Proposed fix: 每个区块容量有限，矿工大多优先选取每单位区块空间支付手续费最高的交易。每单位区块空间的手续费就是<b>手续费费率</b>（以每单位区块空间的 sats 计；一个 sat 是一个比特币的一亿分之一）。
- **F8** (major, segment 20): “随时期漂移” does not convey that supply varies from one period to the next; it can suggest a general drift over time.  
  Proposed fix: 区块供给在不同难度周期之间波动
- **F9** (major, segment 23): “规则设定的每天 144 个区块” reads as a fixed daily count set by the rules rather than a target.  
  Proposed fix: 虚线：比特币规则所设的目标，即每天 144 个区块。
- **F10** (major, segment 25): “规则设定的每天 144 个区块” does not distinguish the target from the realized daily count.  
  Proposed fix: 虚线：比特币规则所设的目标，即每天 144 个区块。
- **F11** (major, segment 26): “虚线是规则设定的每天 144 个区块” presents the reference line as a fixed count instead of the target used to interpret the chart.  
  Proposed fix: 虚线表示比特币规则所设的目标，即每天 144 个区块。
- **F12** (major, segment 28): “区块变慢” can refer to slower processing of individual blocks rather than a lower block arrival rate.  
  Proposed fix: 出块变慢时，手续费上涨
- **F13** (critical, segment 30): “区块慢 10%” can be read as a 10% increase in time per block. The reported estimate is for a 10% reduction in blocks per day.  
  Proposed fix: 2016 年至 2024 年，每日区块数减少 10% 时，典型的手续费费率（中位数）约高 36%，区间为 21% 至 46%。
- **F14** (major, segment 48): “最便宜的交易变化最大” suggests that the transactions themselves changed. The heading refers to the fee-rate response at the low end.  
  Proposed fix: 低费率端的交易费率变化最大
- **F15** (critical, segment 50): “区块慢 10%” leaves the supply measure ambiguous, and “手续费约高 79%” can be read as a change in total fees. These percentages describe fee-rate responses to a reduction in blocks per day.  
  Proposed fix: 每日区块数减少 10% 时，低费率端的手续费费率约高 79%（区间 46% 至 104%）；中间约高 36%；高费率端约高 16%（区间 8% 至 24%）。
- **F16** (critical, segment 61): “区块快 1%” can refer to a shorter time per block. Each dot estimates the response to 1% more blocks per day.  
  Proposed fix: <b>阅读方法：</b>每个点表示每日区块数增加 1% 时手续费费率的估计变化，并附相应区间。越靠左表示反应越强。费率最低的十分之一反应最大，费率最高的十分之一反应最小。
- **F17** (critical, segment 63): “无论如何都能进入” turns the observation that higher bidders were already getting in into a guarantee of inclusion. “保留空间” can also be read as reserving space rather than withholding it.  
  Proposed fix: 原本出价就高的交易本来就能被打包。但这一模式无法告诉我们，起作用的是普通竞争还是其他机制：如果矿工有意不提供部分区块空间，低费率交易也会最先受到冲击。
- **F18** (critical, segment 67): “挖矿越集中，反应反而越弱” turns the qualified direction of the estimates (“if anything, weaker”) into a definite relationship. “保留空间” also fails to distinguish withholding capacity from reserving it.  
  Proposed fix: 将“如果矿工保留空间以抬高手续费”改为“如果矿工有意不提供部分区块空间以抬高手续费”；将“两种情况下，估计都与限制预测的方向相反：挖矿越集中，反应反而越弱”改为“两种衡量所得估计的方向都与限制供给的预测相反：如果说估计显示出什么倾向，那就是挖矿越集中，反应反而越弱”。
- **F19** (critical, segment 82): “高衡量完全位于零的右侧” and “低衡量跨过零” attach these properties to the measures themselves. It is the estimated intervals under the two concentration scenarios that lie wholly above or span zero.  
  Proposed fix: 对集中度而言，判定规则要求两种衡量结果一致：上界情景下的估计区间完全位于零的右侧（反应更弱，方向与限制供给的预测相反），但下界情景下的估计区间跨过零，因此这个问题也仍无定论。
- **F20** (major, segment 84): “矿池从不保留空间” can be read as a statement about reserving space, not about deliberately making less capacity available.  
  Proposed fix: 这些结果无法表明矿池从不有意扣留部分区块空间；即使有一家矿池这样做，也未必会在这些汇总数据中显现。
- **F21** (major, segment 86): “每 1% 变化” leaves the changed variable unnamed, and “任何一方的证据” suggests opposing parties rather than evidence for or against a fee response.  
  Proposed fix: 将“每 1% 变化的反应约为 0%”改为“每日区块数每变化 1%，中位数手续费的反应约为 0%”；将末句改为“我们单独描述这两年的情况，不把它们计为支持或反对存在手续费反应的证据”。
- **F22** (major, segment 91): “保留空间” is ambiguous about withholding capacity. “价格剧烈波动” adds a severity threshold that “a price swing” does not specify.  
  Proposed fix: 矿工或矿池有意不提供部分区块空间，也可能抬高手续费，并首先冲击低费率交易。某种同时影响挖矿和交易需求的因素，例如价格波动期间活动骤增，也可能使两者出现关联。
- **F23** (major, segment 92): “检验仍未解决” can suggest the test has not been completed, rather than that it produced no definitive answer. “与限制相反” omits that the comparison is with the direction predicted by the restriction hypothesis.  
  Proposed fix: 集中度检验未得出定论；在一项计入时间趋势的敏感性分析中，结果的方向与限制供给假说的预测相反。
- **F24** (critical, segment 96): “在九年中都很强且稳定” implies a strong result in every individual year. The English describes strength and stability across the nine-year record, not separate findings for each year.  
  Proposed fix: 从这九年的数据来看，这一关系强而稳定。
- **F25** (major, segment 97): “保留空间” obscures the withholding mechanism, and “可操作预测” sounds like a prediction to be put into practice rather than a testable implication of the mechanism.  
  Proposed fix: 将“认为矿工可以保留空间以抬高手续费”改为“认为矿工可以通过有意不提供部分区块空间来抬高手续费”；将“检验了容量限制的一个可操作预测”改为“检验了容量限制机制的一项可用数据检验的预测”。
- **F26** (major, segment 100): “下限起作用” can mean the floor has some effect, rather than that it is binding. “在下限之上付费” is unclear about what is above the floor.  
  Proposed fix: 当手续费下限成为实际约束时，有多少区块空间未被使用？哪些人支付的手续费高于这一下限？
- **F27** (major, segment 106): “较大的交易” can mean a transaction for a larger monetary amount. The comparison is by the amount of block space used, measured in virtual bytes.  
  Proposed fix: 手续费费率相同时，占用区块空间较多的交易支付的总手续费更高。
- **F28** (major, segment 109): “保留空间” can mean reserving capacity; the question is whether the study shows that miners withhold capacity.  
  Proposed fix: 这是否表明矿工有意不提供部分区块空间？
- **F29** (major, segment 110): “结果仍未解决” does not clearly say that the completed test left the prediction unresolved.  
  Proposed fix: 我们检验了这样一项预测：挖矿越集中，限制区块空间供给就越会增强手续费对供给变化的反应。这项检验未得出定论，本研究也没有衡量任何人的意图。
- **F30** (major, segment 112): “任何一方的证据” suggests evidence for opposing parties, rather than that these years count neither for nor against a response to supply.  
  Proposed fix: 我们单独展示这两年的结果，不把它们计为支持或反对手续费会随供给变化的证据。
- **F31** (critical, segment 116): “将有自己的运行脚本，并在看到这些周期之前设定规则” attaches the advance timing only to the rules. The script and rules are both to be set before those periods are examined, as segment 136 confirms.  
  Proposed fix: 针对 2027 年各难度周期的检验将使用专用运行脚本；脚本和规则都会在查看这些周期的数据之前确定。这项检验将以注明日期的新版本发布，本版本也会保留。
- **F32** (major, segment 127): “上面的文章本身就是完整的” claims completeness. “Stands on its own” says the article can be understood without reading the specialist material.  
  Proposed fix: 供专业读者参考；不读这部分也能独立理解上面的文章。
- **F33** (critical, segment 131): “同一历史分析” obscures that the formal analysis reused the explored history. “中位数斜率” can be read as the median of several slopes rather than the slope for the median fee-rate outcome. In H3, bare “下界” and “上界” can be mistaken for endpoints of the estimate's interval rather than the two concentration assignments.  
  Proposed fix: 将“方案 P020 是在同一数据上进行三次探索会话后冻结的同一历史分析”改为“P020 方案在对同一批数据进行三轮探索后冻结，正式分析仍使用这批历史数据”；将两处“中位数斜率”改为“中位手续费费率的回归斜率”；将 H3 的“下界”“上界”分别改为“集中度下界情景”“集中度上界情景”。
- **F34** (critical, segment 133): “一次冻结的同一历史分析” makes the key limitation hard to understand: the frozen analysis was run on the same data used for exploration.  
  Proposed fix: 这是一项按冻结方案 P020 对同一批历史数据进行的分析，既不是盲测，也不是使用留出数据的确认：所有区块都已在探索阶段检查过。
- **F35** (critical, segment 134): “区块截至 979,892” does not identify the number as a block height and can be read as a block count.  
  Proposed fix: 领域：手续费市场 · 研究 · 纳入截至区块高度 979,892（2026年12月）的所有完整难度周期；检验窗口为 2016–2024 年；2025–26 年仅作描述 · 数据来自我们自己的全节点
- **F36** (major, segment 136): “便宜减昂贵以及相对满载的区间” does not identify the quantities estimated. “最低合格样本” also does not convey a minimum eligible sample size.  
  Proposed fix: 将“便宜减昂贵以及相对满载的区间”改为“低费率端与高费率端斜率之差的区间，以及满载程度对斜率的相对影响区间”；将“最低合格样本”改为“对合格样本量的最低要求”；将“冻结的脚本无法运行一年的窗口”改为“冻结的脚本按现有写法无法对单年数据运行检验”。
- **F37** (major, segment 137): “它们来自什么会改变经济解读” is not intelligible Chinese and obscures the basis for the materiality thresholds.  
  Proposed fix: 这些门槛依据的是多大的效应才会改变经济解读，但设定时已经看过前三轮探索的结果。
- **F38** (critical, segment 139): “退出已确认区块，也会抬高” can suggest that already confirmed transactions are removed, and it turns a possible effect into a definite one. The English says selection into blocks can raise p10 even if bids do not change.  
  Proposed fix: 即使没有人调整出价，较低费率的交易不再被打包进已确认区块，也可能使区块的 p10 上升。因此，出价变化和交易筛选都是可能的机制。
- **F39** (major, segment 140): “中位数斜率” can mean the median of a set of slopes; the reference is to the slope for the median fee-rate outcome.  
  Proposed fix: H2 和 H3 均以相对于中位手续费费率回归斜率的比例表示。
- **F40** (major, segment 141): “已确认手续费费率” makes it sound as if fee rates themselves are confirmed; it is the transactions that are confirmed. “制度变化” suggests institutional changes rather than shifts in the market regime.  
  Proposed fix: 将“改变已确认手续费费率的构成”改为“改变已确认交易的手续费费率分布”；将“第二个周期的比特币价格收益并不能控制交易需求、波动性或制度变化”改为“纳入第二个周期的比特币价格收益率，并不能控制交易需求、波动性或市场状态的变化”。
- **F41** (critical, segment 142): “每块约 16 周” can be read as the duration of a Bitcoin block. The 16 weeks refer to the length of each data block used in resampling.  
  Proposed fix: 将“（每块约 16 周）”改为“（重抽样所用的每个数据块约涵盖 16 周）”；将“块长度和满载变体”改为“采用不同重抽样数据块长度和不同满载定义的变体”。
- **F42** (major, segment 148): “中位数斜率” can mean a median calculated over slope estimates. The denominator is the slope for the median fee-rate outcome.  
  Proposed fix: 较满周期组的斜率减去较空周期组的斜率，以中位手续费费率的回归斜率为基准表示：-49%（-144% 至 +14%）。
- **F43** (critical, segment 149): “下界 +44%”“上界 +28%” read as lower and upper endpoints of a single effect or interval. They are separate estimates under the two concentration assignment scenarios.  
  Proposed fix: 斜率在集中度四分位距上的变化，占斜率的比例：集中度下界情景为 +44%（-13% 至 +148%），集中度上界情景为 +28%（+12% 至 +199%，方向与限制供给的预测相反）；按事先固定的规则，总体仍无定论。
- **F44** (critical, segment 160): In “以窗口内满载区块占比的中位数划分（≥ 3,998,000 WU）”, the weight threshold appears to qualify the median share or the split. It defines which individual blocks count as full.  
  Proposed fix: H2：较满周期组与较空周期组的斜率之差，占 |中位手续费费率的回归斜率| 的比例。以检验窗口内满载区块占比的中位数划分两组；权重 ≥ 3,998,000 WU 的区块计为满载。上界 ≤ −25% 则得到支持；其他类别见方案
- **F45** (critical, segment 164): “下界 +44%”“上界 +28%” can be mistaken for endpoints. Each number is a point estimate with its own interval under a different concentration assignment.  
  Proposed fix: 集中度下界情景：+44%（-13% 至 +148%），尚无定论。集中度上界情景：+28%（+12% 至 +199%），方向相反
- **F46** (critical, segment 168): “绝对值” means mathematical magnitude and cannot describe a signed interval starting at -2.82. Here “absolute” means the unscaled difference in slope units. The concentration labels should also distinguish the assignment scenarios from interval endpoints.  
  Proposed fix: <b>HC1 正态区间：</b>中位手续费费率的回归斜率为 -3.56 至 -2.22；满载分组的斜率差为 -2.82 至 0.01（以斜率原单位表示，未换算为比例）；集中度交互项在下界情景下为 -6% 至 +93%，在上界情景下为 +9% 至 +47%；集中度区间的计算将分母中的斜率视为固定。
- **F47** (critical, segment 170): “下界 +102%”“上界 +31%” can be read as endpoints of one effect. The estimates come from two concentration assignment scenarios, each with its own interval.  
  Proposed fix: 集中度下界情景为 +102%（+16% 至 +293%），集中度上界情景为 +31%（+8% 至 +198%）。
- **F48** (critical, segment 171): “满载比例 -29% 至 -68%” labels the numbers as the share of full blocks. They are the fullness-related slope difference expressed as a share of the reference slope. “便宜减昂贵” and “集中度” likewise leave it unclear that the numbers describe slope contrasts or interactions, not fee or concentration levels.  
  Proposed fix: <b>每次去掉一年（2016–2024 年）：</b>中位手续费费率的回归斜率为 -2.41 至 -3.11；低费率端与高费率端的斜率之差为 -3.55 至 -4.41；满载分组的斜率差相对于基准斜率的比例为 -29% 至 -68%；集中度交互效应所占的比例（两种归属情景）为 +17% 至 +119%。
- **F49** (critical, segment 175): “周期值是其各区块的中位数” describes a median of blocks rather than a median of the corresponding per-block fee-rate statistics. “区块权重第 10、50 和 90 百分位” can also be read as percentiles of block weights across blocks rather than fee-rate percentiles weighted within each block.  
  Proposed fix: <b>手续费费率：</b>使用 getblockstats 的手续费费率百分位数（Bitcoin Core 在每个区块内按权重计算第 10、50 和 90 百分位的手续费费率，排除 coinbase，单位为 sat/vB）。少于两笔交易的区块被剔除；对每个百分位，取周期内各区块相应费率的中位数。
- **F50** (critical, segment 176): “手续费百分位为零” does not identify the eligibility variable as a fee-rate percentile. “价格收益” can also be read as price gains in monetary units rather than the price return used in the model.  
  Proposed fix: 缺少价格收益率或某个手续费费率百分位数为零的周期对被剔除。价格收益率和协变量取第二个周期的值。
- **F51** (critical, segment 178): “在看到任何手续费结果之前提交” says the pool list predates someone's viewing of the results. The English says the commit predates any fee result.  
  Proposed fix: 将矿池自行写入的 coinbase 标签与一份矿池列表匹配；该列表在得出任何手续费结果之前就已通过一次提交记录下来。
- **F52** (critical, segment 181): “用每日手续费费率对拥堵、价格和 SegWit 采用率进行估计” reverses the dependent variable and predictors in the cited study. “每 KB 美元” does not clearly express USD per KB. “供给与手续费的反应随集中度增强” can mean that both supply and fees respond to concentration, rather than that the fee response to supply gets stronger.  
  Proposed fix: 将“针对 2016–2021 年，用每日手续费费率对拥堵、价格和 SegWit 采用率进行估计”改为“利用 2016–2021 年的数据，估计每日手续费费率与拥堵程度、价格和 SegWit 采用率的关系”；将“每 KB 美元”改为“美元/KB”；将“即供给与手续费的反应随集中度增强，该检验仍未解决”改为“即矿池越集中，手续费对区块供给变化的反应就越强；这项检验未得出定论”。
- **F53** (major, segment 182): “保留空间” can mean reserving capacity, and “可操作预测” can be read as a prediction to implement. The passage describes withholding capacity and testing a measurable implication.  
  Proposed fix: 将“认为矿工可以保留空间以抬高手续费”改为“认为矿工可以通过有意不提供部分区块空间来抬高手续费”；将“检验了容量限制的一个可操作预测”改为“检验了容量限制机制的一项可用数据检验的预测”。
- **F54** (major, segment 189): “先前研究检查” can mean previous checks of the current study. The two stages were checks of earlier research.  
  Proposed fix: 查阅既有研究：研究启动时进行阶段 A；方案冻结前进行阶段 B，查阅有关容量限制的研究。
- **F55** (critical, segment 191): “截至 979,892 的每个区块” does not identify 979,892 as a block height.  
  Proposed fix: 使用冻结的采集代码从我们自己的节点采集逐区块统计（涵盖截至区块高度 979,892 的每个区块）
- **F56** (major, segment 201): “手续费百分位数” can be read as percentiles of total fees. The table contains fee-rate percentiles. “两个集中度边界” also risks implying bounds on true concentration, which segment 178 explicitly disclaims.  
  Proposed fix: 每个难度周期一行：每日区块数、满载区块占比、两种归属情景下的集中度、价格收益率、手续费费率百分位数
- **F57** (major, segment 209): “各区块的中位数” makes the blocks themselves the quantity summarized. The measure takes the median of the corresponding fee-rate percentiles across blocks.  
  Proposed fix: <a href="/methods/measures/#period-fee-rate-percentile">周期手续费费率百分位数（取各区块相应百分位数的中位数）</a> <span class="muted">(第 1 版)</span>

## Could not verify

- Segment 163: “both are opposite or no material interaction” could require both scenarios to receive the same classification, as the translation says, or allow one “opposite” and one “no material interaction.” The full P020 decision rule was not supplied.
- Segments 37 and 43: the English labels the axes as changes in one segment and as levels in the other. The translation follows each source segment; the chart itself was not supplied to verify which labels are intended.
- Segment 86: the English gives the uncertainty range as “roughly −1 to +1” without stating its unit there. The translation preserves that omission.

# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `208394c53d242fe0a61460cf15cbb768f30d84070078816507129a57bee8e880`; 40119 tokens in, 16507 out; about $0.12.

## Verdict

Only after the fixes below. The translation changes the scope of some findings, obscures what several percentages measure, and weakens a disclosure about when the 2027 test will be prepared. The standalone titles and chart text listed below also need correction before publication.

## Findings

- **F1** (major, segment 1): The standalone headline adds the specialist shorthand “出块”, which a newcomer may not understand.  
  Proposed fix: 比特币有时生成交易批次（区块）的速度较慢。那时手续费上涨了吗？
- **F2** (critical, segment 2): “区块是否已满” makes it sound as though the study could not determine whether blocks were full. What remained unsettled was whether fullness or the role of large miners mattered to the fee response. “最便宜的空间变化最大” also makes the space itself, rather than its fee, the thing that changed most.  
  Proposed fix: 2016–2024 年，比特币的交易批次（区块）生成得较慢时，每单位空间的手续费较高；生成得较快时，手续费下降。最便宜的区块空间，单位手续费变化最大。区块有多满、大型矿工是否占主导，会不会影响这种变化，仍未确定。
- **F3** (major, segment 4): The repeated headline uses “出块” without explaining it, unlike the plain wording of the English headline.  
  Proposed fix: 比特币有时生成交易批次（区块）的速度较慢。那时手续费上涨了吗？
- **F4** (major, segment 7): “进入区块的通行价格” sounds like a separate toll for entry rather than the going price for transaction space.  
  Proposed fix: 所以我们提出了一个简单的问题：区块生成得较慢时，让一笔交易进入区块所需的手续费费率有什么变化？
- **F5** (critical, segment 10): “最低的手续费” implies that the absolute minimum fee rose most. The English refers to the low-fee end of the market. “区块变慢” can also suggest that individual blocks slowed down.  
  Proposed fix: <b>2016 至 2024 年，按两周一段比较，比特币生成区块较慢时，手续费较高，其中低费率一端涨幅最大。</b>
- **F6** (major, segment 13): “最便宜的空间涨幅最大” attaches the rise to the space rather than to the fee per unit of that space.  
  Proposed fix: 2016 至 2024 年，比特币每天生成的区块（交易批次）较少时，每单位空间的手续费较高，其中最便宜的区块空间的单位手续费涨幅最大。
- **F7** (critical, segment 14): “十分之一空间高出约 79%” makes the percentage appear to describe the amount of space. Both percentages describe fee rates.  
  Proposed fix: <b>低费率一端涨得最多：</b>区块中最便宜的十分之一空间，单位手续费高出约 79%；最贵的十分之一则高出 16%。两个<a href="#evidence">区间</a>的下限也都高于零。
- **F8** (major, segment 16): “扣留了空间” suggests seizing or retaining something already allocated. The hypothesis is that miners deliberately made less block space available.  
  Proposed fix: <b>本研究没有说明的：</b>原因。矿工负责为比特币添加一批批交易，也就是区块。他们可能为了推高手续费而有意少提供一部分区块空间。本研究无法确定是否有矿工这样做。
- **F9** (critical, segment 23): “出块慢 10%” can be read as each block taking 10% longer, whereas the chart's 10% refers to fewer blocks per day. The standalone title also adds the shorthand “出块”.  
  Proposed fix: 比特币每天生成的区块少 10% 时，典型手续费约高 36%
- **F10** (major, segment 29): “数据留有余地的范围” does not tell the reader that the thin lines show the range of estimates the data still allow.  
  Proposed fix: 条形从零开始。细线表示数据仍容许的估计范围（95% 区间）。
- **F11** (major, segment 34): “留有余地的范围” is unclear as a chart note: the lines represent uncertainty about the estimate.  
  Proposed fix: 细线表示估计值仍可能落入的范围（95% 区间）。
- **F12** (critical, segment 38): “区块来得慢 10%” can be read as a 10% increase in the wait for a block. The table's comparison is based on a 10% decrease in blocks per day.  
  Proposed fix: 每日区块数少 10% 时，手续费费率高出多少
- **F13** (critical, segment 48): “区块来得慢 10%” leaves the denominator unclear. “取各区块的典型值” can also mean taking a typical fee within each block, rather than taking the typical value across the blocks' individual cutoffs.  
  Proposed fix: 手续费市场不只有一种价格。有些交易为每单位区块空间出价很低，有些则出价很高。低费率一端变化大得多：每日区块数少 10% 时，低费率一端的手续费费率约高 79%，高费率一端则约高 16%。这里的低费率一端，是先找出每个区块中最便宜的十分之一空间所对应的费率分界值（不是平均值），再取这些分界值在各区块之间的典型值。
- **F14** (major, segment 50): “矿工扣留空间” suggests confiscating space rather than making less of it available; “先冲击便宜一端” leaves the affected fee tier unclear.  
  Proposed fix: 不过要注意：这种模式无法说明起作用的是普通竞争还是其他因素。如果矿工有意少提供一部分区块空间，也可能先影响费率最低的交易。
- **F15** (critical, segment 51): “比特币出块更慢时，典型手续费在 124 个两周周期中的 78 个里上升” does not clearly say that all 124 periods in the denominator were slower periods.  
  Proposed fix: 比特币每天生成的区块较少的 124 个两周周期中，有 78 个周期的典型手续费上涨
- **F16** (major, segment 52): “比特币的两周” does not make sense on its own as the subject of the comparison in a chart subtitle.  
  Proposed fix: 2016–2024 年，每个点比较比特币在某个两周周期和紧邻的前一个两周周期的每日区块数与手续费费率
- **F17** (major, segment 53): “点越靠右，周期越慢” makes the period itself slower and does not explain what the horizontal position means.  
  Proposed fix: 在比特币每天生成的区块（交易批次）较少的 124 个两周周期中，有 78 个周期的每单位区块空间典型手续费上涨。点越靠右，表示每天生成的区块比前一个周期少得越多。
- **F18** (major, segment 67): “有 3 对超出边缘，画在边缘上” does not say what was drawn at the edge, obscuring the chart's treatment of outlying points.  
  Proposed fix: 橙线表示平均趋势。有 3 个周期对的数据点超出绘图范围，标在图的边缘。
- **F19** (major, segment 68): “点越靠右，周期越慢” makes the period itself slower and does not explain what the horizontal position means.  
  Proposed fix: 在比特币每天生成的区块（交易批次）较少的 124 个两周周期中，有 78 个周期的每单位区块空间典型手续费上涨。点越靠右，表示每天生成的区块比前一个周期少得越多。
- **F20** (major, segment 81): “3 对画在边缘” leaves the noun and the plotted object unclear in the chart note.  
  Proposed fix: 橙线表示平均趋势。有 3 个周期对的数据点标在图的边缘。
- **F21** (major, segment 87): “谁能入选的筛选” suggests people are selected, when the mechanism concerns which transactions enter blocks. “扣留空间” suggests confiscation, and “最便宜的交易” can be read as the lowest-value transactions.  
  Proposed fix: 一种解读是普通的供给稀缺：区块供应不足时，手续费费率会上升，低费率一端涨得最多。出价、哪些交易被纳入区块，以及矿工有意少提供一部分区块空间，都是可能的机制；本研究没有观察到其中任何一种。但其他因素也可能产生同样的结果。矿工或矿池如果有意少提供一部分区块空间，也可能推高手续费，并最先影响费率最低的交易。某种同时影响挖矿和需求的因素，例如价格波动期间的活动骤增，也可能把两者联系起来。
- **F22** (critical, segment 88): “所研究年份的中间水平” can be read as the level in the middle year or an unspecified benchmark. The split compares each period's full-block share with the median full-block share over the study window.  
  Proposed fix: 为了区分普通的供给稀缺与矿工有意限制区块空间，我们检验了两项预测。区块更满时（该周期的满载区块占比高于研究期间各周期满载区块占比的中位数），效应是否更强？少数大型矿池找到大部分区块时，效应是否更强？数据未能确定这两点。因此，尚待回答的问题是：是否有矿工限制了区块空间，如果有，原因是什么？
- **F23** (critical, segment 91): “逐年依次去掉后” can mean that years were removed cumulatively. The robustness check omitted one year at a time from the combined estimate.  
  Proposed fix: 在 2016 至 2024 年中，每次只剔除一年并重新估计，结果仍显示区块生成较慢时手续费费率较高；这检验的是合并估计，并非逐年估计。
- **F24** (major, segment 97): “尚无人见过的 2027 年” attaches the unseen-data condition to the calendar year rather than to the data planned for the independent check.  
  Proposed fix: <b>不是盲测。</b>在确定最终检验之前，我们已经探索过同一批年份的数据，所以这不是用新数据做的独立检验。计划用 2027 年的数据进行的检验还没有运行；这些数据尚无人看过，检验规则会在我们查看这些数据之前确定。
- **F25** (major, segment 101): “尚无人见过的 2027 年各周期” leaves unclear that it is the data for those periods that no one has seen.  
  Proposed fix: 用尚无人看过的 2027 年各周期的数据检验时，比特币生成区块较慢的周期里，手续费是否仍然上涨？
- **F26** (major, segment 102): “下限之上的交易” does not say which property of the transactions puts them above the floor. The question is about transactions offering a higher fee rate.  
  Proposed fix: 手续费费率处于下限（观测到的最低费率）时，有多少区块空间没有被使用？出价高于该下限的交易报出的费率是多少？
- **F27** (major, segment 106): “更大的交易” can be read as a transaction transferring more bitcoin. The size that determines the total fee at a given rate is the space the transaction takes up.  
  Proposed fix: 手续费费率相同时，占用区块空间越多的交易，总手续费越高。
- **F28** (critical, segment 116): “而此时我们已经探索过同样这些年份，并且不会再改动” leaves unclear what will not change. The second sentence explicitly sets only the rules before the 2027 data are seen, whereas the English applies that timing to both the runner and the rules.  
  Proposed fix: 我们先探索了同一批年份的数据，随后在运行前不久确定了检验；这项检验不会再改动。因此，这是对已探索过的数据进行的预先设定检验，而不是盲测。对 2027 年各周期的检验会使用单独的运行脚本；该脚本和检验规则都会在查看这些周期的数据之前确定。届时将发布带日期的新版本，并保留本版本。
- **F29** (major, segment 130): The H2 and H3 outcome classes use “仍未解决” instead of the fixed Chinese result label “无定论”. That wording can suggest unfinished work rather than a completed test with no determinate result.  
  Proposed fix: 将 H2 的“<b>仍未解决</b>”改为“<b>无定论</b>”；将 H3 的“仍未解决”和“总体<b>仍未解决</b>”分别改为“无定论”和“总体<b>无定论</b>”。
- **F30** (critical, segment 132): “区块满载或矿池集中度” changes block fullness, a measure of degree, to the binary state of being full. The rule also uses “H3 未解决” rather than the fixed result label.  
  Proposed fix: 将加粗摘要改为：<b>结果不一：区块供给与手续费费率之间的关系得到支持，低费率一端反应更强这一发现也得到支持。区块的满载程度或矿池集中度是否会改变这种反应，仍未确定。</b> 将括号中的“H3 未解决：收窄到关系和满载”改为“H3 无定论：将结论范围收窄到这一关系及满载程度”。
- **F31** (major, segment 133): “仍未解决” is not the glossary's result label. “效应要被计入” also makes the threshold sound like a rule for including data, rather than a minimum effect size judged meaningful.  
  Proposed fix: 我们的用词：“得到支持”“无定论”和“未获支持”是方案在运行前设定的结果类别。“门槛”是效应要被视为具有实质意义所必须达到的大小。“使用同一批历史数据”指检验所用的年份已经探索过。“领域”是我们自己对研究方向的分组。
- **F32** (critical, segment 136): “在检验任何 2027 年周期之前” permits looking at the data before the runner and rules are ready, provided no formal test is run. The English says before any period is examined. The names for the pre-specified check and held-out confirmation also depart from the glossary.  
  Proposed fix: 将小标题改为“<b>不是盲测，也不是使用留出数据的确认：</b>”。将有关检验类别和时间要求的句子改为：“这些是对已探索过的数据进行的预先设定检验，不是使用留出数据的确认。”“该检验的单年运行脚本、最低合格样本要求和解读规则，都会在查看任何 2027 年周期的数据之前完成版本记录、测试并加盖时间戳；冻结的脚本按现状无法对单年窗口运行。”
- **F33** (critical, segment 139): “交易退出已确认的区块” suggests that transactions are removed after confirmation, rather than not making it into confirmed blocks. “也会抬高” turns a possible selection effect into a definite one.  
  Proposed fix: 即使没有人改变出价，如果费率较低的交易未被纳入确认后的区块，该区块的 p10 也可能升高。因此，出价和交易筛选都是可能的机制。
- **F34** (major, segment 141): “已确认手续费费率” treats fee rates as confirmed; it is the transactions whose inclusion is confirmed. “体制变化” suggests institutional or political changes rather than changes in market conditions.  
  Proposed fix: 将“改变已确认手续费费率的构成”改为“改变已确认交易的手续费费率分布”，将“波动或体制变化”改为“市场波动性或市场状态的变化”。
- **F35** (major, segment 145): “观察统计链上显示的情况” introduces the shorthand “链上” without the required first-use explanation and makes the distinction between an observation and an inference harder to follow.  
  Proposed fix: 观察是对比特币链上可见的内容进行计数，这里的“链”指公开记录比特币交易的区块链。
- **F36** (critical, segment 148): “斜率绝对值” adds an absolute-value operation that this English segment does not state. That is material to the denominator and sign of −49%. The adjacent protocol definition does explicitly use absolute value, so the two English formulations need reconciliation. “尚未解决” also departs from the fixed result label.  
  Proposed fix: 按本段英文直译：<span class="fmeta"><a href="#finding-N1">发现 3</a> · 分类 · <b>无定论</b></span><br>较满周期组的斜率减去较空周期组的斜率，所得差值占中位手续费费率回归斜率的比例：-49%（-144% 至 +14%）。
- **F37** (critical, segment 149): “相应回归斜率绝对值” adds an absolute-value operation not stated in this English segment, although the protocol definition elsewhere explicitly uses it. The two uses of “尚未解决” also depart from the fixed outcome label.  
  Proposed fix: 按本段英文直译：<span class="fmeta"><a href="#finding-N2">发现 4</a> · 分类 · <b>无定论</b></span><br>集中度上升一个四分位距时，斜率的变化占相应回归斜率的比例：集中度下界情景 +44%（-13% 至 +148%），集中度上界情景 +28%（+12% 至 +199%，方向与限制区块空间的预测相反）；按预先设定的规则，总体无定论。
- **F38** (major, segment 154): “尚无人见过的 2027 年” attaches the unseen-data condition to the calendar year rather than to the data planned for the independent check.  
  Proposed fix: <b>不是盲测。</b>在确定最终检验之前，我们已经探索过同一批年份的数据，所以这不是用新数据做的独立检验。计划用 2027 年的数据进行的检验还没有运行；这些数据尚无人看过，检验规则会在我们查看这些数据之前确定。
- **F39** (critical, segment 159): “划分固定在窗口中位数” does not identify what is being ranked to set the cutoff. The median is of the full-block shares, not the midpoint of the time window.  
  Proposed fix: <b>满载区块占比：</b>一个周期中权重 ≥ 3,998,000 WU 的区块所占比例；较满和较空两组以检验窗口内各周期满载区块占比的中位数（0.095）为固定分界值。
- **F40** (major, segment 164): “每虚拟字节的 sats” leaves the fee-rate unit unexplained at the first use of “sats”; the definition appears only later.  
  Proposed fix: 将“单位为每虚拟字节的 sats”改为“单位为 sats/虚拟字节；一个 sat 是一个比特币的一亿分之一”。
- **F41** (major, segment 171): “三次探索会话” can read as three conversations rather than three rounds of examining the same blocks. “事先设定的检查” also misses the fixed term for the disclosed type of test.  
  Proposed fix: 在研究文件中，这项检验采用 P020 方案。我们对同一批区块进行了三轮探索，在唯一一次运行前不久确定了方案。因此，这是对已探索过的数据进行的预先设定检验，而不是盲测。
- **F42** (major, segment 185): “仍未解决” is not the fixed outcome label and can suggest an unfinished test rather than a completed test with no determinate result.  
  Proposed fix: <b>无定论</b>
- **F43** (critical, segment 186): “两者都是实质性的限制方向” attaches materiality to a direction and obscures the two separate requirements: the effect must be large enough and must point in the predicted direction. “一致” also leaves unclear what the outcome is consistent with.  
  Proposed fix: H3：分别在两种集中度边界情景下，计算 HHI 上升一个四分位距时斜率的变化占 |斜率| 的比例（负值表示方向符合限制区块空间的预测）。每种情景有五个互斥的类别。只有两种情景的效应都达到实质性门槛，且方向都符合该预测，总体才判为“相符”；只有两种情景均归为“方向相反”或“无实质性交互”，总体才判为“未获支持”；否则为“无定论”。
- **F44** (major, segment 187): “仍未解决” is not the fixed label for the lower-bound scenario's outcome.  
  Proposed fix: 集中度下界情景：+44%（-13% 至 +148%），无定论。集中度上界情景：+28%（+12% 至 +199%），方向相反。
- **F45** (major, segment 188): “仍未解决” is not the fixed outcome label and can suggest an unfinished test rather than a completed test with no determinate result.  
  Proposed fix: <b>无定论</b>
- **F46** (major, segment 197): “把……弹性定为” can read as setting the elasticity rather than estimating it. “供给与手续费的反应” obscures that it is fees responding to supply, and “该检验仍未解决” can suggest that the test itself was not completed.  
  Proposed fix: 将前一处改为“把 2017 年 8 月和 11 月的区块生成速度下降视为自然实验，根据这两次短暂事件估计，比特币交易需求弹性约为 0.4–0.7”；将后一处改为“我们检验了他们所述机制的一项预测，即矿池越集中，手续费对区块供给变化的反应越强。这项检验未能得出定论。”
- **F47** (major, segment 198): “矿工可以扣留空间” suggests confiscating space, not deliberately making less block space available. The closing “该问题仍未解决” does not clearly tie that uncertainty to the outcome of the test.  
  Proposed fix: 将“认为，矿工可以扣留空间来抬高手续费”改为“认为，矿工可以有意少提供一部分区块空间，以抬高手续费”；将末句结尾改为“即矿池集中度越高，手续费对区块供给变化的反应越强；这项检验未能确定该预测是否成立。”
- **F48** (major, segment 217): “矿工大多优先选取” can mean most miners rather than what miners mostly select. “有多少人想挤进接下来的区块” puts people themselves into blocks rather than their transactions.  
  Proposed fix: 要发送比特币，你需要为区块中的空间出价。每个区块能容纳的交易数据量有限。矿工通常优先选取每单位区块空间支付手续费最高的交易。每单位区块空间的手续费就是<b>手续费费率</b>（单位为 sats；一个 sat 是一个比特币的一亿分之一）。因此，手续费费率是一种价格，取决于有多少人想让自己的交易进入接下来的区块，以及这些区块能提供多少空间。
- **F49** (major, segment 219): “在两周周期之间时升时降” can be read as fluctuations in a gap between cycles. The chart title describes differences from one two-week period to the next.  
  Proposed fix: 比特币的日均区块数从一个两周周期到下一个有升有降
- **F50** (major, segment 220): “每个两周周期每天的数量” reads like daily observations, without clearly identifying the plotted value as one daily rate for each period.  
  Proposed fix: 2016–2024 年，比特币在每个两周周期内平均每天生成的区块数。区块是成批记录的交易，比特币大约每十分钟生成一个。
- **F51** (critical, segment 221): “实际的两周周期远高于或远低于这一目标” compares the periods themselves with the target of 144 blocks a day. The comparison is with the observed daily block count in each period.  
  Proposed fix: 比特币的规则以每天稳定生成 144 个区块（交易批次）为目标。折线显示，一些两周周期的日均区块数远高于这一目标，另一些则远低于这一目标。
- **F52** (critical, segment 223): “实际的两周周期远高于或远低于这一目标” compares the periods themselves with the target of 144 blocks a day. The comparison is with the observed daily block count in each period.  
  Proposed fix: 比特币的规则以每天稳定生成 144 个区块（交易批次）为目标。折线显示，一些两周周期的日均区块数远高于这一目标，另一些则远低于这一目标。
- **F53** (critical, segment 230): “区块来得慢 10%” can be read as a 10% increase in the time between blocks. “逐年依次去掉后” can also imply cumulative removals instead of omitting one year per estimate.  
  Proposed fix: 答案是明确的。2016 至 2024 年，每日区块数少 10% 时，典型手续费费率（中位数）约高 36%，估计范围为 21% 至 46%。区块生成得较快时，手续费往往下降。这个范围说明估计在多大程度上取决于历史上的特定区段。在 2016 至 2024 年中，每次只剔除一年并重新估计，结果仍显示区块生成较慢时手续费费率较高；这检验的是合并估计，并非逐年估计。
- **F54** (critical, segment 231): “每天少一成区块，手续费费率就高出约三分之一” reads as an automatic consequence. The English describes the magnitude of an observed association and explicitly rejects a causal conclusion.  
  Proposed fix: 每日区块数少一成时，伴随的是手续费费率约三分之一的涨幅，这一幅度很大。在所研究的这些年里，区块生成较慢的周期，手续费费率高出许多；这是一种关联，不能证明区块生成放慢导致了手续费费率上升。
- **F55** (critical, segment 234): “都保持不变” claims that the size of the gap was unchanged in every extra check, whereas the English says that the gap persisted. “区块来得慢 10%” also leaves the denominator unclear.  
  Proposed fix: 低费率一端变化大得多。每日区块数少 10% 时，低费率一端的手续费约高 79%（范围为 46% 至 104%），中间约高 36%，高费率一端约高 16%（范围为 8% 至 24%）。“敏感性分析”所列的每项额外检验中，低费率一端的涨幅都大于高费率一端。
- **F56** (critical, segment 235): “我们没有观察到” can read as a finding that there were no bids, waits or delays, rather than a disclosure that the study did not observe those variables. “矿工扣留空间的市场，同样会……” makes the final hypothetical less explicit, and “最便宜的交易” could refer to transaction value.  
  Proposed fix: 为什么会这样？一种可能是，空间不足时，出价最低的交易可能最先无法进入区块。这样一来，即使没人改变出价，被纳入区块的交易的手续费费率也会上升。另一种可能是，有些发送者为了让交易进入区块而提高了出价。本研究并未观测出价、等待中的交易或延迟，因此这些是可能的解释，不是发现。钱包的默认手续费设置、服务商的批量处理及其他因素（见方法部分的“未检验的其他解释”）也可能起作用。这种模式无法说明起作用的是普通竞争还是别的因素：如果矿工有意少提供一部分区块空间，费率最低的交易也会最先受到影响。下文会回到这一点。
- **F57** (major, segment 237): “计划在 2027 年进行” commits to when the check will be run. The other descriptions identify 2027 as the period supplying the unseen data and do not give a run date.  
  Proposed fix: 第一次真正的样本外检验计划使用 2027 年的数据。这项检验尚未运行；一年只有约 26 个两周周期对，因此未必能得出定论。
- **F58** (major, segment 239): “总体答案是仍未解决” does not use the fixed outcome label for the decision under the pre-set rule.  
  Proposed fix: 按我们在运行检验之前设定的规则，总体结果为<b>无定论</b>。
- **F59** (critical, segment 240): The standalone title omits “Bitcoin”. “未必涨得更多” suggests a general claim about what does not necessarily happen, rather than a lack of clear evidence in the study.  
  Proposed fix: 比特币区块更满时，手续费是否涨得更多，尚无定论
- **F60** (major, segment 241): “并不明显意味着” is unclear: it can sound as though fuller blocks implied higher fees, only not strongly. The caption should convey that the evidence did not clearly show higher fees.  
  Proposed fix: 区块是比特币成批记录的交易。数据没有清楚表明区块更满时手续费更高。
- **F61** (major, segment 242): “带有 95% 把握范围的点” does not clearly identify the plotted intervals. “并没有明显涨得更多” can be read as an observed absence of a larger rise rather than a finding that the evidence left the question open.  
  Proposed fix: 图中各点均附 95% 区间。2016–2024 年，区块（交易批次）更满时，或少数大型矿工生成了大部分区块时，手续费是否涨得更多？没有一个区间能确定这一点。
- **F62** (major, segment 245): “大矿工集团” suggests a corporate group or coalition. The chart compares scenarios for how concentrated block production was among large mining pools.  
  Proposed fix: 大型矿池的出块集中度（下界情景）
- **F63** (major, segment 246): “大矿工集团” suggests a corporate group or coalition. The chart compares scenarios for how concentrated block production was among large mining pools.  
  Proposed fix: 大型矿池的出块集中度（上界情景）
- **F64** (major, segment 248): “带有 95% 把握范围的点” does not clearly identify the plotted intervals. “并没有明显涨得更多” can be read as an observed absence of a larger rise rather than a finding that the evidence left the question open.  
  Proposed fix: 图中各点均附 95% 区间。2016–2024 年，区块（交易批次）更满时，或少数大型矿工生成了大部分区块时，手续费是否涨得更多？没有一个区间能确定这一点。
- **F65** (major, segment 251): “大矿工集团” suggests a corporate group or coalition. The chart compares scenarios for how concentrated block production was among large mining pools.  
  Proposed fix: 大型矿池的出块集中度（下界情景）
- **F66** (major, segment 252): “大矿工集团” suggests a corporate group or coalition. The chart compares scenarios for how concentrated block production was among large mining pools.  
  Proposed fix: 大型矿池的出块集中度（上界情景）
- **F67** (critical, segment 254): “上界衡量完全落在……下界衡量跨过零” does not identify the ranges as what lies to the right of or crosses zero. This matters because the conclusion depends on the ranges, not simply on the direction of the point estimates.  
  Proposed fix: 在集中度方面，判定规则要求两种衡量方式的结果一致，且效应足够大、方向符合预测。上界情景的整个区间都在零的右侧（反应更弱，方向与限制区块空间的预测相反），但下界情景的区间跨过零，因此这个问题也仍未确定。
- **F68** (major, segment 261): “大矿工集团” suggests a corporate group or coalition rather than a measure of concentration among mining pools.  
  Proposed fix: 大型矿池的出块集中度（下界情景）
- **F69** (major, segment 263): “大矿工集团” suggests a corporate group or coalition rather than a measure of concentration among mining pools.  
  Proposed fix: 大型矿池的出块集中度（上界情景）
- **F70** (major, segment 267): “扣留部分区块空间” suggests confiscation rather than deliberately making less capacity available, which is the conduct the study cannot rule out.  
  Proposed fix: 这些结果无法说明任何矿工的意图，也无法表明矿池从不有意少提供一部分区块空间。即使有一家矿池这样做，也未必会在这些汇总数据中显现出来。
- **F71** (critical, segment 269): “约 0%/1% 的变化，大致在 −1 到 +1 之间” does not identify what changes by 1% or what the near-zero estimate and range describe.  
  Proposed fix: 手续费费率接近这一下限时，典型手续费费率对区块生成速度的反应接近零，且估计不确定：根据 26 个周期对，每日区块数每变动 1%，典型手续费费率约变动 0%，估计范围大致为 −1% 至 +1%。这 26 个周期对中有 24 个来自 2025 年。
- **F72** (major, segment 274): “谁能入选的筛选” suggests selection of people, rather than transactions. “扣留空间” suggests confiscation instead of miners making less block capacity available.  
  Proposed fix: 一种解读是普通的供给稀缺：区块供应不足时，手续费费率会上升，低费率一端涨得最多。出价、哪些交易被纳入区块，以及矿工有意少提供一部分区块空间，都是可能的机制；本研究没有观察到其中任何一种。
- **F73** (major, segment 275): “扣留空间” suggests confiscation rather than miners making less block capacity available.  
  Proposed fix: 如果矿工或矿池有意少提供一部分区块空间，也可能推高手续费，并最先影响费率最低的交易。
- **F74** (major, segment 276): “我们对集中度的检验仍未解决” suggests that the test itself is unfinished. The completed test left the concentration question unsettled.  
  Proposed fix: 我们对集中度的检验未能得出定论；另一项加入“供给 × 年份”项的额外检验（这并不能消除时间效应），则指向了与限制区块空间的预测相反的方向。
- **F75** (critical, segment 278): “逐年依次去掉一年后” can be read as cumulative removal, whereas the relationship kept its direction when each year was omitted separately. “没有确立其中任何一个” leaves the two unresolved questions unnamed in the closing sentence.  
  Proposed fix: 每次只剔除一年并重新估计，这一关系的方向都不变。早期探索曾为区块满载程度和矿池集中度这两个问题提示了可能的答案，但最终检验未能确定其中任何一个。
- **F76** (critical, segment 309): “每个区块至 979,892” does not identify 979,892 as the final block height covered by the extraction.  
  Proposed fix: 使用已冻结的采集代码收集逐区块统计（涵盖截至区块高度 979,892 的每个区块）
- **F77** (major, segment 311): “经四次修订后设定” turns four amendments into four successive rounds of revision. The English identifies four amendments in the protocol as set, then gives the order of freezing and running it.  
  Proposed fix: P020 方案设定时包含四项修订，由一次内部提交冻结，随后运行一次
- **F78** (major, segment 312): “H2、H3 仍未解决” does not use the fixed labels in this record of completed decisions.  
  Proposed fix: 已完成（2026年12月13日）：H1、H1b 得到支持；H2、H3 无定论
- **F79** (critical, segment 325): “取各区块相应百分位数的中位数” can mean taking a median of the percentile ranks. The measure takes the median of the fee-rate values at the same percentile across blocks.  
  Proposed fix: <a href="/methods/measures/#period-fee-rate-percentile">周期手续费费率百分位数（取各区块同一百分位所对应的手续费费率的中位数）</a> <span class="muted">(第 1 版)</span>

## Could not verify

- Whether the unqualified slope denominators in segments 148 and 149 are intended as shorthand for the absolute-value denominators explicitly defined in segments 130, 183 and 186. The proposed translations mirror the local English; the authors should reconcile the wording before applying them.
- Segment 237's English phrase “planned for 2027” can describe the run date or the data window. The proposed fix follows the other segments, which specify 2027 as the data window.
- Exact title and heading matches on linked pages, and how chart text renders in embeds or other standalone placements, cannot be checked from the supplied segments.

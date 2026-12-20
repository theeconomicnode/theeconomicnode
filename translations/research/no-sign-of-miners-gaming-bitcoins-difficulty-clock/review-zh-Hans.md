# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `99b24b9bd8829e55607becfb33535c661b325deb7e55db999ea82b13ca2c609c`; 30648 tokens in, 10128 out; about $0.08.

## Verdict

Only after the fixes below. The translation misstates the date range and direction of the timestamp shift in two chart descriptions, muddles a definition in the technical summary, and obscures several distinctions between a measured result, its classification, and possible miner behavior.

## Findings

- **F1** (major, segment 1): “挖矿难度重置诱惑矿工” is a literal calque that leaves a standalone reader unclear about what miners are tempted to do: influence the difficulty adjustment to their advantage.  
  Proposed fix: 比特币会重新设定挖矿难度，矿工有动机影响这一调整，但没有迹象表明他们这么做了
- **F2** (major, segment 4): “挖矿难度重置诱惑着矿工” obscures the link between the difficulty adjustment and the action miners might take.  
  Proposed fix: 比特币会重新设定挖矿难度，矿工有动机影响这一调整，但没有迹象表明他们这么做了
- **F3** (critical, segment 8): “没有明显变慢” makes the finding about whether the slowdown was apparent. “Did not meaningfully slow” is about whether the slowdown was large enough to matter.  
  Proposed fix: 出块没有放慢到有实际意义的程度
- **F4** (major, segment 12): “它在没有这一偏移时会出现的时间” sounds like an estimate of when the timestamp would appear, rather than what time it would have recorded without the shift.  
  Proposed fix: 周期最后一个区块的时间戳平均比我们估计的无偏移时间戳晚 74 秒
- **F5** (major, segment 18): “矿池分担工作，也分享奖励” can be read as sharing between pools. The English describes miners sharing the work and rewards within a pool.  
  Proposed fix: 许多矿工在矿池中合作，同一矿池的矿工分担工作、分享奖励。
- **F6** (major, segment 22): “一起收手” and “单独收手” suggest stopping altogether. The economic comparison is about holding back, which need not mean stopping.  
  Proposed fix: 只要竞争者一起减少各自的活动就都能获益，但单独减少活动的一方要付出代价，同样的难题就会出现。
- **F7** (major, segment 30): In standalone alt text, “最后一天变慢” leaves the measured activity unnamed, and “探索那一半” reads like an instruction or a reference to a group already introduced.  
  Proposed fix: 比特币难度重置：图中用点和线段显示估计值及其区间，各项数值均按其占最小有实际意义影响的比例绘制。用于确认的一半周期：最后一天的出块放慢幅度为 +1.6%（−0.7% 至 +3.9%），最后一个区块的时间戳偏移为 +74 秒（+18 至 +132 秒）。用于探索的另一半周期：两项估计值分别为 −0.8% 和 −48 秒。虚线标出 100%。
- **F8** (major, segment 36): In the duplicate standalone alt text, “最后一天变慢” leaves the measured activity unnamed, and “探索那一半” does not clearly identify the periods used for exploration.  
  Proposed fix: 比特币难度重置：图中用点和线段显示估计值及其区间，各项数值均按其占最小有实际意义影响的比例绘制。用于确认的一半周期：最后一天的出块放慢幅度为 +1.6%（−0.7% 至 +3.9%），最后一个区块的时间戳偏移为 +74 秒（+18 至 +132 秒）。用于探索的另一半周期：两项估计值分别为 −0.8% 和 −48 秒。虚线标出 100%。
- **F9** (major, segment 79): “穿过全部十四天的直线” can be read as a line passing through all fourteen observations. The baseline is a straight line fitted using all fourteen days.  
  Proposed fix: Replace the two descriptions of the line with “用全部十四天的数据拟合出的一条直线” and “用全部十四天的数据拟合出的直线”, respectively.
- **F10** (critical, segment 89): “向前推后” gives contradictory directions for the shift. “2012 年以前” can exclude 2012, which the first group includes.  
  Proposed fix: 比特币难度重置：柱状图按时期显示各周期最后一个区块的时间戳平均偏晚多少：截至 2012 年，35 秒（48 个周期）；2013–17 年，73 秒（69 个周期）；2018–21 年，32 秒（49 个周期）；2022–26 年，131 秒（69 个周期）。虚线标出 600 秒。
- **F11** (critical, segment 100): The duplicate alt text repeats “向前推后”, which gives contradictory directions, and “2012 年以前”, which can exclude 2012 from the first group.  
  Proposed fix: 比特币难度重置：柱状图按时期显示各周期最后一个区块的时间戳平均偏晚多少：截至 2012 年，35 秒（48 个周期）；2013–17 年，73 秒（69 个周期）；2018–21 年，32 秒（49 个周期）；2022–26 年，131 秒（69 个周期）。虚线标出 600 秒。
- **F12** (major, segment 136): “矿工自己是否在塑造出块时间” can be read as asking only whether miners affect when blocks are produced. In context, “the timing” covers both the pace of block production and the times recorded in blocks.  
  Proposed fix: 这里的问题是，矿工自己是否会影响出块的快慢或区块所记录的时间。
- **F13** (critical, segment 142): “没有发现……矿工……操纵这条规则” drops the explicit distinction between finding no sign of manipulation and finding that manipulation did not occur.  
  Proposed fix: 从全网平均结果来看，本研究没有发现矿工以具有经济意义的方式操纵这条规则、使其对自己有利的迹象。
- **F14** (critical, segment 143): “矿工曾共同克制” can mean that miners jointly refrained from manipulating the rule. The behavior for which the study found no meaningful sign was miners jointly holding back their mining activity.  
  Proposed fix: 如果你不使用比特币，更广泛的问题是经济学家所说的集体行动问题：如果群体中的所有成员都减少投入，整个群体就会受益，但对单个成员来说，不减少投入反而更有利。在十七年的数据中，从全网平均结果看，我们没有发现比特币矿工共同放慢挖矿的有实际意义的迹象。
- **F15** (critical, segment 167): “用窗口 1 至 5 拟合的直线在窗口 6 处的值” identifies only the fitted baseline. The quoted shorthand refers to the placebo comparison for window 6 against that baseline, not to the baseline value alone.  
  Proposed fix: 所以，方案和代码中以窗口 1 至 5 为参照计算窗口 6 的超额，对应本页以窗口 2 至 6 为参照计算窗口 7 的超额；方案和代码中的最后一个窗口 13 对应本页的窗口 14。
- **F16** (critical, segment 179): “最后一个时间戳推后 73.7 秒” reads as though the timestamp was moved. This finding is an observation about the measured shift, not evidence of an action.  
  Proposed fix: 最后一个时间戳平均偏晚 73.7 秒
- **F17** (major, segment 181): “各矿池各自的抵消行为” suggests that each pool engages in offsetting behavior on its own. The unresolved possibility is that different pools' actions offset one another in the aggregate.  
  Proposed fix: 个别矿池的行为是否相互抵消，从而掩盖了较小或孤立的影响，目前尚不清楚。
- **F18** (major, segment 184): The English heading leaves the object of “looking” implicit. “查看结果之前” chooses results, obscuring the distinction in the chronology: exploration came first, and the tests were fixed before the confirmation data were opened.  
  Proposed fix: 在查看确认数据之前，我们定下了哪些检验
- **F19** (critical, segment 236): “两半在两项检验上都判为‘已排除’” presents both halves as formally tested. The English says the exploration figures would receive the same classification under the rules, but were not a second test.  
  Proposed fix: <b>探索与确认对照：</b>按两项检验的判定规则，两半数据的结果均对应“已排除”；但探索数据没有用于第二次检验。

## Could not verify

- The supplied segments do not identify which charts are designated page-only or show how the translated text renders in the charts and embeds.

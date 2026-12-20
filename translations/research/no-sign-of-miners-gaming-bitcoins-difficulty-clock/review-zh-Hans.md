# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `bde18a9dbd123992a6e8eb3f216a804c5940319086dbcd24e9cfb21a77a1fbb9`; 30672 tokens in, 9353 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to clarify what several chart values measure and preserve the distinction between evidence against a specified effect and a conclusion that the effect does not exist.

## Findings

- **F1** (major, segment 12): “时钟推后” sounds like a change to a clock, and “无偏移时间戳” introduces an unexplained label. The reported value is the difference between the recorded time and the authors’ estimate of what it would otherwise have been.  
  Proposed fix: <b>最后一个区块记录的时间仅略偏晚：</b>每个难度周期最后一个区块记录的时间，平均比我们估计原本会记录的时间晚 74 秒，约为有实际意义的最小偏移幅度（600 秒）的八分之一。这一小幅偏移可以测得，但不是协同操纵的证据。
- **F2** (major, segment 22): “一起克制” and “单独克制” can mean resisting the temptation just described. Here, holding back means reducing one's activity, which is the action that creates the shared benefit.  
  Proposed fix: 当竞争者一起减少各自的活动就可能让各方都受益、但任何一方单独减少活动都要付出代价时，同样的难题就会出现。
- **F3** (major, segment 30): In the standalone alt text, “最后一天变慢” does not identify what slowed, and “时间戳被推后” can read as an observed act rather than the name of an estimated shift.  
  Proposed fix: 比特币难度重置：点和线段分别表示估计值及其区间，以各自有实际意义的最小变化为基准，按比例显示。用于确认的一半周期：最后一天的出块减速幅度为 +1.6%（−0.7% 至 +3.9%），最后一个区块的时间戳偏移为 +74 秒（+18 至 +132 秒）。用于探索的另一半周期：两项估计值分别为 −0.8% 和 −48 秒。虚线标出 100%。
- **F4** (major, segment 36): The repeated alt text uses “最后一天变慢” without naming what slowed and “时间戳被推后” where the chart reports an estimated shift, not an observed act.  
  Proposed fix: 比特币难度重置：点和线段分别表示估计值及其区间，以各自有实际意义的最小变化为基准，按比例显示。用于确认的一半周期：最后一天的出块减速幅度为 +1.6%（−0.7% 至 +3.9%），最后一个区块的时间戳偏移为 +74 秒（+18 至 +132 秒）。用于探索的另一半周期：两项估计值分别为 −0.8% 和 −48 秒。虚线标出 100%。
- **F5** (major, segment 65): As a chart title, “重置之前没有有意义的变慢” is a literal rendering that leaves the reader to guess what slowed and what kind of reset is meant.  
  Proposed fix: 比特币难度重置前，出块放慢的幅度未达到有实际意义的门槛
- **F6** (critical, segment 79): In “再减去在周期中段所取的同一度量（+1.6%）”, the placement makes +1.6% look like the mid-period value being subtracted. It is the test result after subtraction.  
  Proposed fix: 在检验中，则先将最后一天的出块用时与此前五天的趋势相比，再减去用同样方法在周期中段算出的数值，所得结果为 +1.6%。
- **F7** (major, segment 85): “这太稳定” can be read as saying the shift was stable over time. The English describes consistency in the clock test, not temporal stability.  
  Proposed fix: 在这项检验中，这一偏移的结果如此一致，不能归因于偶然。
- **F8** (critical, segment 89): “各时代最后一个时间戳” reads as the final timestamp of each era. The chart averages the final-timestamp shift of individual difficulty periods within each era.  
  Proposed fix: 比特币难度重置：柱状图按历史阶段显示各难度周期最后一个区块的时间戳平均偏晚多少：截至 2012 年为 35 秒（48 个周期）；2013–17 年为 73 秒（69 个周期）；2018–21 年为 32 秒（49 个周期）；2022–26 年为 131 秒（69 个周期）。虚线标出 600 秒。
- **F9** (critical, segment 100): The repeated alt text says “各时代最后一个时间戳”, assigning the final timestamp to the era rather than to each difficulty period within it.  
  Proposed fix: 比特币难度重置：柱状图按历史阶段显示各难度周期最后一个区块的时间戳平均偏晚多少：截至 2012 年为 35 秒（48 个周期）；2013–17 年为 73 秒（69 个周期）；2018–21 年为 32 秒（49 个周期）；2022–26 年为 131 秒（69 个周期）。虚线标出 600 秒。
- **F10** (major, segment 127): “纵观这十七年相互竞争、身份匿名的矿工” attaches the time span to the description of the miners. The seventeen years are the period over which the average collective response was assessed.  
  Proposed fix: 在这十七年里，矿工彼此竞争，身份匿名；平均而言，这种诱因并未引发具有经济意义的集体反应。
- **F11** (major, segment 143): “所有成员都克制” and “每个成员不克制” can be read as claims about self-control. The economic comparison is between reducing one's activity and continuing it.  
  Proposed fix: 如果你不使用比特币，更广泛的问题是经济学家所说的集体行动问题：如果群体成员都减少各自的活动，整个群体就会受益，但对每个成员来说，不减少活动反而获益更多。
- **F12** (major, segment 147): “时间扭曲的修复” sounds like a repair to a phenomenon called time distortion, rather than a proposed fix aimed at the time-warp attack.  
  Proposed fix: 这是否意味着针对时间扭曲攻击的修复措施没有必要？
- **F13** (critical, segment 180): “所设定的具有经济意义的平均影响不成立的证据” reads as evidence establishing that the effects do not exist. The English says the results count as evidence against the specified effects, not that they establish nonexistence.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">发现 3</a> · 分类 · <b>得到支持</b></span><br>研究结果：H1 已排除；H2 已排除（结果为否定所设定的、具有经济意义的平均影响提供了证据）。
- **F14** (major, segment 183): “进入以新难度挖出的第一个区块的间隔” is a literal rendering that obscures the endpoints of the interval: the current period’s last block and the next period’s first block.  
  Proposed fix: 窗口 14 结束于下一个周期的第一个区块，因此包含从本周期最后一个区块到下一个周期按新难度挖出的第一个区块之间的时间间隔。

## Could not verify

- Which charts are marked page-only and which text is reused outside the page; chart metadata and rendered pages were not provided.

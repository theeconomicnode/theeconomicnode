# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `713823c51fc3833d2e8d5b72531ee977381a3c797a7c915b1c9c647bf4d5b277`; 27122 tokens in, 13727 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to distinguish changes in recorded timestamps from changes to clocks, identify the sample and baseline behind several estimates, and preserve the scope of the study’s conclusions.

## Findings

- **F1** (major, segment 1): “挖矿重置” reads as a reset of mining itself. The headline refers to the reset of mining difficulty and the incentive it creates.  
  Proposed fix: 比特币的挖矿难度重置给了矿工利用这条规则的动机，但没有迹象表明他们真的这么做了
- **F2** (major, segment 2): “调整时间” can mean changing when mining takes place. The second action is changing the time recorded in a block, distinct from slowing down mining.  
  Proposed fix: 没有证据表明，2009 年至 2026 年间，比特币矿工曾为了让下一次难度重置后的挖矿更容易而放慢出块或改动区块时间戳；无法排除小幅或孤立的影响。
- **F3** (major, segment 4): “挖矿重置” leaves readers with the impression that mining itself resets, rather than its difficulty.  
  Proposed fix: 比特币的挖矿难度重置给了矿工利用这条规则的动机，但没有迹象表明他们真的这么做了
- **F4** (major, segment 5): “后面变容易的挖矿却由所有矿工共享” says miners share the mining itself. What they all share is the benefit of easier mining.  
  Proposed fix: 关机有一个代价：关机的矿工放弃了自己获得奖励的机会，但随后挖矿变容易，所有矿工都能从中受益。
- **F5** (major, segment 12): “时钟推后” can be read as a change to a clock. The result reported here is an offset in a recorded timestamp relative to an estimated baseline.  
  Proposed fix: <b>时间戳偏晚的幅度未达到门槛：</b>周期最后一个时间戳平均比估计的基准时间晚 74 秒，约为所设门槛 600 秒的八分之一。这一小幅偏移可以测得，但并不是协同操纵的证据。
- **F6** (major, segment 18): “矿池分担工作，也分享奖励” makes the pools the parties sharing work and rewards. The sharing takes place among miners within a pool.  
  Proposed fix: 许多矿工在矿池中合作，由同一矿池的成员分担工作、分享奖励。
- **F7** (major, segment 21): “随后变容易的挖矿却属于每一位矿工” describes ownership of the mining rather than who benefits from the lower difficulty.  
  Proposed fix: 但之后挖矿变容易，所有矿工都能受益，包括一直没有停机的矿工。
- **F8** (major, segment 22): “一起收手” and “单独收手” suggest stopping altogether. The comparison also applies when competitors merely scale back.  
  Proposed fix: 只要竞争者一起减少活动就能共同获益，而任何一方单独这样做都要付出代价，就会出现同样的难题。
- **F9** (major, segment 28): “两项检验都远未达到门槛” can sound as though the tests themselves failed to meet a standard. It is their effect estimates that fall well below the thresholds.  
  Proposed fix: 两项检验估计的影响都远低于各自的门槛
- **F10** (major, segment 30): “探索数据” omits that the figures come from one half of the periods.  
  Proposed fix: 用于探索的一半周期：−0.8% 和 −48 秒。
- **F11** (major, segment 34): “探索数据” omits the scope of the estimate: the half of the periods used for exploration.  
  Proposed fix: <tspan font-weight="650">最后一天变慢（用于探索的一半周期）：</tspan> −0.8%（−3.0% 至 +1.5%）
- **F12** (major, segment 35): “探索数据” omits the scope of the estimate: the half of the periods used for exploration.  
  Proposed fix: <tspan font-weight="650">最后一个时间戳偏晚（用于探索的一半周期）：</tspan> −48 秒（−103 至 +5 秒）
- **F13** (major, segment 36): “探索数据” omits that the figures come from one half of the periods.  
  Proposed fix: 用于探索的一半周期：−0.8% 和 −48 秒。
- **F14** (major, segment 40): “探索数据” omits the scope of the estimate: the half of the periods used for exploration.  
  Proposed fix: <tspan font-weight="650">最后一天变慢（用于探索的一半周期）：</tspan> −0.8%（−3.0% 至 +1.5%）
- **F15** (major, segment 41): “探索数据” omits the scope of the estimate: the half of the periods used for exploration.  
  Proposed fix: <tspan font-weight="650">最后一个时间戳偏晚（用于探索的一半周期）：</tspan> −48 秒（−103 至 +5 秒）
- **F16** (critical, segment 63): “出块平均比之前几天的趋势慢 1.6%” reads as a direct comparison with the preceding days. The trailing “这是与……同一度量相比” does not clearly attach the mid-period adjustment to the 1.6% estimate.  
  Proposed fix: 先估计每个周期最后一天的出块相对前几天趋势放慢了多少，再扣除在周期中段按同样方法得到的偏差。据此估计，最后一天的出块平均慢 1.6%（范围为 −0.7% 至 +3.9%）。
- **F17** (major, segment 64): “矿工一起放松” does not say what the miners would reduce. The hypothesis concerns a collective reduction in mining effort.  
  Proposed fix: 如果矿工一起减少挖矿投入，最后一天的数据就会明显偏离其他日子，但它仍与其他日子落在同一狭窄区间内。
- **F18** (major, segment 79): “该直线可容许周期内算力的增长” sounds as if the line permits computing power to grow. The fitted trend accounts for possible growth when comparing block times.  
  Proposed fix: <b>如何阅读：</b>每个点对应周期中的一天：将当天 144 个区块所用的时间与按全部十四天拟合的直线相比，这样可以把周期内算力的增长纳入考虑。
- **F19** (major, segment 84): “时钟上的一点小推后” sounds like a physical clock adjustment. The heading introduces a small offset in the recorded timestamp, whose cause was not established.  
  Proposed fix: 最后一个时间戳略微偏晚
- **F20** (major, segment 116): “探索数据（秒）” omits the half-sample label and can leave the reader unsure which quantity is in seconds.  
  Proposed fix: 探索组（一半周期）的时间戳偏移（秒）
- **F21** (critical, segment 120): “最后一天……平均都在其趋势的 2% 以内” does not identify what stayed within 2% of trend. The percentage refers to the departure in block timing, averaged separately for each half.  
  Proposed fix: 然而，在 2009 年 12 月以来的 470 个周期里，重置前最后一天的出块用时相对于趋势的偏差，在两半数据中分别取平均后，都在 2% 以内（一半为 −0.8%，另一半为 +1.6%）。
- **F22** (critical, segment 127): “在十七年相互竞争、身份匿名的矿工之中” attaches the seventeen years to the miners and can suggest that those miners competed for seventeen years. It is the observation period for the network-wide finding.  
  Proposed fix: 纵观匿名矿工相互竞争的这十七年，平均而言，这种诱惑并未引发具有经济意义的集体反应。
- **F23** (major, segment 131): “一个矿池，或几个……矿池，是看不出来的” says the pools themselves cannot be seen. The limitation is that their actions would not show up in the aggregate data.  
  Proposed fix: 一个矿池单独采取行动，或几个矿池的行动效果相互抵消，都不会在全网数据中显现。
- **F24** (major, segment 136): “出块的时间是原因” can mean that the clock time of a block caused fee changes, rather than the pace of block arrivals. “塑造这个时间” also obscures what miners might change in the present study.  
  Proposed fix: 在那项研究中，出块快慢是影响手续费的原因；本研究则问，矿工是否会自行改变出块快慢或区块中记录的时间。平均而言，我们没有发现他们这样做的迹象达到有意义的程度。
- **F25** (major, segment 137): “当平均值把它掩盖起来时，谁可能会采取行动” can suggest that miners might act because the average conceals their conduct. The question is who might already be acting without it showing up in the average.  
  Proposed fix: 这就留下了一个更有意思的问题：如果平均值掩盖了某些行动，采取这些行动的可能是谁？
- **F26** (critical, segment 142): “本研究没有发现……矿工……操纵这条规则” drops the explicit reference to signs of manipulation. The English reports a lack of indications in the average, not a determination about whether the conduct occurred.  
  Proposed fix: 从平均结果来看，本研究没有发现矿工以任何具有经济意义的方式利用这条规则为自己谋利的迹象。
- **F27** (major, segment 153): “区块……变慢” describes the blocks themselves as becoming slower. The question is about blocks arriving less frequently.  
  Proposed fix: 如果在一个周期临近结束时，出块因矿工无法控制的原因而变慢，手续费会不会像其他出块放缓之后那样上升？
- **F28** (critical, segment 168): “用窗口 1 至 5 拟合窗口 6” and “用窗口 2 至 6 拟合窗口 7” make the later window sound like the object being fitted. The line is fitted to the earlier windows and evaluated at the later window.  
  Proposed fix: 按冻结方案和代码的编号，用窗口 1 至 5 拟合趋势，再在窗口 6 处计算超额；按本页的编号，则是用窗口 2 至 6 拟合趋势，再在窗口 7 处计算超额。
- **F29** (major, segment 168): “周期的区块 1 至 h−2” can be read as beginning at blockchain height 1, especially because the segment uses “区块 1” with that meaning earlier. Here the average starts at the first block of the period.  
  Proposed fix: D2 = S 减去同一量（不缩放）的平均值，平均范围从该周期的第 1 个区块到区块 h−2。
- **F30** (critical, segment 173): “依据是冻结之前探索半的离散程度计算得出” obscures what happened before the freeze. It was the calculation of the detection benchmarks, not merely the exploration from which the spread was obtained.  
  Proposed fix: 冻结方案给出的检测能力是：H1 为 3.2%（对数值为 0.032；精确换算为 3.3%），H2 为 78 秒。这两个数值都是在冻结前根据用于探索的那一半数据的离散程度计算得出的。
- **F31** (major, segment 178): “观察统计链上显示的情况” blurs the boundary between the claim-type label “观察” and its definition. The definition is counting what is visible on-chain, not drawing a statistical inference.  
  Proposed fix: 观察是对链上可见的情况进行计数
- **F32** (critical, segment 182): “不存在” presents the interpretation as categorical, without the scope of the network-wide result. “个别矿池相互抵消的行为” also makes the offsetting behavior sound established, although it is an unresolved explanation.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">I1</a> · 解读 · <b>尚未解决</b></span><br>从全网平均结果看，未见围绕难度时钟的、具有经济意义的系统性协调；个别矿池的行为是否相互抵消、从而掩盖了更小或孤立的影响，目前仍无法判断。
- **F33** (critical, segment 237): “未得到重复验证” can mean that no replication was attempted. Here the comparison was made: the positive shift seen in confirmation was not reproduced in the exploration half.  
  Proposed fix: H2 的区间在确认组中不含零，在探索组中则含零。区间不含零并不是冻结的判定规则，因此这里只把它报告为一项低于门槛、且未在另一半数据中复现的小幅偏移。
- **F34** (major, segment 243): “更宽的区块表” can suggest that the source table covers more blocks. The distinction relevant to rerunning the analysis is that it has more columns.  
  Proposed fix: 冻结的分析读取的是我们区块供应研究中一份包含更多列的区块表；我们发布其中的高度和时间两列，分析只读取这两列。用这两列重新运行分析，两半数据各自的结果都与原来完全一致。
- **F35** (critical, segment 246): “为……每一次符合条件的重置补上了检验” suggests a separate test for each reset. The study adds a test covering all eligible resets, not a series of per-reset tests.  
  Proposed fix: 本研究补充了这样的检验，涵盖 2009 年 12 月 30 日至 2026 年 12 月 12 日之间所有符合条件的重置，并事先确定了最小有意义的影响幅度。
- **F36** (major, segment 271): “附有它的……证明” leaves it unclear whether the OpenTimestamps proof attests PF19 or the manifest. The attested object is the manifest.  
  Proposed fix: ，并提供该清单的 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps 证明</a>、合成测试和划分文件。

## Could not verify

- The linked research materials and rendered charts were not supplied. The review checks the supplied text and markup, not the contents of the linked files, chart rendering, or the exact wording of the frozen protocol.

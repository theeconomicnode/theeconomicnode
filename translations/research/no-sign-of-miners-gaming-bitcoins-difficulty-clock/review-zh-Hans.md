# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `013a47f4b4f8b2bbbdaebd2b8df301ff3c4b6fb2dfefae693eeb0982d99be165`; 27868 tokens in, 8755 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to preserve the study’s distinction between an effect below the preset threshold, a measured timestamp offset, and evidence of manipulation. It also needs to correct the chart’s date boundary and clarify several descriptions of the analysis.

## Findings

- **F1** (critical, segment 8): “出块没有明显变慢” can mean that no slowdown was detectable. The English says the slowdown did not reach a meaningful size, not that none was measurable.  
  Proposed fix: 出块放慢的幅度未达到预设的有意义门槛
- **F2** (major, segment 12): “时钟推后” reads as a change to the clock itself, while “它……会出现的时间” makes the baseline sound like when the timestamp would appear. The comparison is between the recorded timestamp and the estimated value it would otherwise have had.  
  Proposed fix: <b>时间戳偏晚的幅度未达到有意义的门槛：</b>该周期最后一个时间戳平均比估计的无偏移基准晚 74 秒，约为有意义门槛 600 秒的八分之一。这一小幅偏移可以测得，但并不是协同操纵的证据。
- **F3** (critical, segment 26): “不允许……早两小时以上” can prohibit a difference of exactly two hours. The proposed rule prohibits only differences greater than two hours.  
  Proposed fix: 规定一个周期的第一个区块的时间最多只能比前一个区块早两小时
- **F4** (major, segment 30): “最后一个时间戳被推后” reads as an action performed on the timestamp. In this chart label, “pushed” names the measured offset, not an observed act of manipulation.  
  Proposed fix: 最后一个时间戳偏晚 +74 秒（+18 至 +132 秒）
- **F5** (major, segment 36): “最后一个时间戳被推后” reads as an action performed on the timestamp. The chart reports a measured offset, not an observed act of manipulation.  
  Proposed fix: 最后一个时间戳偏晚 +74 秒（+18 至 +132 秒）
- **F6** (critical, segment 64): “每一天都在该周期趋势的约 1.5% 以内” can be read as each day's value being no more than about 1.5% of the trend value. The percentage is the maximum deviation from the trend.  
  Proposed fix: 每一天的出块用时与该周期趋势的偏差幅度都不超过约 1.5%。
- **F7** (critical, segment 79): In “再减去在周期中段所取的同一度量（+1.6%）,” the parenthesis reads as the value of the mid-period measure. +1.6% is the result after subtracting that measure.  
  Proposed fix: 检验则先计算最后一天的出块用时相对前五天趋势的偏差，再减去在周期中段按同样方法算出的偏差，所得结果为 +1.6%。
- **F8** (critical, segment 89): “2012 年以前” can exclude 2012, which “To 2012” includes. “向前推后” also gives conflicting directions for the shift.  
  Proposed fix: 比特币难度重置：柱状图，显示各时代最后一个时间戳的平均偏晚幅度：截至 2012 年 35 秒（48 个周期）；2013–17 年 73 秒（69 个周期）；2018–21 年 32 秒（49 个周期）；2022–26 年 131 秒（69 个周期）。虚线标出 600 秒。
- **F9** (critical, segment 100): “2012 年以前” can exclude 2012, which “To 2012” includes. “向前推后” also gives conflicting directions for the shift.  
  Proposed fix: 比特币难度重置：柱状图，显示各时代最后一个时间戳的平均偏晚幅度：截至 2012 年 35 秒（48 个周期）；2013–17 年 73 秒（69 个周期）；2018–21 年 32 秒（49 个周期）；2022–26 年 131 秒（69 个周期）。虚线标出 600 秒。
- **F10** (critical, segment 120): “出块用时……平均都在其趋势的 2% 以内” can be read as the elapsed time itself being at most 2% of the trend value. It is the average deviation from the trend that is within 2% in both halves.  
  Proposed fix: 然而，在 2009 年 12 月以来的 470 个周期里，重置前最后一天的出块用时相对趋势的平均偏差，在两半数据中都不超过 2%（一半为 −0.8%，另一半为 +1.6%）。
- **F11** (critical, segment 142): “本研究没有发现……矿工……操纵这条规则” says the study did not find the behavior itself. The English specifically says it found no sign of that behavior, on average.  
  Proposed fix: 从平均结果来看，本研究没有发现矿工以任何具有经济意义的方式操纵这条规则、使其对自己有利的迹象。
- **F12** (major, segment 168): “用窗口 1 至 5 拟合的直线在窗口 6 处的值” identifies only the fitted baseline. The English shorthand refers to the placebo measure for window 6 relative to the baseline fitted from windows 1 to 5, not to the baseline alone.  
  Proposed fix: 所以，其中用窗口 1 至 5 作参照计算窗口 6 的超额，对应本页用窗口 2 至 6 作参照计算窗口 7 的超额；其中最后一个窗口 13 对应本页的窗口 14。定义完全相同。
- **F13** (major, segment 180): “最后一个时间戳推后 73.7 秒” can read as a finding that someone pushed the timestamp back. This observation reports the measured shift only.  
  Proposed fix: 最后一个时间戳的偏移量为 +73.7 秒
- **F14** (critical, segment 181): “这是对……平均影响不成立的证据” frames the effects as not holding. The English describes evidence weighing against the specified effects, not a definitive determination that they are absent.  
  Proposed fix: （这些结果为反驳“存在所设定的具有经济意义的平均影响”这一判断提供了证据）
- **F15** (critical, segment 182): “各矿池各自的抵消行为” reads as though individual pools are known to engage in offsetting behavior, possibly within each pool. The unresolved possibility is that behavior by different pools cancels out in the aggregate and hides smaller or isolated effects.  
  Proposed fix: 个别矿池的行为是否会相互抵消，从而掩盖更小或孤立的影响，仍无定论。
- **F16** (major, segment 184): “进入以新难度挖出的第一个区块的间隔” obscures which interval is counted. The window includes the elapsed time from the previous period's last block to the first block mined at the new difficulty.  
  Proposed fix: 所以它包含从本周期最后一个区块到按新难度挖出的第一个区块之间的间隔。
- **F17** (major, segment 295): “一句话结论” does not match the label for the one-sentence finding in segment 7. “对矿工检验的是什么” also reads as though the miners themselves were tested, rather than the study testing for a behavior.  
  Proposed fix: “一句话概括发现”现在写明了研究检验的是矿工是否让下一个周期的挖矿变得更容易，因此这句话在首页和搜索结果中也能被正确理解。
- **F18** (critical, segment 300): “每个输出都能逐字节重建” describes how reconstruction might proceed but does not clearly preserve the claim that the rebuilt outputs are byte-for-byte identical.  
  Proposed fix: 且每项输出重建后都与原输出逐字节一致。

## Could not verify

- The contents of the linked pages, files, and archives, including whether the descriptive link text in segment 157 is an official page title, were not supplied.
- The actual run records, timestamp attestation, and byte-for-byte rebuilds could not be independently verified from the segment pairs.

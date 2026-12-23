# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f13538f4f0eb5e410678313c326acf48f2ea4e85f9152e02a1960bc93bedd355`; 21113 tokens in, 9697 out; about $0.14.

Segments reviewed this round: [1, 4, 5, 12, 25, 26, 27, 33, 48, 72, 84, 85, 91, 99, 101, 103, 107, 121, 123, 127, 133, 136, 141, 144, 150, 152, 153, 207, 209, 213, 215, 221, 226, 228, 230, 236, 246, 270, 273, 274, 281, 283, 286, 327, 328] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between when blocks arrived and the times recorded on them, identify what the tests ruled out, and keep proposed rule changes conditional. Several chart texts also need clearer wording about what their numbers measure.

## Findings

- **F1** (critical, segment 1): “有能力联手放慢出块” states the miners' capability outright instead of preserving the possibility expressed by “could.” The title also replaces the plain “slow it down” with the Bitcoin shorthand “出块.”  
  Proposed fix: 如果比特币矿工联手，就可能让新区块出现得更慢。他们这样做了吗？
- **F2** (critical, segment 4): “有能力联手放慢出块” states a capability outright rather than preserving the possibility in “could slow it down together.”  
  Proposed fix: 如果比特币矿工联手，就可能让新区块出现得更慢。他们这样做了吗？
- **F3** (major, segment 5): “共同的动机” can be read as an actual motive shared by miners, whereas “shared incentive” describes what the rules reward. “检查了全网的出块时间” can also be read as naming just one measure, although the next sentence distinguishes block pace from the times written on blocks.  
  Proposed fix: 比特币的规则给矿工提供了共同的激励。如果所有矿工都在每两周一次的调整前不久放慢挖矿速度，每位矿工之后挖矿都会更容易。我们检查了全网的出块节奏和区块所标的时间。平均来看，我们没有发现幅度大到足以产生实质影响的出块放缓或所标时间推后。
- **F4** (major, segment 25): “比特币出新区块的速度” drops the source title's plain-language reference to batches of transactions. A reader seeing the Chinese chart title on its own is left with unexplained block terminology.  
  Proposed fix: 在 14 天中的最后一天，比特币成批记录交易的节奏比平常慢了 1.4%
- **F5** (critical, segment 48): “每两周末尾” makes the 32-to-131-second range sound as if it applied at the end of every two-week period. The English identifies the position of the blocks within a period, not a result for every period.  
  Proposed fix: 比特币两周周期末尾的区块，所标时间比预期晚 32 至 131 秒
- **F6** (critical, segment 91): “比网络时钟晚约两小时” can be read as the block's clock lagging by two hours. The stated allowance is in the other direction: the written timestamp can name a time up to about two hours after the time shown by the network clock.  
  Proposed fix: 区块所标的时间可以在网络时钟所示的时刻之后，最多超前约两小时；也可能在网络时钟所示的时刻之前。
- **F7** (major, segment 99): “每单位工作……会多找到一点区块” obscures that the comparison is the number of blocks found for the same work. “单独行动而占优” can mean gaining an advantage over other miners rather than coming out ahead after one's own costs.  
  Proposed fix: Use “因此，在接下来的两周里，投入同样多的计算工作，能挖到的区块会略多一些。” and “在 <a href="https://arxiv.org/abs/1902.03899">Goren 和 Spiegelman 的模型</a>中，算力足够大的矿工即使独自采取这种做法，也可能得大于失。”
- **F8** (major, segment 101): “全网平均时间” sounds like an average of clock readings, rather than the network-wide timing measures. The finding concerns the average forward shift in written block times.  
  Proposed fix: 我们用受检周期的数据衡量了全网的平均出块节奏和区块所标时间的平均偏移，没有发现幅度大到足以产生实质影响的平均推后。
- **F9** (major, segment 103): “用更新的区块重新运行” can mean rerunning on blocks that were modified, not on data that include more recently produced blocks. “如果结果有变，会成为新版本” leaves it unclear what is versioned and retained.  
  Proposed fix: 如果日后纳入后来产生的区块重新分析，将以注明日期的更新单独报告结果；如果结果有变化，将另发新版本，并保留本版本。
- **F10** (major, segment 107): “区块在周期末……变慢” makes the blocks themselves sound slower and loses the distinction between near the end and at the endpoint. The question is about blocks arriving less frequently near the end.  
  Proposed fix: 如果接近周期末尾时，出块因矿工无法控制的原因而放缓，手续费会像其他出块放缓之后那样上涨吗？
- **F11** (critical, segment 121): “慢 1.6%，已排除” and “74 秒（18 至 132 秒），已排除” read as if the observed estimates themselves were ruled out. The decision labels concern the pre-specified effects, as segment 123 explains. The exploration results would receive the same labels if read under that rule; they are not additional test decisions.  
  Proposed fix: 结果（确认）：H1 D1 = 0.0155（95% 区间 −0.0074 至 0.0386），慢 1.6%；判定为排除预先设定的效应。H2 D2 = 74 秒（18 至 132 秒）；判定为排除预先设定的效应。探索：H1 −0.0080，H2 −48 秒；若按同一规则解读，两项都会判为排除预先设定的效应。
- **F12** (critical, segment 123): “每项检验可检出的影响幅度都远小于该大小” can mean that all detectable effects are far smaller than the threshold. The English says the tests can detect even effects far smaller than the threshold.  
  Proposed fix: 因为每项检验都有能力检出幅度远小于该门槛的影响。
- **F13** (major, segment 127): “依据是冻结之前探索半的离散程度算出” leaves it unclear what was calculated before the freeze. The English says the detection benchmarks were calculated before the freeze, using the spread in the exploration half.  
  Proposed fix: 冻结的方案列出的检测幅度为：H1 为 3.2%（对数为 0.032；精确换算为 3.3%），H2 为 78 秒。这些数值是在方案冻结前根据探索数据的离散程度计算的。
- **F14** (critical, segment 141): “比网络时钟晚约两小时” can be read as lagging by two hours rather than showing a time up to about two hours ahead. That ambiguity changes which direction the stated limit applies to.  
  Proposed fix: 区块所标的时间可以在网络时钟所示的时刻之后，最多超前约两小时；也可能在网络时钟所示的时刻之前。
- **F15** (major, segment 150): “进入和离开最后一个区块的间隔” does not clearly identify two differences between recorded times. “区块 1 至 2,013 的平均值” can be read as averaging the block numbers or the recorded times themselves, rather than averaging the corresponding measure across those blocks.  
  Proposed fix: 由这些时间可算出最后一个区块与前、后相邻区块之间的两个时间间隔，但还不能算出完整的时间戳度量：计算还需要该周期第一个区块所标的时间（用于计算难度比值），以及该周期内编号 1 至 2,013 的区块所对应的偏移量的平均值（该周期第一个区块编号为 0）。
- **F16** (critical, segment 215): “会限制” states what the proposed rule will do without preserving “would.” The limit being described is conditional on adoption.  
  Proposed fix: Replace “<a href="https://bips.dev/54">共识清理提案（BIP 54）</a>会限制” with “<a href="https://bips.dev/54">共识清理提案（BIP 54）</a>若获采纳，就会限制”.
- **F17** (major, segment 215): “直接在两个杠杆上检验了周期边界” is a literal rendering that does not tell a Chinese reader what was tested. The two measures are block slowdown and a forward shift in the time written on blocks.  
  Proposed fix: 我们直接检验了周期边界处的两项指标：出块是否放缓，以及区块所标时间是否推后。
- **F18** (major, segment 221): “一个足够大的矿工仍可能单独行动而占优” can suggest that a miner would outperform others. In the model, the point is that a miner with enough computing power can gain more from acting alone than it loses by switching off.  
  Proposed fix: 在 <a href="https://arxiv.org/abs/1902.03899">Goren 和 Spiegelman 的模型</a>中，算力足够大的矿工即使独自采取这种做法，也可能得大于失。
- **F19** (critical, segment 226): “对单个区块两小时的普通推后仍然允许” states current permission rather than what would still be allowed under the proposal. It also leaves open whether the delay is in the time written on the block or in the block's arrival.  
  Proposed fix: 如果提案获采纳，通常情况下仍可将单个区块所标的时间往后设两小时。
- **F20** (major, segment 246): “橙色的行是检验” does not identify what the orange rows display. Their contrast with the grey rows is between the results from the tested half and those from the half explored first.  
  Proposed fix: 橙色各行显示受检的那一半周期的结果；灰色各行显示先探索的另一半周期的结果。
- **F21** (critical, segment 273): In “再减去周期中段的同一度量（+1.6%）,” the percentage appears to label the mid-period comparison being subtracted. It is the final test estimate after that subtraction.  
  Proposed fix: 检验中则是把最后一天的用时与之前五天的趋势比较，再减去周期中段按同样方法算出的差值；这样得到的检验结果是 +1.6%。
- **F22** (major, segment 274): “这些时期是描述性的” attaches the limitation to the periods themselves. The averages for those periods are descriptive; they were not results of separate tests.  
  Proposed fix: 按时期列出的平均值只用于描述，各时期未单独接受检验。先探索的那一半数据得出的各时期数值也不同。
- **F23** (critical, segment 281): “最后一个时间戳晚 74 秒” can be read as one timestamp being 74 seconds later than the actual time. This is the average difference for the last block of a period against the study's expected recorded time.  
  Proposed fix: 唯一测得的偏移是：各周期最后一个区块所标的时间平均比预期晚 74 秒，约为判定这一偏移是否有经济意义的门槛的八分之一。我们没有找出原因。
- **F24** (major, segment 283): “被提议的时间扭曲修复……就是针对这类攻击的” leaves “这类攻击” pointing to attacks on the difficulty rule generally. The proposal targets the specific time-warp attack, and the study did not test the proposed fix.  
  Proposed fix: <a href="https://bips.dev/54">BIP 54</a> 是一项旨在防范时间扭曲攻击的提案，本研究并未检验这项提案能否奏效。

## Could not verify

- In segment 152, “before looking” does not specify whether it refers to looking at data or at confirmation results. The translation chooses the latter, which is consistent with the disclosure in segments 121 and 123, but the heading alone does not settle the reference.
- The supplied segments do not include the referenced page's approved Chinese title, so I could check the meaning of the bracketed title in segment 107 but not whether it matches that page's published wording.

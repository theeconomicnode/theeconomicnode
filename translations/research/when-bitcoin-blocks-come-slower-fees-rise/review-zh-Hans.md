# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0e2b1eb717cdb7ffde76c7fc75503d244466e98145bb3d6d764edeade9b54fd3`; 40494 tokens in, 13429 out; about $0.22.

## Verdict

Only after the fixes below. Several standalone passages can be read as reporting total fees rather than fees per unit of block space. The translation also needs to distinguish an unresolved result from evidence of no effect, and mechanisms the study did not observe from mechanisms it looked for but did not find.

## Findings

- **F1** (critical, segment 2): “区块有多满、大矿工是否有影响” can be read as leaving two different questions open: how full the blocks were, and whether large miners mattered. The English leaves open whether full blocks or large miners affected the relationship just described.  
  Proposed fix: 区块满载或大型矿工是否会影响上述关系，还没有确定。
- **F2** (critical, segment 10): “手续费较高，其中低费率一端涨幅最大” appears to switch from total fees to fee rates within the same standalone finding. The study measured fees per unit of space throughout.  
  Proposed fix: <b>2016 至 2024 年，比特币每天生成的区块较少时，每单位区块空间的手续费较高，其中最低一档涨得最多。</b>
- **F3** (critical, segment 23): In a standalone chart title, “典型手续费高出约 36%” can be read as saying that the typical total fee per transaction was about 36% higher. The percentage is for the typical fee per unit of block space.  
  Proposed fix: 比特币每天的区块少 10% 时，每单位区块空间的典型手续费高出约 36%
- **F4** (major, segment 24): “通常的手续费更高” does not identify the chart’s measure and can suggest that total transaction fees were higher.  
  Proposed fix: 交易要等待下一个区块，也就是下一批交易。区块生成得较慢时，每单位区块空间的典型手续费较高。
- **F5** (major, segment 25): In standalone alt text, “便宜一端” and “昂贵一端” do not say what is cheaper or dearer. A reader can mistake these for groups of blocks rather than levels of the price paid per unit of space.  
  Proposed fix: 条形图显示：2016 至 2024 年，在比特币日均区块数少 10% 的两周周期里，每单位区块空间的手续费高出多少。各档均附 95% 区间：低费率档 +79%（46% 至 104%），中间档即典型费率 +36%（21% 至 46%），高费率档 +16%（8% 至 24%）。
- **F6** (major, segment 30): In standalone alt text, “便宜一端” and “昂贵一端” do not say what is cheaper or dearer. A reader can mistake these for groups of blocks rather than levels of the price paid per unit of space.  
  Proposed fix: 条形图显示：2016 至 2024 年，在比特币日均区块数少 10% 的两周周期里，每单位区块空间的手续费高出多少。各档均附 95% 区间：低费率档 +79%（46% 至 104%），中间档即典型费率 +36%（21% 至 46%），高费率档 +16%（8% 至 24%）。
- **F7** (critical, segment 34): “估计值仍可能落入的范围” says that the estimated value might fall somewhere in the interval. The line shows the range the data leave open around the plotted estimate, not where that point estimate might be.  
  Proposed fix: 细线：数据仍容许的范围（95% 区间）。
- **F8** (critical, segment 51): “典型手续费上升” leaves the count of 78 periods open to being read as a count of increases in the typical total transaction fee. It refers to increases in the typical fee per unit of space.  
  Proposed fix: 在比特币日均区块数比上一周期少的 124 个两周周期中，有 78 个周期的每单位区块空间典型手续费上升
- **F9** (critical, segment 53): “点越靠右，表示每天生成的区块比前一个周期少得越多” describes the whole horizontal scale as increasingly large declines. The chart also includes periods that were faster than the one before; farther right means slower relative to that comparison, not necessarily fewer blocks.  
  Proposed fix: 点越靠右，表示该周期相对于前一周期的区块生成速度越慢。
- **F10** (critical, segment 68): “点越靠右，表示每天生成的区块比前一个周期少得越多” describes the whole horizontal scale as increasingly large declines. The chart also includes periods that were faster than the one before; farther right means slower relative to that comparison, not necessarily fewer blocks.  
  Proposed fix: 点越靠右，表示该周期相对于前一周期的区块生成速度越慢。
- **F11** (critical, segment 87): “没有一种被观察到” can read as a negative observation: the researchers looked for the mechanisms and saw none. The limitation is that the study did not directly observe any of those possible mechanisms.  
  Proposed fix: 本研究没有直接观测其中任何一种机制。
- **F12** (major, segment 95): “为什么交易不是支付” can imply that a transaction cannot be a payment. The reference distinguishes a recorded transaction from what can be identified as an economic payment.  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">为什么不能把交易等同于支付</a>
- **F13** (major, segment 136): “便宜减昂贵与相对满载程度的区间” does not identify the quantities whose intervals were new. It can be read as intervals for a fee-level gap and for how full blocks were, rather than for two contrasts in estimated slopes.  
  Proposed fix: 这次运行新增了 bootstrap 区间、固定的满载分组划分、低费率端与高费率端斜率之差的区间、满载分组斜率相对差异的区间，以及敏感性分析。
- **F14** (major, segment 136): “最低合格样本” sounds like a standard for whether an individual sample qualifies. The protocol item is the minimum size of the eligible sample.  
  Proposed fix: 最低合格样本量
- **F15** (major, segment 141): “交易所的批量处理” could mean processing anything in batches, including exchange trades. Here the mechanism is batching payments on Bitcoin.  
  Proposed fix: 交易所的批量支付与服务需求
- **F16** (major, segment 151): “为什么交易不是支付” can imply that a transaction cannot be a payment. The reference distinguishes a recorded transaction from what can be identified as an economic payment.  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">为什么不能把交易等同于支付</a>
- **F17** (critical, segment 156): “顺序可能错乱最多约两小时” can mean that the timestamps remain disordered for up to about two hours. The figure is the approximate maximum amount by which timestamps can go backward in block order.  
  Proposed fix: 区块时间戳由矿工设定；按区块顺序排列时，时间戳可能倒退最多约两小时，相对于两周的跨度很小。
- **F18** (major, segment 164): “每虚拟字节的 sats” uses the unit before explaining what a sat is. The in-text definition in segment 217 comes after this first use.  
  Proposed fix: （按区块权重计算，不含 coinbase；以每虚拟字节多少 sats 计，一个 sat 是一个比特币的一亿分之一）
- **F19** (critical, segment 197): “我们的中位斜率 2.9” can mean the median of several slope estimates. The number is the magnitude of the slope for the median fee rate, as shown by the negative slope reported earlier.  
  Proposed fix: 我们的中位手续费费率回归斜率的绝对值为 2.9，高于这一范围
- **F20** (major, segment 197): “优先级违规” suggests a violation of a formal rule, potentially a Bitcoin protocol rule. The English reports departures from the expected priority order, not invalid blocks.  
  Proposed fix: 未按优先顺序纳入交易的情况
- **F21** (critical, segment 235): “我们没有观察到出价、等待中的交易或延迟” can mean the researchers looked for these things but found none. The point is that the study did not observe them, so it cannot distinguish the proposed mechanisms.  
  Proposed fix: 本研究没有采集出价、等待中的交易或延迟情况的数据，所以这些只是可能的解释，不是研究发现。
- **F22** (major, segment 235): “服务的批量处理” could refer to batch processing of any service operation. The alternative mechanism is service providers batching payments.  
  Proposed fix: 服务商的批量支付
- **F23** (critical, segment 237): “计划在 2027 年进行” makes 2027 a commitment about when the test will run. Elsewhere the source specifies 2027 as the period supplying the unseen data, without giving a run date.  
  Proposed fix: 首次真正的样本外检验计划使用 2027 年的数据；该检验尚未运行，而且一年只有约 26 个两周周期对，因此未必能得出定论。
- **F24** (critical, segment 238): “数据没有证实这一点” introduces confirmation language where the English says the data did not establish the result.  
  Proposed fix: 数据未能确立这一点。
- **F25** (critical, segment 239): “反应即使有差别也是更弱” implies that any real difference must be in the weaker direction. The English qualifies the direction of the estimates, and the next sentence explicitly says that one interval includes a stronger response.  
  Proposed fix: 两种衡量方式得到的估计值都与限制预测的方向相反：从估计值看，挖矿较集中时，反应反而偏弱。
- **F26** (critical, segment 240): “手续费并未明显涨得更多” can read as a finding that there was no appreciable extra increase. The source headline says the evidence did not clearly establish whether there was an extra increase.  
  Proposed fix: 尚不能确定比特币区块更满时手续费是否涨得更多
- **F27** (major, segment 242): “各点均附 95% 区间” replaces the English’s plain-language description with an unexplained statistical label in standalone alt text.  
  Proposed fix: 2016–2024 年的图中，各点旁的线段显示数据仍容许的范围（95% 区间）。这些范围都不足以确定：比特币区块（成批处理的交易）更满时，或少数大型矿工生成大部分区块时，手续费是否涨得更多。
- **F28** (major, segment 245): “大型矿池集中度” suggests that concentration was calculated only among large pools. The label refers to whether block production was concentrated among a few large pools, under the lower assignment scenario.  
  Proposed fix: 出块集中在少数大型矿池的程度（下界情景）
- **F29** (major, segment 246): “大型矿池集中度” suggests that concentration was calculated only among large pools. The label refers to whether block production was concentrated among a few large pools, under the upper assignment scenario.  
  Proposed fix: 出块集中在少数大型矿池的程度（上界情景）
- **F30** (major, segment 248): “各点均附 95% 区间” replaces the English’s plain-language description with an unexplained statistical label in standalone alt text.  
  Proposed fix: 2016–2024 年的图中，各点旁的线段显示数据仍容许的范围（95% 区间）。这些范围都不足以确定：比特币区块（成批处理的交易）更满时，或少数大型矿工生成大部分区块时，手续费是否涨得更多。
- **F31** (major, segment 251): “大型矿池集中度” suggests that concentration was calculated only among large pools. The label refers to whether block production was concentrated among a few large pools, under the lower assignment scenario.  
  Proposed fix: 出块集中在少数大型矿池的程度（下界情景）
- **F32** (major, segment 252): “大型矿池集中度” suggests that concentration was calculated only among large pools. The label refers to whether block production was concentrated among a few large pools, under the upper assignment scenario.  
  Proposed fix: 出块集中在少数大型矿池的程度（上界情景）
- **F33** (major, segment 261): “大型矿池集中度” suggests that concentration was calculated only among large pools. The table row refers to whether block production was concentrated among a few large pools, under the lower assignment scenario.  
  Proposed fix: 出块集中在少数大型矿池的程度（下界情景）
- **F34** (major, segment 263): “大型矿池集中度” suggests that concentration was calculated only among large pools. The table row refers to whether block production was concentrated among a few large pools, under the upper assignment scenario.  
  Proposed fix: 出块集中在少数大型矿池的程度（上界情景）
- **F35** (critical, segment 269): “区块数每变动 1%” refers to a block count rather than the daily block rate. Each complete difficulty period contains a fixed number of blocks; it is the pace that varies. “−1 到 +1” should also stay attached to the percentage change in the fee rate.  
  Proposed fix: （26 个周期对；日均区块数每变动 1%，典型手续费费率约变动 0%，估计的费率变动范围约为 −1% 至 +1%）
- **F36** (major, segment 271): “冻结运行之后” is unclear about what was frozen and can read as if the run itself froze. The disclosure is that the descriptive counts were added after the test had been run under the frozen protocol.  
  Proposed fix: 原始计数是在按冻结方案运行检验之后补充的，仅用于描述数据，不是新的检验。
- **F37** (critical, segment 274): “没有一种被观察到” can read as a negative observation: the researchers looked for the mechanisms and saw none. The limitation is that the study did not directly observe any of those possible mechanisms.  
  Proposed fix: 本研究没有直接观测其中任何一种机制。

## Could not verify

- The exact English title of the linked methods note in segments 95 and 151 is not supplied. The fixes address the link text; if the link cites the note by title, confirm the title and use the required English title followed by the Chinese translation in square brackets.
- The contents of study.json were not supplied, so I could not verify whether “provenance” in segment 166 is a literal field name that should be retained.
- The supplied text does not include any separately rendered equation after segment 172 or the rendered charts. I could review the supplied chart text, but not its placement or correspondence to the plotted marks.

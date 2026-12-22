# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `146e1709cad6609199469529c09caacabea6b34d0fd729720a42b1023ecc6dc5`; 39272 tokens in, 12955 out; about $0.10.

## Verdict

Only after the fixes below. The translation currently changes the force of the headline, blurs the distinction between block intervals and recorded timestamps, and misstates several comparisons and limitations. In particular, the chart percentages and the disclosure about access to the confirmation data need correction before publication.

## Findings

- **F1** (critical, segment 1): “可能会联手” suggests that miners might take the action; the English first states that they had the ability to do so, then asks whether they did. “让它变慢” also leaves the standalone title unclear about what would slow down.  
  Proposed fix: 比特币矿工可以联手放慢出块。他们这样做了吗？
- **F2** (critical, segment 4): “可能会联手让它变慢” shifts from the miners’ ability to slow block production to the possibility that they might act together.  
  Proposed fix: 比特币矿工可以联手放慢出块。他们这样做了吗？
- **F3** (critical, segment 5): “在每两周一次的调整之前一起放慢” drops both “all” and “just before.” The English example assumes that all miners slow down shortly before the adjustment.  
  Proposed fix: 如果所有矿工都在每两周一次的难度调整即将到来时放慢出块，那么调整后，每位矿工挖矿都会变得更容易。
- **F4** (critical, segment 12): “区块时间和区块上所写的时间” can read as two names for the same timestamps. The standalone finding distinguishes the time between blocks from the times written on them.  
  Proposed fix: <b>在比特币的 235 个两周周期中，从全网平均来看，无论是出块间隔还是区块所标的时间，都没有呈现出幅度大到足以产生实际影响的规律。</b>
- **F5** (major, segment 25): “比特币的区块……慢了” replaces the English title’s plain description of transaction batches with an unexplained term and does not say what was slower: the rate at which new batches appeared.  
  Proposed fix: 比特币记录成批交易的间隔，在 14 天周期的最后一天比平常长 1.4%
- **F6** (major, segment 26): “新区块变慢了吗” does not make clear that the question is whether new blocks came less frequently, rather than whether processing the blocks took longer.  
  Proposed fix: 两周周期临近结束时，新区块出得更慢吗？按天展示 235 个两周周期的平均值
- **F7** (major, segment 27): “比特币从未比平常慢超过 1.4%” reads as a claim about Bitcoin generally. The limit applies to the average block-production times plotted for the 14 days.  
  Proposed fix: 折线图，14 天中每天一个点，每个点代表 235 个两周周期的平均值。按这些日均值，比特币出块最慢的是第 14 天，比平常慢 1.4%；其他各天的放慢幅度都没有超过这个数值。5% 处的虚线仅用于提供尺度参照。
- **F8** (major, segment 33): “比特币从未比平常慢超过 1.4%” reads as a claim about Bitcoin generally. The limit applies to the average block-production times plotted for the 14 days.  
  Proposed fix: 折线图，14 天中每天一个点，每个点代表 235 个两周周期的平均值。按这些日均值，比特币出块最慢的是第 14 天，比平常慢 1.4%；其他各天的放慢幅度都没有超过这个数值。5% 处的虚线仅用于提供尺度参照。
- **F9** (critical, segment 48): “所标时间落后” can mean the recorded time lagged behind the reference and was therefore earlier. The chart shows timestamps that were later than expected.  
  Proposed fix: 比特币两周周期最后一个区块的所标时间，按年份分组平均比预期晚 32 至 131 秒
- **F10** (major, segment 72): “一段年份的平均值，没有单独检验” does not identify what was averaged and can make the column, rather than the subgroup, sound like the unit of testing.  
  Proposed fix: 每根柱子表示用于检验的那一半数据中某一组年份的平均时间戳偏移。研究没有单独检验各年份组；另一半数据给出的数值不同（2022–26 年为 −12 秒）。
- **F11** (major, segment 84): “给最后一天的 144 个区块计时” can imply direct timing of arrivals. “减去……同一比较” also leaves unclear that a value calculated using the same comparison is subtracted.  
  Proposed fix: 检验出块是否放慢时，我们根据区块所标的时间算出最后一天 144 个区块的用时，并与此前五天的出块节奏作比较。然后减去在周期中段按同样方法算出的差值；周期中段并不临近重置（<a href="/glossary/#last-day-slowdown">定义</a>）。
- **F12** (major, segment 85): “进入最后一个区块的间隔” and “离开它的间隔” do not clearly identify the two timestamp differences. “不读取” also obscures the limitation: recorded timestamps do not measure actual arrival times or clock changes.  
  Proposed fix: 在时钟检验中，我们比较前一个区块到最后一个区块、最后一个区块到后一个区块的两个时间间隔。最后一个区块的时间标得过晚，会使前一个间隔变长、后一个变短（<a href="/glossary/#timestamp-shift">定义</a>）。这里比较的是区块所标时间之间的间隔，并不测量区块实际何时到达，也不测量时钟被调动了多少。
- **F13** (critical, segment 91): “最多提前约两小时设定” can mean setting the timestamp two hours in advance or setting it earlier than the network clock. The English means the recorded time may be later than the network clock by up to about two hours, and may also be earlier.  
  Proposed fix: 区块所标的时间最多可比网络时钟晚约两小时，也可能比网络时钟早。
- **F14** (critical, segment 99): “不一定” means “not necessarily,” rather than saying that profitability is not clear. “放弃了自己的区块” can also imply surrendering blocks already mined, rather than forgoing blocks the miners might have found during the shutdown.  
  Proposed fix: Opening: “是否划算并不明显。” Shutdown sentence: “矿工关掉机器后，就放弃了停机期间本可挖到的区块，而大部分好处归其他矿工。”
- **F15** (critical, segment 101): “没有发现有意义的平均推动” does not identify the measured result. In this answer, “push” refers to recorded block times being later, not an unspecified influence on the network.  
  Proposed fix: 我们考察了受检周期中全网的平均时间数据，没有发现区块所标时间的平均偏晚幅度大到足以产生实际影响。
- **F16** (critical, segment 103): “以后用更新的区块重新运行，会……” can read as an announcement that a rerun will take place. The English says how a rerun would be reported if it took place.  
  Proposed fix: 如果以后用较新的区块重新运行分析，我们会另行发布注明日期的更新；如果结果有变，就会发布新版本，同时保留本版本。
- **F17** (critical, segment 107): In the cited title, “比特币有时会变慢” turns a question about episodes in the past into a habitual or prospective claim and leaves the reader to guess that it refers to block production.  
  Proposed fix: Replace the bracketed translation only: [比特币曾有过出块较慢的时候。那些时候手续费上涨了吗？]
- **F18** (critical, segment 121): “用时的对数” omits the explicit natural logarithm in the H1 definition. “向前偏移” can be read as an earlier timestamp, but positive H2 denotes a shift toward a later time.  
  Proposed fix: For H1: “最后一个窗口用时的自然对数（ln）”. For H2, replace “即 t<sub>h</sub> 的向前偏移” with “即对 t<sub>h</sub> 偏晚幅度的估计”.
- **F19** (critical, segment 123): “不利于所设定的平均影响的证据” can sound as if the evidence has an adverse effect on the phenomenon. “都能检测到” also risks promising detection rather than describing the tests’ detection capability.  
  Proposed fix: 按方案，这构成了反对“存在所设定的平均影响”这一判断的证据，而不只是“没有检测到影响”，因为每项检验可检出的影响幅度都远低于该门槛。
- **F20** (major, segment 127): “同一数字” implies that the numerical values are identical. The protocol uses the same measure of detection capability on each half and obtains different values.  
  Proposed fix: 冻结的分析还根据用于确认的那一半数据自身的离散程度，按同样方法算出了检测能力：3.4%（对数为 0.033）和 80 秒。
- **F21** (critical, segment 133): “最后一天超额减去安慰剂 0.0155” can be read as saying that 0.0155 is the value to subtract. It is the result after subtraction.  
  Proposed fix: 最后一天的超额减去安慰剂对照值后，结果为 0.0155
- **F22** (critical, segment 136): “各个矿池的相互抵消行为” can presuppose that offsetting behavior by the pools occurred. The English leaves the entire explanation unresolved, including whether there was offsetting behavior that hid an effect.  
  Proposed fix: 尚未弄清是否有个别矿池的行为相互抵消，从而掩盖了较小或孤立的影响。
- **F23** (critical, segment 141): “最多提前约两小时设定” can reverse the direction of the permitted difference or imply that the act of setting the timestamp takes place in advance.  
  Proposed fix: 区块所标的时间最多可比网络时钟晚约两小时，也可能比网络时钟早。
- **F24** (major, segment 144): “包含进入以新难度挖出的第一个区块的间隔” obscures exactly which gap the last window includes. It spans the last block of one period and the first block mined at the new difficulty.  
  Proposed fix: 窗口 14 到下一个周期的第一个区块为止，因此包含从本周期最后一个区块到下一个周期第一个按新难度挖出的区块之间的间隔。
- **F25** (critical, segment 150): “高度可被 2,016 整除再减一” can be read as first taking the height of the last block to be divisible by 2,016. The last block’s height is one less than a multiple of 2,016.  
  Proposed fix: 一个周期最后一个区块（区块高度等于 2,016 的某个整数倍减一）
- **F26** (critical, segment 152): “查看确认数据之前” makes an explicit claim that the confirmation data had not been viewed. The English heading leaves the object of “looking” unstated, and the documented sequence establishes only that the tests were fixed before the confirmation results were computed.  
  Proposed fix: 在看到确认结果前，我们定下了哪些检验
- **F27** (major, segment 153): “提出” dates the posing of the question, not its formal recording. The date in the English is the filing date.  
  Proposed fix: 这个研究问题于 2026 年 12 月 14 日登记。按时间顺序：
- **F28** (critical, segment 207): “排除零并不是一项单独冻结的决定” makes the caveat sound like a decision about whether zero was excluded. The caveat is that exclusion of zero was not a separate pre-specified decision criterion.  
  Proposed fix: 但冻结的方案并未把区间是否排除零另列为一项判定标准
- **F29** (major, segment 209): “进入下一个周期第一个区块的间隔” does not say where that interval starts. The included interval crosses the boundary between periods.  
  Proposed fix: 与最后一个窗口一样，这项比较也包括从本周期最后一个区块到下一个周期第一个区块的时间间隔。
- **F30** (critical, segment 213): “两半都给出相同的结果” can mean the two halves agree with each other. The English says the rerun reproduces each half’s own original results.  
  Proposed fix: 我们发布其中的区块高度和时间两列，分析只读取这两列。仅用这两列重新运行，就能分别复现两半数据各自的原始结果。
- **F31** (major, segment 215): “延迟开工的矿工（‘挖矿空档’）” attaches the term to the miners, but “mining gaps” names the gaps created by delaying the start of mining.  
  Proposed fix: <a href="https://arxiv.org/abs/2606.03153">Kim and Seo</a> 对矿工延迟开始挖矿所形成的“挖矿空档”进行了建模
- **F32** (critical, segment 215): “据提议这可以堵上” presents the proposed change’s ability to stop the attack as part of the claim. The English states the proposal’s purpose and says this study did not test whether it would work.  
  Proposed fix: Replace “据提议这可以堵上由多数算力发动的时间扭曲攻击；我们不检验它是否能做到” with “这项提案旨在防范掌握多数算力的矿工发动的时间扭曲攻击；本研究没有检验该提案能否奏效”.
- **F33** (major, segment 221): “放弃了自己的区块” can suggest surrendering existing blocks, and “变容易的挖矿……属于每一位矿工” does not say clearly that every miner shares the benefit of the lower difficulty.  
  Proposed fix: 关掉机器的矿工会放弃在停机期间本可挖到的区块。之后挖矿变容易，所有矿工都能从中受益，包括继续挖矿的矿工。
- **F34** (critical, segment 226): In the description of the proposed rule, “早两个多小时” can mean a little over two hours. The English specifies a strict limit: no more than two hours earlier.  
  Proposed fix: 按这项提案，一个周期的第一个区块所标的时间，最多只能比前一个区块所标的时间早两小时。
- **F35** (major, segment 228): “比特币的放慢” does not tell a standalone reader what slowed down. The chart compares a slowdown in block production and a delay in the times written on blocks with their respective thresholds.  
  Proposed fix: 比特币出块放慢和区块所标时间偏晚的幅度，都远低于各自具有实际意义的门槛
- **F36** (critical, segment 230): “区块变慢达到 32%。区块上的时间标晚达到 12%” can be read as a 32% slowdown and a 12% delay. These percentages are shares of two different thresholds, not the measured changes themselves.  
  Proposed fix: 每根柱子表示一项结果占其各自门槛的比例。100% 处的虚线表示事先设定的最小有实际意义的幅度。出块放慢的幅度为其门槛的 32%，区块所标时间偏晚的幅度为其门槛的 12%。两项指标的单位不同，不能直接比较。
- **F37** (critical, segment 236): “区块变慢达到 32%。区块上的时间标晚达到 12%” can be read as a 32% slowdown and a 12% delay. These percentages are shares of two different thresholds, not the measured changes themselves.  
  Proposed fix: 每根柱子表示一项结果占其各自门槛的比例。100% 处的虚线表示事先设定的最小有实际意义的幅度。出块放慢的幅度为其门槛的 32%，区块所标时间偏晚的幅度为其门槛的 12%。两项指标的单位不同，不能直接比较。
- **F38** (critical, segment 246): “与它自己的那一条线比较” can direct readers to compare a point with its own 95% interval, since the preceding sentences call the interval a line. The English directs readers to compare each result with its own threshold.  
  Proposed fix: 所以每个点只能与该指标各自的门槛比较。
- **F39** (critical, segment 270): “排除零并不是一项单独冻结的决定” obscures the distinction between an observed interval excluding zero and a decision criterion fixed before the test.  
  Proposed fix: 该区间不含零，但冻结的方案并未把区间是否排除零另列为一项判定标准，而且先探索的那一半数据没有显示同样的规律（−48 秒，区间含零）。
- **F40** (critical, segment 273): “把这条直线拉高（+1.4%）” assigns +1.4% to the amount by which the fitted line was pulled up. It is the last day’s measured deviation from that line. “考虑了周期内算力的增长” also makes growth sound observed rather than something the fit allows for.  
  Proposed fix: Replace the first phrase about the line with “与用全部十四天的数据拟合的直线比较（这种拟合允许周期内算力增长反映在趋势中）”. Replace the comparison with “这里用全部十四天的数据拟合一条直线；最后一天的出块用时相对这条线的偏差为 +1.4%，而该天的数据本身也会拉高这条线”.
- **F41** (critical, segment 274): “较早的那一半” reads as the chronologically earlier half of the observation period. The figures come from the interleaved half that was explored first.  
  Proposed fix: 而先探索的那一半数据给出的各时期数值不同。
- **F42** (major, segment 281): “向每位矿工提供了……共同回报” can imply that the rule directly pays a reward for coordinated slowing. The English describes a shared benefit of easier mining alongside a cost borne by miners who slow down.  
  Proposed fix: 按比特币的难度规则，如果矿工一起放慢出块，所有矿工都能从随后的难度降低中受益，但参与放慢的矿工要自行承担成本。
- **F43** (major, segment 283): “针对的就是它，而本研究不检验它” leaves two consecutive pronouns with different referents and can make it sound as though BIP 54 targets the difficulty rule itself.  
  Proposed fix: 拟议中的 <a href="https://bips.dev/54">BIP 54</a> 旨在防范时间扭曲攻击，本研究并未检验这项修正方案。
- **F44** (major, segment 286): “在那里，时间是原因” turns block timing into time in the abstract. “全网没有发现” then makes the network, rather than the researchers, the subject of the finding.  
  Proposed fix: 在那项研究中，出块节奏是影响手续费的原因。本研究问的是，矿工自身是否影响了出块节奏或区块所标的时间。从全网平均来看，我们没有发现幅度大到足以产生实际影响的出块放慢或所标时间偏晚。
- **F45** (major, segment 327): “外部 AI 审查，方法与编辑” can be read as listing editing among the activities performed by AI. The English identifies the two kinds of review: methods review and editorial review.  
  Proposed fix: 外部 AI 审查：方法审查与编辑审查（AI 审查，不是同行评审）
- **F46** (major, segment 328): “方法与编辑” does not clearly say that both kinds of review were completed and accompanied by the authors’ responses.  
  Proposed fix: 已完成（2026 年 12 月 15 日）：方法审查与编辑审查，附我们的回应

## Could not verify

- Whether the translated title of the linked fees study in segment 107 matches the title on its published Simplified Chinese page.
- How chart text appears in the rendered graphics, including whether any supplied labels are clipped.

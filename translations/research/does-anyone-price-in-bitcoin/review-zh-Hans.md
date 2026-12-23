# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0d77625902200fa0d524535d1bcbe58040ca8dcdb19842a47ed58a97c84269d5`; 18012 tokens in, 9288 out; about $0.13.

Segments reviewed this round: [11, 12, 13, 14, 15, 21, 23, 31, 32, 40, 61, 87, 90, 96, 108, 131, 134, 137, 174, 182, 185, 188, 191, 243, 266, 277, 297, 298, 304] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. Several passages obscure which amounts were counted, change the scope of a result or limitation, or use unexplained terminology in chart text that needs to stand on its own.

## Findings

- **F1** (major, segment 11): “约值十美元” and “约值一美元” add dollar equivalents that the English does not give here. Without an exchange-rate reference, readers can mistake them for dollar values that stay fixed along with the bitcoin steps.  
  Proposed fix: 2025 年，小额币（价值低于 100 美元的单独一份比特币）折合美元后常为整额。美元整额的占比高于按较大固定比特币单位统计的整额占比，但按较小固定单位统计的结果并不逊色。
- **F2** (major, segment 12): “较细的固定比特币步长……下的情形并不落后” leaves readers to guess what is not behind what. The comparison is with the dollar-round share, not the coarse-step share. The parentheticals also add dollar equivalents without stating the exchange-rate basis.  
  Proposed fix: 去年的小额币（价值较小的单独一份比特币）中，折合美元后为整额的比例，约为金额恰好是较大固定比特币单位整数倍的比例的两倍。按较小固定比特币单位计算的整额占比并不低于美元整额占比。
- **F3** (major, segment 13): “较粗的固定比特币步长” and “较细的固定比特币步长” make the standalone result depend on specialist terminology. The comparison is between amounts that fit fixed bitcoin units of two different sizes and amounts that are round in dollars.  
  Proposed fix: 2025 年，按美元计为整额的比例，高于金额恰为一个约合十美元的固定比特币单位整数倍的比例。改用约合一美元的固定比特币单位时，小额组中有 5.6% 的金额恰为该单位的整数倍；美元整额占比并未超过这一比例。
- **F4** (major, segment 14): “约值十美元” and “约值一美元” add exchange-rate-dependent equivalents to a source that specifies only the relative sizes of the bitcoin steps.  
  Proposed fix: 大额币的情况相反：按比特币计为整额比按美元计为整额更常见。2025 年，在小额币（价值低于 100 美元的单独一份比特币）中，美元整额占比高于按较大固定比特币单位统计的整额占比，却不高于按较小固定比特币单位统计的整额占比。
- **F5** (major, segment 15): “约值十美元” and “约值一美元” add dollar equivalents not stated here and can make the fixed bitcoin units sound fixed in dollars as well.  
  Proposed fix: 这是一条线索，不是证明。2025 年，在小额币（价值低于 100 美元的单独一份比特币）中，折合美元后为整额的情形，比金额恰为较大固定比特币单位整数倍的情形更常见。改用较小的固定比特币单位后，金额恰为该单位整数倍的情形与美元整额同样常见。
- **F6** (critical, segment 21): “无法告诉你任何东西是以什么定价的” does not explicitly say that the unknown is the currency of denomination. “金额是怎样写出来的” can also suggest that the study shows how someone entered or produced the amount, rather than what amounts appear in the record.  
  Proposed fix: 本研究无法确定任何商品或其他事物是用哪种货币定价的。它展示的是记录中出现的金额是什么样的：
- **F7** (major, segment 23): “小额币中金额恰为较细的固定比特币步长整数倍” makes the chart description rely on the reader knowing what a bitcoin “步长” is.  
  Proposed fix: 逐年显示比特币小额币中，金额恰好是一个较小固定比特币单位的整数倍的占比，并分别列出早期和近年的平均占比。
- **F8** (major, segment 31): “较粗的固定比特币步长” is unexplained jargon in a standalone chart label. The label should identify what the 10.9% is a share of and what amounts qualify.  
  Proposed fix: 在大额比特币金额中，10.9% 恰为一个约合十美元的固定比特币单位的整数倍，0.4% 按美元计为整额
- **F9** (major, segment 32): “较细的固定比特币步长” makes the 12.2% result unnecessarily hard to interpret without the article. It is the share within the large-amount group whose values are exact multiples of a fixed bitcoin unit worth about a dollar.  
  Proposed fix: 2025 年，按比特币金额大小分组，比较按美元和按比特币计为整额的比例；大额组中，12.2% 的金额恰为一个约合一美元的固定比特币单位的整数倍。
- **F10** (critical, segment 61): “多数输出按两种单位都不算整额” can read as a claim about outputs generally. “Most” refers back to the large outputs under discussion.  
  Proposed fix: 这类大额输出中，多数既不是美元整额，也不是比特币整额：
- **F11** (critical, segment 87): “10,000 sats 占比” and “1,000 sats 占比” can mean the shares of outputs worth exactly those amounts. The measures count exact multiples of the respective steps.  
  Proposed fix: 明确写作“金额恰为 10,000 sats 整数倍的输出占比”和“金额恰为 1,000 sats 整数倍的输出占比”；后面再次提到前者时，可写“按较大固定单位统计的占比”。
- **F12** (critical, segment 87): “在排除……以及把比较起点设在 2016 年时” can read as one check applying both changes together. The English says the decline persists under each change separately.  
  Proposed fix: 无论是排除 2015 年七月至 9 月的数据（按日期区间排除，并非按识别出的垃圾活动排除），还是把比较起点设在 2016 年，这一下降都依然存在。
- **F13** (major, segment 90): “定年规则” and “交叉年份” do not make clear that 2025 is the start of the sustained dollar lead under the rule, not the first year in which dollars were ahead. The very next sentence reports earlier years with a dollar lead.  
  Proposed fix: 将“定年规则”改为“判定领先起始年份的规则”，将“它给出了同一个交叉年份，即 2025 年”改为“按这一规则，美元开始持续领先的年份相同，都是 2025 年”。
- **F14** (critical, segment 108): “无法识别哪些是代币输出” resolves “can't identify them” into a specific limitation about labeling individual outputs. The English ties the limitation to the token protocols suggested by the timing and does not specify that narrower identification task.  
  Proposed fix: 这一时间走势与代币协议活动相符，但凭这些数据无法识别这类活动。
- **F15** (critical, segment 134): “金额达到一个完整步长之后” includes the exact threshold, although the source discusses amounts above it. “变得不符合……网格的条件” can also mean failing the exact-multiple test, rather than falling below the threshold and becoming ineligible to pass at all.  
  Proposed fix: 将“金额达到一个完整步长之后”改为“金额超过这一门槛时”；将“本页没有估计有多少小额输出变得不符合 10,000 sats 网格的条件”改为“本页没有估计有多少小额输出后来低于 10,000 sats，因而不再有可能通过这一判据”。
- **F16** (major, segment 134): “规模上的部分模式” does not identify the size variable and can be read as referring to transaction scale rather than differences by output amount.  
  Proposed fix: 不同金额大小之间的部分差异，以及整额占比下降的一部分，可能由这一门槛造成，而非由行为造成。
- **F17** (major, segment 137): “无论哪一方” suggests two parties, and “偶然背景” does not tell readers what was subtracted. This passage explains that one output can satisfy both criteria and that only the dollar share has had its expected chance share subtracted in the main comparison.  
  Proposed fix: <b>比较两种结果时：</b>当比特币价格接近某个美元整额时，同一个输出可能同时满足两种整额判据。美元整额占比扣除了随机情况下预计出现的占比，比特币整额占比则未作调整。
- **F18** (critical, segment 182): “这一下降不是冻结检验的结果” describes what a test did not produce rather than saying the analysis of this decline was not a frozen test. “这项计算” also narrows the broader category of added coarse calculations to the single decline just mentioned.  
  Proposed fix: 对这一下降的分析不属于方案冻结时定下的检验，仅为描述性分析。本页新增的较粗步长计算及其他新增计算仅用于描述或探索，不决定结果类别。
- **F19** (major, segment 185): “CoinJoin 输出是另一个假设；它们落在何处尚不清楚” makes the outputs themselves sound hypothetical. The hypothesis is that CoinJoin outputs might help explain the result; their classification in the analysis is unknown.  
  Proposed fix: CoinJoin 输出也可能是一个解释，但尚不清楚这些输出在统计中会归入哪一类。
- **F20** (major, segment 188): The standalone title starts with “小额币” and relies on “较粗的固定比特币步长” to identify the comparison. That does not plainly tell a new reader that both counts are for small pieces of bitcoin.  
  Proposed fix: 逐年比较比特币小额币：每 100 枚中，折合美元为整额的，比金额恰为较大固定比特币单位整数倍的多多少枚？
- **F21** (major, segment 191): “向右：美元更高；向左：比特币更高” can sound like a price comparison, and “平静日” does not say what is calm in a chart note that can be read on its own.  
  Proposed fix: 向右表示美元整额净占比较高，向左表示比特币整额占比较高。每年的第二根条只统计价格波动较小的日子。
- **F22** (critical, segment 266): “按交易形态和规模划分” makes both variables sound like transaction properties. The size comparison discussed in this result is by output amount, not transaction size.  
  Proposed fix: 按交易形态和输出金额大小分组
- **F23** (critical, segment 266): “10,000 sats 占比” and “1,000 sats 占比” can be read as shares of outputs of exactly those two values, rather than shares of outputs whose values are exact multiples.  
  Proposed fix: 简单交易中的小额输出里，2025 年和 2026 年截至数据截止日，按美元计为整额的净占比高于金额恰为 10,000 sats 整数倍的输出占比，无论是统计全部日期还是只统计价格波动较小的日子（后者只检验了这一较大的固定单位）；但按全部日期统计，美元整额净占比并不高于金额恰为 1,000 sats 整数倍的输出占比。
- **F24** (major, segment 277): “平静日” is an unexplained group label in a standalone title. The comparison is between days grouped by bitcoin price volatility, not by trading or blockchain activity.  
  Proposed fix: 小额比特币金额折合美元后为整额的比例：价格波动较小的日子为 5.5%，价格波动最大的日子为 1.2%
- **F25** (major, segment 297): “橙色虚线还统计 1,000 sats 的整数倍” leaves out the objects counted and can suggest that a second count is added on top of the solid-line count. The dashed line uses a broader criterion for which outputs count.  
  Proposed fix: 橙色虚线的统计范围更广，包括金额恰为 1,000 sats 整数倍的所有输出。
- **F26** (major, segment 297): In “携带写入比特币网络的数据，例如图片的小额币,” the placement of “例如图片” obscures that images are examples of the data carried, not examples of small coins.  
  Proposed fix: <dfn>铭文</dfn>输出（携带已写入比特币网络的数据的小额币，例如携带图片数据的小额币）
- **F27** (major, segment 297): “该刻度拉伸小的数值” can imply that the chart changes the values themselves. The scale spreads out their positions so the lines remain visible.  
  Proposed fix: 坐标轴拉开了较小数值之间的距离，让三条线都能看清。
- **F28** (major, segment 298): “较粗的固定比特币步长” leaves the standalone headline dependent on technical terminology instead of stating which amounts count toward 10.9%.  
  Proposed fix: <b>在大额比特币金额中，10.9% 恰为一个约合十美元的固定比特币单位的整数倍，0.4% 按美元计为整额</b>
- **F29** (critical, segment 304): “无法告诉你任何东西是以什么定价的” leaves the unknown currency of denomination implicit. “金额在链上是怎样写出来的” can suggest that the study shows how amounts were entered or generated, undermining the explicit distinction between wallet input and recorded values.  
  Proposed fix: 将开头改为“本研究无法确定任何商品或其他事物是用哪种货币定价的。”将末尾两句改为“我们能展示的，只是链上记录了哪些金额特征，而不是任何商店实际收取的价格。”
- **F12@r3** (critical, segment 79): “美元占比”“10,000 sats 占比” and “1,000 sats 占比” can be read as shares of dollar amounts or shares of outputs equal to exactly 10,000 or 1,000 sats. These results compare the net dollar-round share with shares whose amounts are exact multiples of the stated increments.  
  Proposed fix: 将结果段中的“美元占比”改为“美元整额净占比”；首次出现的“10,000 sats 占比”和“1,000 sats 占比”分别改为“金额恰为 10,000 sats 整数倍的输出占比”和“金额恰为 1,000 sats 整数倍的输出占比”，后续可简称为“按 10,000 sats 判据计算的占比”和“按 1,000 sats 判据计算的占比”。

## Could not verify

- Whether the Chinese link text in segment 108 and the quoted chart title in segment 191 exactly match the heading and title they point to; those targets were not supplied.
- Whether the required first-use glosses appear at the actual first occurrences on the page, since intervening segments were omitted.
- Whether “all shapes except consolidations” in segment 90 refers to one pooled group or to each remaining transaction shape separately; the English permits both readings.
- Exactly how the $0.50 floor in segment 134 is applied. The translation makes it a minimum target value; the English excerpt does not define the implementation precisely enough to verify that choice.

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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 8, 11, 12, 13, 14, 15, 21, 23, 25, 31, 32, 33, 43, 74, 76, 77, 83, 100, 103, 137, 141, 152, 180, 181, 187, 188, 253, 255, 257, 262, 266, 269, 297, 298, 307] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several passages obscure what was counted or compared, and a few change the scope of a finding or limitation.

- **F31** (major, segment 2): “数据截至2026年12月9日的区块” does not say that the block records were used to test the predictions. “第二次扫描的输出” also risks being read as Bitcoin transaction outputs in a standalone description.  
  Proposed fix: Replace the second sentence with “研究用截至2026年12月9日的区块记录进行检验；在打开第二次扫描的结果之前，研究团队已定下要检验的预测。”
- **F32** (major, segment 8): The standalone finding uses “一种步长” and “更细的步长” without telling readers that the step is the Bitcoin unit used to decide which amounts count as round. It can sound as though the dollar criterion changes too.  
  Proposed fix: <b>2025 年，以较大的比特币单位的整数倍为比特币整额时，美元整额更常见；改用较小的比特币单位判断时，比特币整额更常见。</b>
- **F33** (critical, segment 11): “这一比例高于较粗的比特币步长” compares a share with a step size; “较细的比特币步长又高于美元” compares a step size with a currency. The finding compares how often amounts meet each criterion.  
  Proposed fix: 2025 年，低于 100 美元的金额按美元计常为整额。美元整额的占比高于恰为较大比特币单位整数倍的金额占比，但低于恰为较小比特币单位整数倍的金额占比。
- **F34** (major, segment 21): “以较细的步长……为单位时” sounds like a change in the unit used to express amounts, not an exact-multiple test. “占比仍高于” also replaces the source's comparison of counts with a comparison of shares.  
  Proposed fix: Replace the text after the colon with “用 0.00001 比特币的整数倍来判断是否为比特币整额时，符合这一条件的金额仍比按美元计为整额的金额多。”
- **F35** (major, segment 25): “按 100,000 美元的价格计算，分别约值 10 美元和 1 美元” leaves the price denominator unstated and can make the equivalents sound like values of the plotted amounts or shares rather than of the two steps.  
  Proposed fix: Replace that clause with “按每比特币 100,000 美元的价格折算，这两个步长分别约合 10 美元和 1 美元。”
- **F36** (major, segment 25): “2026 年只统计了部分日期” can imply that particular days were selected. The English says the 2026 data do not cover the full year.  
  Proposed fix: 2026 年的数据未覆盖全年。
- **F37** (major, segment 31): In this standalone chart title, “按较粗的比特币步长计为整额” leaves “步长” unexplained and does not tell a general reader what qualified for the 10.9%.  
  Proposed fix: 大额金额中，10.9% 恰为所用较大比特币单位的整数倍，0.4% 按美元计为整额
- **F38** (major, segment 32): “按美元计和按比特币计为整额的金额占比” can be read as one share for amounts round in both currencies. The chart compares separate shares.  
  Proposed fix: 2025 年各金额档的整额占比：分别按美元和比特币计算
- **F39** (major, segment 33): “按 100,000 美元的价格计算” does not identify the price as per bitcoin, and “颜色较浅的柱采用 0.00001 比特币” does not say that the lighter bar represents exact multiples of that amount.  
  Proposed fix: Replace the orange-bar parenthesis with “（金额恰为 0.0001 比特币的整数倍；按每比特币 100,000 美元的价格折算，这一步长约合 10 美元；浅橙色柱表示金额恰为 0.00001 比特币整数倍的占比）”。
- **F40** (major, segment 83): “A2 则划分为不同类别” says that A2 itself is divided into categories. It is the outcome of A2 that is assigned a class.  
  Proposed fix: A2 的结果则归入相应的类别。
- **F41** (major, segment 137): “无论哪一方” refers to parties rather than cases. “美元数字已扣除偶然背景” also leaves unclear what was subtracted: the share expected to qualify by chance.  
  Proposed fix: Use “<b>无论哪种情况：</b>” for the lead-in and “美元整额占比已扣除随机情况下预期出现的整额占比，比特币整额占比则未作这项校正。” for the sentence explaining the comparison.
- **F42** (critical, segment 181): “在全部日期、平静日和极平静日，都是 2025 年” can be read as saying those dates all fall in 2025. The year is the crossover result calculated separately for each of the three sets of days.  
  Proposed fix: 未按修订原文运行。我们采用的变体得到 C1 类：用全部日期、仅用平静日或仅用极平静日的数据计算，交叉年份均为 2025 年。
- **F43** (major, segment 187): The standalone title uses “按比特币较大步长计为整额” without saying what it means for an amount to meet that criterion.  
  Proposed fix: 2025 年，按美元计为整额的小额金额，多于恰为所用较大比特币单位整数倍的小额金额
- **F44** (major, segment 188): “符合较粗的比特币步长” leaves the counting rule unclear in a standalone chart description. It could mean meeting a minimum amount rather than being an exact multiple.  
  Proposed fix: 按年比较：每 100 笔小额金额中，按美元计为整额的，比恰为所用较大比特币单位整数倍的多多少笔
- **F45** (critical, segment 253): “并非已识别的垃圾交易” can sound as though the removed records were determined not to be spam. The limitation is that the exclusion was based on dates, not on identifying spam.  
  Proposed fix: 从早期时段中去掉 2015 年 7 月至 9 月（仅按日期排除这段时期的数据，未区分哪些是垃圾交易）
- **F46** (critical, segment 255): “未识别垃圾交易” can be read as a report that no spam was detected, rather than a limitation that the analysis does not distinguish spam.  
  Proposed fix: 早期时段从 2016 年而非 2015 年开始（未区分哪些是垃圾交易）
- **F47** (critical, segment 266): “按交易形态和规模划分” reads as grouping by transaction shape and transaction size. The size grouping is by output amount.  
  Proposed fix: 按交易形态和输出金额大小分组
- **F48** (major, segment 266): “长期的算术变化” leaves unclear what changed. As the supplied context makes explicit, the arithmetic explains most of the long-run change in the gap between the two shares.  
  Proposed fix: 从算术上看，两种整额占比之间的差距之所以长期变化，主要是因为按比特币计为整额的占比下降。
- **F49** (critical, segment 266): “频率远高于按美元” supplies a comparator that the English does not explicitly name. In context, “the contrast by size” can also be read as comparing large and small outputs.  
  Proposed fix: 按输出金额大小比较时，大额输出按比特币计为整额的情况要常见得多。这也是一项新的测量，不过这种差异可能部分来自固定的 sat 步长。
- **F50** (major, segment 297): “再减去……的输出” can imply that particular outputs were identified and removed. The adjustment subtracts an expected count, not specific records.  
  Proposed fix: 蓝线统计按当日价格折算后与某个美元整额相差不超过 1% 的输出数量，再扣除随机情况下预计落入这一范围的输出数量。
- **F51** (major, segment 297): In “携带写入比特币网络的数据，例如图片的小额币”, the placement of “例如图片” makes it sound like an example of the coins rather than of the data.  
  Proposed fix: Replace the parenthetical definition after “<dfn>铭文</dfn>输出” with “（携带数据的小额币；这些数据写入比特币网络，可以是图片等）”。
- **F52** (major, segment 298): The standalone heading “按较粗的比特币步长计为整额” leaves the rule behind the 10.9% unexplained.  
  Proposed fix: <b>大额金额中，10.9% 恰为所用较大比特币单位的整数倍，0.4% 按美元计为整额</b>
- **F53** (major, segment 307): “按规模” does not identify what is grouped by size. The comparison is by the monetary size of the outputs, not by transaction or study scale.  
  Proposed fix: Replace “在同一批输出上、按规模、跨越比特币有价格的历史（2010年8月至2026年12月）” with “在比特币有价格数据的整个时期（2010年8月至2026年12月），对同一批输出按金额大小分组”。

## Minimal-diff review, 2026-12-29

Segments [67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 67 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [50, 66] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 50 needs no major or critical fix. Segment 66 narrows the linked title from amounts to transactions, obscures what the fee study measured, and makes an untested explanation read like something that happened.

- **F54** (major, segment 66): The translated title says “小额交易” for “small amounts.” That narrows the title to transactions; the English introduces whole transactions separately when it describes the study’s method.  
  Proposed fix: ［金额较小时，比特币手续费占其中多大比例？］
- **F55** (major, segment 66): “同样的美元大小档” does not clearly identify the bands as ranges of transaction amounts measured in dollars.  
  Proposed fix: 手续费研究按整笔交易的金额（以美元计）分组，采用与本研究相同的金额区间。
- **F56** (major, segment 66): “小额交易拿出去付手续费的价值份额” makes transactions sound like they pay fees. The finding is about the share of each transaction’s value that went to fees.  
  Proposed fix: 该研究发现，小额交易的手续费占整笔交易金额的比例要高得多。
- **F57** (critical, segment 66): “小额支付离开了比特币” reads as an event that happened and can imply that the payments stopped using bitcoin altogether. The English presents a possible shift away from on-chain payments that neither study tested.  
  Proposed fix: 这一发现与本研究结果的另一种可能解释有关：随着手续费上升，小额支付可能转向比特币链上交易以外的渠道。两项研究都没有检验这一解释。

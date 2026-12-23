# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5670fea5f9a562d01a48f8fb874f930608e8116f0bc784792dda5c7a42ac3a1a`; 48988 tokens in, 16514 out; about $0.26.

## Verdict

Only after the fixes below. Several passages change what was measured: they describe testing whether recorded amounts were already round as actively rounding those amounts, blur counts of records with monetary amounts, or weaken distinctions between outputs, payments and prices. Some standalone chart and summary text also obscures which Bitcoin comparison the finding depends on.

## Findings

- **F1** (major, segment 1): “有什么是用比特币定价的” can be read as asking which things are priced in bitcoin, presupposing that some are. The title asks whether anything is.  
  Proposed fix: 有任何东西是用比特币定价的吗，还是所有东西都用美元定价？
- **F2** (major, segment 4): “有什么是用比特币定价的” can be read as asking which things are priced in bitcoin rather than whether anything is.  
  Proposed fix: 有任何东西是用比特币定价的吗，还是所有东西都用美元定价？
- **F3** (critical, segment 8): “按美元计为整额” loses the explicit “whole-dollar” qualification. Also, “小额币” is left unexplained at its first use, in the standalone finding.  
  Proposed fix: <b>2025 年，小额币（价值低于 100 美元的单独一份比特币）折合美元时，金额常是整数；以比特币表示时，金额为整额的情形也同样常见。</b>
- **F4** (major, segment 11): “粗档比特币步长” and “细档比特币步长” are unexplained in the standalone summary. The reader cannot tell what distinguishes the two comparisons.  
  Proposed fix: 2025 年，小额币（价值低于 100 美元的单独一份比特币）折合美元时常是整额。这个比例高于金额恰为约值 10 美元的比特币单位整数倍的比例，但与采用约值 1 美元的比特币单位所得的比例相当。
- **F5** (major, segment 12): “去年的小额币” has no stable date when reused on its own, and “粗档／细档比特币步长” does not explain the two comparisons.  
  Proposed fix: 2025 年，在小额币（价值低于 100 美元的单独一份比特币）中，美元整额出现的频率，约为金额恰好是 0.0001 比特币整数倍的两倍。改用更小的单位 0.00001 比特币时，比特币整额并不比美元整额少见。
- **F6** (critical, segment 13): “按相当于一美元的步长取整时，比特币占小额金额的 5.6%” says the amounts were rounded and makes 5.6% sound like a share of monetary value. It is the share of small recorded amounts already meeting the finer Bitcoin criterion.  
  Proposed fix: 2025 年，按美元计为整额的占比，高于金额恰为相当于十美元的比特币单位整数倍的占比。若采用相当于一美元的比特币单位，5.6% 的小额金额恰为该单位的整数倍，按美元计为整额的占比并未超过这一比例。
- **F7** (major, segment 14): “大额币的情形则相反” is a bare comparison when reused on its own, and “粗档／细档步长” leaves the two Bitcoin criteria unexplained.  
  Proposed fix: 大额币按比特币计为整额比按美元计为整额更常见。2025 年，在小额币（价值低于 100 美元的单独一份比特币）中，美元整额的占比高于金额恰为 0.0001 比特币整数倍的占比，却不高于金额恰为 0.00001 比特币整数倍的占比。
- **F8** (major, segment 15): “粗档比特币步长” and “细档比特币步长” leave the key qualification unexplained in this standalone finding.  
  Proposed fix: 这是一条线索，不是证明。2025 年，在小额币（价值低于 100 美元的单独一份比特币）中，美元整额比恰为 0.0001 比特币整数倍的金额更常见。若改看恰为 0.00001 比特币整数倍的金额，两者同样常见。
- **F9** (critical, segment 21): “无法表明” changes an inability to confirm into an inability to indicate. “比特币整额的金额仍多于美元整额的金额” can also be read as comparing the sums of money rather than how often the amounts qualify.  
  Proposed fix: 所以，如果你听说现在价格是用比特币定的，不能凭整额确认这一点。如果你听说没有人用比特币计算，也不能凭整额下定论：采用相当于一美元的比特币单位时，按比特币计为整额的占比仍高于按美元计为整额的占比。
- **F10** (major, segment 23): “符合细档比特币步长” leaves the standalone chart subtitle unclear about what qualifies and what the averages summarize.  
  Proposed fix: 按年显示小额币中金额恰为 0.00001 比特币整数倍的占比，并分别列出早期和近年各年占比的平均值
- **F11** (critical, segment 24): “按 0.00001 比特币取整” and “按 0.0001 比特币取整” describe changing the recorded amounts. The chart counts amounts already equal to exact multiples.  
  Proposed fix: 折线图，对数刻度。金额恰为 0.00001 比特币整数倍的占比从 2014 年的 37% 降至 2026 年的 2.5%。金额恰为 0.0001 比特币整数倍的占比从 31% 降至 0.9%。按美元计为整额的占比保持在 1.7% 至 5.1% 之间，没有明显趋势。该占比在 2021–22 年超过 0.0001 比特币对应的占比，在 2023–24 年低于它，在 2025 年和 2026 年再次超过它。
- **F12** (critical, segment 25): “按比特币取整到约 10 美元，虚线表示约 1 美元” makes the dollar equivalents sound like rounding targets for individual amounts, rather than the approximate values of the two units whose multiples are counted. “数据不完整” can also imply missing observations rather than partial-year coverage.  
  Proposed fix: <b>如何阅读：</b>两条橙色线的终点都远低于起点。实线表示金额恰为约值 10 美元的比特币单位整数倍的占比，虚线则采用约值 1 美元的比特币单位。2025 年，蓝线（按美元计为整额，3.9%）高于橙色实线（2.0%），低于虚线（5.6%）。21.5% 和 6.7% 是虚线上不同时段内各年占比的平均值。2026 年只统计了部分日期。
- **F13** (major, segment 31): “按相当于十美元的比特币步长计为整额” leaves the standalone chart title unclear about whether the chart counts amounts near ten dollars or multiples of a Bitcoin unit.  
  Proposed fix: 大额金额中，10.9% 恰为相当于十美元的比特币单位的整数倍，0.4% 按美元计为整额
- **F14** (critical, segment 32): “大额金额按一美元步长为 12.2%” does not say that this is the finer Bitcoin criterion, so 12.2% can be read as a dollar-rounding share.  
  Proposed fix: 2025 年按金额大小比较美元整额与比特币整额的占比；大额金额中，12.2% 恰为相当于一美元的比特币单位的整数倍
- **F15** (critical, segment 33): “按 0.0001 比特币取整” describes an operation rather than a test for exact multiples. “橙色实线” points to a line in a bar chart, and “约 10 美元” needs to modify the Bitcoin unit, not the counted amounts.  
  Proposed fix: <b>如何阅读：</b>在每个金额档，比较蓝色柱（按美元计为整额）和橙色柱（金额恰为 0.0001 比特币的整数倍，这一单位约合 10 美元；颜色较浅的柱采用 0.00001 比特币）。只有在 100 美元以下，蓝色柱才较高，而且只高于较深的橙色柱。这一模式可能部分来自比特币判据本身：低于步长的金额无法通过，而且判据对不同金额档的严格程度并不相同。
- **F16** (critical, segment 40): “处于 50 美元 1% 以内” can mean having a value no greater than 1% of $50, rather than differing from $50 by at most 1%. “偶然预计” misplaces the chance qualifier, and “小十倍” obscures the exact ratio.  
  Proposed fix: 按当日收盘价，折合美元后与 50 美元相差不超过 1% 的金额，计入美元整额的统计。再从这个计数中减去在随机情况下预计会落入该区间的数量。其他美元整额也用同样的方法处理。恰为 0.0001 比特币整数倍的金额，计为比特币整额。我们还报告一个更细的判据，步长是前者的十分之一。
- **F17** (critical, segment 43): “退回给付款方” changes the sender into a payer, contradicting the explicit limitation that the records do not identify payments. The explanation also replaces “coins” with another use of “outputs.”  
  Proposed fix: <b>是输出，不是支付。</b>我们统计的是交易生成的币，其中包括退回给发送方的找零。这些数据无法单独识别找零。
- **F18** (major, segment 48): “将纳入我们未来研究的清单” reads as a commitment to put these questions on the list. “Feed our list” says they inform it.  
  Proposed fix: <b>下一步的问题</b>（这些问题为我们拟订后续研究清单提供参考）：
- **F19** (major, segment 50): “固定按美元，还是固定按比特币” can be read as asking which currency recurring payments use. The question is which denomination keeps the amount unchanged.  
  Proposed fix: 重复发生的支付，其金额是按美元保持不变，还是按比特币保持不变？
- **F20** (critical, segment 53): “有 2.0% 按 0.0001 比特币取整” describes actively rounding 2.0% of the outputs. The finding is that their amounts were already exact multiples.  
  Proposed fix: 2025 年，简单交易中的小额输出里，金额恰为 0.0001 比特币整数倍的占 2.0%，按美元计为整额的占 3.9%。若也计入金额恰为 0.00001 比特币整数倍的输出，比特币整额占比达到 5.6%，低于 2015–19 年约 21% 的年均值。
- **F21** (critical, segment 55): “1、2、2.5 或 5 × 10ⁿ 美元” can attach the multiplier only to 5, and “处于……1% 以内” does not clearly express distance from the target. The chance subtraction applies to the count, not to the classification of an individual output.  
  Proposed fix: 按当日收盘价，如果一个输出的美元金额与某个美元整额目标〔（1、2、2.5 或 5）× 10ⁿ 美元〕相差不超过 1%，就计入近整额区间。计算美元整额占比时，再从计数中扣除在随机情况下预计会落入该区间的数量。
- **F22** (critical, segment 61): “大额简单输出” obscures that “simple” describes the transaction. “低于 0.0001 的网格” does not identify the minimum amount, and “也无法区分账户之间的转移” can mean the ledger cannot distinguish transfers from one another. The limitation is that the ledger cannot tell savings, payments and transfers apart.  
  Proposed fix: 简单交易中的大额输出约有 11% 的金额恰为 0.0001 比特币的整数倍，例如 0.25 或 1.5 比特币；按美元计为整额的占 0.4%。多数输出按两种单位都不算整额：最多约 16% 的大额输出金额接近某个美元整额，或恰为更小单位 0.00001 比特币的整数倍（原始计数，未作任何调整）。小额输出的金额可能低于 0.0001 比特币，大额输出的金额则不会。链上记录也无法判断一笔金额对应的是储蓄、支付，还是账户间转移。因此，无论哪种整额更常见，我们都不把这一结果视为定价证据。
- **F23** (major, segment 63): “任何改动都将” uses a future assertion where the English describes what would happen if there were a change. The answer first says the published numbers will not change.  
  Proposed fix: 如有改动，我们会发布注明日期的新版本，并保留原版本。
- **F24** (major, segment 66): “整数美元数额” narrows the linked title’s “round dollar figures” to whole-dollar amounts.  
  Proposed fix: <b>在此基础上的研究：</b><a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [比特币金额是否与 50 美元这样的美元整额相符？]。
- **F25** (critical, segment 79): “分为……两类” implies mutually exclusive, exhaustive categories, although an output can satisfy both criteria or neither. “区块奖励生成的输出” misstates what creates a coinbase output, and the formula can be read as applying × 10ⁿ to 5 alone.  
  Proposed fix: 我们使用高度从 0 到 979,414 的每个区块，在有价格数据的日期内，对金额为 1,000 sats（一个 sat 是一枚比特币的一亿分之一）及以上的输出，分别判断其金额按美元和按比特币是否为整额。OP_RETURN 输出和 coinbase 输出（由区块中发放区块补贴和手续费的那笔交易生成的输出）不计入。美元整额指标按当日收盘价计算：统计距离（1、2、2.5 或 5）× 10ⁿ 美元的目标值在 ±1% 以内的占比，再扣除根据偏离目标值 3–5% 的区间估计的偶然基线。
- **F26** (major, segment 82): “偶然预计会落在该处” grammatically makes the estimate itself accidental. The estimate concerns how many outputs would fall there by chance.  
  Proposed fix: “按美元计为整额”始终指净占比：接近某个美元整额的输出占比，减去在随机情况下预计会落入该区间的占比。
- **F27** (major, segment 83): “不带抽样区间” can be read as referring to the spacing or window used for sampling, not to an uncertainty interval for sampling error.  
  Proposed fix: 各年占比根据全部符合条件的输出计算，因此没有反映抽样误差的区间；只有平静日比较给出了区间。
- **F28** (critical, segment 87): “一个日历窗口，不是已识别的垃圾输出” compares a time window with a kind of output. The qualification is that the exclusion was made by date, not by identifying spam outputs.  
  Proposed fix: 在排除 2015 年 7 月至 9 月的数据（按日期排除，而不是排除逐个识别出的垃圾输出）以及把比较起点设在 2016 年时，这一下降同样存在。
- **F29** (critical, segment 90): “2023–24 年持平” reads as equality in running prose. Here “tied” is the study’s label for an interval that does not resolve which side led.  
  Proposed fix: 在平静日，简单交易中的美元整额占比在 2020–22 年也领先；2023–24 年则无法判断哪一方领先。
- **F30** (critical, segment 95): “按 1,000 sats 取整的小额输出” says the amounts were rounded rather than already being exact multiples. “数据不完整” can imply missing records rather than a partial calendar year.  
  Proposed fix: 简单交易中的小额输出里，金额恰为 1,000 sats 整数倍的占比，按各年占比取平均，2015–19 年为 21.5%，2022–26 年为 6.7%（2026 年只统计了部分日期）。
- **F31** (critical, segment 96): “一个日历窗口，不是已识别的垃圾输出” does not clearly state that the researchers excluded a period, rather than screening for spam outputs.  
  Proposed fix: 无论排除 2015 年 7 月至 9 月的数据（按日期排除，而不是排除逐个识别出的垃圾输出），还是把比较起点设在 2016 年，这一下降都依然存在。
- **F32** (major, segment 101): “托管、交易所和资金库的转移……是……可能来源之一” can group three distinct possible sources into one or leave “转移” modifying only “资金库.”  
  Proposed fix: 托管资金划转、交易所资金划转和资金库划转，都可能是大额输出出现比特币整额的原因，但也可能有其他原因。这里没有识别出其中任何一种，这种整额现象也不是定价的证据。
- **F33** (critical, segment 108): “高于 2022 年水平的每个输出” can be read as comparing each output’s monetary value with a 2022 benchmark. The assumption applies to the number of small outputs in excess of the 2022 count. “上限” also makes the expressly disclaimed bound specifically an upper bound.  
  Proposed fix: 如果假定小额输出数量超出 2022 年水平的那部分输出全部不符合比特币整额判据，这一下降依然成立：2015–19 年为 21.5%，2022–26 年为 8.7%。这是在一项假设下所作的检验，并不能为代币的实际影响划定界限。
- **F34** (major, segment 131): “其再授权不属于我们” is unclear about why the files are withheld. The disclosure says the project does not have the right to relicense them.  
  Proposed fix: <b>未发布的内容：</b>我们无权为这两份价格文件重新授予许可；<a href="/research/does-anyone-price-in-bitcoin/materials/#data">数据说明</a>介绍了如何重建它们。
- **F35** (critical, segment 134): “处于某个整额数字 1% 以内” does not clearly express a deviation from the figure. “在网格之上” also obscures that the next point concerns amounts above the minimum step, not amounts already on the grid.  
  Proposed fix: 美元判据是相对的：与某个整额目标值相差不超过 1%，最小的目标值为 0.50 美元。……金额超过 10,000 sats 后，是否恰为该步长的整数倍取决于金额的分布，而不只取决于金额大小；因此，大额输出并不会仅因金额大就更容易通过。
- **F36** (critical, segment 136): “都能……产生” weakens the stated mechanism from one that creates round-dollar outputs to one that merely can do so.  
  Proposed fix: 以法币输入金额的钱包和“买入价值 X 美元的比特币”式的提现，会产生按美元计为整额的输出，而这些整额并不对应任何定价。
- **F37** (critical, segment 137): “1,000 sats 金额对美元的领先” can suggest that amounts equal to 1,000 sats are compared to dollar amounts. The 0.03-point result is the difference between the share qualifying at the 1,000-sat level and the net dollar-round share.  
  Proposed fix: 方案按均匀随机分布的假设对比特币整额占比作校正（10,000 sats 判据扣除 0.01%，1,000 sats 判据扣除 0.1%）。这不会使任何结果逆转，但会把 2026 年按 1,000 sats 判据得到的比特币整额占比相对于美元整额净占比的领先幅度缩小到 0.03 个百分点；我们不认为这一差距有实际意义。
- **F38** (major, segment 140): “交易生成的一笔比特币资金” replaces the definition of an output as a separate coin with a phrase that can suggest a sum of funds or a payment.  
  Proposed fix: 我们查看了比特币历史上的每个区块，逐一判断每个<dfn>输出</dfn>（交易生成的一枚币）的金额按哪种货币计为整额。
- **F39** (critical, segment 174): “不是已识别的垃圾输出” does not clearly state how the exclusion was made. “以及从 2016 年起” also leaves unclear that starting the comparison in 2016 is a separate check.  
  Proposed fix: 无论排除 2015 年 7 月至 9 月的数据（按日期排除，而不是排除逐个识别出的垃圾输出），还是把比较起点设在 2016 年，T5 的预测都仍然成立。
- **F40** (critical, segment 182): “10,000 sats 的下降” can mean a decrease of 10,000 sats instead of a decline in a share. “粗判据及其他新增的计算” can also imply that the coarse criterion itself plays no role in the protocol outcome, rather than limiting that statement to the additional calculations.  
  Proposed fix: 按 10,000 sats 判据计算的比特币整额占比从 2015–19 年的 16.24% 降至 2022–26 年的 2.99%；这一下降不是冻结检验的结果，只是描述性结果。本页按较粗判据所作的这项计算和其他新增计算，仅用于描述或探索，不决定结果类别。
- **F41** (major, segment 185): “技术性假象审查” means a review of a spurious effect, not a review of technical research materials. “逐行检查了输出” and “对照……输出” can be read as referring to blockchain transaction outputs instead of the generated results under review.  
  Proposed fix: 技术材料审查逐行核查了运行结果，随后另一个 AI 红队对照方案、代码和运行结果审查了页面草稿。
- **F42** (major, segment 188): “按粗档比特币步长计为整额” leaves the standalone chart subtitle unclear about what is being compared per 100 coins.  
  Proposed fix: 按年比较：每 100 枚小额币中，按美元计为整额的比金额恰为 0.0001 比特币整数倍的多多少枚
- **F43** (critical, segment 191): “把领先定在 2025 年起” does not distinguish the start of the lasting lead from the earlier lead in 2020–22 mentioned in the same caption.  
  Proposed fix: 在平静日，美元在 2020–22 年领先，2023–24 年无定论（过于接近而无法判断）；因此，按我们的规则，在已观察的年份内，美元持续领先是从 2025 年开始的。
- **F44** (critical, segment 243): “两个持平的年份” can be read as saying the shares were equal. The defined result is that the comparison could not resolve which side led.  
  Proposed fix: 而 2023–24 年这两个无法判断哪一方领先的年份，正是我们怀疑结果可能受到干扰的年份。
- **F45** (critical, segment 266): “同时测量按美元和按比特币取整” describes actively rounding the same outputs in two currencies. The contribution is measuring whether their recorded amounts already qualify as round in each currency.  
  Proposed fix: <b>本研究的新增之处。</b>在我们读过的研究中，没有一项在同一批比特币输出上同时测量按美元计为整额和按比特币计为整额的情况。
- **F46** (critical, segment 269): “按 1,000 sats……取整” changes an exact-multiple measurement into a rounding operation. “支付出一笔或两笔金额” can also turn a structural transaction definition into a claim about payments.  
  Proposed fix: <b>比特币整额逐渐减少：</b>在比特币网络上记录的小额金额中，恰为 1,000 sats（一个 sat 是一枚比特币的一亿分之一）整数倍的占比，2015–19 年平均为 21.5%，2022–26 年为 6.7%。2022–26 年，按美元计为整额的占比每年在 1.7% 至 5.1% 之间，平均略高于 2015–19 年。这里的小额指简单交易（产生一笔或两笔金额的交易）中低于 100 美元的金额。这一下降在两项事先设定的检验和一项事后添加的检验中均成立（表格见<a href="#decline-checks">方法与完整结果</a>）。
- **F47** (critical, segment 275): “有两项检验可以区分” turns the conditional “would tell these apart” into a present assertion, even though the second check requires data this study cannot provide.  
  Proposed fix: 如果能做下面两项检验，就能区分这两种机制。
- **F48** (major, segment 277): “平静日为 5.5%” uses the same Chinese label as the separately defined calm-day group with a cutoff of about 3%. The 5.5% in this chart is for the least volatile group, under 2%.  
  Proposed fix: 小额金额按美元计为整额的占比：波动最小的日子为 5.5%，波动最大的日子为 1.2%
- **F49** (major, segment 281): “按 0.0001 比特币 1.9%” does not identify what the chart percentage counts: amounts already equal to exact multiples of the stated unit.  
  Proposed fix: <i style="width:19.2%;background:var(--btc)"></i><span>金额为 0.0001 比特币整数倍：1.9%</span>
- **F50** (major, segment 284): “按 0.0001 比特币 2.1%” does not identify the exact-multiple criterion behind the chart percentage.  
  Proposed fix: <i style="width:21.5%;background:var(--btc)"></i><span>金额为 0.0001 比特币整数倍：2.1%</span>
- **F51** (major, segment 287): “按 0.0001 比特币 2.1%” does not identify the exact-multiple criterion behind the chart percentage.  
  Proposed fix: <i style="width:21.8%;background:var(--btc)"></i><span>金额为 0.0001 比特币整数倍：2.1%</span>
- **F52** (major, segment 290): “按 0.0001 比特币 2.8%” does not identify the exact-multiple criterion behind the chart percentage.  
  Proposed fix: <i style="width:28.6%;background:var(--btc)"></i><span>金额为 0.0001 比特币整数倍：2.8%</span>
- **F53** (major, segment 297): “携带数据、如图片的小额币，被写入比特币” attaches “written into Bitcoin” to the coins rather than to the data they carry. “无法把它们分开” also leaves the object of the identification limitation unclear.  
  Proposed fix: 2023 年按比特币计为整额的占比可能受到<dfn>铭文</dfn>输出（携带写入比特币网络的数据，例如图片的小额币）的影响；这是本数据无法检验的假设。我们无法在这些数据中单独识别铭文输出。
- **F54** (major, segment 298): “按相当于十美元的比特币步长计为整额” leaves the repeated chart title unclear about whether amounts near ten dollars or multiples of a Bitcoin unit are counted.  
  Proposed fix: <b>大额金额中，10.9% 恰为相当于十美元的比特币单位的整数倍，0.4% 按美元计为整额</b>
- **F55** (critical, segment 299): “橙色实线” identifies the wrong kind of chart mark, and “按 10,000 sats 取整” says the chart rounds amounts rather than counting existing exact multiples.  
  Proposed fix: 蓝色柱表示按美元计为整额的占比。较深的橙色柱表示金额恰为 10,000 sats 整数倍的占比，较浅的橙色柱还计入金额恰为 1,000 sats 整数倍的输出。
- **F56** (critical, segment 301): “任何人所用的计价货币” replaces the currency someone thinks in with the currency they use to set prices. Those are distinct limitations in the English.  
  Proposed fix: 这一说法是本研究无法检验的观点：仅凭整额，无法识别价格，无法判断任何人在心里用哪种货币来衡量金额，也无法判断货币处于哪个阶段。
- **F57** (critical, segment 304): “无法表明” changes an inability to confirm into an inability to indicate. “比特币整额的金额仍多于美元整额的金额” can also read as a comparison of sums rather than frequencies.  
  Proposed fix: 但仅凭整额不能确认价格是用比特币定的，也不能排除人们用比特币计算：按更细的 1,000 sats 判据，按比特币计为整额的占比仍高于按美元计为整额的占比。
- **F58** (major, segment 309): “购买比特币的金额” explicitly narrows “purchases” to bitcoin purchases. This summary states the unresolved distinction more generally.  
  Proposed fix: <b>仍然未知：</b>固定的 sats 步长在多大程度上造成了这一模式，美元整额是价格还是购买金额，以及链外发生了什么。

## Could not verify

- Segment 260 says “Pooling all shapes,” but segments 244 and 259 describe a pooled comparison that excludes consolidations. The translation follows segment 260 literally; the supplied text does not resolve which population the percentages refer to.
- Rendered chart layouts and linked destination pages were not supplied. The review could check the supplied text, markup and visible references, but not their rendering or the headings on external destinations.

# Translation review: /zh/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3ac30d1f1479104eb83d758cce83ee6299da8a6e4c10958bc8cc92704fee16e5`; 43396 tokens in, 15008 out; about $0.12.

## Verdict

Only after the fixes below. Several summaries and chart labels obscure the distinction between the number of amounts that were round and the number above the expected count. The technical sections also need corrections to the comparison rule, the resampling unit, and the distinction between percent and percentage points.

## Findings

- **F1** (major, segment 1): “与 50 美元这样的美元整额相符” leaves the dollar conversion implicit and makes the standalone title sound like a comparison between amounts in different units.  
  Proposed fix: 比特币金额换算成美元后，会与 50 美元这样的整额相符吗？
- **F2** (major, segment 2): “整额金额……主要指向美元” does not explain what points to the dollar, and “日元、英镑或人民币的规律” does not say that the undetected patterns were specifically round-amount patterns.  
  Proposed fix: 在 2020 年至 2026 年约十亿笔比特币交易中，金额呈现的整额现象主要见于按美元换算时；未检测到日元、英镑或人民币的整额规律。
- **F3** (major, segment 4): “与 50 美元这样的美元整额相符” obscures that the Bitcoin amounts are being compared after conversion to dollars.  
  Proposed fix: 比特币金额换算成美元后，会与 50 美元这样的整额相符吗？
- **F4** (critical, segment 5): “只有美元数额是整的” turns the conditional “would be round” into an unqualified statement.  
  Proposed fix: 在这种情况下，只有按美元计的金额才会是整额。
- **F5** (critical, segment 7): “每 100 笔里约有 2.7 笔落在美元整额上” reads as the total round-dollar count. The 2.7 is the excess over the count predicted by neighboring amounts.  
  Proposed fix: 我们清楚地看到了美元的印记：在低于 10,000 美元的金额中，每 100 笔落在美元整额上的笔数，比根据邻近金额预计的约多 2.7 笔。
- **F6** (critical, segment 8): “很小” strengthens “small” to “very small.”  
  Proposed fix: 2023 年至 2026 年 11 月，欧元留下了一点印记。
- **F7** (critical, segment 12): “落在美元整额上的情形，多于旁边的金额” compares occurrences with amounts rather than comparing how often amounts fall at the round and neighboring values.  
  Proposed fix: <b>自 2020 年起，在低于 10,000 美元的比特币金额中，落在美元整额上的比落在紧邻这些整额的数值上的更常见；欧元、日元、英镑和人民币的整额则少见得多。</b>
- **F8** (critical, segment 15): “比紧挨着它们的金额更多” can be read as comparing monetary values. The finding compares the number of amounts at round figures with the number at nearby figures.  
  Proposed fix: 自 2020 年以来，比特币金额换算成美元后，落在 50 美元这类整额上的笔数比落在紧邻这些整额的数值上的笔数略多。这里看到的是金额，而不是谁选定了这些金额。
- **F9** (critical, segment 16): “美元整额金额约为……欧元整额金额的 13 倍” can mean that the monetary values were 13 times larger. “显示得很少，或者完全没有” also leaves out what was scarce or absent.  
  Proposed fix: 自 2023 年以来，比特币金额中，按美元计为整额的笔数超出预期的部分，约为欧元对应部分的 13 倍。日元、英镑和人民币的整额笔数则很少或完全没有超出预期。
- **F10** (major, segment 25): In the standalone title, “美元整额……比欧元整额常见得多” can sound like a general comparison of dollar and euro amounts rather than a comparison of the same Bitcoin amounts after conversion.  
  Proposed fix: 比特币金额换算后，50 美元这样的美元整额比欧元整额常见得多
- **F11** (major, segment 26): “多于偶然预期的整额金额” does not say whether the chart shows larger values or more occurrences.  
  Proposed fix: 2023 年至 2026 年 11 月，按货币比较：比特币金额落在整额上的笔数比随机情况下预计多多少
- **F12** (major, segment 27): “日元 −0.01，英镑 −0.09，即完全没有多出来” does not make clear that the no-excess explanation applies to both negative values, and “比邻近金额多” obscures the expected-count comparison.  
  Proposed fix: 条形图，2023 年至 2026 年 11 月，仅统计低于 10,000 美元的比特币金额。以邻近金额估算预期笔数，每 100 笔中，落在美元整额上的比预期多 2.57 笔，欧元多 0.19 笔，人民币多 0.15 笔（幅度太小，无法确定）；日元为 −0.01，英镑为 −0.09，两者都没有多出。
- **F13** (major, segment 33): “日元 −0.01，英镑 −0.09，即完全没有多出来” does not make clear that the no-excess explanation applies to both negative values, and “比邻近金额多” obscures the expected-count comparison.  
  Proposed fix: 条形图，2023 年至 2026 年 11 月，仅统计低于 10,000 美元的比特币金额。以邻近金额估算预期笔数，每 100 笔中，落在美元整额上的比预期多 2.57 笔，欧元多 0.19 笔，人民币多 0.15 笔（幅度太小，无法确定）；日元为 −0.01，英镑为 −0.09，两者都没有多出。
- **F14** (critical, segment 39): “约有 2.6 笔比偶然预期的多落在” obscures that 2.6 is the difference in counts. “3 个同样大” suggests equal exchange rates; the comparison counts simulated results that were at least as large as the yuan estimate.  
  Proposed fix: <b>看最上方的条形。</b>在低于 10,000 美元的金额中，每 100 笔落在美元整额上的笔数比随机情况下预计约多 2.6 笔。欧元的 0.19 略高于用虚构汇率得出的结果。人民币的 0.15 则不突出：用 16 个虚构汇率得出的结果中，有 3 个达到或超过 0.15。等于或低于零，表示没有发现多出的笔数。
- **F15** (critical, segment 52): “只留下了一个很小的规律” strengthens “left only a small one” by adding “很.”  
  Proposed fix: 排名第二的欧元也只在 2023 年至 2026 年留下了一个幅度较小的整额规律。
- **F16** (major, segment 54): “美元整额……多为小额” reads as a statement about dollar amounts generally. It does not convey that the chart title refers to Bitcoin amounts that are round when converted to dollars.  
  Proposed fix: 换算成美元后是 50 美元这类整额的比特币金额，大多低于 3,000 美元
- **F17** (major, segment 55): “多于偶然预期的美元整额金额” does not say whether the values or the counts exceed expectations.  
  Proposed fix: 2020 年至 2026 年 11 月，按金额大小比较：落在美元整额上的比特币金额笔数比随机情况下预计多多少
- **F18** (major, segment 56): “每 100 笔各档金额中……美元整额比特币金额的笔数” obscures what is converted and that the denominator is 100 amounts within each size range.  
  Proposed fix: 条形图，2020 年至 2026 年 11 月。各档比特币金额中，每 100 笔落在美元整额上的笔数比随机情况下预计多出：低于 3,000 美元，2.81 笔；3,000 至 10,000 美元，1.06 笔；10,000 至 30,000 美元，1.18 笔；30,000 美元及以上，0.04 笔。
- **F19** (major, segment 61): “每 100 笔各档金额中……美元整额比特币金额的笔数” obscures what is converted and that the denominator is 100 amounts within each size range.  
  Proposed fix: 条形图，2020 年至 2026 年 11 月。各档比特币金额中，每 100 笔落在美元整额上的笔数比随机情况下预计多出：低于 3,000 美元，2.81 笔；3,000 至 10,000 美元，1.06 笔；10,000 至 30,000 美元，1.18 笔；30,000 美元及以上，0.04 笔。
- **F20** (major, segment 79): “落在 100 美元 1% 以内” does not clearly express a distance from $100, and “其他整数” narrows the method to integers rather than round amounts.  
  Proposed fix: 统计与 100 美元相差不超过 1% 的金额笔数。……对其他整额，我们做了同样的处理。
- **F21** (major, segment 88): “将纳入” promises future inclusion in the list; “feed our list” says the questions inform it.  
  Proposed fix: <b>接下来要问的问题</b>（这些问题为拟定未来的研究清单提供参考）：
- **F22** (major, segment 95): “某个整数倍” makes any integer multiple sound sufficient; “墨西哥比索接近 20，瑞士法郎接近 1” omits what the exchange-rate figures are relative to.  
  Proposed fix: 许多看似有信号的情况，是因为 1 美元恰好接近另一种货币的某个整额，例如 1 美元约合 20 墨西哥比索或 1 瑞士法郎。
- **F23** (critical, segment 97): “我们有 95% 把握的范围的上端” never says the interval concerns the excess round-yen count. This makes 0.09 per 100 easy to mistake for an upper bound on the observed number of round-yen amounts.  
  Proposed fix: 在我们检验的四种日元结果组合中（两个时期、两个金额范围），日元整额超出预期笔数的 95% 区间上限，至多为每 100 笔金额中的 0.09 笔。这不是日元使用量的上限，因为幅度较小或形态不同的规律可能未被检出。
- **F24** (critical, segment 99): “检验结果已经固定” says only that the result is fixed. The English says the test through that cutoff is fixed; later reruns are separate.  
  Proposed fix: 使用截至2026年11月30日数据的这次检验已固定。
- **F25** (major, segment 102): “五种本国货币” suggests five currencies of one home country. “美元水平” also fails to identify the dollar measure being repeated.  
  Proposed fix: 本研究将第一项研究对美元整额与比特币整额的比较扩展到五种国家货币；其中，美元整额的额外占比用改进后的估计方法重新测量，作为一致性检验。
- **F26** (major, segment 105): “它们将纳入我们未来研究的清单” promises that these questions will be added; the English says they inform the list.  
  Proposed fix: 每一条都是问题，而不是发现；这些问题为拟定未来的研究清单提供参考。
- **F27** (major, segment 106): The first “币” is not glossed as a separate piece of bitcoin, and “被花费” is not glossed as being moved rather than necessarily paid. “金额零碎” can also mean small fragments rather than amounts that are not round.  
  Proposed fix: 创建时按美元计为整额的币（每枚是单独的一份比特币），是否比金额不是整额的币更早被花费（即被移转，不一定用于支付）？ <span class="muted">见 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [比特币的大额币更常被花费，但差距缩小了]。</span>
- **F28** (critical, segment 120): “排除 1,000 sats 的下限” sounds as if the minimum is discarded. The usable-width calculation excludes the portion below that minimum. “近区间 − 预期” also omits that the subtraction and division are of counts.  
  Proposed fix: 近区间的预期计数 = 背景区间计数 × 可用宽度之比。计算可用宽度时，不计低于 1,000 sats 的部分；对非美元货币，还不计距美元整额 5% 以内的区域（金额为 0.001 BTC 整数倍的输出也从这些货币的候选输出中剔除）。额外占比 = Σ（近区间实际计数 − 预期计数）/ 符合条件的输出数量。
- **F29** (major, segment 120): “对日历月份做有放回重抽样” omits “individual,” which distinguishes the main procedure from the later check using blocks of consecutive months.  
  Proposed fix: 采用以单个日历月为单位进行有放回重抽样的自助法
- **F30** (critical, segment 120): “达到该下限……其他单元格均未达到” says no other cell reached the 0.1-point floor. The substantive finding is that only this euro cell met the full rule; the yuan estimate reached the floor but did not clear the comparison rates. “次要检验” also blurs the distinction between descriptive results and confirmatory tests.  
  Proposed fix: 描述性次要结果（各 2,000 次抽样）：按时期（2020–22、2023–26）和金额档，将每种货币与 16 个匹配汇率的零基准比较，并设 0.1 个百分点的下限。2023–26 年低于 10k 美元的欧元一档符合判定规则（0.19 个百分点，95% 区间 0.12 至 0.27）；其他单元格均不符合。
- **F31** (critical, segment 122): “不是逐步变化的梯度” sounds as though the study found there was no steady gradient. The limitation is that H3 does not test for a steady gradient.  
  Proposed fix: H3 只比较最小和最大的两个金额档，并不检验额外占比是否随金额大小呈现稳定的梯度变化。
- **F32** (major, segment 123): “它的整数没有任何意义” substitutes integers for the round amounts obtained using the invented rate.  
  Proposed fix: “安慰剂”是一个虚构汇率，其波动方式与真实货币的汇率相同，但按它换算后得到的整额并无实际意义。
- **F33** (major, segment 126): “该测量发表于同一条链上的” says the earlier study was published on the blockchain. The studies used the same blockchain; the earlier measure was published in the linked study.  
  Proposed fix: <b>与早期研究的重叠：</b>美元整额的额外占比（H1）复算了 <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [有什么是用比特币定价的，还是全部以美元定价？] 中发表的一项指标。两次测量都基于同一条比特币区块链；本研究采用了改进后的估计方法，并使用全部输出，而不是只使用简单交易。因此，这是一致性检验，不是新的证据。
- **F34** (critical, segment 130): “额外占比为输出的 2.72 个百分点” attaches percentage points to the outputs themselves rather than to the difference between observed and expected shares.  
  Proposed fix: 2020 年至 2026 年 11 月，在低于 10,000 美元的输出中，按美元计为整额的输出占比比预期高 2.72 个百分点（95% 区间 2.57 至 2.88）。
- **F35** (major, segment 136): “美元整额与以美元设定的金额相符” sounds like a match between two sets of amounts rather than a pattern consistent with an explanation. “尚无定论” also uses the result label in prose instead of stating what remains undetermined.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">发现 7</a> · 解读 · <b>无定论</b></span><br>美元整额这一现象与部分金额以美元设定的解释相符；这反映的是人们使用的记账单位，还是钱包和支付服务默认使用美元，目前还没有确定。
- **F36** (major, segment 139): “根据每个整数旁边的金额来估计偶然水平” narrows round numbers to integers and does not say what the method estimates from the nearby amounts.  
  Proposed fix: <b>如何估算随机情况下的预期笔数。</b>该方法利用紧邻每个整额的金额，估算仅凭偶然会有多少笔落在该整额附近。
- **F37** (critical, segment 142): “小于每 100 个金额中约 0.2 至 0.3 个的规律” does not identify what the 0.2 to 0.3 counts. It refers to additional round amounts per 100 amounts, not to a count of patterns.  
  Proposed fix: 在探索时，如果每 100 笔金额中落在整额附近的笔数比预期多不到约 0.2 至 0.3 笔，这样的规律可能检不出来。
- **F38** (critical, segment 145): “R 的四分之一个百分点” changes a relative distance equal to a quarter of a percent of R into percentage points.  
  Proposed fix: 若按通常的百分比直接划定区间，外侧边界的移动量最多为 R 的百分之零点二五。
- **F39** (critical, segment 145): The excess definition says to subtract a count from “输出” and divide by “所有符合条件的输出,” without specifying counts in those two places.  
  Proposed fix: <b>额外占比：</b>与整额相差不超过 1% 的输出数量，减去根据相距 3–5% 的区间估算的输出数量（按可用区间宽度换算），再除以所有符合条件的输出数量。
- **F40** (major, segment 145): “任何整数都不会映射到另一个整数附近” changes the construction of the matched-rate nulls from round figures to all integers.  
  Proposed fix: 这些常数的选取确保任何整额都不会映射到另一个整额附近；所得汇率与该货币的真实汇率波动完全一致，但按这些汇率换算得出的整额没有实际意义。
- **F41** (major, segment 154): “整数” narrows round numbers to integers, and “本国货币” implies the sender's home currency rather than any national currency.  
  Proposed fix: 商店价格、账单、礼物和转账的金额，往往集中在按设定金额时所用单位计算的整额附近。比特币有自己的单位，但有些金额可能先按某种国家货币选定，再在发送时换算。
- **F42** (critical, segment 155): After describing the 3% to 5% bands, “会有多少落在那里” points to those bands. They are used to estimate the count in the near band, not the count expected in the background bands. “整数” also narrows the set of round figures.  
  Proposed fix: 然后我们统计与 20、50、100 或 250 这类整额相差不超过 1% 的金额笔数。我们利用稍远处、与这些整额相差 3% 至 5% 的金额，估算仅凭偶然会有多少笔落在整额附近。多出来的笔数就是我们报告的结果。
- **F43** (major, segment 155): “把整数放在了不同的位置” again substitutes integers for the round figures used in the invented-rate comparison.  
  Proposed fix: 这些汇率与真实汇率的波动完全一致，但换算后，整额会出现在不同的位置。
- **F44** (major, segment 156): “比特币自身的整额单位” sounds like denominations rather than amounts round in bitcoin. “各本国货币” suggests home currencies rather than national currencies generally.  
  Proposed fix: 我们早先的研究 <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [有什么是用比特币定价的，还是全部以美元定价？] 比较了按美元计为整额与按比特币计为整额的情况。本研究进一步问：在各国货币中，哪些呈现整额规律，幅度有多大？
- **F45** (critical, segment 160): “仅含工作日” can exclude weekday public holidays. The check uses weekdays, distinct from the check using only days with a newly published rate.  
  Proposed fix: 下文有一项仅使用周一至周五数据的检验：三项检验仍然全部通过，H1 为 2.54 个百分点。
- **F46** (major, segment 161): “对日历月份有放回地重抽样” omits that the sampling unit is one calendar month, the key distinction from what the protocol called “moving-block.”  
  Proposed fix: 以单个日历月为单位进行有放回重抽样
- **F47** (critical, segment 186): “与之一样大的安慰剂数” counts exact matches, whereas the table counts comparison estimates that meet or exceed the observed estimate.  
  Proposed fix: 达到或超过实际估计值的安慰剂结果数
- **F48** (critical, segment 297): “16 个安慰剂中有 3 个同样大” suggests three exact ties. The rule counts comparison results at least as large as the observed estimate.  
  Proposed fix: 但 16 个安慰剂结果中有 3 个达到或超过该估计值（安慰剂结果范围 −0.262 至 0.394），所以判读为“未检测到”。
- **F49** (major, segment 299): “只计算背景清晰的整数点” changes the stricter version's criterion from round figures to integer points.  
  Proposed fix: 只统计周围背景分布清晰的整额位置
- **F50** (critical, segment 301): “三个同样大” says three nulls were equal to the yuan result instead of three comparison estimates being at least as large.  
  Proposed fix: 0.15 个百分点；用 16 个零基准得出的估计值中，有三个达到或超过这一数值，因此不能把人民币的结果与安慰剂结果区分开。
- **F51** (major, segment 304): “共读取了……单元格” says entries were read from data, rather than specifying how many currency–period–size combinations were interpreted.  
  Proposed fix: 共对十四个由货币、时期和金额档组合而成的单元格作了判读。
- **F52** (critical, segment 305): “仅看工作日（1,804 天）” assigns the 1,804 days to business days. The English counts Monday through Friday, separately from days with a newly published rate.  
  Proposed fix: 仅看周一至周五（1,804 天），H1 为 2.54 个百分点，H2 为 2.31 个百分点，H3 为 2.58 个百分点；
- **F53** (major, segment 310): “每年在比特币中都很常见” does not give standalone readers a clear population: the pattern is in Bitcoin amounts after conversion, not in Bitcoin generally.  
  Proposed fix: 比特币金额换算成美元后，每年都常见 50 美元这样的整额
- **F54** (critical, segment 311): “与邻近金额之比” says the chart plots a ratio. The English describes a comparison against nearby amounts, not division by them.  
  Proposed fix: 2020 年至 2026 年，逐年对比落在美元整额上和落在邻近数值上的比特币金额笔数
- **F55** (major, segment 329): “整数比特币金额” implies whole-bitcoin amounts; “在……网格上为整数” turns alignment with a grid into a claim about integers. “多种本国货币” also misstates the cross-country scope.  
  Proposed fix: 将“整数比特币金额”改为“以比特币为单位时呈整额的金额”；将“在按约一美元缩放的网格上为整数的金额”改为“落在以约一美元为间距的网格上的金额”；将“多种本国货币”改为“多种国家货币”。
- **F56** (major, segment 330): “多种本国货币” suggests currencies of a single home country rather than several national currencies.  
  Proposed fix: 检验按多种国家货币换算时的整额现象
- **F57** (major, segment 332): “欧元整额比……虚构货币……更突出” compares amounts with currencies and leaves the standalone reader to guess what was simulated and compared.  
  Proposed fix: 比特币金额按欧元换算时的整额现象，比用 16 种虚构汇率换算时都更明显
- **F58** (major, segment 333): “多于偶然预期的整额金额” is unclear about whether the chart plots values or counts. “大点为货币，小点为虚构汇率” can suggest the dots plot exchange rates themselves.  
  Proposed fix: 2023 年至 2026 年 11 月，比特币整额笔数比随机情况下预计多多少：大点为实际汇率的结果，小点为虚构汇率的结果
- **F59** (critical, segment 344): “位于它 16 个虚构汇率的全部右侧” compares a percentage with exchange rates, and “三个同样大” suggests exact ties rather than results meeting or exceeding the observed value.  
  Proposed fix: <b>如何阅读：</b>虚构汇率与真实汇率的波动完全一致，但按这些汇率换算得出的整额没有实际意义。小点显示的是用这些汇率得出的结果，并非经过校准的随机水平。欧元的实际结果为 0.19%，略高于用其 16 个虚构汇率得出的所有结果。人民币的 0.15% 在其虚构汇率的结果范围内（有三个结果达到或超过 0.15%）；日元的 -0.01% 也在其结果范围内；英镑的 -0.09% 则低于其 16 个虚构汇率得出的所有结果。
- **F60** (critical, segment 348): “虚构汇率，从最低到最高” labels the percentages as exchange rates rather than the range of estimates obtained using those rates.  
  Proposed fix: 用虚构汇率得出的结果范围（最低至最高）
- **F61** (critical, segment 349): “与真实汇率一样大的虚构汇率” changes both the quantity and the comparison: the column counts estimates at least as large as the observed estimate, not exchange rates equal to the real rate.  
  Proposed fix: 达到或超过实际估计值的虚构汇率结果数
- **F62** (critical, segment 364): “约有 2.6 笔……更多地落在” obscures that 2.6 is the excess count, and “3 个同样大” suggests exact ties between exchange rates instead of comparison results at least as large as the yuan estimate.  
  Proposed fix: 将有关 2.57% 的句子改为“2.57% 的意思是：在低于 10,000 美元的金额中，每 100 笔落在美元整额上的笔数比随机情况下预计约多 2.6 笔。”将人民币句中的括注改为“（用其 16 个虚构汇率得出的结果中，有 3 个达到或超过 0.15%）”。
- **F63** (major, segment 368): “本国单位”“本国货币” suggest a home country for Bitcoin or the sender. The English refers to the units of national currencies without assigning anyone a country.  
  Proposed fix: 将“哪些本国单位”改为“哪些国家货币的单位”，将“按某种本国货币计为整额”改为“按某种国家货币计为整额”。
- **F64** (major, segment 369): “不一定是花费” blurs economic spending with the page's gloss of “花费” as movement. “大额金额倾向于比特币自己的整额单位” makes an observed pattern sound like a preference for denominations.  
  Proposed fix: 将首句改为“小额金额不一定对应实际支出：其中包括找零、提款和同一个人自己的钱包之间的转账。”将早期研究的发现改为“该研究发现，大额金额更常在以比特币为单位时呈整额。”
- **F65** (critical, segment 369): “很小的规律” strengthens “a small one” to “a very small one.”  
  Proposed fix: 欧元是唯一也呈现自身整额规律的其他货币，且幅度较小。
- **F66** (major, segment 373): “超出了我们的想象” adds emphasis absent from “went further than we thought.” “方法的一个特殊之处” understates that much of the apparent euro signal came from the method rather than the data.  
  Proposed fix: 将“它领先的幅度超出了我们的想象”改为“美元领先的幅度比我们预期的更大”；将“其中很多后来发现是我们方法的一个特殊之处，我们已作更正”改为“后来发现，表面信号有很大一部分是由我们的方法造成的；我们已校正了这个问题”。
- **F67** (major, segment 397): “该证明在……得到确认” can imply independent verification of the proof. The claim is that the OpenTimestamps proof was attested in the specified Bitcoin block.  
  Proposed fix: 该证明以比特币区块 979,624 为时间戳凭据，比唯一一次确认运行早约三小时。
- **F68** (major, segment 414): “每项发现均已回应” reads as if the study's research findings were answered. “Finding” here means a point raised in the methods or editorial review.  
  Proposed fix: 已完成（2026年12月11日）：方法和编辑审查第 1 轮，每条审查意见均已回应。

## Could not verify

- Segment 46 is ambiguous about whether “not readable for the euro” qualifies only the 2020–22 component or the pooled 0.22% as well. The translation selects the first reading; segment 131 supports it but does not resolve the wording of the table note.
- In the standalone alt text in segments 334 and 339, the English does not specify whether the 0.06 maximum applies only to the euro's invented rates. The ranges later in the article make that scope important. The Chinese preserves the source ambiguity.
- The material does not include the rendered charts, table cells outside the numbered segments, or the approved Chinese titles on the cited pages, so their display and cross-page wording could not be checked.

# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `cfedb5db1116b84ab2f7758a5fd071483579a38a4c8b5fffd9fe80dab5f3b6d7`; 31081 tokens in, 16369 out; about $0.11.

## Verdict

Only after the fixes below. The main publication risk is that several results describe amounts as being rounded to a value when the study actually counts amounts that already meet a criterion. The translation also strengthens one evidentiary claim and blurs some distinctions that matter to the methods and disclosures. The English wording on the start of the dollar lead and on the scope of the 10,000-sat result needs clarification before those passages are finalized.

## Findings

- **F1** (major, segment 1): “用比特币定价” can be read as using Bitcoin to set prices, rather than denominating prices in bitcoin.  
  Proposed fix: 有人以比特币计价吗？
- **F2** (major, segment 2): “检查了……预测……已冻结” separates the block inspection from the test of the frozen predictions. “打开数据” is also an overly literal rendering of access to the data.  
  Proposed fix: 如今，小额比特币金额按美元计是整额，还是按比特币计是整额？检验覆盖 2010 年以来的每个区块，所用预测在查阅数据之前已冻结。
- **F3** (major, segment 4): As in [1], “用比特币定价” is less precise about the currency in which prices are denominated.  
  Proposed fix: 有人以比特币计价吗？
- **F4** (minor, segment 9): “比特币主要判据” leaves out the reference to the main round units; the distinction is between two measurement increments, not two unrelated criteria.  
  Proposed fix: 金额如今按美元计为整额的情况，多于按比特币的主要整额步长判定为整额的情况
- **F5** (minor, segment 13): “（两者可同时成立）” adds a statement not made in this summary sentence, even though it is stated later on the page.  
  Proposed fix: 我们分别判断 1,000 sats 及以上的输出（不含 OP_RETURN 和 coinbase 输出，仅限有价格数据的日期）是否按美元计为整额、是否按比特币计为整额。
- **F6** (major, segment 13): “取自相距 3–5% 的区间的偶然基线” leaves unclear what the bands are 3–5% away from. The wording also makes the chance deduction sound like part of classifying an individual amount rather than estimating the share.  
  Proposed fix: 按美元计为整额的判据是：以每日收盘价换算，金额与（1、2、2.5 或 5）× 10ⁿ 美元的目标值相差不超过 ±1%；估算占比时，扣除根据偏离目标值 3–5% 的区间得到的偶然基线。
- **F7** (major, segment 13): “对代币输出做探索性分母敏感性分析” can imply that the analysis was run on identified token outputs. The sensitivity check changes the denominator under an assumption about token outputs.  
  Proposed fix: 在考虑代币输出影响的探索性分母敏感性分析中，占比也仍低于早期水平。
- **F8** (critical, segment 19): “取整到 1,000 sats” describes rounding an amount, not counting outputs whose amounts are already exact multiples. “每年在……之间变动” can also suggest variation within each year rather than variation across annual shares.  
  Proposed fix: 恰为 1,000 sats 整数倍的输出占比，2015–19 年平均为 21.5%，2022–26 年平均为 6.7%。……美元整额的年度占比在 1.7% 到 5.1% 之间波动，平均略高于 2015–19 年。
- **F9** (minor, segment 24): “2023 年的比特币一侧” and “小额币” are literal renderings that obscure what may be inflated and what the inscriptions are carried by.  
  Proposed fix: 2023 年按比特币计为整额的占比可能因<dfn>铭文</dfn>输出（携带写入比特币区块链的数据，例如图片的小额比特币输出）而偏高；这类输出的常见默认金额恰为 10,000 sats。
- **F10** (minor, segment 26): “2026年12月10日的主运行” reads like a literal software label rather than identifying the main analysis run as the source.  
  Proposed fix: 来源：The Economic Node 于2026年12月10日进行的主要分析。
- **F11** (major, segment 28): “交易创建的一枚币” can make each output sound like one whole bitcoin, even though the output can carry a fractional amount.  
  Proposed fix: 每个<dfn>输出</dfn>（一笔交易生成的一份比特币资金）
- **F12** (major, segment 29): “主要数字使用……简单交易” is unclear about whether the numbers count transactions or their outputs. “不是支付或发送者的标签” does not clearly express what transaction shape cannot identify.  
  Proposed fix: 主要数字来自<b>简单交易</b>中的输出（这类交易有一个或两个输出，且不是合并交易）。交易形态只反映结构，不能据此认定交易属于支付，也不能据此判断是谁发送的。
- **F13** (minor, segment 32): “规模类别” is vague about what is grouped and is inconsistent with “金额档” in [31] and [125].  
  Proposed fix: 每组对应一个金额档。
- **F14** (minor, segment 34): “主运行。2025 日历年；……154.5 百万个” is visibly literal. The source is the main analysis run, and the count is of outputs over the full calendar year.  
  Proposed fix: 来源：The Economic Node 的主要分析。2025 年全年，简单交易中的输出共 154,500,000 个。
- **F15** (critical, segment 38): “证据表明” is stronger than “What the evidence suggests.”  
  Proposed fix: <b>证据提示的是：</b>
- **F16** (major, segment 39): “源于判定方法本身” narrows “mechanical reasons” to the classification rules. The English also allows changes in detection driven by price movements.  
  Proposed fix: <b>还有哪些可能的解释：</b>两项指标的变化可能由测量机制或判定规则造成，而不一定反映行为变化。最重要的有两个机制。
- **F17** (minor, segment 40): “一笔输入为恰好 50 美元的支付” is machine-like and obscures that $50 is the amount entered before the output is valued at the close.  
  Proposed fix: 一笔支付在输入时金额恰为 50 美元，按收盘价换算却可能落在我们的 ±1% 区间之外，因而未被计入。
- **F18** (minor, segment 42): “随金额缩放的比特币检验” reads as though the test itself is resized. The English means the test criterion scales with the amount.  
  Proposed fix: 对于 sats 步长问题，需要采用一种比特币整额判据会随金额大小调整的检验。
- **F19** (critical, segment 43): “波动较大的日期……平静日为 1.9%” loosens the groups to which the bitcoin percentages refer. In context, the English continues the comparison between the calmest and most volatile days.  
  Proposed fix: 比特币整额占比也从最平静日的 1.9% 略升至波动最大日的 2.8%。
- **F20** (major, segment 46): “任何人心中所想的货币” means the currency someone is thinking about, rather than the currency in which they mentally reckon amounts.  
  Proposed fix: 整额特征并不能识别价格，也不能判断人们心里以哪种货币为单位计算，或货币处于哪个发展阶段。
- **F21** (minor, segment 47): “金额是用该货币选定的” is a literal construction that makes the role of the currency unclear.  
  Proposed fix: 这与金额是以该货币为单位确定的解释相符，但并不能证明这一点。
- **F22** (minor, segment 49): “交易创建的币” can suggest newly issued coins; “背景区间” also breaks the terminology used for the chance bands in the definitions.  
  Proposed fix: 我们统计的是交易生成的输出，其中包括找零输出。找零输出可能被计为比特币整额，也可能接近某个美元整额或落入偶然基线区间
- **F23** (major, segment 51): “币的选择” can mean choosing a cryptocurrency. Here “coin selection” means choosing which UTXOs to spend.  
  Proposed fix: 以及 UTXO 的选择。
- **F24** (minor, segment 52): “没有证据表明……能否” is awkward enough to sound like a claim that there is no evidence the correction works, rather than no evidence either way.  
  Proposed fix: 我们没有证据可用于判断偶然性校正能否抵消这一现象。
- **F25** (major, segment 54): “时间点与代币协议相符” can read as though the dates conform to protocol rules. The source says the timing is consistent with token-protocol activity, not that the outputs were identified.  
  Proposed fix: 这些跃升的时间与代币协议相关活动的时间相符，但这些数据无法识别相关输出。
- **F26** (major, segment 55): “提出这些预测的较早扫描” conflates the exploratory evidence that suggested the predictions with the act of formulating them.  
  Proposed fix: 检验我们预测的那次扫描，重新读取了较早一次扫描所读取的同一条区块链；这些预测源于较早扫描的结果。因此，第二次扫描并不是独立样本。
- **F27** (minor, segment 57): “按规模” is ambiguous about the grouping variable, which is output amount.  
  Proposed fix: 我们没有找到在同一批输出中按金额档分组、覆盖比特币整个历史的美元整额与比特币整额的直接比较。
- **F28** (critical, segment 59): “以美元取整和以比特币取整” turns classification into numerical rounding. “就我们所知” also loses the explicit qualification that this first-of-its-kind claim is limited to what the search found.  
  Proposed fix: <b>本研究的贡献：</b>就我们查到的资料而言，这是首次在比特币整个历史范围内，按金额档对同一批链上输出中按美元计为整额和按比特币计为整额的金额作并列统计。
- **F29** (minor, segment 60): “购买比特币的金额” supplies a specific object for “purchases,” which is left unstated in this summary.  
  Proposed fix: 美元整额究竟是价格，还是购买时支付的金额
- **F30** (major, segment 62): “取整检验会讲述同样的故事” suggests a rounding operation and is a literal rendering of the idiom.  
  Proposed fix: 如果比特币整额的判据随金额大小调整，检验会得出同样的结论吗？
- **F31** (major, segment 63): “固定在美元还是 sats 上” can ask which unit the payment uses, rather than in which unit its amount stays constant across payments.  
  Proposed fix: 反复发生的支付，其金额是按美元计保持不变，还是按 sats 计保持不变？
- **F32** (critical, segment 68): “很少显示出这种情况” can describe how rarely the ledger observes actual use as a unit of account. The English instead says the one measure provides little evidence of such use.  
  Proposed fix: 就这一项指标而言，链上的小额输出几乎没有提供比特币被用作记账单位的迹象。
- **F33** (minor, segment 70): “落在美元整额……1% 以内” does not clearly say that 1% is a distance on either side of the target amount.  
  Proposed fix: 按当天收盘价换算，如果输出的金额与某个美元整额（（1、2、2.5 或 5）× 10ⁿ 美元）相差不超过 1%，就计为美元整额；再减去预计仅因偶然而符合该条件的输出数量。
- **F34** (minor, segment 72): “如实说明” adds a claim about candor, and “挑选……水平” is unclear about what would be selected.  
  Proposed fix: 我们把这个结果也列出来，而不是挑选对某个答案有利的判据。
- **F35** (minor, segment 74): “只公布总数” can mean only one grand total is published. The disclosure is that only aggregate counts are published, not records about individual outputs or senders.  
  Proposed fix: 我们按金额和日期统计符合条件的输出，只公布汇总计数。
- **F36** (minor, segment 76): “只有 0.4%” adds emphasis to a comparison stated neutrally in the English.  
  Proposed fix: 而按美元计为整额的占比为 0.4%。
- **F37** (major, segment 78): “在需要时” adds an unstated condition to the reassessment flag.  
  Proposed fix: 每周检查会把这些数字与更新区块中的数据进行比较，并将本研究标记为待重新评估。
- **F38** (minor, segment 82): “初次了解我们的工作方式？” is a literal question about the act of learning, rather than whether the reader is new to the methods.  
  Proposed fix: <b>还不熟悉我们的工作方式？</b>
- **F39** (minor, segment 86): “一次一项发现” is a visible calque of “one finding at a time.”  
  Proposed fix: 通过一项项发现，逐步了解比特币经济。
- **F40** (major, segment 88): “另附任何更正的通知” implies that correction notices are attachments to the weekly email. The English promises notice of any correction in addition to the publication emails.  
  Proposed fix: 只有在有新内容发布的那一周才会发送一封邮件；如有更正，也会发送通知。
- **F41** (minor, segment 89): “敏感性表格” is a literal label that does not clearly identify tables of sensitivity analyses.  
  Proposed fix: 敏感性分析表
- **F42** (minor, segment 94): “比特币从……的每个区块；有价格日期的输出” is machine-like and obscures the distinction between the block range read and the dated subset of outputs with price data.  
  Proposed fix: 比特币区块链上从 0 到 979,414 的每个区块；只统计有价格数据的日期内产生的输出，日期范围为2010年8月16日至2026年12月9日
- **F43** (critical, segment 95): “打开第二次扫描的结果” blurs scan outputs with test results; “只运行了一次检验” can mean that only one test was run. “第一次扫描提出了预测” also makes the exploratory scan the author of the predictions rather than their source.  
  Proposed fix: <b>结果：已确认，范围更窄。</b>我们在打开第二次扫描生成的数据之前写下预测，并在比特币区块链上加盖时间戳；随后只运行了一轮检验。当时已知第一次扫描的探索结果，确认方案也披露了这一点：预测来自第一次扫描的结果，由第二次扫描的数据加以检验。
- **F44** (critical, segment 96): “美元取整”“以比特币取整” imply numerical operations. “1,000 sats 的占比”和“10,000 sats 的占比” also leave unclear whether the shares are for exactly those amounts or for their multiples.  
  Proposed fix: <b>已确认：</b>在简单交易的小额输出中，美元整额的净占比在 2025 年和 2026 年高于恰为 10,000 sats 整数倍的占比。恰为 1,000 sats 整数倍的占比从 2015–19 年到 2022–26 年下降；剔除 2015 年的垃圾交易月份或从 2016 年开始比较，下降依然成立。恰为 10,000 sats 整数倍的占比也下降了（仅作描述，不是检验结果）。大额输出按比特币计为整额的比例远高于按美元计为整额的比例。
- **F45** (major, segment 97): “比特币取整仍然领先” calls the measured pattern a rounding operation.  
  Proposed fix: <b>未确认：</b>采用 1,000 sats 整数倍判据时，美元整额占比领先的预测。按这一判据，比特币整额占比仍然领先。
- **F46** (critical, segment 98): “更精细的比特币检验不成立” can mean the test itself is invalid. It is the predicted dollar lead that does not hold under the finer criterion.  
  Proposed fix: 当主要判据下的领先反转和下降均成立、但按更精细的比特币判据比较时美元并不领先，方案的结果表就给出这一标签。结论中的美元领先仅限于与 10,000 sats 整数倍占比的比较
- **F47** (major, segment 99): “定年规则” sounds like a method for dating events. Unqualified “持平” can also read as exact equality, rather than the status defined by the bootstrap interval in [173].  
  Proposed fix: 平静日检验使用运行前写入代码的总体界定和确定持续领先起始年份的规则（见下文披露）。……在平静日，简单交易中美元在 2020–22 年也领先，2023–24 年则判为“持平”。
- **F48** (minor, segment 101): “永久编号” implies numeric numbering although these are permanent identifiers such as F1 and I4. “推断借助统计检验超出所统计的数据” also reads as an overreach rather than a definition of inference.  
  Proposed fix: 每项主要结论都有一个永久标识符，便于引用和追踪。……推断借助统计检验得出超出计数数据本身的结论
- **F49** (critical, segment 102): “以美元取整”“取整到 10,000 sats” change both percentage referents from existing amount patterns to rounding operations.  
  Proposed fix: 2025 年，简单交易中低于 100 美元的小额输出有 3.9% 按美元计为整额（扣除偶然因素后），有 2.0% 的金额恰为 10,000 sats 的整数倍。
- **F50** (critical, segment 103): “若计入 1,000 sats” can refer to outputs of exactly 1,000 sats. “以比特币取整” implies that the amounts were changed.  
  Proposed fix: 以 1,000 sats 的整数倍为判据，同一批输出中有 5.6% 按比特币计为整额，因此采用这一更精细的判据时，比特币整额占比仍然领先。
- **F51** (critical, segment 104): “取整到 1,000 sats 的小额简单输出占比” misstates the numerator and makes “simple” modify the output rather than the transaction.  
  Proposed fix: 在简单交易的小额输出中，金额恰为 1,000 sats 整数倍的占比，2015–19 年平均为 21.5%，2022–26 年平均为 6.7%。
- **F52** (minor, segment 105): “2015年七月至9月” uses mixed month notation, contrary to the Chinese date format.  
  Proposed fix: 2015年7月至9月
- **F53** (critical, segment 106): “10.9% 取整到 10,000 sats，以美元取整的为 0.4%” misstates both percentages as numerical rounding results.  
  Proposed fix: 2025 年，简单交易中超过 10,000 美元的大额输出有 10.9% 的金额恰为 10,000 sats 的整数倍，按美元计为整额的占比为 0.4%。
- **F54** (critical, segment 107): “2025 年首次领先” carries over an ambiguity in “first lead”: taken as the first lead ever, it contradicts the earlier leads in the same sentence and elsewhere. The rule in [221] dates the start of the sustained lead.  
  Proposed fix: 若此处指 [221] 定义的持续领先：无论按全部日期还是仅按平静日统计，美元持续领先的起点都是 2025 年；按平静日统计，美元在 2020–22 年也曾领先，2023–24 年则判为“持平”。
- **F55** (critical, segment 108): “10,000 sats 取整”“1,000 sats 取整” misstate the two criteria that determine the narrower result.  
  Proposed fix: 研究结果：已确认，范围更窄。美元整额的占比高于金额恰为 10,000 sats 整数倍的占比，但不高于金额恰为 1,000 sats 整数倍的占比。
- **F56** (major, segment 109): “以美元取整的情况多于以比特币取整” describes operations performed on the amounts, rather than an observed pattern that is only consistent with dollar-based amount choice.  
  Proposed fix: 链上小额输出按美元计为整额的比例高于按比特币计为整额的比例，这与金额以美元为单位确定的解释相符；但这不是以美元定价的证据。
- **F57** (major, segment 110): “大额输出的比特币取整” implies an operation rather than the amount pattern interpreted in this finding.  
  Proposed fix: 大额输出按比特币计为整额的现象与托管、交易所和资金库的资金转移相符，不是定价的证据；数据无法区分这些情况。
- **F58** (minor, segment 116): “规模类别” is inconsistent with “金额档” and less clear about the basis for the categories in [117].  
  Proposed fix: 金额档
- **F59** (critical, segment 128): “规模模式和下降的一部分” can mean the entire size pattern and only part of the decline. “小到无法进入……网格” is unclear about the numerical exclusion: it means amounts below 10,000 sats, not every amount that misses a multiple.  
  Proposed fix: 不同金额档之间的差异和占比下降，都可能有一部分来自这一因素，而不是行为变化。具体占多少，这些数据无法说明：冻结的表格没有列出小额输出中金额低于 10,000 sats 的比例。
- **F60** (minor, segment 130): “并不对应任何定价” substitutes the process of setting a price for the absence of a price corresponding to the output amount.  
  Proposed fix: 会产生并不对应任何价格的美元整额输出
- **F61** (minor, segment 131): “均匀偶然调整” is a literal rendering that obscures the uniform-chance assumption.  
  Proposed fix: 方案对 sats 整额占比按均匀随机假设作校正
- **F62** (minor, segment 136): “3–5% 偶然区间” can read as a probability range rather than bands that are 3–5% away from a round-dollar target.  
  Proposed fix: 落在偏离美元整额目标值 3–5% 的偶然基线区间内的占比
- **F63** (minor, segment 140): “净值” can suggest a monetary value; the column is a net share.  
  Proposed fix: 净占比（报告值）
- **F64** (minor, segment 141): “十二月9日” mixes spelled-out and digit notation in a date.  
  Proposed fix: 2026（截至12月9日）
- **F65** (minor, segment 154): “按 1,000 sats 水平” is a literal and less precise label for the finer criterion.  
  Proposed fix: 同上，但改用 1,000 sats 整数倍判据
- **F66** (critical, segment 171): “或更大的步长” resolves the English “at 10,000 sats or above” as a statement about larger test increments. The supplied test results establish the comparison at 10,000 sats and 1,000 sats, not which further increments, if any, the phrase covers.  
  Proposed fix: 若作者确认此处只指报告中的两种判据，改为“采用 10,000 sats 整数倍判据时美元领先，采用 1,000 sats 整数倍判据时则不领先”；若“or above”另有所指，应先明确其范围再译。
- **F67** (minor, segment 173): “较少的美元整额会漂出” reads literally and makes the detection issue harder to follow.  
  Proposed fix: 在这样的日子里，因价格波动而落在我们 ±1% 区间之外的美元整额更少，但仍可能有一些。
- **F68** (minor, segment 217): “十二月8日” mixes spelled-out and digit notation in a date.  
  Proposed fix: 2026（截至12月8日）
- **F69** (major, segment 221): “在此后每一年都领先的起始年份” can exclude 2025 itself from the uninterrupted lead. “有两点不同” also omits that these two differences stand out.  
  Proposed fix: 按冻结规则，仅看平静日，美元从 2025 年起每年都领先，起始年份与按全部日期统计时相同（修订中的 C1 类）。……与按全部日期统计的结果相比，有两点差异尤其明显。
- **F70** (major, segment 222): “已提交并记录” does not clearly convey that the implementation choice was committed in code and logged. “首次在此后每一年都领先” also invites an absolute-first reading or a reading that excludes 2025 itself.  
  Proposed fix: 这一选择在运行前已提交到代码库并记入日志，但并未写入冻结文本。……若采用除合并交易外的所有形态，美元从 2025 年起每年都领先；无论按全部日期还是仅按平静日统计，持续领先的起点都是这一年。
- **F71** (critical, segment 224): “恰为 1,000 sats 整数倍的小额输出占比” leaves open whether the denominator is all outputs or only small outputs. The English specifies the share among small outputs.  
  Proposed fix: 每一行都比较早期时段和 2022–26 年的小额输出中，金额恰为 1,000 sats 整数倍的比例。
- **F72** (minor, segment 231): “2015年七月至9月” uses mixed month notation.  
  Proposed fix: 2015年7月至9月
- **F73** (minor, segment 235): “每年 60.0 百万个” is visibly literal. The annual cap and the prorating should remain explicit.  
  Proposed fix: （每年 60,000,000 个，2026 年按 343 天折算）
- **F74** (critical, segment 238): “2022 年以来新增的小额输出全部” can mean all outputs newly created since 2022, rather than the growth above the 2022 count used in the sensitivity check.  
  Proposed fix: 代币一行假设，小额输出中超出 2022 年数量水平的部分均不符合比特币整额判据。
- **F75** (major, segment 240): Unqualified “输出” can be confused with blockchain outputs here. “为本页增加了局限” says the reviews created limitations rather than adding disclosures about them.  
  Proposed fix: 一次技术材料审查逐行检查了运行输出，随后另由一个 AI 红队对照方案、代码和运行输出审查了页面草稿。两项审查均未改变任何检验结果，但都补充了本页对研究局限的说明：
- **F76** (minor, segment 242): “约 1.28 十亿个” is a visibly literal number construction.  
  Proposed fix: 它统计了截至区块 613,999 的约 1,280,000,000 个非零输出的小数位精度。
- **F77** (critical, segment 242): “整枚比特币金额” can be read as amounts of exactly one BTC, rather than amounts that are whole multiples of one BTC.  
  Proposed fix: 金额为整数 BTC 的输出占比从 2012 年的约 10% 降至 2019 年以来的约 0.6%。
- **F78** (critical, segment 243): “单笔转账金额为整美元的比例” does not clearly restrict the group to transactions containing only one transfer. The comparison is between transfers in single-transfer and multi-transfer transactions.  
  Proposed fix: 约 187,000,000 笔转账中，平均有 23.7% 的金额为整数美元。只含一笔转账的交易中，转账金额为整数美元的比例远高于含多笔转账的交易。
- **F79** (minor, segment 244): “按交易形态和规模划分”“按规模的对比” obscure the output-amount grouping. “情况多得多” can also be read as a raw count, rather than a higher frequency.  
  Proposed fix: 按交易形态和输出金额档划分……按金额档比较也是一项新的测量：大额输出按比特币计为整额的比例高得多，尽管部分差异可能来自固定的 sats 步长。
- **F80** (major, segment 251): “获得完整结果之前” can imply that the results did not yet exist, whereas the surrounding audit disclosures distinguish generating results from looking at them.  
  Proposed fix: 查阅完整结果之前写下的问题
- **F81** (minor, segment 274): “按日期、交易形态和规模的计数” is unclear about what size measures and is inconsistent with “金额档.”  
  Proposed fix: 按日期、交易形态和输出金额档汇总的计数
- **F82** (critical, segment 275): “一项修订中规定的检验” implies that the amendment specified the implemented check. “An amendment check” is less specific, and [222] discloses a difference between the frozen text and the primary group used in code.  
  Proposed fix: 本页的每个数字都对应一项冻结检验、一项与修订有关的检验，或一项已标明为探索性的计算。
- **F83** (major, segment 281): “以美元取整” misnames the linked measure as a rounding operation and is inconsistent with [120].  
  Proposed fix: <a href="/methods/measures/#round-usd-net">按美元计为整额（扣除偶然因素）</a> <span class="muted">（第 1 版）</span>
- **F84** (major, segment 282): “以比特币取整” misnames the linked measure and is inconsistent with [122].  
  Proposed fix: <a href="/methods/measures/#round-sats-10k">按比特币计为整额（10,000 sats）</a> <span class="muted">（第 1 版）</span>
- **F85** (major, segment 283): “以比特币取整” likewise misnames the finer linked measure.  
  Proposed fix: <a href="/methods/measures/#round-sats-1k">按比特币计为整额（1,000 sats）</a> <span class="muted">（第 1 版）</span>
- **F86** (minor, segment 284): “输出的规模类别” is inconsistent with “金额档” and can suggest a structural size rather than an amount band.  
  Proposed fix: <a href="/methods/measures/#size-class-output-usd">输出的金额档（美元）</a> <span class="muted">（第 1 版）</span>
- **F87** (minor, segment 299): “每个提到的来源” drops the restriction to named sources. “改由本站托管” also implies a previous host not specified in the English.  
  Proposed fix: 每个点名的来源都加了链接，图表为手机重新绘制，研究材料由本站托管
- **F88** (major, segment 299): “为提高可读性和开放链接而审阅” makes opening links sound like an action taken by the founder. The English describes what the founder checked on the published page.  
  Proposed fix: <span class="muted">原因：创始人审阅已发布的页面，检查可读性以及链接是否可公开访问。</span>

## Could not verify

- In [107], the English says both that dollars “first lead” in 2025 and that they were ahead on calm days in 2020–22. The proposed wording follows the sustained-lead definition in [221]; the intended reading should be confirmed.
- In [171], the English does not establish what “or above” covers beyond the 10,000-sat criterion.
- The target page title in [82] is not supplied, so it is not possible to determine whether the link text is a formal self-citation subject to the bilingual-title rule or a descriptive navigation label.
- The supplied text does not establish whether “challenger and edit” in [267] names two stages, two roles, or a review and a subsequent edit.

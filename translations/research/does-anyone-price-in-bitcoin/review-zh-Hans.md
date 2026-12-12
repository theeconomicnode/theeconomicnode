# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `2331c7d4fb2525752844920fc326e6f62bbf62cfecbecd5354beb62bed0c541f`; 31678 tokens in, 17280 out; about $0.12.

## Verdict

Only after the fixes below. Several passages make it sound as though amounts were rounded rather than classified as already round, and some labels obscure that the bitcoin tests count exact multiples. The translation also strengthens an evidential claim and blurs disclosures about what was checked and when.

## Findings

- **F1** (major, segment 2): “我们检查了……每个区块，预测……已冻结” gives the block coverage and the timing of the freeze but leaves out that the blocks were used to test those predictions.  
  Proposed fix: 我们使用 2010 年以来的每个区块检验预测；这些预测在打开数据之前已冻结。
- **F2** (minor, segment 6): “金额如何书写” can sound like a claim about written formatting rather than the amounts recorded on-chain. The same wording recurs in 65 and 68.  
  Proposed fix: 这些数字描述的是金额在链上如何记录，而不说明任何东西是以什么计价的。
- **F3** (minor, segment 9): “比特币主要判据” replaces the reference to bitcoin's main round units with a generic reference to a criterion.  
  Proposed fix: 金额如今更常按美元计为整额，而不是按比特币的主要整额单位计为整额
- **F4** (minor, segment 13): “两者可同时成立” is an added methodological statement. The English makes that disclosure separately in segment 52.  
  Proposed fix: 分别判断这些输出是否按美元计为整额、是否按比特币计为整额。
- **F5** (critical, segment 19): “取整到 1,000 sats 的占比” makes the figures sound like shares of amounts rounded to a target, rather than shares already equal to exact multiples. It also leaves the second period's averaging implicit.  
  Proposed fix: 恰为 1,000 sats 整数倍的输出占比，在 2015–19 年和 2022–26 年分别平均为 21.5% 和 6.7%。
- **F6** (minor, segment 24): “小额币” is unclear in a definition of inscription outputs, and “将其分离” sounds like physically separating them rather than distinguishing them in the data.  
  Proposed fix: 2023 年按比特币计为整额的占比可能因<dfn>铭文</dfn>输出（携带写入比特币的数据的小额输出，例如携带图片）而偏高；这类输出常用的默认金额恰好是 10,000 sats。我们无法在这些数据中单独识别这类输出。
- **F7** (minor, segment 26): “主运行” is a calque that does not clearly identify the main run of the analysis.  
  Proposed fix: 来源：The Economic Node，2026年12月10日主要分析的运行结果。
- **F8** (major, segment 28): “交易创建的一枚币” can be read as one whole bitcoin. Here “a coin” refers to a unit of spendable funds created by a transaction, whatever the amount.  
  Proposed fix: 每个<dfn>输出</dfn>（一笔交易生成的一份比特币资金）
- **F9** (minor, segment 32): “规模类别” and “大额金额” obscure the fact that the groups are bands of monetary value.  
  Proposed fix: 每组对应一个金额档。……这一现象可能部分源于比特币检验的判定方式：金额越大，越容易通过这项检验。
- **F10** (minor, segment 34): “主运行”“2025 日历年” and “154.5 百万个” read as calques. The count can be expressed in natural Chinese without changing the digits or converting to 万 or 亿.  
  Proposed fix: 来源：The Economic Node，主要分析的运行结果。2025 年全年；简单交易中的输出总数以百万计为 154.5。
- **F11** (minor, segment 36): “真实但脆弱的证据” does not clearly convey that the evidence exists but is not robust.  
  Proposed fix: 链上确实有一些证据，有助于判断人们用哪种货币算账，但这些证据并不稳健。
- **F12** (critical, segment 38): “证据表明” is stronger than “What the evidence suggests.”  
  Proposed fix: <b>证据提示：</b>
- **F13** (minor, segment 39): “还有什么可以解释” can be read as asking what else can be explained, rather than asking for alternative explanations of the finding.  
  Proposed fix: <b>还有哪些可能的解释：</b>
- **F14** (minor, segment 40): “一笔输入为恰好 50 美元的支付” is machine-like and does not clearly say that the amount entered for the payment was exactly $50.  
  Proposed fix: 当比特币价格在日内波动时，即使输入的支付金额正好是 50 美元，也可能落在我们的 ±1% 判定区间之外，因而未被计入。
- **F15** (minor, segment 41): “这一步长在小额支付中所占比例” can sound as though the step is a component of the payment rather than a quantity compared with the payment amount.  
  Proposed fix: 随着价格上涨，这一步长相对于小额支付金额的比例变大了。
- **F16** (minor, segment 42): “随金额缩放” and “数据无法提供这种检验” leave the method and the distinction between data and a test less clear than the English.  
  Proposed fix: 至于 sats 步长，需要一种根据金额大小调整判定尺度的比特币检验。现有数据无法支持这种检验；下一次扫描将进行这项检验。
- **F17** (minor, segment 46): “门格尔”和“米塞斯” replace proper names for which the glossary supplies no translated forms.  
  Proposed fix: <a href="https://mises.org/library/book/origins-money">Menger</a>和<a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>
- **F18** (major, segment 46): “任何人心中所想的货币” can mean a currency someone happens to be thinking about. The limitation concerns the currency in which people think about amounts.  
  Proposed fix: 整额特征无法识别价格，也无法判断人们是以哪种货币为单位来考虑金额的，或货币处于哪个发展阶段。
- **F19** (minor, segment 47): “金额是用该货币选定的” can read as using the currency to make a payment rather than as choosing the amount in that unit.  
  Proposed fix: 这与人们以该货币为单位选定金额的解释相符，但并不能证明这一点。
- **F20** (major, segment 51): “币的选择” can be read as choosing a currency. “Coin selection” here is choosing which coins to use as transaction inputs.  
  Proposed fix: 交易所提现和款项发放、钱包默认设置、扣除手续费，以及选择哪些币用作交易输入。
- **F21** (minor, segment 52): “没有证据表明……能否” is unclear about whether evidence is absent in both directions or merely lacking in support of an offset.  
  Proposed fix: 我们没有证据判断偶然性校正是否抵消了这一现象。
- **F22** (critical, segment 55): “提出这些预测的较早扫描” turns exploratory evidence that suggested the predictions into a scan that formulated them. The distinction matters to the independence disclosure.  
  Proposed fix: 检验预测的扫描重新读取了同一条区块链；较早的扫描只是为这些预测提供了线索。因此，第二次扫描使用的并不是独立样本。
- **F23** (major, segment 57): “按规模” does not specify that the comparison is by output amount and could mean transaction size. “以美元选择金额” also fails to express denomination naturally.  
  Proposed fix: 一项 2024 年关于地址聚类的研究则假设，人们以美元为单位选定金额。两项研究都没有测量按美元计为整额的情况。我们没有找到任何覆盖比特币整个历史、以同一批输出为对象并按金额分档、直接比较美元整额与比特币整额的研究。
- **F24** (major, segment 59): “以美元取整和以比特币取整” describes changing amounts, not counting amounts that are already round; “按规模” leaves the grouping variable unclear.  
  Proposed fix: 据我们查到的资料，这是首次覆盖比特币整个历史，在同一批链上输出中按金额分档，对照统计按美元计为整额和按比特币计为整额的金额。
- **F25** (minor, segment 61): “我们未来研究的清单” can sound like a list of studies already planned rather than a list that helps determine what to study next.  
  Proposed fix: <b>接下来要问的问题</b>（这些问题将纳入后续研究的选题清单）：
- **F26** (major, segment 62): “比特币取整检验会讲述同样的故事吗” sounds like an operation that rounds amounts followed by a literal calque. The question is whether a size-adjusted classification yields the same pattern.  
  Proposed fix: 如果根据金额大小调整比特币整额判据，结果还会呈现同样的现象吗？
- **F27** (major, segment 63): “定期支付” implies a regular schedule not required by “recurring,” and “固定在美元还是 sats 上” does not clearly identify the amount as what stays fixed.  
  Proposed fix: 反复发生的支付，是以美元计的金额保持不变，还是以 sats 计的金额保持不变？
- **F28** (minor, segment 65): “金额在链上如何书写” can suggest typography or notation rather than the amounts as recorded.  
  Proposed fix: 我们能展示的是金额在链上如何记录。
- **F29** (major, segment 68): “账本在链上小额输出中很少显示出这种情况” sounds like occasional direct observation of unit-of-account use. The English says this measure gives little indication of such use. “金额如何书写” also risks a formatting reading.  
  Proposed fix: 就这一项指标而言，从账本中的小额链上输出看不出多少比特币被用作记账单位的迹象。……整额特征显示的是金额在链上如何记录，而不是人们的意图。
- **F30** (minor, segment 70): “落在美元整额……1% 以内” does not clearly state in Chinese that the 1% is the distance from a target amount.  
  Proposed fix: 按当天收盘价换算后，与某个美元整额〔（1、2、2.5 或 5）× 10ⁿ 美元〕相差不超过 1% 的输出计为美元整额，再减去预计会偶然落入该区间的输出数量。
- **F31** (minor, segment 72): “我们如实说明” adds a claim about candour to the plain “We say so.”  
  Proposed fix: 我们说明这一结果，而不是挑选对某一种答案有利的判据。
- **F32** (minor, segment 74): “只公布总数” can imply one grand total. “Totals only” specifies disclosure at the aggregate level.  
  Proposed fix: 我们按符合条件的输出统计金额和日期，只公布汇总数。
- **F33** (minor, segment 76): “只有 0.4%” adds emphasis to the neutral comparison “against 0.4%.”  
  Proposed fix: 相比之下，按美元计为整额的占 0.4%。
- **F34** (major, segment 78): “在需要时” inserts an unspecified condition into the disclosure about the weekly check and reassessment flag.  
  Proposed fix: 每周进行一次检查，将这些数字与较新区块的数据比较，并将本研究标记为待重新评估。
- **F35** (minor, segment 81): The citation to “Why Bitcoin fees are more on small transactions” lacks the square-bracketed Chinese title required for citations to the project's own pages.  
  Proposed fix: <a href="/research/why-bitcoin-fees-weigh-more-on-small-transactions/">Why Bitcoin fees are more on small transactions [为什么比特币小额交易的手续费占比更高]</a>
- **F36** (critical, segment 81): “小额支付转移到了链下” presents the migration as something that happened, although the English offers it as an alternative explanation that the cited study did not test.  
  Proposed fix: 这一发现与本研究的一种替代解释有关：随着手续费上涨，小额支付可能转移到了链下。不过，该研究并未检验是否发生了这种转移。
- **F37** (minor, segment 85): “初次了解我们的工作方式？” is machine-like. The title-like link to the project's methods note also replaces the English wording instead of retaining it with a bracketed translation.  
  Proposed fix: <b>还不熟悉我们的研究流程？</b><a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results. [为什么我们在查看结果之前就确定检验方案]</a>
- **F38** (minor, segment 87): “建议一个研究问题” is a calque; readers are invited to submit a question.  
  Proposed fix: 提出一个研究问题
- **F39** (minor, segment 88): “建议一个研究问题” repeats the unclear call to action in segment 87.  
  Proposed fix: 提出一个研究问题
- **F40** (minor, segment 92): “理解比特币经济，一次一项发现” is a machine-like rendering of a cumulative process.  
  Proposed fix: 通过一项项发现，逐步理解比特币经济。
- **F41** (major, segment 94): “另附任何更正的通知” implies that correction notices are attached to the weekly email. The English promises notice of any correction without tying it to that email.  
  Proposed fix: 仅在有新内容发布的周发送一封邮件。如有任何更正，也会发出通知。
- **F42** (minor, segment 100): “有价格日期的输出” is machine-like and makes the coverage condition hard to parse.  
  Proposed fix: 比特币从 0 到 979,414 的每个区块；仅计有价格数据的日期内的输出，日期范围为2010年8月16日至2026年12月9日
- **F43** (critical, segment 101): “打开第二次扫描的结果之前” can be read as before seeing the test results, rather than before opening the data produced by the second scan.  
  Proposed fix: 我们在打开第二次扫描生成的数据之前写下预测，并在比特币上为预测加盖时间戳，随后只运行了一次检验。
- **F44** (critical, segment 101): “方案中对此作了披露” can mean that the protocol discloses only that the exploratory results were already known. “第一次扫描提出了预测” also assigns prediction formulation to the scan, whereas the findings only suggested the predictions.  
  Proposed fix: 我们当时已知道第一次扫描的探索性结果，方案也披露了这些结果：第一次扫描为预测提供线索，第二次扫描则检验预测。
- **F45** (critical, segment 102): “美元取整”“10,000 sats 的占比” and “1,000 sats 的占比” suggest either altering amounts or counting outputs of those exact amounts instead of counting exact multiples.  
  Proposed fix: <b>已确认：</b>在简单交易的小额输出中，2025 年和 2026 年的美元整额净占比都高于恰为 10,000 sats 整数倍的输出占比。恰为 1,000 sats 整数倍的输出占比从 2015–19 年到 2022–26 年有所下降；去掉 2015 年的垃圾交易月份或从 2016 年开始比较，下降仍然成立。恰为 10,000 sats 整数倍的输出占比也有所下降（仅为描述，并非检验结果）。大额输出按比特币计为整额的情况远多于按美元计为整额的情况。
- **F46** (critical, segment 103): “比特币取整仍然领先” sounds like an amount-rounding operation rather than the measured share under the finer criterion.  
  Proposed fix: <b>未确认：</b>按 1,000 sats 的整数倍判定比特币整额时，美元整额占比并未领先；领先的仍是比特币整额占比。
- **F47** (major, segment 104): “主要交叉” is opaque, “检验不成立” can suggest that the test itself is invalid, and “与 10,000 sats 的比较” sounds like a comparison with a single amount.  
  Proposed fix: <b>为什么是“范围更窄”：</b>当按主要判据比较时的领先反转和占比下降均得到支持、但更精细判据下的预测未通过检验时，方案的结果表给出这一标签。美元领先的结论仅适用于与 10,000 sats 整数倍占比的比较，各处都同时列出 1,000 sats 判据的结果。
- **F48** (minor, segment 105): “定年规则” does not clearly say that the rule determines the crossover year.  
  Proposed fix: 平静日检验采用了运行前就在代码中确定的统计总体和交叉年份判定规则（见下文披露）。
- **F49** (major, segment 105): “2023–24 年则持平” can imply equal measured shares, whereas “tied” is explicitly defined in 179 as the interval including zero.  
  Proposed fix: 2023–24 年则未能判定哪一方领先。
- **F50** (minor, segment 107): “观察统计链上显示的情况” and “推断借助统计检验超出所统计的数据” blur the definitions of observation and inference.  
  Proposed fix: 观察是对链上可见现象的计数，分类是按事先确定的规则对结果归类，推断是借助统计检验作出超出计数本身的判断，解读则是说明观察到的模式意味着什么。
- **F51** (critical, segment 108): “以美元取整” and “取整到 10,000 sats” make the percentages sound like shares of values modified by rounding rather than shares that met the criteria as recorded.  
  Proposed fix: 3.9% 按美元计为整额（扣除偶然因素后），2.0% 恰为 10,000 sats 的整数倍。
- **F52** (critical, segment 109): “若计入 1,000 sats” implies including outputs of exactly 1,000 sats, rather than all exact multiples. “以比特币取整” suggests modifying amounts.  
  Proposed fix: 若以 1,000 sats 的整数倍为判据，同一批输出中有 5.6% 按比特币计为整额；按这一更精细的判据，比特币整额占比仍然领先。
- **F53** (critical, segment 110): “取整到 1,000 sats 的小额简单输出” makes the figure refer to amounts rounded to a target and treats “simple” as a property of the output, not the transaction.  
  Proposed fix: 在简单交易的小额输出中，恰为 1,000 sats 整数倍的输出占比，在 2015–19 年和 2022–26 年分别平均为 21.5% 和 6.7%。
- **F54** (minor, segment 111): “2015年七月至9月” mixes written and digit months, departing from the glossary's date format.  
  Proposed fix: 去掉2015年7月至9月的垃圾交易月份，或将比较起点改为 2016 年，下降依然成立。
- **F55** (critical, segment 112): “取整到 10,000 sats” and “以美元取整” present the figures as the result of changing amounts, not of classifying them.  
  Proposed fix: 10.9% 恰为 10,000 sats 的整数倍，按美元计为整额的则占 0.4%。
- **F56** (major, segment 113): “2023–24 年持平” can imply equal shares rather than the interval-based classification defined in 179.  
  Proposed fix: 2023–24 年则未能判定哪一方领先。
- **F57** (critical, segment 114): “相对于 10,000 sats 取整” and “相对于 1,000 sats 取整” obscure that the finding compares shares defined by exact multiples, not outputs modified by rounding.  
  Proposed fix: 美元整额占比高于恰为 10,000 sats 整数倍的输出占比，但不高于恰为 1,000 sats 整数倍的输出占比。
- **F58** (major, segment 115): “以美元取整……以比特币取整” describes an operation on the amounts rather than a pattern in the observed amounts.  
  Proposed fix: 链上小额输出按美元计为整额的情况多于按比特币计为整额的情况，这与人们以美元为单位选定金额的解释相符，但不是以美元定价的证据。
- **F59** (major, segment 116): “大额输出的比特币取整” suggests amounts were rounded, whereas the interpretation refers to their observed roundness.  
  Proposed fix: 大额输出按比特币计为整额的现象，与托管、交易所及资金库相关的资金划转相符，但不是定价的证据；数据无法区分这些情况。
- **F60** (minor, segment 122): “规模类别” leaves open whether size refers to value or to transaction or data size. The definition in 123 is a set of monetary bands.  
  Proposed fix: 金额档
- **F61** (critical, segment 134): “小到无法进入 10,000 sats 网格” could mean outputs off the grid, including outputs over 10,000 sats that are not exact multiples. The missing statistic refers specifically to outputs below 10,000 sats.  
  Proposed fix: 具体有多少由此造成，这些数据无法说明：冻结表格没有列出小额输出中低于 10,000 sats、因而无法通过该检验的占比。
- **F62** (minor, segment 137): “均匀偶然调整” is opaque about what is assumed to be uniform.  
  Proposed fix: 方案对 sats 指标采用基于均匀分布假设的偶然性校正
- **F63** (critical, segment 140): “偶然基线区间的宽度” can refer to either individual band. The ratio of 1.933 refers to their combined width.  
  Proposed fix: 在对数尺度上，偶然基线区间的总宽度是近整额区间宽度的 1.933 倍，而不是恰好 2 倍。
- **F64** (major, segment 141): “平静日的区间” can mean the price range defining a calm day. The English refers to statistical intervals computed for the calm-day comparison.  
  Proposed fix: 平静日比较中的不确定性区间通过对单日重新抽样得出。
- **F65** (critical, segment 142): “在 3–5% 偶然区间内” does not say what the 3–5% is relative to.  
  Proposed fix: 落在距美元整额 3–5% 的偶然基线区间内的占比
- **F66** (minor, segment 147): “十二月9日” mixes written and digit dates and departs from the prescribed format.  
  Proposed fix: 2026（截至12月9日）
- **F67** (minor, segment 149): “核实价格文件与第一次扫描的逐字节相同” lacks a clear second file in the comparison.  
  Proposed fix: 在 T1 之前，我们核实了价格文件与第一次扫描所用的文件逐字节一致：
- **F68** (minor, segment 160): “按 1,000 sats 水平” is an unclear calque for the alternative criterion.  
  Proposed fix: 同上，但改用 1,000 sats 的整数倍作为比特币整额判据。
- **F69** (minor, segment 179): “较少的美元整额会漂出” is machine-like, and “因此不会影响” leaves unclear that the point is about the missing dates.  
  Proposed fix: 在这些日子里，落在 ±1% 判定区间之外的美元整额较少，但仍可能有一些。……2014 年比特币领先约 28 个百分点，因此缺失的日期不会影响交叉年份的判定。
- **F70** (minor, segment 179): The defined label “持平” ordinarily suggests equality, which the definition explicitly disclaims. The same label is used outside the definition.  
  Proposed fix: “未分出领先方”指按日自助抽样得到的差值 95% 区间包含零（10,000 次抽取，固定种子）；并不表示两个占比相等。
- **F71** (major, segment 216): “持平” can be read as equality of the two shares rather than an interval that includes zero.  
  Proposed fix: 未分出领先方
- **F72** (major, segment 219): “持平” can be read as equality of the two shares rather than an interval that includes zero.  
  Proposed fix: 未分出领先方
- **F73** (minor, segment 223): “十二月8日” mixes written and digit dates and departs from the prescribed format.  
  Proposed fix: 2026（截至12月8日）
- **F74** (major, segment 227): “两个持平年份” can imply equal shares; the source refers to years in which the interval rule did not distinguish a leader.  
  Proposed fix: 而未能判定哪一方领先的 2023–24 年，正是我们怀疑结果可能受到干扰的年份。
- **F75** (minor, segment 228): “平静日的年份” is vague about which year the bootstrap status determines.  
  Proposed fix: 按全部日期计算时，交叉年份根据点估计判定；按平静日计算时，则根据自助法区间所判定的领先状态确定交叉年份。
- **F76** (minor, segment 237): “2015年七月至9月” mixes written and digit months, departing from the glossary's date format.  
  Proposed fix: 从早期时段中去掉2015年7月至9月（2015 年的洪泛攻击）
- **F77** (minor, segment 241): “每年 60.0 百万个” uses an unnatural classifier construction.  
  Proposed fix: 上限按年计为 60.0（单位：百万个输出），2026 年按 343 天折算
- **F78** (minor, segment 243): “简单交易组可能被掏空” sounds informal and does not clearly identify what may have shifted out of the group.  
  Proposed fix: 将除合并交易外的所有形态合并统计，以考虑交易所改用批量交易后，大量原属简单交易组的输出可能转入批量交易组的情形。
- **F79** (critical, segment 244): “2022 年以来新增的小额输出全部” can mean all newly created outputs since 2022. The assumption applies only to counts above the 2022 baseline, as specified in 241.  
  Proposed fix: 代币敏感性分析这一行假设：小额输出数量超出 2022 年水平的那一部分，全部不符合比特币整额判据。
- **F80** (major, segment 246): “一个与之分开的 AI 红队” is a calque. “两者都为本页增加了局限” can imply the reviews introduced weaknesses rather than prompted disclosure of limitations.  
  Proposed fix: 技术材料审查逐行核查了输出。随后，另有一个 AI 红队对照方案、代码和输出审查了页面草稿。两项审查都没有改变任何检验结果，但都促使我们在本页补充说明局限：
- **F81** (minor, segment 248): “约 1.28 十亿个” and “推动了额外的精度” are machine-like.  
  Proposed fix: 它统计了截至区块 613,999 的非零输出的小数位精度，所涉及的输出数量以十亿计约为 1.28。……它提出，以法币设定金额的支付可能是精度提高的原因，但没有测量按法币计为整额的情况。
- **F82** (major, segment 249): “单笔转账金额为整美元的比例” can mean the proportion among individual transfers generally. The comparison is between transfers in single-transfer transactions and transfers in multi-transfer transactions. “187 百万笔” is also machine-like.  
  Proposed fix: 转账笔数以百万计约为 187，平均有 23.7% 的转账金额为整美元。只包含一笔转账的交易中，转账金额为整美元的比例远高于包含多笔转账的交易中的相应比例。
- **F83** (major, segment 250): “按交易形态和规模划分” can make both grouping variables sound like properties of the transaction. The grouping is by transaction shape and output amount.  
  Proposed fix: 按交易形态和输出金额分组
- **F84** (major, segment 250): “核查价格波动的影响” can imply that the check identified the effect of volatility. It instead checks whether the result holds when the comparison is restricted to calm days.  
  Proposed fix: 另在价格波动较小的日子重复比较，检查结果是否仍然成立。
- **F85** (minor, segment 256): “审查文件夹” translates the materials-folder label “reviews,” making it harder to match to the identifier used on the materials page.  
  Proposed fix: 每项发现及我们的回应都收录在 reviews 文件夹中。
- **F86** (minor, segment 261): “在第二次扫描上” is a machine-like prepositional calque.  
  Proposed fix: 使用第二次扫描的数据进行确认检验
- **F87** (minor, segment 265): “重跑先前的两次运行” is an awkward rendering of rerunning both earlier analyses.  
  Proposed fix: 使用版本已锁定的代码和数据，对先前两次分析进行独立复跑
- **F88** (minor, segment 273): “质疑者环节与编辑环节” adds a two-stage structure not specified by “challenger and edit.”  
  Proposed fix: 外部 AI 审查，第 2 轮（质疑与编辑）
- **F89** (minor, segment 279): “研究材料” omits the possessive “study's,” which identifies the materials as specific to this study.  
  Proposed fix: 以下所有内容均收录在本站托管的<a href="/research/does-anyone-price-in-bitcoin/materials/">本研究的材料</a>中。
- **F90** (major, segment 280): “按日期、交易形态和规模的计数” leaves the grouping variable “size” ambiguous, and “如何重建它们” has an avoidably unclear referent.  
  Proposed fix: （按日期、交易形态和输出金额档汇总的计数，2010年8月16日至2026年12月9日）……数据说明介绍了如何重建这两个价格序列。
- **F91** (minor, segment 281): “我们的检查……重跑它” is machine-like and leaves the pronoun unnecessarily ambiguous.  
  Proposed fix: 每次改动时，核查流程都会重新运行重建脚本，并逐字节比对结果。
- **F92** (major, segment 287): The label “以美元取整” describes an operation rather than the measure defined as “按美元计为整额” in 126.  
  Proposed fix: <a href="/methods/measures/#round-usd-net">按美元计为整额（扣除偶然因素）</a>
- **F93** (major, segment 288): The label “以比特币取整” describes an operation and is inconsistent with the defined measure in 128.  
  Proposed fix: <a href="/methods/measures/#round-sats-10k">按比特币计为整额（10,000 sats）</a>
- **F94** (major, segment 289): The label “以比特币取整” describes an operation and is inconsistent with the defined measure in 128.  
  Proposed fix: <a href="/methods/measures/#round-sats-1k">按比特币计为整额（1,000 sats）</a>
- **F95** (minor, segment 290): “输出的规模类别” can be read as a technical size category rather than a dollar-value band.  
  Proposed fix: <a href="/methods/measures/#size-class-output-usd">输出金额档（美元）</a>
- **F96** (minor, segment 305): “每个提到的来源” is broader than “every named source,” and “改由本站托管” adds an explicit change of host not stated in the English.  
  Proposed fix: 每个明确点名的来源都加了链接，图表已针对手机屏幕重新绘制，研究材料由本站托管
- **F97** (major, segment 305): “为提高可读性和开放链接而审阅” says the founder reviewed the page in order to open up links, rather than checking readability and link accessibility.  
  Proposed fix: <span class="muted">原因：创始人审阅了已发布的页面，检查页面是否易读、链接是否可以打开。</span>

## Could not verify

- Segment 85: The linked page's official title was not provided separately; the proposed fix preserves the supplied English link text.
- Segment 113: The English says “first lead in 2025” but also reports earlier leads. Segments 53 and 227 suggest that “first” means the start of the lasting lead; confirm that reading before making it explicit in Chinese.
- Segment 115: The English leaves the bitcoin criterion implicit. The surrounding findings point to the 10,000-sat comparison, but no criterion has been added to the proposed translation.

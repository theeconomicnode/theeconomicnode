# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `270c058bf78117cc3f22de3507baa93894e21472edc25fa3aba840f7becd84c6`; 31567 tokens in, 18235 out; about $0.12.

## Verdict

Only after the fixes below. Several passages describe an observed amount as if it had been rounded, rather than classified under a stated rule. The translation also strengthens the evidence in one summary, blurs what the first and second scans did, and changes the meaning of the token sensitivity assumption in one place. Correct these before publishing the page as a labelled translation.

## Findings

- **F1** (major, segment 2): “我们检查了……每个区块” says the blocks were examined but does not say they were used to test the predictions.  
  Proposed fix: 我们用 2010 年以来的每个区块检验预测；预测在打开数据前已冻结。
- **F2** (major, segment 6): “按比特币计为整额的金额变少了” can mean that the absolute number fell. The comparison is about how common those amounts were.  
  Proposed fix: 长期变化主要来自按比特币计为整额的金额占比下降。
- **F3** (minor, segment 9): “比特币主要判据” loses the reference to the monetary unit or increment in “bitcoin's main round units,” which the sentence contrasts with a finer increment.  
  Proposed fix: 金额如今按美元计为整额的情况，比按比特币的主要整额单位计为整额更常见
- **F4** (minor, segment 13): “（两者可同时成立）” adds a disclosure not made in this segment of the English. The separate paragraph on overlap already makes it.  
  Proposed fix: 我们分别判定 1,000 sats 及以上的输出（不含 OP_RETURN 和 coinbase 输出，仅限有价格的日期）是否按美元计为整额、是否按比特币计为整额。
- **F5** (major, segment 13): “对代币输出做探索性分母敏感性分析” can imply that the analysis was performed on identified token outputs. It varies the denominator to account for possible token outputs.  
  Proposed fix: 以及在考虑代币输出影响的探索性分母敏感性分析中，这一下降仍然成立。
- **F6** (critical, segment 19): “取整到 1,000 sats” suggests changing an amount by rounding it, or rounding it to exactly 1,000 sats. The share is of outputs already equal to exact multiples.  
  Proposed fix: 恰为 1,000 sats 整数倍的输出占比，2015–19 年平均为 21.5%，2022–26 年平均为 6.7%。
- **F7** (major, segment 21): “比特币整额已逐渐变少” can read as a change in the absolute number. The headline describes declining prevalence among small outputs.  
  Proposed fix: 按比特币计为整额的金额在小额输出中已不那么常见
- **F8** (minor, segment 24): “携带……数据……的小额币” sounds like a category of low-value currencies rather than small outputs carrying data.  
  Proposed fix: <dfn>铭文</dfn>输出（携带写入比特币的数据的小额输出，这些数据可以是图片等）
- **F9** (minor, segment 26): “2026年12月10日的主运行” is a literal rendering of “main run” that is not clear in a source credit.  
  Proposed fix: 来源：The Economic Node，2026年12月10日运行的主要分析。
- **F10** (major, segment 28): “交易创建的一枚币” can be read as one whole bitcoin. The parenthetical defines an output regardless of its amount.  
  Proposed fix: <dfn>输出</dfn>（一笔交易生成的一笔比特币资金）
- **F11** (minor, segment 29): “主要数字使用……一个或两个输出” has an unnatural subject and does not clearly attach the output count to each simple transaction.  
  Proposed fix: 主要数字根据<b>简单交易</b>得出（这类交易有一个或两个输出，且不是合并交易）。
- **F12** (minor, segment 32): “规模类别” does not tell the reader that the chart groups outputs by monetary amount; “美元才胜过……指标” also leaves the quantities being compared implicit.  
  Proposed fix: 每组对应一个金额档。……只有在低于 100 美元的金额档，美元整额占比才高于 10,000 sats 整数倍的占比。
- **F13** (minor, segment 34): “主运行” and “154.5 百万个” are literal renderings that read as machine-translated Chinese.  
  Proposed fix: 来源：The Economic Node，主要分析。2025 年全年，简单交易中的输出共 154,500,000 个。
- **F14** (major, segment 36): “比特币整额逐渐变少” can mean an absolute count fell. The explanation here is that the exact-multiple share fell.  
  Proposed fix: 从长期看，美元取得领先主要是因为比特币整额占比下降。
- **F15** (critical, segment 38): “证据表明” is more conclusive than “What the evidence suggests.”  
  Proposed fix: <b>证据提示：</b>
- **F16** (minor, segment 40): “比特币在一天之内波动” leaves the variable unstated, and “一笔输入为恰好……的支付” is a literal rendering of the amount-entry example.  
  Proposed fix: 如果比特币价格在日内波动，即使一笔支付输入的金额正好是 50 美元，也可能落在我们的 ±1% 区间之外而未被计入。
- **F17** (minor, segment 42): “随金额缩放” reads like a graphical resizing operation rather than a test whose criterion varies with the amount.  
  Proposed fix: 对于 sats 步长问题，需要一种判据随金额大小调整的比特币检验。
- **F18** (minor, segment 46): “门格尔” and “米塞斯” change proper names for which the supplied glossary gives no Chinese forms.  
  Proposed fix: <a href="https://mises.org/library/book/origins-money">Menger</a>和<a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>
- **F19** (major, segment 46): “任何人心中所想的货币” can mean the currency someone is thinking about. “The currency anyone thinks in” means the unit in which someone thinks about amounts.  
  Proposed fix: 整额特征无法告诉我们某个金额是不是价格、任何人是按哪种货币单位来考虑金额的，或货币发展到了哪个阶段。
- **F20** (minor, segment 47): “金额是用该货币选定的” is a calque that can be read as referring to the currency used to pay rather than the unit in which the amount was chosen.  
  Proposed fix: 这与金额是按该货币单位选定的解释相符，但并不能证明这一点。
- **F21** (major, segment 51): “交易所提现和付款” blurs payouts with ordinary payments; “币的选择” can mean choosing a currency rather than selecting coins to spend. “从金额中” adds a detail not specified in this list.  
  Proposed fix: 交易所提现和款项发放、钱包默认设置、手续费扣除以及选币。
- **F22** (major, segment 55): “提出这些预测的较早扫描” makes the first scan the source of the predictions themselves. Its results suggested the predictions; the second scan tested them.  
  Proposed fix: 检验预测的那次扫描与先前为这些预测提供线索的扫描读取了同一条区块链，因此所用数据并非独立样本。
- **F23** (minor, segment 57): “在同一批输出上、按规模、跨越整个历史” is a calque, and “按规模” leaves it unclear whether the comparison is by monetary amount or transaction size.  
  Proposed fix: 我们没有找到覆盖比特币整个历史、对同一批输出按金额档直接比较美元整额与比特币整额的研究。
- **F24** (major, segment 59): “以美元取整和以比特币取整” describes rounding amounts, not counting existing amounts that meet each criterion. “就我们所知” also loses the reference to the work the authors found.  
  Proposed fix: <b>本研究的贡献：</b>在我们找到的研究中，这是首次覆盖比特币整个历史，按金额档对同一批链上输出作并列统计，分别统计按美元计为整额和按比特币计为整额的金额。
- **F25** (major, segment 62): “比特币取整检验” can imply a test that rounds amounts; “讲述同样的故事” is an unnatural literal rendering of the question about whether the result holds.  
  Proposed fix: 如果比特币整额检验的判据随金额大小调整，还会得出同样的结果吗？
- **F26** (major, segment 63): “定期支付是固定在美元还是 sats 上” does not identify what stays fixed. The question is whether the recurring payment amount remains constant in either unit.  
  Proposed fix: 定期支付的金额是以美元计保持不变，还是以 sats 计保持不变？
- **F27** (major, segment 68): “账本在链上小额输出中很少显示出这种情况” can mean that the ledger occasionally shows actual use as a unit of account, rather than that it provides little evidence of such use.  
  Proposed fix: 单看这一项指标，链上小额输出很少提供比特币被用作记账单位的迹象。
- **F28** (major, segment 70): “落在美元整额……1% 以内” does not clearly say that 1% is the permitted difference from the target, not a fraction of the amount itself.  
  Proposed fix: 按当天收盘价折算，若输出金额与某个美元整额（即（1、2、2.5 或 5）× 10ⁿ 美元）相差不超过 1%，就计入美元整额一侧，再扣除预期会偶然落入该区间的输出数量。
- **F29** (minor, segment 76): “只有 0.4%” adds emphasis to the neutral comparison “against 0.4%.”  
  Proposed fix: 而按美元计为整额的占 0.4%。
- **F30** (major, segment 78): “并在需要时” adds a condition to the stated reassessment procedure. The English says that the weekly check flags the study and does not state a trigger.  
  Proposed fix: 每周用较新的区块数据与这些数字作比较，并将本研究标记为待重新评估。
- **F31** (minor, segment 89): “理解比特币经济，一次一项发现” copies the English construction and is not idiomatic Chinese.  
  Proposed fix: 通过一项项发现，了解比特币经济。
- **F32** (critical, segment 91): “另附任何更正的通知” suggests correction notices are attachments to the weekly publication email. The English promises notice of any correction in addition to the publication emails.  
  Proposed fix: 只在有新文章发布的周发送邮件，每周一封。如有更正，也会发出通知。
- **F33** (minor, segment 92): “这项研究” narrows the support label to the current study. The adjoining text describes support for the research programme and funding the next study.  
  Proposed fix: 支持我们的研究
- **F34** (minor, segment 93): “可以帮助资助” is a literal rendering of “can help fund” that reads as two overlapping verbs.  
  Proposed fix: 如果我们的研究对你有用，你可以为下一项研究提供经费支持。
- **F35** (minor, segment 94): “支持这项研究” narrows the same support label to the current study.  
  Proposed fix: <a class="support-btn" href="/support/" data-support>支持我们的研究</a>
- **F36** (minor, segment 95): “敏感性表格” sounds as though sensitivity describes the tables themselves, rather than the analyses they report.  
  Proposed fix: 敏感性分析表
- **F37** (major, segment 100): “比特币从 0 到 979,414 的每个区块；有价格日期的输出” does not clearly distinguish the range of block heights scanned from the dated subset of outputs included.  
  Proposed fix: 比特币区块链上高度为 0 至 979,414 的所有区块；仅纳入有价格数据的日期内的输出（2010年8月16日至2026年12月9日）
- **F38** (critical, segment 101): “打开第二次扫描的结果” blurs the distinction between opening the scan outputs and examining the test results. “第一次扫描提出了预测” also turns exploratory evidence that suggested predictions into predictions from the scan itself.  
  Proposed fix: 我们在打开第二次扫描生成的输出之前写下预测，并在比特币上加盖时间戳，随后只运行了一次检验。第一次扫描的探索性结果在当时已经知晓，方案也披露了这一点：第一次扫描为形成预测提供了线索，第二次扫描检验了这些预测。
- **F39** (critical, segment 102): “美元取整” and “以比特币取整” describe a rounding operation. “10,000 sats 的占比” and “1,000 sats 的占比” can mean shares of those exact amounts rather than shares of exact multiples.  
  Proposed fix: <b>已确认：</b>在简单交易的小额输出中，美元整额净占比在 2025 年和 2026 年高于恰为 10,000 sats 整数倍的占比。恰为 1,000 sats 整数倍的占比从 2015–19 年到 2022–26 年下降；去掉 2015 年的垃圾交易月份或从 2016 年开始比较时也是如此。恰为 10,000 sats 整数倍的占比也下降了（仅作描述，未进行检验）。大额输出按比特币计为整额的情况远多于按美元计为整额的情况。
- **F40** (major, segment 103): “比特币取整仍然领先” describes a rounding operation rather than the share of amounts already round at the finer level.  
  Proposed fix: <b>未确认：</b>按 1,000 sats 判据，未确认美元整额占比领先。按这一判据，比特币整额占比仍然领先。
- **F41** (major, segment 104): “更精细的比特币检验不成立” can mean the test itself is invalid. It is the predicted dollar lead at the finer level that failed the test.  
  Proposed fix: 当主要比较中的领先反转和占比下降均成立，但更细步长下美元领先的预测未通过检验时，方案的结果表给出这一标签。
- **F42** (minor, segment 105): “写入我们代码的总体和定年规则” is a calque. “定年” can suggest dating an object rather than deciding which year qualifies as the crossover.  
  Proposed fix: 平静日检验采用了运行前在代码中设定的分析总体和交叉年份判定规则（见下文披露）。
- **F43** (minor, segment 107): “推断借助统计检验超出所统计的数据” leaves the reader to infer what extends beyond the counted data. It is the conclusion.  
  Proposed fix: 推断借助统计检验得出超出已统计数据本身的结论
- **F44** (critical, segment 108): “以美元取整” implies an operation on the amounts. “取整到 10,000 sats” can indicate rounding to exactly 10,000 sats rather than observing exact multiples.  
  Proposed fix: 2025 年简单交易中的小额输出（低于 100 美元）里，按美元计为整额的净占比为 3.9%（已扣除偶然基线），恰为 10,000 sats 整数倍的占比为 2.0%。
- **F45** (critical, segment 109): “若计入 1,000 sats” can mean adding only outputs of exactly 1,000 sats. “以比特币取整” again suggests transforming the amounts.  
  Proposed fix: 若以 1,000 sats 的整数倍为判据，同一批输出中有 5.6% 按比特币计为整额，因此按这一更细的判据，比特币整额占比仍然领先。
- **F46** (critical, segment 110): “取整到 1,000 sats 的小额简单输出” makes an exact-multiple observation sound like a rounding operation and applies the simple classification to outputs rather than transactions.  
  Proposed fix: 简单交易的小额输出中，恰为 1,000 sats 整数倍的占比，2015–19 年平均为 21.5%，2022–26 年平均为 6.7%。
- **F47** (major, segment 111): “去掉……以及从……时” can read as one combined exclusion rather than two separate checks. The months also use mixed numeral styles.  
  Proposed fix: 无论是去掉2015年7月至9月的垃圾交易月份，还是从 2016 年开始比较，下降都依然成立。
- **F48** (critical, segment 112): “取整到 10,000 sats” and “以美元取整” report apparent rounding operations, not shares of outputs meeting the two criteria.  
  Proposed fix: 2025 年简单交易中的大额输出（超过 10,000 美元）里，恰为 10,000 sats 整数倍的占比为 10.9%，按美元计为整额的占比为 0.4%。
- **F49** (major, segment 114): “相对于……取整成立” compares the lead to rounding operations rather than to the shares at two measured increments.  
  Proposed fix: 美元整额占比高于恰为 10,000 sats 整数倍的占比，但不高于恰为 1,000 sats 整数倍的占比。
- **F50** (critical, segment 115): “以美元取整的情况多于以比特币取整” describes how amounts were rounded, not how often existing amounts meet the criteria. This matters because the next clause offers an interpretation, not an observation about how the amounts were chosen.  
  Proposed fix: 链上小额输出按美元计为整额的情况比按比特币计为整额更常见，这与金额是按美元单位选定的解释相符；但这不是以美元定价的证据。
- **F51** (major, segment 116): “比特币取整” again describes an operation. “资金库” can suggest a technical storage facility rather than treasury activity, and “尚无定论” blurs the “Unresolved” status with the glossary's separate “Inconclusive” result label.  
  Proposed fix: <span class="fmeta"><a href="#finding-I3">I3</a> · 解读 · <b>尚未解决</b></span><br>大额输出按比特币计为整额的现象，与托管、交易所及财资管理中的资金调拨相符，并不是定价的证据；数据无法区分这些情况。
- **F52** (minor, segment 119): “且在有收盘价的日期” is an incomplete condition: the output must have been created on such a date.  
  Proposed fix: 且生成于有收盘价的日期（自2010年8月16日起）。
- **F53** (minor, segment 122): “规模类别” does not identify monetary value as the basis for the class, despite the immediately following definition in dollars.  
  Proposed fix: 金额档
- **F54** (minor, segment 125): “每个 UTC 日一个” is a literal construction with an unstated object and unit.  
  Proposed fix: 每个 UTC 自然日有一个收盘价
- **F55** (critical, segment 127): In “后者宽度约为前者的两倍”, the preceding noun phrase is the combined share in the chance bands, not their width. “已识别输出” also leaves out what the outputs would have been identified as.  
  Proposed fix: 报告的占比等于近整额区间内的占比，减去偏离整额目标 3–5% 的偶然基线区间合计占比的一半。基线区间的总宽度约为近整额区间的两倍。这是净估计值，不是逐个识别为美元整额的输出数量。
- **F56** (critical, segment 134): “规模模式和下降的一部分” can say that the entire size pattern, but only part of the decline, has a mechanical explanation. “无法进入……网格” can also mean failing to be a multiple, rather than being below the minimum possible multiple.  
  Proposed fix: 不同金额档之间的差异和占比下降，都可能有一部分源于这一机制，而不是行为变化。这些数据无法说明具体有多少：冻结的表格未列出小额输出中低于 10,000 sats、因而不可能通过该项检验的占比。
- **F57** (minor, segment 136): “并不对应任何定价” refers to a pricing process, whereas “without any price” refers to the output not representing a price.  
  Proposed fix: 以法币输入金额的钱包，以及按“买入价值 X 美元的比特币”操作的提现，都可能形成不代表任何价格的美元整额输出。
- **F58** (major, segment 137): “均匀偶然调整” does not clearly state the assumption behind the adjustment: the chance baseline for sats assumes a uniform distribution.  
  Proposed fix: 方案在均匀随机的假设下对 sats 整额占比作校正
- **F59** (major, segment 140): “不改变任何检验结果” can deny any change in the reported numerical results, even though the example gives such a change. What stays unchanged is the test determination and the ordering.  
  Proposed fix: 不改变任何检验的判定或各项占比的排序。
- **F60** (major, segment 142): “3–5% 偶然区间” does not state what the percentages refer to: distance from the round-dollar target.  
  Proposed fix: 落在偏离美元整额目标 3–5% 的偶然基线区间内的占比
- **F61** (minor, segment 146): “净值” is generic and can suggest a monetary net value. This table column reports a net share.  
  Proposed fix: 净占比（报告值）
- **F62** (minor, segment 147): “截至十二月9日” mixes numeral styles and departs from the glossary's Chinese date convention.  
  Proposed fix: 2026 年（截至12月9日）
- **F63** (minor, segment 149): “价格文件与第一次扫描的逐字节相同” leaves the second file implicit in an awkward construction. The byte comparison is between the files used in the two scans.  
  Proposed fix: 在 T1 之前，我们核实两次扫描所用的价格文件逐字节相同：
- **F64** (minor, segment 160): “按 1,000 sats 水平” is a calque and does not clearly identify 1,000 sats as the increment used in the criterion.  
  Proposed fix: 同上，改用 1,000 sats 整数倍判据
- **F65** (minor, segment 179): “美元整额会漂出” makes the amounts sound as though they move. It is the valuation relative to the detection band that can cause an amount to be missed.  
  Proposed fix: 在这样的日子里，落到我们 ±1% 区间之外的美元整额较少，但仍有一些可能落在区间之外。
- **F66** (minor, segment 223): “截至十二月8日” mixes numeral styles and departs from the glossary's Chinese date convention.  
  Proposed fix: 2026 年（截至12月8日）
- **F67** (minor, segment 237): “2015年七月至9月” mixes numeral styles within one date range.  
  Proposed fix: 从早期时段中去掉2015年7月至9月（2015 年的洪泛攻击）
- **F68** (major, segment 230): “恰为 1,000 sats 整数倍的小额输出占比” can be read as the share of all outputs that are both small and exact multiples. Small outputs are the denominator.  
  Proposed fix: 每一行都比较两个时段中小额输出里恰为 1,000 sats 整数倍的占比：一个早期时段和 2022–26 年。
- **F69** (minor, segment 241): “每年 60.0 百万个” is a literal rendering that does not read naturally in Chinese.  
  Proposed fix: 每年 60,000,000 个，2026 年按 343 天折算
- **F70** (minor, segment 243): “简单交易组可能被掏空” can suggest deliberate depletion. The English describes a possible shift in which group contains the outputs.  
  Proposed fix: 除合并交易外，将所有形态合并计算，以考虑交易所改用批量交易、使原有输出移出简单交易组的可能性。
- **F71** (critical, segment 244): “2022 年以来新增的小额输出全部” can mean all newly created small outputs since 2022. The assumption applies only to the excess above the 2022 count.  
  Proposed fix: 代币一行假设，超出 2022 年小额输出数量水平的那部分输出全部不符合比特币整额判据。
- **F72** (minor, segment 246): “一个与之分开的 AI 红队” is a literal construction that obscures the distinction between the two reviews.  
  Proposed fix: 随后另由 AI 红队对照方案、代码和输出审查了页面草稿。
- **F73** (major, segment 246): “为本页增加了局限” can mean the reviews introduced limitations rather than documenting them. “重复计数” can also suggest duplicate counts inside one measure, rather than an output counted under both measures.  
  Proposed fix: 两项审查都促使我们在本页补充局限说明：2023 年的铭文、针对代币输出的敏感性分析、固定的 sats 步长、价格接近美元整额时同一输出可能同时计入两项指标，以及分别有利于两侧指标的偏差。
- **F74** (minor, segment 248): “约 1.28 十亿个” copies the English grouping in a form that reads unnaturally in Chinese.  
  Proposed fix: 它统计了截至区块 613,999 的约 1,280,000,000 个非零输出的小数精度。
- **F75** (major, segment 248): “整枚比特币金额” can be read as amounts of exactly one bitcoin. The comparison refers to outputs amounting to any whole number of bitcoin.  
  Proposed fix: 金额为整数个 BTC 的输出占比，从 2012 年的约 10% 降至 2019 年以来的约 0.6%。
- **F76** (minor, segment 248): “推动了额外的精度” is a calque that obscures what the cited work suggested had increased.  
  Proposed fix: 它提出，以法币设定支付金额可能是金额精度提高的原因，但没有测量按法币计为整额的情况。
- **F77** (minor, segment 249): “约 187 百万笔” is a literal grouping that does not read naturally in Chinese.  
  Proposed fix: 约 187,000,000 笔转账
- **F78** (critical, segment 249): “单笔转账金额” can mean the amount of any individual transfer, including one inside a multi-transfer transaction. The cited finding compares transfers in single-transfer transactions with transfers in multi-transfer transactions.  
  Proposed fix: 只含一笔转账的交易中，转账金额为整美元的比例远高于包含多笔转账的交易中的相应比例。
- **F79** (minor, segment 250): “按交易形态和规模划分” can be read as grouping by transaction size. The size split is by output amount.  
  Proposed fix: 按交易形态和输出金额档划分
- **F80** (major, segment 250): “按比特币计为整额的金额变少了” can imply a fall in the count rather than the prevalence of round-bitcoin amounts.  
  Proposed fix: 长期变化主要来自比特币整额占比下降
- **F81** (minor, segment 273): “质疑者环节与编辑环节” adds a formal two-stage structure not stated in the English label.  
  Proposed fix: 外部 AI 审查，第 2 轮（质疑者审查及编辑）
- **F82** (minor, segment 279): “研究材料” drops the explicit reference to this study's materials.  
  Proposed fix: 以下所有内容都在本站托管的<a href="/research/does-anyone-price-in-bitcoin/materials/">本研究的材料</a>中。
- **F83** (major, segment 280): “按日期、交易形态和规模的计数” can imply that the table is grouped by transaction size rather than the dollar size of outputs.  
  Proposed fix: 按日期、交易形态和输出金额档统计的计数
- **F84** (major, segment 281): “一项修订中规定的检验” says the check was specified in the amendment. “An amendment check” does not make that stronger claim; the page discloses an implementation choice absent from the frozen text.  
  Proposed fix: 本页的每个数字都对应一项冻结检验、一项与修订有关的检验，或一项已标明为探索性的计算。
- **F85** (major, segment 287): “以美元取整” names a rounding operation rather than the defined condition “Round in dollars.” It is inconsistent with the definition heading.  
  Proposed fix: <a href="/methods/measures/#round-usd-net">按美元计为整额（扣除偶然因素）</a>
- **F86** (major, segment 288): “以比特币取整” names a rounding operation rather than the defined condition “Round in bitcoin.”  
  Proposed fix: <a href="/methods/measures/#round-sats-10k">按比特币计为整额（10,000 sats）</a>
- **F87** (major, segment 289): “以比特币取整” repeats the same departure from the definition heading for the finer measure.  
  Proposed fix: <a href="/methods/measures/#round-sats-1k">按比特币计为整额（1,000 sats）</a>
- **F88** (minor, segment 290): “输出的规模类别” is less explicit than the page's monetary definition and inconsistent with the clearer “金额档” used elsewhere.  
  Proposed fix: <a href="/methods/measures/#size-class-output-usd">输出金额档（美元）</a>
- **F89** (major, segment 305): “每个提到的来源” broadens “every named source”; “改由本站托管” implies previous hosting elsewhere; and “为提高可读性和开放链接” turns the topics of the review into actions and leaves “开放链接” unclear.  
  Proposed fix: 每个点名的来源都加了链接，图表针对手机屏幕重新绘制，研究材料现由本站托管。<span class="muted">原因：创始人审阅了已发布的页面，检查其可读性及链接的可访问性。</span>

## Could not verify

- Segment 82: The linked page's title is not supplied. If “Why we fix our tests before looking at the results.” is the title rather than descriptive link text, the glossary requires keeping it in English and adding the Chinese translation in square brackets.
- Segment 86: The English does not unambiguously establish whether “each one” refers to each reader question or each future study selected from the list.
- Segment 113: “First lead in 2025” is ambiguous in the same sentence that reports an earlier lead. Elsewhere 2025 is the first year of the lasting lead under the preset rule; the translation follows the literal wording here.
- Segment 177: The English does not establish whether “or above” means coarser test increments or something else. The supplied results report tests at 10,000 and 1,000 sats; the translation reads it as a claim about larger increments.
- Segment 256: The directory listing is not supplied. If “reviews” is the literal folder name rather than a description, it should be retained in English.
- Segment 305: “Open links” could refer to links being accessible or to links to openly available sources. The proposed wording uses accessibility without asserting that the linked sources are open access.
- The chart renderings, linked materials and cited works were not supplied for checking beyond the text and links shown.

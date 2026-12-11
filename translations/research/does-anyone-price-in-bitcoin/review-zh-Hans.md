# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `c5c1df2a9d614526a6ec1a095650ea0840de92be846033b8025986ccfdc4907a`; 26241 tokens in, 21192 out; about $0.13.

## Verdict

Only after the fixes below. The translation should not be published as a labelled translation until it preserves the reported result categories, the strength of the evidence, and the distinction between transaction outputs, scan results, and estimated shares.

## Findings

- **F1** (minor, segment 1): “用比特币定价” can suggest using bitcoin as a basis for setting prices. The title asks whether prices are denominated in bitcoin.  
  Proposed fix: 有人以比特币计价吗？
- **F2** (major, segment 2): “我们检查了……每个区块” describes inspecting the blocks, not testing the frozen predictions against the block data.  
  Proposed fix: 如今，小额比特币金额按美元算是整额，还是按比特币算是整额？我们在打开数据之前冻结了预测，并用 2010 年以来的每个区块进行检验。
- **F3** (minor, segment 4): As in segment 1, “用比特币定价” does not state as clearly that the question is about the currency in which prices are expressed.  
  Proposed fix: 有人以比特币计价吗？
- **F4** (major, segment 6): “扣除偶然因素后” is broader than the English adjustment: the estimate subtracts a baseline for amounts that meet the dollar criterion by chance, not chance effects in general.  
  Proposed fix: 按美元计为整额的估计占比（扣除偶然命中的基线后）
- **F5** (minor, segment 6): “金额如何书写” can be read as referring to the formatting of numbers rather than the rounding of recorded amounts.  
  Proposed fix: 这些数字描述的是记录下来的金额按哪种货币计为整额，而不是任何商品或服务以何种货币计价。
- **F6** (major, segment 8): “打开第二次扫描的输出” can be read as opening transaction outputs. Here “outputs” means the results produced by the scan.  
  Proposed fix: 检验在打开第二次扫描生成的结果之前就已写好，并在比特币上加盖了时间戳，随后只运行了一次。
- **F7** (critical, segment 8): “2023–24 年则无法判定哪项领先” replaces the formal result category “tied,” defined as “持平” in segment 149. The label does not mean that the shares were equal.  
  Proposed fix: 在平静日，简单交易中的美元整额占比在 2020–22 年也领先，2023–24 年则按检验标准判为持平。
- **F8** (minor, segment 14): “按比特币主要判据” leaves out that the main comparison is based on round units of bitcoin.  
  Proposed fix: 金额如今按美元计为整额的情况，比按比特币的主要整额单位计为整额的情况更常见
- **F9** (minor, segment 16): “比特币整额正在扩散” and “任何东西以什么计价” are literal renderings that obscure the contrast between increasingly common round amounts and the denomination of prices.  
  Proposed fix: 链上很少有迹象显示，按比特币计为整额的金额正变得更常见；但链上数据无法说明事物是以哪种货币计价的，也无法说明人们心里想的是哪种货币
- **F10** (minor, segment 18): “（两者可同时成立）” adds a statement not made in this segment. The English explains overlap separately in segment 55.  
  Proposed fix: 分别判断这些输出是否按美元计为整额、是否按比特币计为整额。
- **F11** (major, segment 18): “打开第二次扫描的输出” is ambiguous between scan results and transaction outputs.  
  Proposed fix: 预测在打开第二次扫描生成的结果之前已冻结并加盖时间戳，并在一次运行中接受检验。
- **F12** (major, segment 18): “对代币输出做探索性分母敏感性分析” suggests that the analysis used an identified set of token outputs. It tests a denominator assumption about their possible effect.  
  Proposed fix: 在一项考察代币输出潜在影响的探索性分母敏感性分析中，这一下降也依然成立。
- **F13** (major, segment 23): “按比特币计为整额的输出远多于按美元计为整额的输出” reads as a comparison of counts of identified outputs. The English compares how often amounts meet the two measures, one of which is a net estimate.  
  Proposed fix: 按比特币计为整额的占比为 10.9%，远高于按美元计为整额的 0.4%。
- **F14** (critical, segment 25): “计为整额的小额输出……占比” leaves it unclear whether the denominator is all outputs in simple transactions or only the small ones. The English uses only small outputs.  
  Proposed fix: 简单交易的小额输出（低于 100 美元）中，整额输出所占比例，按年份列示：2014–2026 年（2026 年截至12月9日）
- **F15** (minor, segment 26): “它……超过 10,000 sats 线” leaves the quantity represented by that line unstated and is awkward as standalone chart text.  
  Proposed fix: 美元整额占比在 2021–22 年超过恰为 10,000 sats 整数倍的输出占比，2023–24 年低于该占比，2025 年和 2026 年再次领先。
- **F16** (minor, segment 27): “按偶然情况预计会落在那里的数量” is a literal rendering that obscures both what is counted and which interval “那里” refers to.  
  Proposed fix: 并减去预计会偶然落入该区间的输出数量。
- **F17** (minor, segment 27): “其常见默认值” leaves unclear whether the default refers to the data carried by an inscription or to the amount of the output.  
  Proposed fix: 这类输出的常见默认金额恰好是 10,000 sats。
- **F18** (major, segment 31): “交易创建的一枚币” can be read as saying that an output is one whole bitcoin, rather than a coin of whatever amount the transaction creates.  
  Proposed fix: 每个<dfn>输出</dfn>（交易生成的一笔比特币资金）
- **F19** (minor, segment 32): “主要数字使用……交易” and “不是支付或发送者的标签” are literal renderings that make it harder to see what is being classified.  
  Proposed fix: 主要结果的数字取自<b>简单交易</b>（有一个或两个输出，且不是合并交易）。交易形态按结构分类，不按交易是否属于支付或发送者是谁来分类：一笔简单交易可以用于支付、提现或转给自己，通常带有一个找零输出。
- **F20** (major, segment 35): “规模类别” is less specific than the amount bands defined in segments 34 and 93. “橙色实心为恰为” is ungrammatical, and “美元才胜过 10,000 sats 指标” obscures that the bars compare shares.  
  Proposed fix: <b>阅读方法：</b>每组代表一个金额档。蓝色柱表示美元整额占比，实心橙色柱表示恰为 10,000 sats 整数倍的输出占比，颜色较浅的柱还计入 1,000 sats 的整数倍。只有在低于 100 美元的一档，美元整额占比才高于按 10,000 sats 判据计算的占比。
- **F21** (minor, segment 37): “154.5 百万个” is an unnatural hybrid of English number grouping and Chinese counting syntax.  
  Proposed fix: 2025 日历年；简单交易中的输出共 154,500,000 个。
- **F22** (minor, segment 39): “这一教训” suggests a negative lesson, and “真实但脆弱的证据” is a literal rendering of the distinction between evidence that exists and evidence that is not robust.  
  Proposed fix: 这一点并不限于本研究。链上确有关于人们用哪种货币算账的证据，但这些证据并不稳固。只突出一个主要数字，可能掩盖答案在多大程度上取决于定义。
- **F23** (critical, segment 41): “证据表明” is stronger than “What the evidence suggests.”  
  Proposed fix: <b>证据提示：</b>
- **F24** (major, segment 41): “在数量上超过了……输出” turns a comparison with the main bitcoin measure into a comparison of individually identified outputs.  
  Proposed fix: 而按美元计为整额的占比如今高于按主要比特币判据算出的整额占比。
- **F25** (major, segment 42): “源于判定方法本身” narrows “mechanical reasons” to the method alone. The mechanisms that follow concern how the measures respond to price level or volatility without a change in behaviour.  
  Proposed fix: <b>还有什么可能解释这一现象：</b>两项指标的变动可能是机械性因素所致，而非行为变化所致。最重要的有两个机制。
- **F26** (minor, segment 43): “一笔输入为恰好 50 美元的支付” is ungrammatical and makes the role of the amount harder to follow.  
  Proposed fix: 一笔输入金额恰为 50 美元的支付
- **F27** (minor, segment 45): “数据无法提供这种检验；我们……提供” is a literal rendering that obscures what can be done with the data and what will be done in the next scan.  
  Proposed fix: 这些数据不足以进行这种检验；我们将在下一次扫描中做这项检验。
- **F28** (minor, segment 46): “识别程度不同” is unclear about what is detected. The comparison distinguishes detection of round amounts from the activity taking place on each type of day.  
  Proposed fix: 因此，平静日和波动日不仅在整额识别上有差别，链上活动也不同。
- **F29** (minor, segment 47): “一个 50 美元的整额究竟是价格，还是有人买入了……” switches from what the amount represents to a separate action.  
  Proposed fix: 以及一笔 50 美元的整额究竟代表某个价格，还是代表买入了价值 50 美元的比特币。
- **F30** (minor, segment 49): “识别……任何人心中所想的货币” and “整额……扩散” are literal renderings that obscure the limits of the measure.  
  Proposed fix: 金额是否为整额，不能告诉我们哪些金额是价格、人们是按哪种货币考虑金额的，或货币处于哪个发展阶段。我们最多只能说，这一项指标没有显示比特币整额在链上小额输出中变得更常见。
- **F31** (major, segment 50): “要表明这一点” can refer back to the preceding negative finding, as if off-chain evidence were needed to show that there is no result. The English says it is needed to show how goods or services are priced.  
  Proposed fix: 要证实商品或服务以其中一种货币计价，需要链外证据，例如商家价目表和钱包默认设置。
- **F32** (major, segment 54): “币的选择” can mean a choice of currency. “Coin selection” is the wallet's choice of which existing outputs to spend. Also, “从金额中” specifies a particular fee-deduction method that this segment does not specify.  
  Proposed fix: 交易所提现和款项发放、钱包默认设置、手续费扣除方式，以及钱包选择花费哪些输出。
- **F33** (minor, segment 60): “以美元选择金额” and “在同一批输出上、按规模、跨越整个历史” are literal renderings. In particular, “规模” does not clearly refer to the amounts of the outputs.  
  Proposed fix: 一项 2024 年关于地址聚类的研究则假设，人们以美元为单位选定金额。两项研究都未测量美元整额。我们没有找到覆盖整个比特币历史、按金额大小分组、在同一批输出上直接比较美元整额与比特币整额的研究。
- **F34** (minor, segment 65): “书写” can suggest number formatting, and “这不是任何商店的要价” compares the displayed data itself with a shop's asking price, rather than saying what the data cannot show.  
  Proposed fix: 我们能展示的是链上记录的金额有什么整额特征，不能据此看出任何商店实际收取的价格。这也完全不涉及比特币作为投资的问题。
- **F35** (major, segment 68): “账本在链上小额输出中很少显示出这种情况” can read as saying the ledger observed use as a unit of account but only rarely. The English says this one measure provides little evidence of that use.  
  Proposed fix: 单看这一项指标，账本所记录的小额输出中，看不出多少比特币被用作记账单位的迹象。
- **F36** (minor, segment 68): “若按 1,000 sats 的整数倍判定” omits the inclusive “too” when introducing the finer measure.  
  Proposed fix: 若也计入 1,000 sats 的整数倍，比特币整额占比为 5.6%，低于 2015–19 年的约 21%。
- **F37** (minor, segment 70): “落在美元整额……1% 以内” makes the reference for the percentage awkward, and “按偶然情况预计会落在那里的数量” obscures the chance correction.  
  Proposed fix: 按当天收盘价，输出的价值若与某个美元整额（（1、2、2.5 或 5）× 10ⁿ 美元）相差不超过 1%，就计入美元整额，再从总数中减去预计会偶然落入该区间的输出数量。
- **F38** (minor, segment 72): “我们如实说明” adds an explicit claim of candour where the English simply says the result is reported; “水平” is unclear about what might be selectively chosen.  
  Proposed fix: 我们报告这一结果，而不是专挑有利于某个答案的整额判据。
- **F39** (minor, segment 74): “只公布总数” can be read as publishing only one grand total. The English says only aggregate totals are published.  
  Proposed fix: 我们统计符合条件的输出的金额和日期，只公布汇总计数。
- **F40** (minor, segment 76): “只有 0.4%” adds emphasis to the neutral comparison “against 0.4%.”  
  Proposed fix: 相比之下，按美元计为整额的占比为 0.4%。
- **F41** (major, segment 78): “在需要时” adds a condition to flagging the study for reassessment that the English does not state.  
  Proposed fix: 每周检查会将这些数字与更新的区块数据作比较，并将本研究标记为待重新评估。
- **F42** (minor, segment 92): “规模类别” is ambiguous in isolation and differs from “金额档,” used for the same grouping elsewhere. This label refers to the dollar value of an output.  
  Proposed fix: 金额档
- **F43** (major, segment 97): “后者宽度约为前者的两倍” follows a comparison of shares and of half a share, making it unclear what is twice as wide. The English refers to the combined width of the chance bands versus the near band.  
  Proposed fix: 报告的占比等于近整额区间的占比，减去偏离目标 3–5% 的偶然基线区间合计占比的一半。偶然基线区间的总宽度约为近整额区间的两倍。
- **F44** (critical, segment 104): “规模模式和下降的一部分” can mean the entire size pattern and only part of the decline. The English limits the possible fixed-step explanation to part of each.  
  Proposed fix: 不同金额档之间的差异和比特币整额占比的下降，各有一部分可能源于这一点，而非行为变化。
- **F45** (critical, segment 104): “无法进入 10,000 sats 网格” can be read as failing to be an exact multiple at any amount. The missing share is specifically that of small outputs whose amounts are below the first step.  
  Proposed fix: 具体能解释多少，这些数据无法说明：冻结的表格未列出金额低于 10,000 sats 的小额输出所占比例。
- **F46** (minor, segment 106): “不对应任何定价” refers to the act or method of pricing. “Without any price” refers to the absence of an underlying price for these outputs.  
  Proposed fix: 以法币输入金额的钱包和“买入价值 X 美元的比特币”式的提现会产生不对应任何价格的美元整额输出。
- **F47** (minor, segment 107): “均匀偶然调整” is unclear about the uniform-chance assumption. The source expresses the subtracted baselines as percentages and the remaining lead as percentage points. The translation gives equivalent arithmetic but no longer preserves this distinction in how they are reported.  
  Proposed fix: 方案按均匀随机假设对 sats 占比作了校正（在 10,000 sats 判据下从占比中减去 0.01%，在 1,000 sats 判据下减去 0.1%）。这一校正没有逆转任何结果，但使 2026 年按 1,000 sats 判据计算的比特币整额占比相对美元整额占比的领先幅度缩小到 0.03 个百分点。
- **F48** (minor, segment 110): “价格来源及其时点” can make “时点” refer to the source. The uncertainty concerns the price source and the timing of the price used.  
  Proposed fix: <b>测量：</b>价格来源、取价时点和偶然性校正。
- **F49** (minor, segment 112): “3–5% 偶然区间” neither names the reference point for the percentage nor uses “偶然基线区间,” the term used for the same bands in segments 97 and 115.  
  Proposed fix: 落在偏离美元整额 3–5% 的偶然基线区间内的占比
- **F50** (minor, segment 116): “净值” can suggest an amount or asset value. The table column reports a net share.  
  Proposed fix: 净占比（报告值）
- **F51** (minor, segment 117): “十二月9日” mixes written and digit forms and departs from the glossary's Chinese date format.  
  Proposed fix: 2026 年（截至12月9日）
- **F52** (major, segment 119): “打开第二次扫描的输出” again fails to distinguish opening scan results from accessing transaction outputs.  
  Proposed fix: 时间均早于打开第二次扫描生成的结果。
- **F53** (minor, segment 119): “与第一次扫描的逐字节相同” leaves the object of the byte-for-byte comparison awkwardly unstated.  
  Proposed fix: 在运行 T1 之前，我们核实了价格文件与第一次扫描使用的文件逐字节相同
- **F54** (minor, segment 130): “按 1,000 sats 水平” is a literal rendering of “at the 1,000-sat level.” Here it means using the other rounding criterion.  
  Proposed fix: 同上，但采用 1,000 sats 判据
- **F55** (minor, segment 149): “较少的美元整额会漂出” is a literal calque. The point is that fewer amounts fall outside the measurement band on calm days, not that the amounts themselves move.  
  Proposed fix: 在这样的日子里，落到我们 ±1% 区间之外的美元整额会少一些，但仍可能有一些落在区间之外。
- **F56** (minor, segment 193): “十二月8日” mixes written and digit forms and departs from the glossary's Chinese date format.  
  Proposed fix: 2026 年（截至12月8日）
- **F57** (minor, segment 197): “与全部日期相比有两点不同” literally compares the calm-day results with dates, and omits the emphasis in “stand out.”  
  Proposed fix: 与按全部日期计算的结果相比，有两点差异尤其明显。
- **F58** (major, segment 198): “代码以简单交易为主要总体” can make transactions themselves sound like the units measured, although the comparison is between populations of outputs.  
  Proposed fix: 我们的代码则把简单交易中的小额输出作为主要分析总体。
- **F59** (critical, segment 198): “从 2025 年起首次在此后每一年都领先” can be read as saying dollars first took the lead in 2025. This is the first year of the lasting lead, not necessarily the first year with a lead.  
  Proposed fix: 纳入除合并交易外的所有形态后，无论按全部日期计算（3.66% 对 2.34%），还是只按平静日计算（4.74% 对 2.30%），美元持续领先的起始年份都是 2025 年，且均未触发构成标记。
- **F60** (minor, segment 207): “七月至9月” mixes written and digit forms within one date range.  
  Proposed fix: 从早期时段中去掉2015年7月至9月（2015 年的洪泛攻击）
- **F61** (minor, segment 211): “60.0 百万个” is an unnatural hybrid rendering of the annual count cap.  
  Proposed fix: 每年 60,000,000 个，2026 年按 343 天折算
- **F62** (major, segment 213): “交易所改用批量交易后……可能被掏空” treats the switch to batch transactions as given and hedges only its consequence. The English presents the whole scenario as a possibility.  
  Proposed fix: 汇总除合并交易外的所有形态，以检验以下可能情形是否影响结果：交易所转用批量交易，导致简单交易组被抽空。
- **F63** (critical, segment 214): “2022 年以来新增的小额输出” can mean all small outputs created since 2022. The assumption applies only to the increase over the 2022 count level.  
  Proposed fix: 代币一行假设，小额输出数量超出 2022 年水平的那部分输出全都不符合比特币整额判据。
- **F64** (major, segment 216): Both uses of “输出” can be mistaken for blockchain transaction outputs. Here they are the results produced by the analysis. “一个与之分开的 AI 红队” is also a literal rendering of a separate review.  
  Proposed fix: 技术材料审查逐行检查了运行生成的结果，随后另由 AI 红队对照方案、代码和运行结果审查了页面草稿。
- **F65** (major, segment 216): “两者都为本页增加了局限” can imply that the reviews created limitations. They added disclosures about limitations to the page.  
  Proposed fix: 两项审查都促使本页补充了对研究局限的说明：
- **F66** (minor, segment 218): “约 1.28 十亿个” is an unnatural hybrid number form, and “截至区块 613,999 约……” leaves the block cutoff awkwardly attached.  
  Proposed fix: 该研究统计了截至区块高度 613,999 的约 1,280,000,000 个非零输出的金额小数精度。
- **F67** (major, segment 218): “写到 satoshi 这一精度” does not clearly express precision down to an individual satoshi, and “整枚比特币金额” can be read as one whole bitcoin rather than any integer number of BTC.  
  Proposed fix: 金额精确到单个 satoshi 的输出占比从 2012 年的约 40% 升至近年的 70% 以上（所有年份合计为 60.1%）；金额为整数 BTC 的输出占比则从 2012 年的约 10% 降至 2019 年以来的约 0.6%。
- **F68** (minor, segment 218): “推动了额外的精度” is a literal rendering that obscures the suggested explanation for amounts being recorded more precisely.  
  Proposed fix: 该研究提出，金额以法币确定的支付可能使比特币金额记录得更精细，但它没有测量按法币计为整额的情况。
- **F69** (minor, segment 219): “约 187 百万笔” is an unnatural hybrid number form.  
  Proposed fix: 约 187,000,000 笔转账
- **F70** (major, segment 219): “单笔转账” can mean any individual transfer. The English contrasts transfers that occur alone with transfers inside multi-transfer transactions.  
  Proposed fix: 金额为整数美元的转账平均占 23.7%；在只含一笔转账的交易中，这一比例远高于在含多笔转账的交易中按笔计算的比例。
- **F71** (minor, segment 219): “恰好的整美元” is a literal rendering of a test for amounts that are exactly a whole number of dollars.  
  Proposed fix: 它的指标（金额是否恰为整数美元）也与我们的不同
- **F72** (major, segment 220): “按交易形态和规模划分” can be read as grouping by transaction size. The study groups by transaction shape and by the dollar value of each output.  
  Proposed fix: 按交易形态和输出金额档划分
- **F73** (major, segment 220): “BitMEX 已从比特币一侧看到了这一点” can make “这一点” refer to the full explanation of the long-run gap. BitMEX previously saw the decline in bitcoin rounding, not its contribution to the dollar lead.  
  Proposed fix: 长期变化主要来自按比特币计为整额的金额变少；BitMEX 此前已观察到比特币整额的减少。
- **F74** (minor, segment 227): “在第二次扫描上进行” is a literal rendering that obscures what the confirmation tests use.  
  Proposed fix: 用第二次扫描的结果进行确认检验
- **F75** (minor, segment 231): “重跑先前的两次运行” is redundant and reads as a literal rendering of “rerun of both runs.”  
  Proposed fix: 使用锁定版本的代码和数据，独立重跑此前的两次分析
- **F76** (minor, segment 239): “质疑者环节与编辑环节” makes these two formal stages. The short English label names a challenger and an edit without specifying that structure.  
  Proposed fix: 外部 AI 审查，第 2 轮（质疑者与编辑）
- **F77** (major, segment 249): “按日期、交易形态和规模的计数” can make “规模” refer to transaction size rather than output amount.  
  Proposed fix: 按日期、交易形态和输出金额档汇总的计数
- **F78** (major, segment 249): “平静日检验的冻结输出” can be mistaken for a set of blockchain transaction outputs. The linked material is the frozen result produced by the check.  
  Proposed fix: 平静日检验的冻结结果

## Could not verify

- Segment 239 does not establish whether “challenger and edit” are formal workflow stages, roles, or shorthand for the materials from that round.
- The linked files, chart and table cells not included in the segments, and any citation entry following segment 253 were not provided and could not be checked.

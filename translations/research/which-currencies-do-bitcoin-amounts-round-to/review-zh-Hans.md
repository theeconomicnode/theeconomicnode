# Translation review: /zh/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `11be29cfacd8125c70c626fb4d3ba02a0bfa4623c91c7fb5c000343c791bf8c4`; 13348 tokens in, 4889 out; about $0.08.

Segments reviewed this round: [76, 95, 106, 132, 135, 299, 312, 315, 365, 370] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation introduces a claim about the sender’s habitual currency, blurs some of the distinctions between counts and amounts, and makes the role of the placebo comparisons less clear.

## Findings

- **F1** (major, segment 76): “发送者惯用的货币单位” introduces habitual currency use. The English contrasts the tool’s default currency with the sender’s, without saying what currency the sender habitually uses.  
  Proposed fix: 所以，某个按美元计为整额的金额，可能反映的是工具默认采用的货币，而不是发送者默认采用的货币。
- **F2** (major, segment 95): “欧元看起来仍然最强” can be read as a claim about the strength of the euro itself. What still looked strongest after the correction was the euro signal.  
  Proposed fix: 校正这一点后，欧元的信号看起来仍然最强。
- **F3** (critical, segment 132): “以各自金额档内统计的全部金额为分母” can mean dividing by the sum of the bitcoin amounts. The denominator for each rate is the number of amounts counted in that size bin.  
  Proposed fix: 这两个比率的分母分别是各自金额档内纳入统计的金额个数。
- **F4** (major, segment 135): “用作对照” drops the specific role of the 16 currencies: they are placebo comparisons, not simply other currencies used for comparison.  
  Proposed fix: 高于全部 16 种安慰剂对照货币各自的估计值，也高于 0.1 个百分点的下限
- **F5** (major, segment 299): “对照估计值” does not distinguish the null benchmarks in the rule from the placebo range used in exploration. Both phrases currently read as generic comparisons.  
  Proposed fix: 将“高于全部 16 项对照估计值”改为“高于用作零效应参照的全部 16 个对照值”；将“落在对照估计值的范围内”改为“落在安慰剂对照值的范围内”。
- **F6** (major, segment 299): “背景清晰的整额位置” can sound like a description of a chart. The English describes which round points the stricter measure counted: those whose background level could be clearly judged.  
  Proposed fix: （只统计能清楚判断其背景水平的整额点）
- **F7** (major, segment 312): In the standalone alt text, “欧元整额按同样方式计算” leaves the plotted quantity implicit, and “超出偶然预期的个数” can imply that the euro values were always above zero. The English gives only an upper bound for the euro line.  
  Proposed fix: 按欧元计为整额的情况与偶然预期相比，每 100 个这样的金额中，两者的个数之差始终低于 0.4；2020 年至 2022 年的欧元估计值不够可靠。
- **F8** (major, segment 315): In the standalone alt text, “欧元整额按同样方式计算” leaves the plotted quantity implicit, and “超出偶然预期的个数” can imply that the euro values were always above zero. The English gives only an upper bound for the euro line.  
  Proposed fix: 按欧元计为整额的情况与偶然预期相比，每 100 个这样的金额中，两者的个数之差始终低于 0.4；2020 年至 2022 年的欧元估计值不够可靠。
- **F9** (major, segment 365): “笔数” and “金额笔数” suggest counts of transactions or payments. The bars count amounts, and the denominator is the number of amounts counted in the same size range.  
  Proposed fix: 图中每个条形表示：在该金额档内，按美元计为整额的金额比偶然预期多出多少个，再用这个差值除以该档内纳入统计的金额个数。
- **F10** (critical, segment 365): “0.04 是……算出的比率” can be read as a decimal proportion of 0.04 (4%). The figure refers to 0.04 per 100 amounts in the $30,000-and-up range, as specified in segment 132.  
  Proposed fix: 图中 30,000 美元及以上一档的 0.04，表示该档每 100 个金额中，按美元计为整额的比偶然预期多 0.04 个，并不是大额整额金额的个数。
- **F11** (major, segment 370): “发送者惯用的货币单位” introduces habitual currency use rather than keeping the comparison between the tool’s default currency and the sender’s.  
  Proposed fix: 所以，某个按美元计为整额的金额，可能反映的是工具默认采用的货币，而不是发送者默认采用的货币。
- **F12** (major, segment 370): “批量处理” could mean generic data processing rather than combining transfers in one Bitcoin transaction, and “交易所的提款规则” can suggest withdrawing cash rather than bitcoin from an exchange.  
  Proposed fix: 找零、扣除手续费、批量转账（将多笔转账合在一笔交易中）以及交易所的提币规则，都可能改变哪些金额会出现，但数据没有显示这些变化的方向。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation overstates what is known about who chose the unit, obscures several comparisons of observed counts with expected counts, and in several places compares results with exchange rates rather than with the results those rates produced.

- **F13** (critical, segment 2): “无从得知” says there is no way to find out who chose. The English says only that who chose is unknown.  
  Proposed fix: 是谁选定的，尚不清楚。
- **F14** (major, segment 2): “集中在美元整额上的程度，远高于欧元、日元、英镑或人民币整额” compares a degree of clustering with monetary figures. The standalone description should compare how strongly the same Bitcoin amounts clustered at round figures when converted into each currency.  
  Proposed fix: 2020 年至 2026 年 11 月，低于 10,000 美元的比特币金额，换算成美元后在整额处的集中程度，远高于换算成欧元、日元、英镑或人民币时。
- **F15** (major, segment 6): “它的货币” sounds like the currency in which the amount is recorded, rather than the currency in which it may have been set. “我们统计了五种货币” also makes the currencies sound like what was counted, rather than what the counts were broken down by.  
  Proposed fix: 现在设想有数百万笔这样的金额。把它们放在一起看，金额就可能集中在某种货币的整额上，比如 50 美元或 100 欧元。只看一笔金额，无法确定它是用哪种货币设定的。不过，记录是公开的，任何人都可以统计金额在整额上集中到什么程度。我们做了这项统计，分别考察了美元、欧元、日元、英镑和人民币这五种货币。
- **F16** (major, segment 7): “我们明确发现了美元” sounds as if the study discovered the currency itself. “紧邻其上下的金额所给出的约多 2.7 个” obscures what 2.7 is measured against: the expected count inferred from values just above and below the round figures.  
  Proposed fix: 美元整额上的集中现象很明显：每 100 笔低于 10,000 美元的金额中，落在 50 美元这类美元整额上的笔数，比根据整额上下紧邻的数值估算出的笔数约多 2.7 笔。
- **F17** (major, segment 8): “欧元显示出小幅集中” leaves the reader to infer what clustered and where. The observation concerns Bitcoin amounts clustering at round figures when expressed in euros, not the euro itself clustering.  
  Proposed fix: 2023 年至 2026 年 11 月，比特币金额换算成欧元后，在整额处略有集中。
- **F18** (critical, segment 16): “集中程度约为欧元整额的 13 倍” can be read as a ratio of the overall shares landing on round figures. The 13-fold comparison is between the excesses over the expected shares, not between the overall shares.  
  Proposed fix: 2023 年至 2026 年 11 月，在低于 10,000 美元的比特币金额中，换算成美元后落在整额上的比例比预期高出的幅度，约为换算成欧元时的 13 倍。
- **F19** (major, segment 24): In “也可能是某个应用做的。它统计的是金额，不是人,” the nearest antecedent of “它” is the app. It is the study, not the app, that counts amounts rather than people.  
  Proposed fix: 这项研究统计的是金额，不是人，所以不能据此说大多数人使用美元。
- **F20** (major, segment 25): As a standalone chart title, “美元整额远比欧元整额突出” does not tell a general reader what stood out: the clustering of Bitcoin amounts at round figures after conversion.  
  Proposed fix: 比特币金额换算后，在美元整额处比在欧元整额处集中得多
- **F21** (critical, segment 39): “超过了……全部 16 个汇率” compares the euro's result with the exchange rates themselves. “同样大的结果” also limits the yuan comparison to exact ties, whereas the check counts results that reached or exceeded the observed value.  
  Proposed fix: 欧元的 0.19 很小，但仍高于用全部 16 个虚构汇率分别算出的结果。人民币的 0.15 则没有超过所有对照结果：用其 16 个虚构汇率算出的结果中，有 3 个达到或超过了 0.15。
- **F22** (major, segment 53): “比特币整额” means amounts that are round in bitcoin units, as it does elsewhere on the page. Here the comparison is with Bitcoin amounts that are round when expressed in the currencies being examined.  
  Proposed fix: 交易量（某种货币被买卖的数量）与换算成所考察货币后呈整额的比特币金额是两回事，所以这只是背景，不是检验。
- **F23** (major, segment 310): “每年在比特币中出现的次数” makes it sound as though dollar figures themselves appear in Bitcoin. The standalone title should say that the chart counts Bitcoin amounts that come to round figures when converted to dollars.  
  Proposed fix: 比特币金额换算成美元后，每年落在 50 美元这类整额上的笔数都比预期多
- **F24** (major, segment 311): “落在美元整额上与落在邻近数值上的比特币金额笔数对比” buries what is being compared and does not make clear that the nearby values are also dollar values next to the round figures.  
  Proposed fix: 逐年比较比特币金额换算成美元后落在整额及其邻近数值上的笔数（2020 年至 2026 年 11 月）
- **F25** (critical, segment 312): “超出偶然预期的个数” can be read as counting individual amounts whose values exceeded an expectation. The 0.4 refers to the excess count at round euro figures per 100 amounts. “按同样方式计算” also adds a claim about how the euro was calculated that the English does not make.  
  Proposed fix: 代表欧元整额的线始终低于每 100 笔多出 0.4 笔；2020 年至 2022 年的欧元数据点无法解读，因为该方法会使这几年的欧元结果失真。
- **F26** (critical, segment 315): “超出偶然预期的个数” can be read as counting individual amounts whose values exceeded an expectation. The 0.4 refers to the excess count at round euro figures per 100 amounts. “按同样方式计算” also adds a claim about how the euro was calculated that the English does not make.  
  Proposed fix: 代表欧元整额的线始终低于每 100 笔多出 0.4 笔；2020 年至 2022 年的欧元数据点无法解读，因为该方法会使这几年的欧元结果失真。
- **F27** (critical, segment 334): “未能超过各自的虚构汇率” and “低于其虚构汇率” compare results with exchange rates instead of with the results obtained using those rates. The yuan and yen failed to beat all their comparison results; the sentence should not imply that they beat none.  
  Proposed fix: 人民币和日元的结果都未能超过各自的全部对照结果；英镑的结果则低于用其虚构汇率得出的结果。
- **F28** (critical, segment 339): “未能超过各自的虚构汇率” and “低于其虚构汇率” compare results with exchange rates instead of with the results obtained using those rates. The yuan and yen failed to beat all their comparison results; the sentence should not imply that they beat none.  
  Proposed fix: 人民币和日元的结果都未能超过各自的全部对照结果；英镑的结果则低于用其虚构汇率得出的结果。
- **F29** (major, segment 368): “用哪种货币来表示金额” can mean which currency an amount is displayed in after conversion. “Which money people count in” asks which monetary unit people use to work out amounts, as the earlier discussion of the unit of account does.  
  Proposed fix: 人们用哪种货币单位来计算金额，是货币经济学的核心问题之一，也就是记账单位问题。

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 103 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The Chinese title in segment 107 omits the period covered by the finding. Segments 380 and 381 have no critical or major issues.

- **F30** (critical, segment 107): The Chinese title «比特币中金额较大的币更常被花费，但近来差距缩小了» omits «In 2014–25». The years are present in the English link text, but the Chinese title leaves the finding’s time span unstated.  
  Proposed fix: [2014–25 年间，比特币中金额较大的币更常被花费，但近来差距缩小了]

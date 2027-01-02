# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fda4cc7a888d86b0503553488277e36d599fe3ff66293282ada866885befac94`; 13546 tokens in, 6877 out; about $0.10.

Segments reviewed this round: [101, 105, 192, 201, 239, 240, 270, 278, 300] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation omits the period from two citations, blurs the distinction between the amount moved and the frequency of movement, and leaves several standalone chart texts open to being read as measures of payments.

## Findings

- **F1** (critical, segment 101): The Chinese title in brackets omits “In 2014–25,” the period for the cited finding. The date remains in the English link text but is missing from the Chinese rendering.  
  Proposed fix: [2014–25 年，所含比特币数额较大的币被花费得更多，但近来差距缩小]
- **F2** (major, segment 105): “在链上转移得更多” can mean the coins moved more often. The question contrasts a rise in the share of bitcoin moved in the smallest size groups with how often individual small coins moved relative to what their ages predicted.  
  Proposed fix: 2022 年之后，在所含比特币数额最小的几组币中，被转移的比特币所占比例上升。这和小额币被花费（即被转移，不一定用于支付）的频率高于按这些币此前未被转移的时长推算的频率，是同一种变化吗？
- **F3** (critical, segment 105): The Chinese title in brackets omits “In 2014–25,” the period for the cited finding.  
  Proposed fix: [2014–25 年，所含比特币数额较大的币被花费得更多，但近来差距缩小]
- **F4** (major, segment 192): “比特币输出的队列表” can be read as a queue or list of outputs. “Cohort tables” are tables that group the outputs by cohort.  
  Proposed fix: 按同期群编制了比特币输出表，并给出了一种流通速度定义
- **F5** (major, segment 192): “单独的计数结果” can sound like a standalone tally. The English refers to a separate result obtained by counting coins one by one rather than by weighting them by the amount of bitcoin they contain.  
  Proposed fix: 以及另行按币的枚数计算得出的结果。
- **F6** (critical, segment 201): “另外两组中较大的一组” points readers to the group with larger coins, or possibly to the group with more observations. The comparison is with whichever of the two other groups had the higher estimate.  
  Proposed fix: （按年计，小额币相对于另外两组中估计值较高的那组，差值为 +0.22，区间为 +0.14 至 +0.33）
- **F7** (major, segment 201): “不是在未看过数据的情况下作出的预测” says the researchers had seen the data. The disclosure is more specific: they had seen rough estimates before choosing the threshold, so the prediction was not blind.  
  Proposed fix: 我们是在看过粗略估计之后才选定这个门槛的，因此这不是盲预测。
- **F8** (critical, segment 201): “结果也就仍未确定” adds “still,” implying that the result was already unresolved under the original calculation. The English says the result would have been unresolved under the alternative calculation, whereas it narrowly passed under the original one.  
  Proposed fix: 如果当时计算区间时以连续四个季度而不是连续两个季度为一组，下限就会是 0.042，结果也就不会明确。
- **F9** (major, segment 270): In standalone alt text, “每年被花费的比例” can be read as the share used for purchases. The chart measures the share moved, whether or not a payment took place.  
  Proposed fix: 显示各组所含比特币每年被花费（即被转移，不一定用于支付）的比例
- **F10** (major, segment 278): In standalone alt text, “每年被花费的比例” can be read as the share used for purchases. The chart measures the share moved, whether or not a payment took place.  
  Proposed fix: 显示各组所含比特币每年被花费（即被转移，不一定用于支付）的比例
- **F11** (major, segment 300): The standalone caption opens with “每年被花费的比例” without saying that this measures bitcoin moved, not necessarily bitcoin used for purchases. That reading would also carry over to the comparisons in the caption.  
  Proposed fix: <b>在较早年份产生的比特币，近来每年被花费（即被转移，不一定用于支付）的比例低于 2016–17 年。</b>

## Could not verify

- In segments 270 and 278, “jumps by ten” could mean an increase of ten units or a tenfold increase. The Chinese chooses a tenfold increase, but no chart or axis tick labels were supplied to verify that reading.
- The excerpts do not establish where the glossary terms first appear on the full page, so page-level first-use glosses could not be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The translation sometimes makes a share of existing bitcoin sound like a count of coins, an amount spent, or a transfer speed. It also leaves the comparison group for the +0.22 result unclear and blurs the distinction between a result that narrowly passed and one that becomes unsettled under a different calculation.

- **F12** (critical, segment 2): “现有比特币为何被花费得更少” does not identify the decline as a smaller share of existing bitcoin being spent. In this standalone description, “较老的币” also leaves unclear what makes a piece of bitcoin older, and “花费” can be read as payment rather than movement.  
  Proposed fix: 已有比特币中被花费（也就是被转移）的比例为何下降？能否用其中有些币（比特币中独立的一份）更久未被转移来解释？尚未弄清：2023–25 年，小额币比 2013–16 年币龄相同的币更常被花费。
- **F13** (major, segment 6): “被花费的速度确实放缓了” can mean that individual transfers took longer. The English says that spending from existing bitcoin slowed, not that transfers became slower.  
  Proposed fix: 已有比特币中被花费的比例确实下降了，但花费并没有停止。
- **F14** (critical, segment 9): “已经存在的比特币被花费得更少” leaves the reader to guess whether less bitcoin was spent in absolute terms or whether a smaller share of the existing stock was spent. The finding is about the share.  
  Proposed fix: <b>2023–25 年，小额币比 2013–16 年币龄相同的币更常被花费，而已有比特币中被花费的比例下降了；原因尚未弄清。</b>
- **F15** (critical, segment 12): “已经存在的比特币被花费得更少” does not distinguish a fall in the share of existing bitcoin spent from a fall in the absolute amount spent.  
  Proposed fix: 2023–25 年，小额币比 2013–16 年币龄相同的币更常被花费，而已有比特币中被花费的比例下降了；原因尚未弄清。
- **F16** (critical, segment 13): “每 100 个中的 100 个” and “63 个” read as counts of distinct coins or whole bitcoins selected from a set. The figures are amounts spent per 100 units of existing bitcoin, and repeat spends count.  
  Proposed fix: 若将每年的已有比特币总额记为 100，2016–17 年每年被花费的比特币数额接近 100，2023–25 年约为 63（有些比特币在同一年内被花费不止一次，每次都计入）。
- **F17** (critical, segment 15): “结果仍无定论” suggests that the result was already unsettled under the original calculation. The English distinguishes narrowly clearing the threshold under that calculation from getting an unsettled result with a different interval calculation.  
  Proposed fix: 小额币这一结果的证据有限：它只是勉强越过我们设定的门槛；改用另一种方法计算区间，就得不出定论。
- **F18** (major, segment 23): “频率高于从前同龄的币” compares a frequency directly with coins and makes it unclear whether “从前” qualifies when the coins were spent or when they were the same age. The standalone title needs to state the comparison directly.  
  Proposed fix: 比特币中，小额币比过去同样久未被转移的币更常被花费（也就是被转移）
- **F19** (major, segment 24): “一种大小的币” can be read as coins of one exact size. Each line represents a group defined by the amount of bitcoin per coin.  
  Proposed fix: 每条线代表一组币，按每枚币所含的比特币数额分组
- **F20** (critical, segment 25): “不足 0.01 比特币的币从 2018 年起高于零” does not say what is above zero, and “每年 +0.18” drops the unit. The plotted difference is in additional spends per coin per year relative to coins of the same age in 2013–16.  
  Proposed fix: 折线图，2014 年至 2026 年。按每枚币所含的比特币数额分组，显示各组平均每枚币每年被花费（也就是被转移）的次数，相比 2013–16 年币龄相同的币多或少多少次。所含比特币不足 0.01 的一组自 2018 年起高于参照水平，2023–25 年平均每枚币每年约多 0.18 次；数额较大的各组在 2017 年达到峰值，自 2022 年起接近或低于参照水平。
- **F21** (critical, segment 30): “不足 0.01 比特币的币从 2018 年起高于零” does not say what is above zero, and “每年 +0.18” drops the unit. The plotted difference is in additional spends per coin per year relative to coins of the same age in 2013–16.  
  Proposed fix: 折线图，2014 年至 2026 年。按每枚币所含的比特币数额分组，显示各组平均每枚币每年被花费（也就是被转移）的次数，相比 2013–16 年币龄相同的币多或少多少次。所含比特币不足 0.01 的一组自 2018 年起高于参照水平，2023–25 年平均每枚币每年约多 0.18 次；数额较大的各组在 2017 年达到峰值，自 2022 年起接近或低于参照水平。
- **F22** (major, segment 46): After a comparison based on amounts of bitcoin, “而不是更少” can switch the reader back to amounts. The English is still talking about whether small coins were spent more or less often.  
  Proposed fix: 然而与 2013–16 年币龄相同的币相比，小额币在 2023–25 年被花费的频率更高，而不是更低。
- **F23** (critical, segment 47): “已经存在的比特币被花费得比 2016–17 年少” can be read as a comparison of absolute amounts. The chart compares the share of existing bitcoin spent.  
  Proposed fix: 2023–25 年，已有比特币中被花费的比例低于 2016–17 年
- **F24** (critical, segment 49): “每 100 个中的 99 个” and “63 个” read as counts of distinct items. The chart compares the amount spent with the amount of existing bitcoin, counting repeat spends.  
  Proposed fix: 折线图，2012 年至 2026 年，显示已有比特币的年度花费比例下降。若将每年的已有比特币总额记为 100，2016–17 年每年被花费的比特币数额约为 99，2023–25 年约为 63（有些比特币在同一年内被花费不止一次，每次都计入）。币龄较长可能解释部分降幅。
- **F25** (critical, segment 54): “每 100 个中的 99 个” and “63 个” read as counts of distinct items. The chart compares the amount spent with the amount of existing bitcoin, counting repeat spends.  
  Proposed fix: 折线图，2012 年至 2026 年，显示已有比特币的年度花费比例下降。若将每年的已有比特币总额记为 100，2016–17 年每年被花费的比特币数额约为 99，2023–25 年约为 63（有些比特币在同一年内被花费不止一次，每次都计入）。币龄较长可能解释部分降幅。
- **F26** (critical, segment 124): “数据是全部输出” can be read as saying that the data are all the outputs of the code just discussed. The limitation is that the intervals reflect dependence on particular quarters even though the underlying data cover every transaction output.  
  Proposed fix: 这些区间反映结果对特定季度的依赖；原始数据涵盖每一项交易输出。
- **F27** (major, segment 124): “对冻结规则的第二次实现” can mean a second run of the same implementation. The English specifies a separate implementation of the same rule, also using different random draws.  
  Proposed fix: 这一结果也会随随机抽样而变动：采用同一冻结规则的另一套实现使用了不同的随机抽样，得到条件 (a) 的下限约在 0.045 到 0.052 之间。
- **F28** (critical, segment 132): “平均约为每年 0.99，在2023–25年为 0.63” marks only the first figure as an approximate annual average. The second figure, too, is an approximate annual average.  
  Proposed fix: 按比特币数额加权，现有存量的花费速度在 2016–17 年平均约为每年 0.99，在 2023–25 年平均约为每年 0.63；
- **F29** (major, segment 160): “区段起点近似” does not say what was approximated. It can be confused with an approximation of the quarter start rather than the documented use of the creation-bin start as a proxy for output creation time.  
  Proposed fix: 首次运行（用创建区段的起点近似输出的创建时间）
- **F30** (major, segment 182): “首次运行（区段起点近似）” obscures the distinction central to the revision history: the earlier run approximated output creation times, not quarter start dates.  
  Proposed fix: 版本 1 是基于首次运行（用创建区段的起点近似输出的创建时间）构建的预览版，从未发布，其文本和输出保存在材料中。
- **F31** (major, segment 199): “币变老了” can make the proposed explanation sound like individual coins simply aging. The comparison is about the age of the existing coins as a group.  
  Proposed fix: 但这可能部分是因为现有币的币龄整体变长了。
- **F32** (critical, segment 201): “小额币的结果比另外两组中较大的一组高 +0.22” identifies the comparator as the group with larger coins. It is the group with the larger positive difference from the frequency predicted by age, as the methods context makes explicit.  
  Proposed fix: （以仅凭币龄预测的花费频率为参照，比较各组平均每枚币每年多被花费的次数：小额币比另外两组中这一差值较高的一组高 +0.22 次，区间为 +0.14 至 +0.33）
- **F33** (major, segment 203): “按比特币数量衡量” does not use the glossary term that distinguishes an amount of bitcoin from a coin count. “同期币变老了” also presents as individual aging what the following figures measure as a shift in the age composition of the existing stock.  
  Proposed fix: 将“按比特币数量衡量”改为“按比特币数额衡量”，将“同期币变老了：”改为“同期，现有币的币龄整体变长：”。
- **F34** (major, segment 234): “仅币变老” and “只有它们的币龄发生了变化” can make the first comparison sound like tracking the same individual coins as they age. It holds the spending frequency at each age fixed and changes the mix of coin ages. The quoted chart title also needs to match the correction in segment 47.  
  Proposed fix: 为了估算降幅中有多少可由币龄构成变化来解释，我们做了两种比较。<b>第一，只改变币龄构成</b>（第二个问题，关于币龄较长的币）：假设各币龄的币仍按 2013–16 年的频率被花费，只有币龄构成发生变化。那么年度花费率会从 0.79 降到 0.60，约相当于实际降幅的 54%。<b>第二，保持币龄构成不变</b>（第一个问题，关于某一币龄的币）：假设币龄构成保持在 2013–16 年的水平，只有各币龄的币被花费的频率发生变化。这样就能看出，同一币龄的币是否比以前更少被花费。文章中的图表“2023–25 年，已有比特币中被花费的比例低于 2016–17 年”同时展示了这两种比较。
- **F35** (critical, segment 239): “被花费比特币降幅” can mean a fall in the amount or price of the bitcoin spent. The 37% to 60% refers to the share of the decline in the annual spending rate that a shift toward older coins could explain.  
  Proposed fix: 币龄整体变长可能解释已有比特币年度花费比例降幅的 37% 至 60%
- **F36** (major, segment 240): “被花费比特币的降幅” leaves the chart's denominator unclear. The denominator is the decline in the share of existing bitcoin spent, not a decline in bitcoin's price or in the absolute amount spent.  
  Proposed fix: 按三种方式划分币龄，估算币龄较长的币可能解释已有比特币年度花费比例降幅中的多少
- **F37** (critical, segment 241): “被花费比特币的降幅” does not identify the decline to which the 37% to 60% applies. The dots show how much of the fall in the annual spending share could be explained by coins having gone longer without being spent.  
  Proposed fix: 点图：按币龄给币分组，共用三种分法，每种运行九次。每个点都落在 37% 至 60% 之间，表示已有比特币年度花费比例的降幅中，有多少可能由币未被花费的时间变长来解释。
- **F38** (critical, segment 247): “被花费比特币的降幅” does not identify the decline to which the 37% to 60% applies. The dots show how much of the fall in the annual spending share could be explained by coins having gone longer without being spent.  
  Proposed fix: 点图：按币龄给币分组，共用三种分法，每种运行九次。每个点都落在 37% 至 60% 之间，表示已有比特币年度花费比例的降幅中，有多少可能由币未被花费的时间变长来解释。
- **F39** (critical, segment 269): “一年内被花费的比特币所占比例，按……划分” can be read as breaking down all spent bitcoin into age-group shares. The denominator is instead the bitcoin in each age group, as segment 296 specifies.  
  Proposed fix: 按币此前未被花费的时间长短分组，比较三个时期内各组每年被花费的比特币数额占该组比特币总额的比例
- **F40** (major, segment 299): “频率高于从前同龄的币” compares a frequency with coins, and “低于同龄的币” leaves the historical reference implicit. Above and below zero both refer to the same comparison with coins of the same age in 2013–16.  
  Proposed fix: <b>比特币中，小额币比过去同样久未被转移的币更常被花费（也就是被转移）。</b>每条线代表一组按每枚币所含比特币数额划分的币。与 2013–16 年币龄相同的币相比，高于零表示该组的币更常被花费，低于零表示该组的币较少被花费。
- **F41** (critical, segment 300): “已经存在的比特币被花费得比 2016–17 年少” makes the finding sound like a drop in absolute spending. It is a drop in the share of existing bitcoin spent, which is also the decline referred to in the next sentence.  
  Proposed fix: <b>2023–25 年，已有比特币中被花费的比例低于 2016–17 年。</b>

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translated link title confuses how much bitcoin moved with how often coins were spent, and omits the study period. Segment 105 also needs to distinguish those two measures in the question itself.

- **F42** (critical, segment 101): The bracketed title says “更常被花费,” which reports how often coins were spent rather than how much of the bitcoin in large coins was spent. It also leaves “2014–25” out of the Chinese title.  
  Proposed fix: Replace only the bracketed translation with [2014–25年，大额币所含的比特币中，被花费的部分较大，但近来差距缩小了]。
- **F43** (major, segment 105): “在链上转移得更多” can mean that the smallest coins moved more often. The question instead compares a rise in how much bitcoin moved with a higher-than-expected frequency of spending.  
  Proposed fix: Replace the text before the <span> with: 2022年后，金额最小的几组币所含的比特币中，被转移的部分变大了。这与小额币被花费的频率高于按币龄推算的频率，是同一种变化吗？
- **F44** (critical, segment 105): The bracketed title repeats “更常被花费,” changing the measure to spending frequency, and again omits “2014–25” from the Chinese title.  
  Proposed fix: Replace only the bracketed translation with [2014–25年，大额币所含的比特币中，被花费的部分较大，但近来差距缩小了]。

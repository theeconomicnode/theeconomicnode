# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `89ece07edbc9f37e3d69f5c5fefb93cfa8b2bd935c3accab5f773269a2aab11b`; 45141 tokens in, 14176 out; about $0.12.

## Verdict

Only after the fixes below. Several standalone texts blur the difference between how often coins were spent and how much bitcoin was spent. The translation also needs to distinguish measured results from the study’s outcome labels, preserve what the correction did and did not establish, and fix the description of the chart scale.

## Findings

- **F1** (critical, segment 1): “被花费的频率” narrows the title to frequency. The English leaves open whether the comparison is by coin count or by amount of bitcoin.  
  Proposed fix: 如今，比特币被花费得比过去更多，还是更少？
- **F2** (major, segment 2): The standalone description opens with “小额币” without identifying Bitcoin, and “币龄能解释多少” leaves out what the age of the coins might explain.  
  Proposed fix: 近来，比特币的小额币比2013–16年币龄相同的币更常被花费。被花费的比特币总量却减少了；币龄变长能解释多少降幅，尚未弄清。
- **F3** (critical, segment 4): “被花费的频率” narrows the headline to frequency, although the English does not choose between frequency and amount.  
  Proposed fix: 如今，比特币被花费得比过去更多，还是更少？
- **F4** (major, segment 5): At the first body use, “每一枚币的每一次花费” leaves both terms open to their everyday readings: whole bitcoins or payments. The final caveat does not say what a coin is or what the record counts as a spend.  
  Proposed fix: 你很可能见过类似的说法：没人再花比特币了，它只是放在那里。这种说法有一部分可以用比特币的公开账本来核查：比特币中每个独立的部分称为一枚币，每枚币每次被花费，也就是在链上被移动，都会留下公开记录，但这样的移动不一定是支付。
- **F5** (major, segment 6): “花费的部分确实放缓了” makes a portion of bitcoin, rather than the spending of existing bitcoin, the thing that slowed.  
  Proposed fix: 所以我们查了一下。已经存在的比特币被花费的速度确实放缓了，但花费并没有停止。小额币却被花费得更频繁了。
- **F6** (major, segment 13): “其三分之二” can refer back to the amount of bitcoin in 2016–17. The recent rate is relative to the amount of bitcoin that existed in the recent period.  
  Proposed fix: 2016–17年，一年内被花费的比特币数额几乎相当于当时的比特币总量；近来则约相当于同期比特币总量的三分之二。
- **F7** (major, segment 14): “也许约占一半” does not say what accounts for half of what. In this standalone summary bullet, it can be read as a share of spending instead of a share of the decline.  
  Proposed fix: 比特币花费减少，只是因为币变老了吗？币变老也许能解释约一半的降幅。这是线索，不是证明。
- **F8** (major, segment 22): In “整体上就会变慢,” what slows is left unstated. The analogy is about the overall movement of the reader’s money, not the amount of savings or the speed at which savings grow.  
  Proposed fix: 如果你的钱有更大一部分成了多年未动的积蓄，那么即使你花钱包里现金的方式与过去完全一样，你的钱整体流动也会放缓。
- **F9** (critical, segment 23): “被花费得更多” can mean a larger amount of bitcoin. This chart title refers to how often coins were spent.  
  Proposed fix: 币龄两年的比特币小额币，如今比2013–16年更常被花费
- **F10** (major, segment 24): “按币的大小分，比特币的币” is hard to parse on its own and does not make clear that size means the amount of bitcoin in each coin.  
  Proposed fix: 按每枚币所含的比特币数额分组：各组的币比2013–16年更常被花费多少
- **F11** (major, segment 25): The standalone alt text starts with bare “币,” and “每枚币每年约 +0.18” omits the unit of the plotted difference: additional spends per coin per year.  
  Proposed fix: 折线图，2014至2026年。按每枚币所含的比特币数额分组，显示各组每枚币每年的花费次数比2013–16年同龄的币多多少。所含比特币低于 0.01 的币自2018年起高于零，2023–25年平均每枚每年约多 +0.18 次；金额较大的币保持在零附近或以下。
- **F12** (major, segment 30): The standalone alt text starts with bare “币,” and “每枚币每年约 +0.18” omits the unit of the plotted difference: additional spends per coin per year.  
  Proposed fix: 折线图，2014至2026年。按每枚币所含的比特币数额分组，显示各组每枚币每年的花费次数比2013–16年同龄的币多多少。所含比特币低于 0.01 的币自2018年起高于零，2023–25年平均每枚每年约多 +0.18 次；金额较大的币保持在零附近或以下。
- **F13** (major, segment 47): “早年产生” suggests bitcoin from Bitcoin’s early years. “Made in earlier years” refers to bitcoin created in prior years, not just the network’s early years.  
  Proposed fix: 在较早年份产生的比特币，近来不及2016–17年那样常被花费
- **F14** (critical, segment 48): “每一个比特币” suggests counting individual coins. The subtitle describes a ratio of two amounts of bitcoin, with the amount already in existence as the denominator.  
  Proposed fix: 2012–26年：一年内被花费的比特币数额与期初已有比特币数额的比率，另列两项比较。
- **F15** (critical, segment 49): “每 100 个比特币中……有 100 个被花费” reads as a count of individual coins spent. The chart shows an amount spent relative to the amount already in existence.  
  Proposed fix: 折线图，2012至2026年，走势向下。以已有比特币的数额为基准，每已有 100 比特币，2016–17年一年内被花费的数额接近 100 比特币，2023–25年约为 67 比特币。币龄变长解释了部分降幅。只统计币，不统计人。
- **F16** (critical, segment 54): “每 100 个比特币中……有 100 个被花费” reads as a count of individual coins spent. The chart shows an amount spent relative to the amount already in existence.  
  Proposed fix: 折线图，2012至2026年，走势向下。以已有比特币的数额为基准，每已有 100 比特币，2016–17年一年内被花费的数额接近 100 比特币，2023–25年约为 67 比特币。币龄变长解释了部分降幅。只统计币，不统计人。
- **F17** (major, segment 66): “花费的价值，除以这些币的价值” can be read as a ratio of market values. Both quantities are amounts of bitcoin, and the denominator comes from the existing coins.  
  Proposed fix: 每年从已有币中花费的比特币数额，除以这些币所含的比特币总额。
- **F18** (major, segment 78): “链上” is not glossed at its first use, and “任何人持有了多久” leaves the object implicit in a key distinction between coin age and how long someone held bitcoin.  
  Proposed fix: <b>币龄不是持有时间。</b>一枚币在同一所有者自己的钱包之间移动后，币龄会从零重新计算；从链上记录（即比特币的公开区块链记录）无法看出任何人持有比特币多久。
- **F19** (major, segment 83): After “哪些类型的交易,” “它们移动时” can refer to the transactions. The English asks whether fee conditions change when the small coins move.  
  Proposed fix: 哪些类型的交易比过去更常花费小额币？小额币被移动时，手续费条件是否发生变化？
- **F20** (critical, segment 94): “具体占多少仍无定论” implies that the result was already unresolved and only the exact share remained unknown. The correction changed the outcome from supported to unresolved.  
  Proposed fix: 精确确定每个期初已经存在哪些币后，币龄变老所能解释的占比从约四分之三降至约一半，结果由得到支持变为无定论。
- **F21** (major, segment 98): “更正记录说明了原因” says the record explains why the run differed from the plan. The English says it explains how it differed.  
  Proposed fix: 确定币创建时间的方法和运行的时间确实与计划不同，更正记录说明了具体有哪些不同。如日后有修订，将发布注明日期的新版本，并保留本版本。
- **F22** (major, segment 101): The translated title “大额的币被花费得更多” drops “bitcoin.” The last clause also leaves it easy to read “同一币龄下” as a comparison with larger coins, rather than with same-age coins in the earlier period.  
  Proposed fix: <b>提供背景：</b><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [比特币的大额币被花费得更多，但差距缩小了]。该研究测量各金额档的币移动了多少；本研究把已有币的币龄构成与各币龄的花费情况分开，发现小额币比过去相同币龄的币更常被花费。
- **F23** (major, segment 105): The cited title drops “bitcoin” in “大额的币,” and “其币龄所预期的” makes the age itself sound like the predictor rather than the rates used to make the comparison.  
  Proposed fix: 2022年之后，金额最小的几档币移动得更多，这与小额币被花费的频率高于按币龄推算的频率，是同一种变化吗？<span class="muted">结合 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [比特币的大额币被花费得更多，但差距缩小了]。</span>
- **F24** (major, segment 118): “1,000 sats” is not glossed at first use. “季度区块自助法” can be mistaken for resampling blockchain blocks, rather than groups of quarters. The result label “未解决” also departs from the fixed “无定论.”  
  Proposed fix: At first use write “1,000 sats（一个 sat 是一亿分之一个比特币）及以上的输出”; use “按季度成块重抽样的自助法得到的 95% 区间” and “以四个季度为一块进行自助重抽样”; replace each outcome label “未解决” in this segment with “无定论.”
- **F25** (critical, segment 120): “较大的输出与零无法区分” compares the outputs themselves with zero. The quantity not distinguishable from zero is the difference between observed spending frequency and the prediction for the larger size classes.  
  Proposed fix: 低于 0.01 BTC 的输出被花费的频率高于按2013–16年各币龄花费率推算的频率；金额较大的输出，其实际花费频率与预测频率之差无法与零区分
- **F26** (major, segment 121): The glossary assigns “无定论” to the formal outcome label. This definition instead assigns it “未解决,” which can read as unfinished work rather than an evidentiary classification.  
  Proposed fix: 我们的用词：“得到支持”“无定论”和“不支持”是方案在运行前设定的结果类别。
- **F27** (critical, segment 122): “各自独立的 95% 区间” can assert statistical independence. “On its own” means each interval has 95% coverage individually, without a multiple-test adjustment.  
  Proposed fix: 没有做多重检验校正；95% 的置信水平适用于每个单独的区间。
- **F28** (major, segment 124): “区块长度 2” can mean two blockchain blocks; here the blocks are groups of quarters. The four-quarter outcome is also labeled “未解决” instead of “无定论.”  
  Proposed fix: Use “以季度为单位的循环移动块自助法（每个重抽样块含 2 个季度），2,000 次重抽样，采用百分位区间”; call the resampling blocks “重抽样块” throughout; write “后者会被判为无定论.”
- **F29** (major, segment 125): “创币（coinbase）标记” can be read as a flag for newly created bitcoin generally. It identifies outputs from a block’s coinbase transaction.  
  Proposed fix: 扫描的最终余额与区块 979,718 处的 UTXO 快照按创建区段、金额档和 coinbase 标记（表示输出是否来自区块中发放挖矿奖励的交易）进行了比较。
- **F30** (major, segment 132): “输出……持有其价值” makes outputs act as holders and leaves “其” unclear. The percentages are shares of the amount of bitcoin in the existing stock.  
  Proposed fix: 币龄四年及以上的输出所含的比特币，占现有存量中比特币总额的比例在2016年为 21%，在2025年为 39%。
- **F31** (major, segment 133): “未解决” is not the fixed result label, and “价值流通速度” can suggest economic circulation rather than the study’s measure of output spending by bitcoin amount.  
  Proposed fix: Use “<b>无定论</b>” and “从2016–17年到2023–25年，按比特币数额计的花费速度降幅中，仅由币龄变老预测的占比为 0.54（0.39–0.96）.”
- **F32** (major, segment 134): “未解决” is not the fixed result label, and “价值流通速度” can be mistaken for economic circulation rather than the defined spending measure.  
  Proposed fix: Use “<b>无定论</b>” and “按2013–16年的币龄构成计算，2023–25年按比特币数额计的花费速度为2016–17年水平的 0.82（0.68–0.99）.”
- **F33** (major, segment 135): “0.54（未解决）” uses the wrong glossary label for the corrected outcome.  
  Proposed fix: 0.54（无定论）
- **F34** (major, segment 140): “第二层（如闪电网络）” gives a name but does not gloss it at first use. It also leaves unstated where the excluded payments do not appear.  
  Proposed fix: <b>未涵盖的部分。</b>低于 1,000 sats 的币不在范围内；通过闪电网络等建立在比特币区块链之上的第二层网络进行的支付，也不会出现在链上记录中。
- **F35** (major, segment 157): “协议 P016c” sounds like a Bitcoin network protocol and is inconsistent with “方案” for the same research plan elsewhere.  
  Proposed fix: 在研究文件中，这项检验对应方案 P016c。
- **F36** (major, segment 161): “价值流通速度” can point to the separate concept of economic circulation, “95% 下限” does not name the interval, and the formal result label is “无定论.”  
  Proposed fix: H1：2016–17年 → 2023–25年按比特币数额计的花费速度降幅中，仅由币龄变老预测的占比。若 95% 区间的下限 ≥ 0.5，则得到支持；若上限 &lt; 0.5，则不支持；否则无定论。若在 27 种设定中至少有 18 种的点估计 ≥ 0.5，则为稳健
- **F37** (major, segment 162): “未解决” is not the fixed name of the outcome class.  
  Proposed fix: <b>无定论</b>，不稳健
- **F38** (major, segment 164): “价值流通速度” can be mistaken for economic circulation, and “未解决” does not match the fixed outcome label.  
  Proposed fix: H2：固定币龄构成时，按比特币数额计的花费速度之比，2023–25年 ÷ 2016–17年。若下限 ≥ 0.75，则为“没有实质性下降”；若上限 &lt; 0.75，则为“实质性下降”；否则无定论
- **F39** (major, segment 165): “未解决” is not the fixed name of the outcome class.  
  Proposed fix: <b>无定论</b>
- **F40** (major, segment 167): The decision rule calls the remaining outcome “未解决” instead of the fixed “无定论.”  
  Proposed fix: 若两个下限均 ≥ 0.05，则得到支持；若任一上限 &lt; 0.05，则不支持；否则无定论
- **F41** (major, segment 171): “按每两个一块” and “抽取四个区块” can be read as sampling blockchain blocks. Each resampling block consists of two quarters.  
  Proposed fix: 区间来自对这些季度进行的成块重抽样，每块含两个季度（2,000 次重抽样），说明某个数字在多大程度上取决于特定季度。前期只有 8 个季度，因此每次重抽样抽取四组，每组两个季度。
- **F42** (major, segment 172): The table heading “价值流通速度” can be mistaken for economic circulation, even though the table measures spending from outputs by bitcoin amount.  
  Proposed fix: 各时间段按比特币数额计的花费速度（精确的季度起点）
- **F43** (major, segment 184): “预先检查” can make the check that dropped the straddling bin sound like an advance part of the protocol. It was a preliminary check after the review. The formal results also use “未解决” instead of “无定论.”  
  Proposed fix: Use “初步核查时剔除了跨越季度起点的区段，使 H1 变为 0.52” and “结果：H1 和 H2 无定论，H3 得到支持.”
- **F44** (critical, segment 187): “究竟占多少已无法确定” substitutes an inability to determine the exact share for a change in the study’s formal outcome. The corrected estimate still exists; the result became unresolved.  
  Proposed fix: 当我们精确确定每个期间开始时存在哪些币之后，这一占比的估计降至约一半，结果由得到支持变为无定论。
- **F45** (critical, segment 188): “352,633 个已经被花费的比特币” reads as a count of whole coins. The figures “0.99” through “0.64” are also presented as amounts of value rather than annual spending relative to existing stock.  
  Proposed fix: 因此，2010年起的每个存量总额都多计了已经被花费的 352,633 比特币，因而超过了当时已发行的比特币总量。扣除这部分后，币龄变老所能解释的占比从 0.539 变为 0.542；一年内被花费的比特币数额相对于已有存量的比率，在2016–17年从 0.99 变为 1.01，在2023–25年从 0.63 变为 0.64。
- **F46** (major, segment 194): The heading uses bare “币” without identifying Bitcoin, so “花费减少” can read as an ordinary spending question.  
  Proposed fix: 比特币花费减少了，还是币变老了？
- **F47** (critical, segment 197): “每枚币仍然只被花费一次” can imply that every coin does get spent. The limitation is that a coin can be spent at most once. “将” also makes the illustrative annualized calculation sound like a forecast.  
  Proposed fix: 按这个速度推算，一年内被花费的比特币数额会相当于这些币所含比特币总额的 40%。这个比率统计的是被花费的比特币数额；每枚币仍然最多只能被花费一次。
- **F48** (major, segment 198): The heading uses bare “小额币” and does not identify Bitcoin.  
  Proposed fix: 比特币的小额币比以前更常被花费
- **F49** (major, segment 206): “分层区带图” is not a readily recognizable chart description in standalone alt text.  
  Proposed fix: 由多条色带叠成的图，2012至2026年。四年或更久未被花费的币所含的比特币，占全部比特币的比例从2016年的 21% 升至2025年的 39%。这里统计的是币，不是人。
- **F50** (major, segment 214): “分层区带图” is not a readily recognizable chart description in standalone alt text.  
  Proposed fix: 由多条色带叠成的图，2012至2026年。四年或更久未被花费的币所含的比特币，占全部比特币的比例从2016年的 21% 升至2025年的 39%。这里统计的是币，不是人。
- **F51** (major, segment 235): The heading names neither Bitcoin nor the slowdown whose share is in question. “有多少只是因为币变老” leaves the reader to supply both.  
  Proposed fix: 比特币花费放缓，有多少只是因为币变老？还没有确定
- **F52** (major, segment 236): The bold formal result “未解决” does not match the fixed label.  
  Proposed fix: 这个区间的下端远低于一半，所以结果是<b>无定论</b>。
- **F53** (major, segment 237): The bold formal result “未解决” does not match the fixed label.  
  Proposed fix: 所以这一项也是<b>无定论</b>。
- **F54** (major, segment 239): “比特币中的币变老，可能解释了花费下降的……” is hard to parse as a chart title and leaves the reader to infer that the percentage is a share of the decline in bitcoin spent.  
  Proposed fix: 币龄变长可能解释比特币花费降幅的 37% 至 60%
- **F55** (major, segment 240): “币变老可能解释的下降所占份额” does not make clear that the plotted share is a fraction of the decline in bitcoin spent.  
  Proposed fix: 按 27 种分组方式估算：比特币花费降幅中，币龄变长可能解释的比例
- **F56** (major, segment 241): “币停留更久” does not say what the coins are staying in or what duration is measured. In standalone alt text it can suggest a holder keeping the coins longer.  
  Proposed fix: 点图，每个点代表 27 种按币龄分组的方式之一。所有点都落在 37% 至 60% 之间，表示比特币花费降幅中，币自创建以来未被花费的时间变长可能解释的比例。
- **F57** (major, segment 247): “币停留更久” does not say what the coins are staying in or what duration is measured. In standalone alt text it can suggest a holder keeping the coins longer.  
  Proposed fix: 点图，每个点代表 27 种按币龄分组的方式之一。所有点都落在 37% 至 60% 之间，表示比特币花费降幅中，币自创建以来未被花费的时间变长可能解释的比例。
- **F58** (major, segment 268): “比新比特币少” can compare quantities of old and new bitcoin rather than the proportions spent.  
  Proposed fix: 多年未动的比特币，花费比例比过去高，但仍低于新形成的币
- **F59** (critical, segment 270): “纵轴每条网格线增加十” describes an additive scale. The chart-reading note establishes that each gridline represents a factor of ten.  
  Proposed fix: 折线图，对比三个时期。按币在花费前已经存在的时间分组，显示各组一年内被花费的比特币占比。纵轴上，相邻网格线的数值相差十倍。四至八年未被花费的币：2013–16年每年约 2%，2022–25年为 22%。
- **F60** (critical, segment 278): “纵轴每条网格线增加十” describes an additive scale. The chart-reading note establishes that each gridline represents a factor of ten.  
  Proposed fix: 折线图，对比三个时期。按币在花费前已经存在的时间分组，显示各组一年内被花费的比特币占比。纵轴上，相邻网格线的数值相差十倍。四至八年未被花费的币：2013–16年每年约 2%，2022–25年为 22%。
- **F61** (critical, segment 285): “币龄 4–8 年：每年被花费 2%” is readily read as a percentage of the number of coins. The percentages refer to the amount of bitcoin in those coins.  
  Proposed fix: 币龄 4–8 年的币所含比特币，每年被花费的比例为 2%（2013–16）、22%（2022–25）。
- **F62** (critical, segment 296): “币每年花费的价值，除以所持有的价值” makes coins the spenders and leaves the denominator open to a reading about holders or market value.  
  Proposed fix: 按币龄分组：每年被花费的比特币数额，除以该组币所含的比特币总额。
- **F63** (critical, segment 299): In the repeated title, “被花费得更多” can indicate a larger bitcoin amount, whereas this chart compares spending frequency.  
  Proposed fix: <b>币龄两年的比特币小额币，如今比2013–16年更常被花费。</b>
- **F64** (major, segment 300): “早年产生的比特币” suggests bitcoin from the early years of the network. The comparison refers to bitcoin created in prior years.  
  Proposed fix: <b>在较早年份产生的比特币，近来不及2016–17年那样常被花费。</b>
- **F65** (critical, segment 310): “具体占多少仍无定论” implies the result had already been unresolved and only the exact share was in doubt. The first run indicated most of the slowdown; the correction brought the estimate to about half and changed the result to unresolved.  
  Proposed fix: 第一次运行显示放缓主要来自币变老；精确确定每个期初存在哪些币后，币龄变老所能解释的占比估计降至约一半，结果变为无定论。
- **F66** (major, segment 333): “在……加载程序修正版配套结果……上运行” says the frozen test takes the corrected results as input. It takes the corrected companion data and checks each run against its own published output.  
  Proposed fix: <b>重新运行：</b>下载本研究的文件，然后运行 <code>python3 code/rebuild.py out</code>（Python 3，仅用标准库）。脚本用已公布的汇总数据、加载程序修正后的配套数据和首次运行的数据分别运行冻结的检验，并将每次运行的结果与各自已公布的运行输出核对。
- **F67** (major, segment 348): “仅限于范围更窄的表述” makes the review condition sound like a wording edit. “Only in narrower form” does not limit the requested narrowing to wording.  
  Proposed fix: 已完成（2026年12月13日）：“仅可采用范围更窄的版本”，17 项发现；回应已公布
- **F68** (major, segment 350): “H1、H2 未解决” does not use the fixed outcome label for the corrected results.  
  Proposed fix: 已完成（2026年12月13日）：H1、H2 无定论；H3 得到支持

## Could not verify

- The wording of headings outside the supplied segments, including the table title quoted in segment 182 and the chart title quoted in segment 234, could not be checked against the headings they point to.
- Segment 135’s English syntax can be read as attributing the change from 0.74 to 0.54 to the use of the bin-start proxy rather than to its replacement. The translation follows the direction given in the supplied correction history.
- The supplied segments do not identify what “retention” denotes in the exploration checklist in segment 339, so its precise technical referent could not be verified.

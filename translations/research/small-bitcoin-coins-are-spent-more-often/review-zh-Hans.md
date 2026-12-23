# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `58b8029b5fafdce36b17729ae041a4c2189b59953eca05e45cdc6859a29eb4ed`; 45791 tokens in, 18373 out; about $0.28.

## Verdict

Only after the fixes below. The translation should not be published as a labelled translation until it distinguishes spending frequency from the share of bitcoin spent, makes the age-composition comparison clear, and corrects the standalone text and cited titles. The authors should also resolve the direction of the change described in segment 135 before publication.

## Findings

- **F1** (major, segment 1): In a standalone headline, “比特币的花费” can read as the cost or expense of using bitcoin rather than bitcoin being moved.  
  Proposed fix: 与过去相比，比特币被花费（也就是被转移）得更多了，还是更少了？
- **F2** (major, segment 9): The standalone finding leaves “比特币中的小额币” unexplained and compares a frequency directly with coins in “频率高于2013–16年同龄的币”. A cold reader needs to know that size means the amount of bitcoin in each piece and that the comparison is between equally old pieces.  
  Proposed fix: <b>近来，所含比特币数额较小的币，比2013–16年自创建以来经过同样长时间的币更常被花费（即被转移），但被花费的比特币总量反而更少；原因尚未弄清。</b>
- **F3** (major, segment 12): “比特币中的小额币” is unexplained in this reusable finding, and “频率高于2013–16年同龄的币” compares a frequency with coins rather than comparing how often the two groups were spent.  
  Proposed fix: 近来，所含比特币数额较小的币，比2013–16年自创建以来经过同样长时间的币更常被花费（即被转移），但被花费的比特币总量反而更少；原因尚未弄清。
- **F4** (critical, segment 15): “很薄弱” reads as a stronger appraisal of the weakness than “thin.” The English characterizes the evidence as limited and then specifies that the result only just passed.  
  Proposed fix: 小额币这一结果的证据有限：它只是勉强通过了我们用来排除偶然性的检验。
- **F5** (critical, segment 21): “这是原因的一部分” turns “that is part of the story” into a causal assertion. The English says that age accounts for part of the observed slowdown, without settling whether it accounts for most.  
  Proposed fix: 就已有的比特币而言，币龄增长能解释部分放缓，但是否能解释大部分，尚未弄清。这项研究并不说明任何持有者的行为。
- **F6** (major, segment 35): “每条线代表一种币的大小” can read as a physical size or a type of currency. The lines represent groups defined by how much bitcoin each coin contains.  
  Proposed fix: 每条线代表一组按每枚币所含的比特币数额划分的币。高于零表示这组币比2013–16年同龄的币更常被花费。小额币这组自2018年起每年都高于零（2025年每枚币每年多 +0.21 次）。
- **F7** (critical, segment 47): “被花费的频率” makes this standalone chart title sound like a count of spend events. This chart compares annual bitcoin amounts spent relative to the amount already in existence.  
  Proposed fix: 在较早年份产生的比特币中，近来每年被花费的比例低于2016–17年
- **F8** (major, segment 49): In the standalone alt text, “较老的币解释了其中一部分” can point back to the 67 bitcoin just mentioned. It is part of the decline, not part of the spent amount, that the age change explains.  
  Proposed fix: 币龄增长解释了部分降幅。
- **F9** (major, segment 51): “仅币龄变老” does not make clear what varies in this chart line. It is the mix of coin ages, not a group consisting only of old coins.  
  Proposed fix: 只考虑币龄构成的变化
- **F10** (major, segment 54): In the standalone alt text, “较老的币解释了其中一部分” can refer to a portion of the 67 bitcoin rather than a portion of the decline.  
  Proposed fix: 币龄增长解释了部分降幅。
- **F11** (major, segment 56): “仅币龄变老” obscures that the comparison changes the age mix of the stock, not which subset of old coins is counted.  
  Proposed fix: 只考虑币龄构成的变化
- **F12** (critical, segment 59): “仅靠较老的币” and “仅较老的币按估算会解释” can make the dashed line sound like a calculation on older coins alone. The counterfactual uses coins of every age, holds the 2013–16 rates fixed, and lets only the age mix vary.  
  Proposed fix: <b>如何读图：</b>橙色线是实际结果。灰色虚线表示，如果各币龄的币仍像2013–16年那样频繁地被花费，只改变币龄构成会得到什么结果。在这一假设下，币龄构成的变化会解释约一半的降幅，但这一比例可能低至五分之二，也可能接近全部。浅灰色线是第二种比较，在“方法与完整结果”中说明。
- **F13** (major, segment 63): The table label “仅币龄变老” obscures that this column varies the age mix while holding the rates by age fixed.  
  Proposed fix: 只考虑币龄构成的变化
- **F14** (major, segment 84): “花费是否发生了转移” can be read as asking whether coins were moved, the study’s meaning of 花费, rather than whether the timing of spending shifted within the first year after creation.  
  Proposed fix: 在币创建后的第一年里，花费活动是否从最初几周转向了之后的几个月？
- **F15** (critical, segment 85): “无人看过的2027年上半年数据” does not explicitly retain “yet.” The question is about a future check on data nobody has seen as of now, not a claim that nobody will have seen the data when the check is run.  
  Proposed fix: 如果用2027年上半年的数据来检验（目前还没有人看过这些数据），币龄增长能解释至少一半的放缓吗？
- **F16** (critical, segment 101): The Chinese title in brackets omits “In 2014–25” and turns “big coins” into “大额比特币,” an amount of bitcoin rather than separate coins of a larger size. In the body, “各组的转移量” also implies gross group volume where the English says how much the coins in each size group move.  
  Proposed fix: <b>提供背景：</b><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25年，所含比特币数额较大的币被花费得更多，但近来差距缩小]。该研究衡量不同数额组的币有多活跃；本研究把现有币的币龄构成与各币龄的花费情况分开考察，发现币龄相同时，小额币更常被花费。
- **F17** (critical, segment 105): The bracketed Chinese title again omits “In 2014–25” and renders “big coins” as “大额比特币,” losing the reference to individual coins grouped by size.  
  Proposed fix: [2014–25年，所含比特币数额较大的币被花费得更多，但近来差距缩小]
- **F18** (critical, segment 118): In the defining formula, “花费的价值 ÷ 这些输出在期初的价值” leaves readers to infer a market valuation. Both terms are amounts of bitcoin; the calculation does not use prices.  
  Proposed fix: 按币龄段计算现有存量各季度的花费速度：4 × 本季度从期初已存在的输出中花费的比特币数额 ÷ 这些输出在期初所含的比特币总额。
- **F19** (critical, segment 132): “按价值加权” leaves the basis of the 0.99 and 0.63 finding open to a market-price reading. The weights are amounts of bitcoin, not fiat valuations.  
  Proposed fix: 现有存量按比特币数额加权的花费速度
- **F20** (major, segment 175): “仅币龄变老” leaves unclear what the counterfactual column varies. The age composition varies while the reference rates are fixed.  
  Proposed fix: 只考虑币龄构成的变化
- **F21** (major, segment 192): “存量的老化” suggests deterioration of the stock. The cited work tracked the stock getting older in the sense of coin age.  
  Proposed fix: 则跟踪了存量中币的币龄如何随时间推移而增长
- **F22** (major, segment 195): “而不出手” adds a sale-specific reading to the cited report’s interpretation. “Holding on to their bitcoin” does not specify selling as the action people refrained from.  
  Proposed fix: 并将其解读为人们继续持有自己的比特币
- **F23** (major, segment 201): “这不是一次盲测预测” conflates a blind test and a blind prediction, and “小额币的行为不同” can make the measured spending pattern sound like behavior attributed to the coins.  
  Proposed fix: 我们是在看过粗略估计之后才选定这个门槛的，因此这不是在未看过数据的情况下作出的预测。〔后文〕这表明小额币的花费模式不同，但没有说明原因。
- **F24** (critical, segment 205): “现有比特币的占比” obscures the denominator and can read as the proportion that is existing bitcoin. The chart shows each age group’s share of all existing bitcoin.  
  Proposed fix: 2012至2026年：按每枚币未被花费的时长分组，显示各组所含比特币占现有比特币总量的比例。
- **F25** (major, segment 222): “顶部的几层，也就是最老的币，随时间增厚” equates growing chart bands with coins themselves growing thicker. The bands represent the oldest groups and grow as their share rises.  
  Proposed fix: 顶部几层代表币龄最长的几组币；这些色带随时间变宽，表示各组所含比特币的占比上升。
- **F26** (critical, segment 232): “现有比特币的价值” can be read as the market value of the stock. The denominator is the total amount of existing bitcoin.  
  Proposed fix: 各币龄组的币所含比特币占现有比特币总量的比例。
- **F27** (major, segment 239): The standalone title substitutes “独立份额,” which can suggest ownership shares, for the fixed coin term. It also leaves “花费量” open to an expenditure reading.  
  Proposed fix: 比特币的币未被转移的时间变长，可能解释被花费的比特币数额降幅的 37% 至 60%
- **F28** (critical, segment 240): “按币龄……作 27 种分组” explicitly attributes all 27 settings to different age groupings. There are three age groupings; the 27 settings also vary the reference period and minimum coin size.  
  Proposed fix: 在 27 种设定下，估算币未被转移的时间变长可能解释的比特币花费降幅占比。
- **F29** (major, segment 246): “三个起始时期” can be mistaken for three dates or periods when measurement started. These are the three alternative reference periods used in the comparisons.  
  Proposed fix: 点：采用三个不同比较基期的结果。阴影：主要币龄分组方式下的 95% 区间。
- **F30** (major, segment 252): “三个起始时期” does not identify the periods as comparison baselines and can be read as three measurement start periods.  
  Proposed fix: 点：采用三个不同比较基期的结果。阴影：主要币龄分组方式下的 95% 区间。
- **F31** (major, segment 266): In a standalone heading, “老币中……的比特币” can sound like bitcoin contained in older cryptocurrencies. The comparison is about pieces of bitcoin that have gone unspent for longer.  
  Proposed fix: 币龄较长的币所含的比特币，每年被花费的比例比过去高
- **F32** (critical, segment 268): “未移动时间较短的比特币” broadens “new bitcoin” to any bitcoin that has gone unspent for a shorter time. The comparison is with recently created coins, not every younger age group.  
  Proposed fix: 多年未动的比特币，被花费的比例比以前高，但仍低于新近创建的币所含比特币的花费比例
- **F33** (major, segment 270): The standalone alt text says “被花费的价值占比” without naming bitcoin. This can be read as a share of market value rather than a share of the amount of bitcoin in each age group.  
  Proposed fix: 按币未被花费的时长分组，显示各组所含比特币中每年被花费的比例
- **F34** (major, segment 278): “被花费的价值占比” leaves the subject and unit of the standalone alt text unclear: the plotted share is based on bitcoin amounts, not fiat valuations.  
  Proposed fix: 按币未被花费的时长分组，显示各组所含比特币中每年被花费的比例
- **F35** (major, segment 299): “每条线代表一种币的大小” makes the legend sound like a distinction between types or physical sizes of currency rather than groups defined by the amount of bitcoin each coin contains.  
  Proposed fix: 每条线代表一组按每枚币所含的比特币数额划分的币。
- **F36** (critical, segment 300): “被花费的频率” makes the chart sound count-based. “仅较老的币按估算会解释” then makes the counterfactual sound restricted to an older subset, although the calculation varies the age mix across all age groups.  
  Proposed fix: <b>在较早年份产生的比特币中，近来每年被花费的比例低于2016–17年。</b>在各币龄的花费率保持不变的假设下，仅币龄构成的变化就会解释约一半的降幅（范围 39% 至 96%）。
- **F37** (major, segment 302): “二者的比例证据尚不能确定” is hard to parse and can suggest only that the ratio between the two explanations is unknown. The evidence does not establish how much of the decline each explains.  
  Proposed fix: 就移动的比特币数额而言，结果与币龄增长和各币龄的花费减少这两种解释都相符，但证据尚不能确定两者各能解释多少降幅。
- **F38** (critical, segment 307): “这是原因的一部分” renders “part of the story” as a causal conclusion. The English leaves this at the level of an explanation for part of the observed slowdown.  
  Proposed fix: 就已有的比特币而言，币龄增长能解释部分放缓，但是否能解释大部分，尚未弄清。
- **F39** (major, segment 310): “捂着自己的币” can suggest deliberately withholding coins from sale. The English asks whether holders were keeping their coins, without specifying a selling motive or strategy.  
  Proposed fix: 我们最初想问，比特币移动减少是否说明持有者一直把币留在自己手中。

## Could not verify

- Segment 135: the local English syntax attributes the move from 0.74 to 0.54 to using bin-start dates instead of exact quarter starts. The translation attributes it to switching in the opposite direction, in agreement with segments 118, 162–163 and 187. The authors need to confirm the intended wording rather than have the translation silently choose between them.
- Segments 270, 278 and 286: the chart itself was not supplied. “Jumps by ten” does not explicitly distinguish a tenfold step from an additive step of ten; the translation assumes a factor of ten. If the axis is logarithmic, unambiguous Chinese wording is “相邻网格线中，较高一条的刻度值是较低一条的十倍”.
- The exact target heading for “What survives the alternatives” in segment 182 was not supplied. In segment 234, the quoted chart title “Older coins explain part of the slowdown” does not match the supplied title of the chart showing the two comparisons in segments 47 and 300, so the intended cross-reference could not be verified.

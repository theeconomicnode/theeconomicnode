# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `971f44dc1f6ce60aecc9fb87942a9051f097b6fc4e3acc57eac1f168dbbb484e`; 50840 tokens in, 20476 out; about $0.15.

## Verdict

Only after the fixes below. Several titles and chart labels make a rate of movement sound like an amount spent, a count of spending events, or a change in coin size. The translation also needs to preserve the limits on what appears in Bitcoin’s public record, distinguish individual interval coverage from statistical independence, and identify the correction file separately from the frozen results.

## Findings

- **F1** (critical, segment 1): “花得更多” reads as spending a larger amount or making more purchases. The finding is about how often coins moved.  
  Proposed fix: 比特币大额币比小额币更常被花费（即移动），但频率差距已缩小
- **F2** (major, segment 2): In a standalone description, “币的大小” does not make clear that size means the amount of bitcoin in one separate piece, and “周转快得多” leaves the frequency comparison implicit.  
  Proposed fix: 在比特币网络上，一枚币（一份单独记录的比特币）所含的比特币量能否预测它移动的频率？2014–2025 年间，大额币比小额币移动得频繁得多，但两者的移动频率之比从约 54 倍降至 2023–25 年的 6.5 倍。
- **F3** (critical, segment 4): “被花费得更多” can mean a greater amount was spent. The heading compares frequencies.  
  Proposed fix: 比特币大额币比小额币更常被花费（即移动），但频率差距已缩小
- **F4** (major, segment 6): “存放在币里” makes coins sound like containers rather than separate pieces of bitcoin. In “没有被移动，不一定指没有付给某人”, the negation also makes the spending gloss hard to interpret.  
  Proposed fix: 比特币不是合在一起的一整笔金额，而是分成一份份单独记录的<a href="/glossary/#coin">币</a>。一枚币是一份尚未被花费的比特币。这里的“花费”指移动，不一定是支付给别人。一笔交易创建这枚币，后来的一笔交易把它整枚用掉。每枚币所含的比特币量不限，有些很小，有些很大。
- **F5** (major, segment 7): “一直不动” asks whether large coins never move. The English asks whether they tend to sit still, by analogy with large banknotes.  
  Proposed fix: 所以我们查看了比特币的公开记录，想知道：大额币是否通常不怎么移动，就像大面额纸币常被留作储蓄一样？
- **F6** (critical, segment 14): The bold lead “被花费得多得多” can state a difference in spending volume rather than frequency. The next sentences use 39 times as a frequency ratio for equal amounts of bitcoin.  
  Proposed fix: <b>比特币大额币被花费的频率高得多。</b>一枚币是一份尚未被花费的比特币。按相同的比特币量比较，最大额币被花费的频率是最小额币的 39 倍。
- **F7** (major, segment 22): “大户在花钱” suggests making purchases. The English contrasts measured coin movement with spending by people who hold a lot of bitcoin.  
  Proposed fix: 大额币在移动，并不等于持有大量比特币的人在花费比特币。
- **F8** (major, segment 23): “某一笔交易创建的金额，包括……找零” can be read as one coin containing the payment and change together. Change returned to the sender is itself a possible coin created by the transaction.  
  Proposed fix: 一枚币的金额由创建它的交易决定；退回发送者自己钱包的找零，也会形成一枚币。
- **F9** (critical, segment 24): “大额币被花费得更多” drops the comparison with small coins and can mean greater spending volume. The standalone title also no longer identifies Bitcoin.  
  Proposed fix: 比特币大额币比小额币更常被花费（即移动），但频率差距缩小了
- **F10** (major, segment 25): “最大的币”“最小的币”“八种大小” do not identify either Bitcoin or what size means when the chart subtitle is read on its own.  
  Proposed fix: 比特币最大额币的花费频率是最小额币的多少倍？根据八组不同金额的币估算
- **F11** (major, segment 26): “拟合差距，依据八种币的大小” leaves a standalone reader with unexplained fitting jargon and does not clearly say which frequency is 54 or 6.5 times the other.  
  Proposed fix: 两根柱比较比特币最大额币和最小额币被花费（即移动）的频率。根据八组不同金额的币估算，最大额币的频率在 2014–19 年约为最小额币的 54 倍，在 2023–25 年为 6.5 倍。2020–22 年的结果取决于计算方式。
- **F12** (major, segment 29): “拟合差距，依据八种币的大小” obscures what the bars compare and what the displayed multiples mean.  
  Proposed fix: 两根柱比较比特币最大额币和最小额币被花费（即移动）的频率。根据八组不同金额的币估算，最大额币的频率在 2014–19 年约为最小额币的 54 倍，在 2023–25 年为 6.5 倍。2020–22 年的结果取决于计算方式。
- **F13** (major, segment 32): “约为最小的币的 54 倍” does not name the denominator as the spending frequency of the bitcoin in the smallest coins. “穿过全部八种大小” also suggests the fitted line passes through every observation.  
  Proposed fix: <b>如何阅读：</b>每根柱代表一个时期，柱越长，频率差距越大。2014–19 年，最大额币中的比特币被花费的频率约为最小额币中比特币的花费频率的 54 倍；2023–25 年约为 6.5 倍。这些倍数由一条用全部八个金额档的数据拟合的直线估算，并非只根据两端的金额档计算。2020–22 年的两种算法得出的结果不一致，但都显示 2023–25 年的差距更小：见<a href="#gap-two-ways">用两种方式衡量差距</a>。
- **F14** (critical, segment 35): “按所持有的数量计” does not identify the denominator as the amount of bitcoin. It could mean the number of coins.  
  Proposed fix: 最大额币与最小额币的花费频率之比（按相同的比特币量比较，拟合估计）
- **F15** (critical, segment 38): “各种大小的币彼此靠拢” can mean that the sizes of coins converged. It was the turnover rates across the size groups that converged. “顶部” also obscures which groups are meant.  
  Proposed fix: 2022 年之后，各金额档的周转率彼此更接近了，而且这种变化并不限于大额档。
- **F16** (major, segment 39): “币变慢了” describes the speed of the coins rather than how frequently they were spent.  
  Proposed fix: 0.01 至 1 比特币的币被花费的频率下降了。
- **F17** (major, segment 40): “最小的币加快了” leaves the reader to guess what the yearly counts refer to. It is the spending frequency that rose.  
  Proposed fix: 最小额币被花费的频率上升了，从每年不到一次增至约两次。
- **F18** (major, segment 41): “最大的币也变慢了” and “降到 17 次” do not clearly identify the measure as annual spending frequency.  
  Proposed fix: 最大额币被花费的频率也下降了。100 比特币及以上的币从 2014–19 年的每年 44 次、2020–22 年的每年 74 次，降至每年 17 次。
- **F19** (major, segment 43): The standalone title uses “大额币” without identifying Bitcoin.  
  Proposed fix: 截至 2026 年 12 月 8 日，比特币大额币的花费频率与近年相当
- **F20** (major, segment 44): “按所持有的每个比特币计” can sound like counting the actions of each individual bitcoin. The denominator is the amount of bitcoin in the size group.  
  Proposed fix: 四个时期中，100 比特币及以上的币每年被花费的次数，按该组币所含的每比特币计算
- **F21** (major, segment 54): “相对于持有量” leaves it unclear whether the denominator is the number of coins or their total BTC amount.  
  Proposed fix: 100 BTC 及以上的币每年的花费频率（按该档币所含的比特币量计算）
- **F22** (major, segment 60): “是谁造成了这些变化” substitutes a claim about who caused the change for the limitation that the breakdown cannot tell who spent or held the bitcoin. “个别持有者” can also mean only a few exceptional holders.  
  Proposed fix: 对比的只是两个年份，因此无法确定变化发生的时间，也无法确定是谁花费或持有这些比特币。所以还有一个问题没有答案：这种变化是否反映了持有者个人的行为？
- **F23** (critical, segment 62): “币在平均一天里持有的比特币” makes coins the holders and obscures the denominator: the average daily amount of bitcoin contained in the size group. “每年 45” also leaves out what the rate counts.  
  Proposed fix: 以 100 BTC 及以上的币为例。我们把一年里从这一档的币中花费的比特币量加总，再除以这一档的币平均每天所含的比特币量。2014 到 2025 年间，算出的周转率平均约为每年 45 次。
- **F24** (major, segment 63): In “我们对全部八种大小都做了同样的计算，称为……大小档”, the last clause can name the calculation rather than the groups of coins.  
  Proposed fix: 我们把币按金额划分为八个<a href="/glossary/#size-band">大小档</a>，对每一档都做了同样的计算。
- **F25** (major, segment 67): “谁持有某一大小档”“它为何移动” make the entire size category the thing someone holds and the thing that moves. The limitation concerns the coins in each category.  
  Proposed fix: 我们无法确定是谁持有各个大小档里的币，也无法确定这些币为何移动。我们不尝试识别任何人。
- **F26** (critical, segment 69): “才会出现” makes the appearance of funding or settlement transactions sound assured; “can” preserves possibility. The first use of “sats” has no unit gloss, and “Lightning Network” repeats the name without explaining what it is.  
  Proposed fix: <b>未纳入的部分。</b>按事先设定的规则，我们排除了低于 1,000 sats（0.00001 比特币）的币。一个 sat 是一个比特币的一亿分之一。在比特币主记录之外进行的支付，例如通过闪电网络（在主记录之外处理支付的网络）进行的支付，不会逐笔出现在主记录中；只有为这些支付提供资金或进行结算的交易才可能出现在主记录中。
- **F27** (major, segment 74): “最小的币加快” asks about speed without saying that what increased was spending frequency.  
  Proposed fix: 2022 年之后，最小额币被花费得更频繁了。这是因为当时的手续费条件让这些币得以移动，还是因为这些币的创建方式？
- **F28** (major, segment 77): “尚未被花费” is followed by “又被后来的一笔交易整体用掉”, which reads as if the same coin has already been spent. The second clause describes what happens when it is eventually spent.  
  Proposed fix: 一枚币是一笔尚未被花费的比特币金额，由一笔交易创建，日后花费时由另一笔交易整枚用掉。（技术上称为“未花费交易输出”。）一个钱包的余额通常由若干枚币组成。
- **F29** (critical, segment 87): “任何修订都将” turns a conditional procedure into a future statement. The English does not say a revision will occur.  
  Proposed fix: 如果有修订，会另行发布带日期的新版本，并保留本版本。
- **F30** (critical, segment 103): “每天创建和花费的输出的个数与价值” can be read as counting only outputs both created and spent that day. Also, “占……b8 花费的 54%” does not specify that the share is of bitcoin value, not output count.  
  Proposed fix: 开头改为“根据第二次完整扫描（区块 0 至 979,414），按大小档（b1 1,000–9,999 sats … b8 100 BTC 及以上）分别列出每日创建的输出和每日被花费的输出的个数及价值；各档的存量为自创世以来的累计创建减去累计花费。”H3 括号改为“（占 2020–22 年 b8 档被花费的比特币量的 54%，平均币龄 0.7 天）”。
- **F31** (major, segment 105): “扫描 2 的输出” is easy to confuse with transaction outputs in this study. “构建，梯度依然存在” also fails to identify what was adjusted for: the mix of transaction kinds.  
  Proposed fix: 将“P09 在扫描 2 的输出打开之前冻结”改为“P09 在打开第二次扫描的结果之前已冻结”，将“P009b（构建，梯度依然存在）”改为“P009b（交易构造检查：按交易类型构成调整后，梯度仍然存在）”。
- **F32** (major, segment 106): “未决” suggests a decision is pending rather than naming the glossary outcome class “无定论”. “效应要被计入” also suggests including data rather than meeting the criterion used to judge the result.  
  Proposed fix: 我们的用语：“得到支持”“无定论”和“未得到支持”是每个方案在运行前设定的结果类别。“门槛”指判定结果时效应必须达到的大小。
- **F33** (critical, segment 107): “各自独立的 95% 区间” can assert statistical independence. The English says only that 95% coverage applies to each interval separately, not jointly.  
  Proposed fix: 我们没有做多重检验校正。95% 只适用于单独看每个区间，不适用于这些区间的联合覆盖。
- **F34** (major, segment 108): “创建和花费的每个输出” can describe only outputs that had already been spent, which would exclude live outputs from a stock reconstruction.  
  Proposed fix: 存量根据区块 0 至 979,414（2026年12月9日）所记录的全部输出创建和花费记录重建
- **F35** (critical, segment 123): “100+ BTC 花费价值的 54%” does not clearly identify a share of the bitcoin amount spent from that size band. “这限制的是该水平” then obscures that the bound is on how much the 2020–22 rate can fall when those coins are removed, not on their contribution to the increase since 2014–19.  
  Proposed fix: <span class="fmeta"><a href="#finding-F8">发现 10</a> · 观察 · <b>得到支持</b></span><br>2020–22 年，从 100+ BTC 档花费的比特币中，有 54% 来自创建时金额为 10,000 BTC 及以上的币（每枚币等权计算，平均币龄为 0.7 天）。剔除这些币后，2020–22 年 100+ BTC 档的周转率最多降低 47%（按日终数据核查为 47.2%），低于 50% 的门槛。这个上限约束的是剔除这些币后该时期周转率的降幅，并不约束这些币对相较 2014–19 年周转率增幅的贡献。数据没有给出降幅的下限（H3 未得到支持）。
- **F36** (major, segment 127): “新币的比特币大小” can be read as the size of newly issued currency. The English refers to newly created transaction outputs, not issuance.  
  Proposed fix: 价格变化不会让已有的币换档；它改变的是在美元金额相同的情况下，新创建的币会包含多少比特币。
- **F37** (critical, segment 128): “才会出现” suggests that funding and settlement transactions do appear, rather than being the only transactions that can appear.  
  Proposed fix: 在比特币主记录之外进行的支付，例如通过闪电网络进行的支付，不会逐笔出现在主记录中；只有为这些支付提供资金或进行结算的交易才可能出现在主记录中。
- **F38** (major, segment 129): “被迅速再次花费的币” sounds as though the same coin can be spent twice. Here the same-day effect comes from newly created coins being spent quickly. “增加花费” also sounds like an increase in expenditure rather than in the measured numerator.  
  Proposed fix: 在同一天内创建并被花费的币会计入被花费的比特币量，却不会计入日终存量，因此会抬高新创建的币很快被花费的那些金额档的周转率。
- **F39** (major, segment 142): “每档被花费” makes a size category the thing spent. The heading also uses “币” without identifying Bitcoin.  
  Proposed fix: 我们如何测量：比特币的币、金额分档及各档币的花费频率
- **F40** (major, segment 143): “每一档在每一天持有多少比特币” makes the category a holder rather than describing the bitcoin contained in its coins.  
  Proposed fix: 一枚币永远不会换档。把自第一个区块以来每档创建的币所含的比特币量加总，再减去从该档花费的比特币量，就能算出每天各档的币中有多少比特币。
- **F41** (critical, segment 144): “该档……所持有”“该档……花费了” make a statistical category a holder and spender. The definition compares two measured quantities, not actions by the category or its holders.  
  Proposed fix: 我们按每档币所含的比特币量来衡量该档币被花费的频率。具体做法是用一年里从该档花费的比特币量，除以该档币平均每天所含的比特币量。研究者把这称为<b><dfn>周转</dfn></b>。周转率为 10，表示一年里从该档花费的比特币量是该档日均比特币量的十倍。这并不意味着每枚币移动了十次：一枚币只能被花费一次，而且许多币从不移动。
- **F42** (major, segment 169): The standalone chart title “大币与小币” does not identify Bitcoin and can suggest different cryptocurrencies rather than different amounts of bitcoin.  
  Proposed fix: 到 2023–25 年，比特币大额币和小额币的花费频率差距已缩小
- **F43** (major, segment 170): “比特币每年被花费的次数” can read as a tally of spending events rather than turnover by amount for each of the eight groups.  
  Proposed fix: 比特币的币按金额从小到大分为八组：按各组所含的比特币量计算每年的花费频率
- **F44** (critical, segment 171): “大币与小币靠得近得多” makes the convergence sound like a change in coin sizes, rather than in the plotted spending frequencies.  
  Proposed fix: 点图比较三个时期中八组不同金额的比特币币每年被花费的频率。2023–25 年，大额币和小额币的花费频率比此前接近得多。
- **F45** (critical, segment 181): “大币与小币靠得近得多” does not identify what converged. It was the spending frequencies, not the sizes of the coins.  
  Proposed fix: 点图比较三个时期中八组不同金额的比特币币每年被花费的频率。2023–25 年，大额币和小额币的花费频率比此前接近得多。
- **F46** (major, segment 191): “八种大小彼此靠得比以前近得多” can mean the size groups themselves drew closer. “相对于持有量” also leaves the base unit unclear.  
  Proposed fix: <b>如何阅读：</b>2023–25 年（最醒目的点），八个金额档的花费频率比此前更接近。每行代表一个金额档，每个点代表一个时期。按各档币所含的比特币量计算，点越靠右，花费就越频繁。根据八个金额档的数据估算，最大额币与最小额币的花费频率之比从 2014–19 年的约 54 倍降至 2023–25 年的 6.5 倍。
- **F47** (critical, segment 202): “币中所持价值每年被花费的次数” can be read as a count of spending events or a measure of monetary value in another currency. The unit is annual bitcoin flow relative to bitcoin stock in each group.  
  Proposed fix: 每个金额档一年中被花费的比特币量，相当于该档币所含比特币量的多少倍。
- **F48** (major, segment 205): “从底部到顶部读出” does not say what is read or what the endpoints are. The two endpoints are the smallest and largest size bands on the fitted line.  
  Proposed fix: 用八个金额档（编号 1 到 8）的周转率自然对数拟合一条直线，再根据直线两端的拟合值计算最大额档与最小额档的周转率之比；这个比值是检验所用的统计量。
- **F49** (major, segment 212): “穿过全部八个档的那条线” can imply the line passes through all eight observed rates. It is fitted using all eight bands, which explains how the fitted slope can flatten even as the top rises.  
  Proposed fix: 所以即使最高金额档的周转率上升，用全部八个档的数据拟合的直线仍然更平缓。
- **F50** (major, segment 221): “各时期之间最大值 ÷ 最小值” leaves it unclear whether the extrema are period-specific fitted ratios or individual band turnover rates. The H2 threshold applies to the former.  
  Proposed fix: H2 时期依赖性：先分别估算各时期最大额档与最小额档的周转率之比（将 b1–b8 的 ln 周转率拟合斜率乘以 7 后取 exp），再用这些时期比值中的最大值除以最小值；所得统计量的 95% 区间下界须 ≥ 2。
- **F51** (major, segment 231): “一天之内被再次花费的币” sounds like the same output was spent twice. “次要检查未决” also makes the recorded outcome sound pending rather than inconclusive.  
  Proposed fix: 将“对于一天之内被再次花费的币”改为“对于在同一天内创建并被花费的币”，将“次要检查未决”改为“次要检查无定论”。
- **F52** (critical, segment 232): “对齐到截至十一月的截止日期” can read as if November is the study’s cutoff. For this set of coins, the records can be aligned only through November, not to the December 8 cutoff used elsewhere.  
  Proposed fix: 对于 2026 年，10,000+ BTC 这组币的数据只能对齐到 11 月，无法对齐到本研究的 12 月 8 日截止日，因此本页不报告这组币在 2026 年的花费占比或币龄。
- **F53** (major, segment 234): “在一个区段内创建并再次花费的币” implies the same coin was spent more than once. The timing bias arises when a coin is created and then spent within the same block bin.  
  Proposed fix: 这些记录把每枚币的创建时间定在其 1,000 区块区段的开头，所以在同一区段内创建后就被花费的币，看起来会在存量中停留最长约一周。
- **F54** (major, segment 235): “未决” sounds like the check is awaiting a decision. This is the recorded result class, for which the glossary specifies “无定论”.  
  Proposed fix: <b>次要检查：无定论。</b>
- **F55** (critical, segment 271): “逐个时期缩小” suggests a decline at every step. The English introduces an examination by period; the two measures disagree on the direction of change in the middle period.  
  Proposed fix: 分时期看，差距是怎样缩小的
- **F56** (major, segment 272): “大小差距” can refer to differences in the sizes themselves. “最小币的 54 倍” also leaves the denominator of the ratio unstated.  
  Proposed fix: 把这十二年分成三个时期来看，大额币和小额币的花费频率差距在最后一个时期急剧缩小。根据全部八个金额档估算，最大额币中的比特币被花费的频率，在 2014–19 年约为最小额币中比特币的花费频率的 54 倍；2020–22 年约为 38 倍，2023–25 年约为 6.5 倍。
- **F57** (major, segment 274): “构建核对” does not identify what is being constructed; it can be read as a check on the data build. P009b concerns how transactions are constructed.  
  Proposed fix: 交易构造检查
- **F58** (major, segment 289): “梯度在构建检验后依然存在” makes the result sound like a statement about test sequence. The classification is that the age gradient remains after adjustment for transaction construction. “被花费一侧” also obscures the scope of the check.  
  Proposed fix: 将结果类别改为“事先设定的结果类别：<b>按交易类型构成调整后，币龄梯度仍然存在</b>。”将“这只是被花费一侧”改为“这里仅分析被花费的币”。
- **F59** (major, segment 293): “顶部几个大小放缓” does not say what slowed. “是谁造成了变化” substitutes causal responsibility for the limitation that the breakdown cannot identify who spent or held the bitcoin.  
  Proposed fix: 这项拆分能说明一部分情况：中间几个金额档的周转率下降，主要是因为这些档所含的比特币量增加；最高几个金额档的周转率下降，则主要是因为从这些档花费的比特币量减少。对比的只是两个年份，无法确定变化发生的时间，也无法确定是谁花费或持有这些比特币。因此，这种变化是否反映了持有者个人的行为，仍未确定。
- **F60** (major, segment 302): “最大的币的花费” can mean expenditure by coins. The column refers to the amount of bitcoin spent from the largest size group.  
  Proposed fix: 从最大额币中花费的比特币量
- **F61** (major, segment 305): “最小的币的花费” can mean expenditure by coins, not the amount moved from the smallest size group.  
  Proposed fix: 从最小额币中花费的比特币量
- **F62** (major, segment 309): “金额在固定的比特币档位之间移位” suggests existing coins can change groups when the price moves. The proposed mechanism concerns which band a given dollar amount corresponds to.  
  Proposed fix: 价格变动会使同一美元金额折合成不同的比特币量，因而可能对应不同的固定金额档
- **F63** (major, segment 317): “较富有的主体所持的币周转更快” moves the cited finding from the level of clustered entities to the coins they hold. That distinction matters because the cited study is contrasted with this study’s coin-size analysis.  
  Proposed fix: <a href="https://arxiv.org/abs/2201.13416">Campajola、D'Errico 和 Tessone</a> 在另外四条区块链上发现，在通过聚类识别的实体中，较富有的实体的资金周转率更高。
- **F64** (major, segment 320): “大额币” does not identify Bitcoin in the standalone title.  
  Proposed fix: 比特币大额币在 12 年中的 8 年里被花费（即移动）得最频繁
- **F65** (major, segment 321): “相对于所持有的比特币” does not clearly state the per-bitcoin unit or that the denominator belongs to each size group.  
  Proposed fix: 2014 年至 2025 年各金额档币每年的花费频率，按该档币所含的每比特币计算；颜色越深，花费越频繁
- **F66** (major, segment 322): “相对于持有的比特币” does not express the per-bitcoin scale clearly in standalone alt text. “106.8 次” can consequently read as a raw count.  
  Proposed fix: 比特币的币按金额分组，每列一组，每行一年，涵盖 2014 年至 2025 年，另列 2026 年截至统计日的数据。按各组币所含的比特币量计算，花费频率越高，颜色越深。最大额币（100 比特币及以上）在多数年份颜色最深，2022 年达到峰值，为每年 106.8 次。
- **F67** (major, segment 332): The alt text’s “相对于持有的比特币” leaves the normalization unclear, so the 2022 peak can be read as a count of spending events.  
  Proposed fix: 比特币的币按金额分组，每列一组，每行一年，涵盖 2014 年至 2025 年，另列 2026 年截至统计日的数据。按各组币所含的比特币量计算，花费频率越高，颜色越深。最大额币（100 比特币及以上）在多数年份颜色最深，2022 年达到峰值，为每年 106.8 次。
- **F68** (critical, segment 354): “币中所持价值每年被花费的次数” can be read as a count of spending events. The table reports annual spending relative to the amount of bitcoin in each size group.  
  Proposed fix: 每个金额档一年中被花费的比特币量，相当于该档币所含比特币量的多少倍。
- **F69** (critical, segment 359): “大额币的花费有一半以上” does not say whether the share is of spending events or of the bitcoin amount spent. The finding is about the amount.  
  Proposed fix: 2020–22 年，从比特币大额币中花费的比特币量有一半以上来自超大额币
- **F70** (critical, segment 360): “在大额币全部花费中所占的份额，统计的是币” can read as a share of the number of coins spent. The denominator is the amount of bitcoin spent from large coins.  
  Proposed fix: 从比特币大额币中花费的比特币量，有多少来自超大额币？统计的是币的移动，不是人的行为
- **F71** (critical, segment 361): “贡献了大额币全部花费的一半以上” leaves the share open to interpretation as an event count, and the standalone alt text does not identify Bitcoin.  
  Proposed fix: 三根柱比较三个时期：2020–22 年，从比特币大额币中花费的比特币量有一半以上来自超大额币，另外两个时期的比例低得多。图中统计的是币的移动，不是人的行为。
- **F72** (critical, segment 366): “大额币全部花费的一半以上” does not specify the measured denominator, and the standalone alt text does not identify Bitcoin.  
  Proposed fix: 三根柱比较三个时期：2020–22 年，从比特币大额币中花费的比特币量有一半以上来自超大额币，另外两个时期的比例低得多。图中统计的是币的移动，不是人的行为。
- **F73** (critical, segment 374): “100+ BTC 的币的花费中……占比” can refer to counts. The table compares amounts of bitcoin spent.  
  Proposed fix: 从 100+ BTC 档花费的比特币量中，来自 10,000+ BTC 币的比例
- **F74** (major, segment 380): “其花费和所持有的比特币”“它们自身的持有量” make coins the spenders and holders. “被再次花费的币” can also imply that a single coin is spent twice.  
  Proposed fix: 将开头改为“如果同时扣除从这些币中花费的比特币量和这些币所含的比特币存量”，将记录限制改为“我们的记录也无法为降幅设定下限。部分币创建后几小时内就被花费，而记录的时间精度只有周和月，很难据此确定这些币在存量中占了多少。”
- **F75** (major, segment 383): “大额币每年被花费 44 次” reads like the number of times a coin was spent. The standalone chart title reports a turnover rate per amount of bitcoin.  
  Proposed fix: 按比特币量计算，大额币的年花费频率从 44 次降到 17 次
- **F76** (major, segment 384): “相对于所持有的比特币” leaves the per-bitcoin unit of the chart unclear.  
  Proposed fix: 三个时期中，各金额档的币每年被花费的频率，按该档币所含的每比特币计算
- **F77** (major, segment 385): “每种币的大小……被花费的次数” makes size itself what is spent and does not clearly identify the per-bitcoin scale.  
  Proposed fix: 折线图比较三个时期中比特币各金额档币的年花费频率，按各档币所含的比特币量计算。100 比特币及以上的币：43.7、74.4、16.8。最小额币：0.66、0.65、1.95。各档的频率在 2023–25 年更接近。
- **F78** (major, segment 395): “每种币的大小……被花费的次数” obscures both what was spent and how the rates were normalized.  
  Proposed fix: 折线图比较三个时期中比特币各金额档币的年花费频率，按各档币所含的比特币量计算。100 比特币及以上的币：43.7、74.4、16.8。最小额币：0.66、0.65、1.95。各档的频率在 2023–25 年更接近。
- **F79** (major, segment 404): “拟合差距” does not tell a reader encountering the chart label on its own what the multiples compare.  
  Proposed fix: 根据八个金额档估算，比特币最大额币与最小额币的花费频率之比依次为 54 倍、38 倍和 6.5 倍。
- **F80** (major, segment 405): “各种大小的表现更相似” does not identify the plotted measure, and “刻度上的每一步都是相乘” is not intelligible as an explanation of the scale.  
  Proposed fix: 线条靠拢，表示各金额档的花费频率更接近。刻度按倍数递增，不是每格加上同一个数。
- **F81** (critical, segment 416): “币中所持价值每年被花费的次数” can be read as a count of spending events or as fiat value. It is an annual ratio of bitcoin amounts.  
  Proposed fix: 每个金额档一年中被花费的比特币量，相当于该档币所含比特币量的多少倍。
- **F82** (major, segment 418): “是两件不同的事造成的” invites a causal reading despite the explicit accounting-only limitation. “它们的持有量” makes the smallest coins holders, and “中间档被花费” makes the category, rather than its coins, what was spent.  
  Proposed fix: 开头改为“从账面拆分来看，中间档和最高金额档的周转率下降，主要对应不同的变化。”末尾改为“最小额币的周转率上升，因为从该档花费的比特币量增长得比该档所含的比特币量快。币被花费时的币龄也更长：2023–25 年，中间档的币被花费时平均已存在 39 到 45 天，而 2014–19 年为 10 到 25 天。”
- **F83** (major, segment 422): “大小差距缩小了”“各档之间……靠得近” can suggest that coin amounts or band boundaries changed. The dots show that the spending rates became more similar.  
  Proposed fix: <b>2022 年之后，比特币大额币和小额币的花费频率差距缩小了。</b>每行代表一个金额档，每个点表示该档币在一个时期内被花费的频率。同行的点相距越远，说明该档的频率变化越大。刻度按倍数递增：1、3、10、30、100。2023–25 年（深色点），各档的花费频率比此前接近得多。
- **F84** (critical, segment 423): “结果是其 0.24” leaves the number without an intelligible reference. It is 0.24 times the 2020–22 annual turnover rate, not a percentage or an absolute rate.  
  Proposed fix: 预先设定的检查是：截至 12 月 8 日的数据折算成年率后，是否至多为 2020–22 年水平的一半？结果是当时水平的 0.24 倍。
- **F85** (major, segment 425): “其所持的币移动得更快” changes an entity-level finding into a claim about how fast the coins themselves moved. The point of the cited comparison is that it is about holders rather than coin sizes.  
  Proposed fix: 一项针对另外四条区块链的相关研究（<a href="https://arxiv.org/abs/2201.13416">Campajola、D'Errico 和 Tessone</a>）发现，在根据数据推定的实体中，持币较多的实体的资金周转率更高。
- **F86** (major, segment 426): “币的大小来自所发送的金额加上找零” reads as an arithmetic rule for one coin: payment plus change. The English is compressed here; the earlier explanation distinguishes amounts sent from change outputs.  
  Proposed fix: 币不是纸币：一枚币的金额取决于交易为它分配的金额，可以是发送出去的一笔金额，也可以是退回的找零。币的移动也可能只是所有者在自己的钱包之间转移比特币。
- **F87** (major, segment 428): “包括一阵特大的币在创建后不久就被花费的突增” is machine-like and obscures what surged: the spending of very large coins soon after creation.  
  Proposed fix: 在最大额币最活跃的时期，有一段时间，超大额币在创建后不久就被花费的活动突然增多。
- **F88** (major, segment 461): “梯度在构建检验后依然存在” gives the timing of a check rather than the named result: the age gradient survives adjustment for transaction construction.  
  Proposed fix: 已完成（2026年12月12日）：按交易类型构成调整后，币龄梯度仍然存在
- **F89** (critical, segment 470): “机器可读输出（data/p009c_correction.json）的更正记录” incorrectly identifies the correction file as the test output. The English explicitly separates the correction record from the untouched frozen results.  
  Proposed fix: 分时期检验的机器可读输出另有一份更正记录（data/p009c_correction.json）。这是单独的文件，不是重新运行的结果，也不替代确认结果。更正记录与原样公布的冻结输出（data/p009c_results.json）并列保存；H3 的判定以书面判定规则为准。
- **F90** (major, segment 471): “次要检查未决” suggests the verdict has not yet been issued. The check has a recorded outcome, “无定论”.  
  Proposed fix: 已完成（2026年12月12日，运行之后）：H3 未得到支持，次要检查无定论

## Could not verify

- The rendered charts and page were not supplied, so I could not check the translated text against the plotted marks, visual units, or text visible only in images.
- Linked pages and files were not supplied, so I could not verify exact wording against headings on other pages or determine whether “outputs” in segment 450 is a literal directory name or a prose label.

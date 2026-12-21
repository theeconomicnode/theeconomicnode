# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9cdfbde289a6a0882b1ab3129ceae5742a37425a5ff763c811f16c66e57776a6`; 49002 tokens in, 14390 out; about $0.12.

## Verdict

Only after the fixes below. The translation is generally aligned with the English, but several summaries and chart labels blur the distinction between a turnover rate, a count of coin movements, and spending by people. The statistical-independence claim, the treatment of the correction file, and the other changes to findings and limitations should also be corrected before publication.

## Findings

- **F1** (major, segment 1): “在比特币上，大额币” does not make clear in a standalone title that 大额币 means a separate piece containing a large amount of bitcoin, not a type of currency.  
  Proposed fix: 比特币中，大额币（金额较大的单份比特币）周转更快，但与小额币的差距已缩小
- **F2** (major, segment 2): “在比特币上，币的大小” leaves 币 unexplained in a standalone description, and “差距……降到……倍” does not tell the reader what the multiples compare.  
  Proposed fix: 在比特币的公开记录中，一枚币（单独一份比特币）的金额能否预测它移动的频率？2014–2025 年，大额币的周转快得多，但大额币与小额币的周转率之比已从约 54 倍降至 2023–25 年的 6.5 倍。
- **F3** (major, segment 4): The repeated heading “在比特币上，大额币” leaves 大额币 open to being read as a currency type rather than a piece of bitcoin. Use the same wording as the corrected title.  
  Proposed fix: 比特币中，大额币（金额较大的单份比特币）周转更快，但与小额币的差距已缩小
- **F4** (critical, segment 11): “比特币被移动的频率远高于最小的币” compares a frequency with the smallest coins themselves. The English compares how often the bitcoin in the two groups moved.  
  Proposed fix: <b>2014 至 2025 年，比特币记录中金额最大的一档币所含的比特币，被移动的频率远高于金额最小的一档；但在 2023–25 年，两档的频率差距比 2014–19 年小得多。</b>
- **F5** (critical, segment 14): “这一比值约为我们统计的最小的币……的 39 倍” makes the smallest coins, rather than their corresponding turnover ratio, the comparison base.  
  Proposed fix: 最大档（每枚 100 比特币及以上）的这一比值，约为纳入统计的最小档（每枚不到 0.0001 比特币，比这一档更小的币未计入）对应比值的 39 倍。
- **F6** (major, segment 15): “八种合在一起看” can mean pooling the coins into one group. The English contrasts an estimate using all eight size bands with a direct comparison of the two end bands.  
  Proposed fix: 把八个档位都纳入估算后，最大档与最小档的周转率之比在 2014–19 年约为 54 倍，在 2023–25 年约为 6.5 倍。对中间的 2020–22 年，结论取决于计算方式：用全部八档估算，差距当时已经缩小；只比较最大档与最小档的实际周转率，差距当时反而最大。
- **F7** (major, segment 23): “一笔交易所创建的金额：一次支付，或者退回来的找零” mixes an amount with an act of payment. The point is that the coin's amount can be the payment amount or the change amount.  
  Proposed fix: 而一枚币的大小取决于一笔交易为它生成的金额，可以是支付金额，也可以是退回的找零金额。
- **F8** (critical, segment 24): “2022 年以来” can include 2022, the peak year. The surrounding English identifies the narrower gap as the period after 2022.  
  Proposed fix: 比特币的大额币周转比小额币频繁得多，但 2022 年过后差距缩小了
- **F9** (critical, segment 25): “每年被花费的次数” reads as a literal event count. The plotted measure is the amount moved per year relative to the amount in each band.  
  Proposed fix: 2014–2025 年分三个时期：各金额档每年被花费（转移）的比特币量相当于该档存量的多少倍
- **F10** (major, segment 26): “比特币上币的花费” is hard to parse and can suggest expenditure or the listing of a currency; “每年的周转” does not identify the rate plotted.  
  Proposed fix: 比特币周转率点图：比较三个时期各金额档每年转移的比特币量相当于该档存量的多少倍。2023–25 年，各档的点比以前靠得近得多。
- **F11** (major, segment 36): The duplicate alt text uses the same ambiguous “比特币上币的花费” and does not clearly say what the dots measure.  
  Proposed fix: 比特币周转率点图：比较三个时期各金额档每年转移的比特币量相当于该档存量的多少倍。2023–25 年，各档的点比以前靠得近得多。
- **F12** (major, segment 46): “八种大小彼此靠得……近” says the sizes themselves drew closer. It is the plotted turnover rates that converged; “最醒目的点” also does not identify the dark marks used for the later period.  
  Proposed fix: <b>如何阅读：</b>2023–25 年（颜色最深的点），比特币各金额档的周转率比以前接近得多。每行代表一个金额档，每个点代表一个时期；点越靠右，表示每年转移的比特币量相对于该档存量越大。综合八档拟合得到的最大档与最小档周转率之比，从 2014–19 年的约 54 倍降至 2023–25 年的 6.5 倍。
- **F13** (major, segment 49): “1k–10k sats” is the first occurrence of sats, but the unit is not explained for a general reader.  
  Proposed fix: 1k–10k sats（一 sat 是一亿分之一比特币）
- **F14** (critical, segment 57): “所持价值每年被花费的次数” can be read as a count of spending events or a measure of monetary value in another currency. The table reports annual turnover relative to each band’s bitcoin stock.  
  Proposed fix: 各金额档每年被花费（转移）的比特币量相当于该档存量的多少倍。
- **F15** (critical, segment 60): “各种大小的币彼此靠近” describes coins coming closer together. The finding is that the turnover rates of different size bands converged, not just at the top end.  
  Proposed fix: 2022 年之后，各金额档的周转率彼此更接近了，而且变化不只发生在大额档。三件事同时发生。
- **F16** (critical, segment 62): “最小的币加快了，从每年不到一次变为约两次” can give the impression that individual coins moved about twice a year. This is the turnover rate of the smallest band as a whole.  
  Proposed fix: 最小档的年周转率从不到一次升至约两次。
- **F17** (critical, segment 63): In “100 比特币及以上的币，从……每年 44 次……降到 17 次”, the numbers are attached to the coins rather than the band’s annual rate.  
  Proposed fix: 最大档的周转率也下降了：每枚 100 比特币及以上这一档，从 2014–19 年的每年 44 次、2020–22 年的每年 74 次，降至每年 17 次。
- **F18** (major, segment 65): “大额币移动得像 2023–25 年” does not make clear what was similar. The chart compares turnover rates, not how a transfer was made or how fast it completed.  
  Proposed fix: 2026 年，比特币大额币的周转率接近 2023–25 年，而非 2020–22 年
- **F19** (critical, segment 66): “比特币每年被花费的次数” can be read as a literal count of events. The figure is an annual ratio of amounts for one size band.  
  Proposed fix: 每枚 100 BTC 及以上这一档，每年转移的比特币量相当于该档存量的多少倍（统计的是币，不是人）
- **F20** (major, segment 67): “比特币上币的花费，按币的大小分” suggests spending or multiple plotted size groups; this chart compares periods for a single size band.  
  Proposed fix: 图中每条横线末端的圆点表示每枚 100 BTC 及以上这一档比特币的年周转率：2014–19 年为 43.7，2020–22 年为 74.4，2023–25 年为 16.8，2026 年截至 12 月 8 日为 18.0。2026 年这段数据单独留出，直到检验时才使用。
- **F21** (major, segment 70): The duplicate alt text also introduces the chart as “按币的大小分”, obscuring that it shows one size band across four periods.  
  Proposed fix: 图中每条横线末端的圆点表示每枚 100 BTC 及以上这一档比特币的年周转率：2014–19 年为 43.7，2020–22 年为 74.4，2023–25 年为 16.8，2026 年截至 12 月 8 日为 18.0。2026 年这段数据单独留出，直到检验时才使用。
- **F22** (major, segment 73): “空心点是 2026 年截至 12 月 8 日，按全年放大计算” leaves unclear what was scaled. The dot is an annualized rate calculated from the partial-year observations, not a full-year observation.  
  Proposed fix: <b>如何阅读：</b>每条线的末端表示每枚 100 BTC 及以上这一档在一个时期的年周转率。空心点用 2026 年截至 12 月 8 日的数据折算成年率。这个年率为 18.0，接近 2023–25 年的 16.8，远低于 2020–22 年的 74.4。
- **F23** (major, segment 84): “这一档的币在平均一天里持有的比特币” makes the coins the holders and obscures the denominator, which is the average daily amount of bitcoin contained in the band.  
  Proposed fix: 我们把一年里从这一档的币中花费的比特币加总，再除以这一档的币所含的日均比特币量。2014 到 2025 年平均下来，结果约为每年 45 次周转。
- **F24** (critical, segment 89): “谁持有某一大小档，也无法说明它为何移动” turns a size band into something people hold and that can move. The disclosure is about the identities of people who hold coins in a band and the reasons those coins move.  
  Proposed fix: <b>统计的是币，不是人。</b>我们无法说明谁持有某一金额档里的币，也无法说明这些币为何移动；我们也不试图识别任何人。这一指标计入币的每一次移动，包括同一所有者在自己的钱包之间转移、找零，以及合并多枚币。
- **F25** (major, segment 91): “闪电网络等第二层上的支付完全不出现” introduces both Lightning and 第二层 without explaining them or saying where those payments do not appear. That makes the exclusion hard to understand.  
  Proposed fix: 闪电网络等建在比特币基础网络之上的支付网络所处理的支付，完全不会出现在本研究使用的公开记录中。
- **F26** (critical, segment 107): “不指明任何具体地址、交易或持有者” can mean that these are identified internally but not disclosed. The English answers whether the researchers identify them.  
  Proposed fix: 不会。我们只公布按金额档汇总的每日总量，不识别任何具体地址、交易或持有者。
- **F27** (major, segment 109): “事先固定的代码运行” can attach “事先固定” to the runs. The English says the code used for those runs was fixed in advance.  
  Proposed fix: 不会。公布的数字是运行事先固定的代码得出的。如有修订，将另行发布注明日期的新版本，并保留本版本。
- **F28** (critical, segment 125): “每日创建和花费的输出的数量与价值” can restrict the tabulation to outputs both created and spent that day. The method tabulates creations and spends separately.  
  Proposed fix: 根据第二次完整扫描（区块 0 至 979,414），按金额档（b1 为 1,000–9,999 sats，…，b8 为 100 BTC 及以上），分别汇总每天创建的输出和当天被花费的输出的数量与价值；每一档的存量为自创世区块以来累计创建量减去累计花费量。
- **F29** (critical, segment 128): “未决” replaces the fixed result label “无定论”. Also, “效应要被计入” makes the threshold sound like a rule for including observations rather than a criterion for judging an effect.  
  Proposed fix: 我们的用语：“得到支持”“无定论”和“未得到支持”是每个协议在运行前设定的结果类别。“门槛”指效应必须达到、才算符合判定条件的幅度。
- **F30** (critical, segment 129): “各自独立的 95% 区间” asserts statistical independence. The English says only that each interval has its own 95% level, not that the intervals are independent or jointly have that level.  
  Proposed fix: 未对多重检验作校正；95% 只适用于单个区间，不适用于所有区间合在一起。
- **F31** (critical, segment 130): “创建和花费的每个输出” can imply that only outputs with both events in the range were included, which would exclude still-unspent outputs from the reconstructed stock.  
  Proposed fix: 领域：货币结构 · 研究 · 根据区块 0 至 979,414（2026 年 12 月 9 日）中发生的所有输出创建和花费记录重建存量；检验针对 1,000 sats 及以上的档位，覆盖 2014–2025 年，2026 年截至 12 月 8 日的数据单独留出 · 数据来自我们自己的全节点
- **F32** (major, segment 135): “链上显示的情况” introduces 链 as an unexplained term where the text is explaining what an observation measures.  
  Proposed fix: 观察统计比特币链（公开记录交易的区块链）上显示的情况
- **F33** (major, segment 171): “从底部到顶部读出” could mean reading vertical positions on a graph. The endpoints refer to the smallest and largest size bands, and the statistic is their fitted turnover ratio.  
  Proposed fix: 检验采用的是拟合比值：对八个金额档（编号 1 到 8）的周转率取 ln 后拟合一条直线，再根据两端的拟合值求出最大档与最小档的周转率之比。
- **F34** (critical, segment 197): “次要检查未决” does not use the fixed result label for the secondary check; it can sound as though a decision is still pending rather than that the check yielded no resolution.  
  Proposed fix: 按书面判定规则，H3 未得到支持，次要检查无定论。
- **F35** (critical, segment 201): “是否仍然异常（相对于 2014–19 年的比值 ≤ 1.25）” can attach the inequality directly to the meaning of “异常”. The English shorthand does not make that attachment explicit. The fixed outcome label is also “无定论”, not “未决”.  
  Proposed fix: <b>次要检查：无定论。</b>这项检查问的是，去掉最大的币之后，2020–22 年是否仍属异常。预设判定条件为 2020–22 年与 2014–19 年的周转率之比 ≤ 1.25。去掉这些币后，2020–22 年的周转率至少为 39.3，没有有限的上界；2014–19 年的周转率为 49.4–57.0。
- **F36** (critical, segment 264): “梯度在构建检验后依然存在” describes when the gradient persisted, rather than what it persisted after adjusting for. The pre-set result is about transaction construction.  
  Proposed fix: 事先固定的结果类别：<b>按交易构建方式调整后，梯度仍然存在</b>。
- **F37** (major, segment 266): “找零作为一枚新币退回” omits “any” and can suggest that there is always change. “每一档……持有” also makes the band a holder rather than describing the bitcoin it contains.  
  Proposed fix: 每枚币由一笔交易创建，并被后来的一笔交易整体用掉；如有找零，就以一枚新币退回给发送者。……一枚币永远不会换档。因此，把自第一个区块以来各档创建的币所含的比特币量加总，再减去已花费的币所含的比特币量，就能算出每档每天的比特币存量。
- **F38** (critical, segment 267): “该档一年中花费了其平均持有量的十倍” makes the band a spender. Ten is a ratio of bitcoin moved to average stock, not expenditure by the band or its holders.  
  Proposed fix: 我们用某个金额档一年中被花费的比特币量，除以该档的日均比特币存量。研究者称之为<b><dfn>周转率</dfn></b>。周转率为 10，意味着该档一年中被花费的比特币量相当于其日均存量的十倍。这并不意味着每枚币移动了十次：每枚币最多只会被花费一次，而且许多币从未移动。
- **F39** (critical, segment 271): “2022 年之前” excludes 2022. The chart and accompanying English include 2022, when the largest band reached its peak.  
  Proposed fix: 截至 2022 年，比特币大额币的周转最活跃
- **F40** (critical, segment 272): “每年被花费的次数” describes a count rather than the annualized turnover ratio shown by color.  
  Proposed fix: 各金额档每年转移的比特币量相当于该档存量的多少倍；颜色越深，周转率越高
- **F41** (major, segment 273): “比特币上币的花费” can be read as expenditure, and “颜色越深越快” does not tell a standalone reader whether color denotes transfer speed or turnover.  
  Proposed fix: 比特币八个金额档的年周转率热力图，涵盖 2014 至 2025 年及 2026 年截至 12 月 8 日的数据（折算成年率）。颜色越深，周转率越高。每枚 100 BTC 及以上的一档在 12 个完整年份中有 8 年位居第一，且从未低于第三。自 2020 年起，中间档（0.01 至 1 BTC）的颜色变浅，最小的几档略微变深。100+ BTC 档的周转率在 2022 年达到 106.8 的峰值，自 2023 年起为 12.7 至 19.1。
- **F42** (major, segment 283): The duplicate alt text has the same ambiguity in “比特币上币的花费” and “颜色越深越快”.  
  Proposed fix: 比特币八个金额档的年周转率热力图，涵盖 2014 至 2025 年及 2026 年截至 12 月 8 日的数据（折算成年率）。颜色越深，周转率越高。每枚 100 BTC 及以上的一档在 12 个完整年份中有 8 年位居第一，且从未低于第三。自 2020 年起，中间档（0.01 至 1 BTC）的颜色变浅，最小的几档略微变深。100+ BTC 档的周转率在 2022 年达到 106.8 的峰值，自 2023 年起为 12.7 至 19.1。
- **F43** (critical, segment 305): “所持价值每年被花费的次数” makes a flow-to-stock ratio read as a literal event count.  
  Proposed fix: 各金额档每年被花费（转移）的比特币量相当于该档存量的多少倍。
- **F44** (critical, segment 308): “逐个时期缩小” implies that the gap shrank from each period to the next. The English heading introduces a period-by-period account; the direct largest-to-smallest comparison first rose.  
  Proposed fix: 分时期看，差距是怎样缩小的
- **F45** (critical, segment 310): “最小的币……从每年不到一次加快到约两次” and “最大的币……降到每年 17 次” attach annual turnover multiples to the coins themselves.  
  Proposed fix: 最小档（每枚 1,000 至 10,000 sats）的年周转率从不到一次升至约两次。最大档（每枚 100 BTC 及以上）的年周转率则从 2014–19 年的 44 次、2020–22 年的 74 次降至 17 次。
- **F46** (critical, segment 313): “100+ BTC 的币的花费中，一半以上” does not make clear that the denominator is the amount of bitcoin moved, not the number of moves or payments.  
  Proposed fix: 2020–22 年，从 100+ BTC 币中转移的比特币量，逾半来自 10,000+ BTC 币
- **F47** (critical, segment 314): “币的花费中……的占比” leaves open whether the chart counts spending events or measures the quantity of bitcoin moved.  
  Proposed fix: 币是一份份比特币，不是人。从 100+ BTC 的币中被花费（转移）的比特币总量里，有多少比例来自 10,000+ BTC 的币？
- **F48** (critical, segment 315): “全部花费中……的占比” leaves the percentage base unclear in standalone alt text. The percentages are shares of the bitcoin amount moved.  
  Proposed fix: 柱形图显示，从 100+ BTC 的币中转移的比特币总量里，来自每枚 10,000 BTC 及以上的币的比例：2014–19 年为 5%，2020–22 年为 54%，2023–25 年为 14%。这些币被转移时的平均币龄依次为 31 天、0.7 天和 19 天。
- **F49** (critical, segment 320): The duplicate alt text also leaves the denominator of the percentages unclear in “全部花费中……的占比”.  
  Proposed fix: 柱形图显示，从 100+ BTC 的币中转移的比特币总量里，来自每枚 10,000 BTC 及以上的币的比例：2014–19 年为 5%，2020–22 年为 54%，2023–25 年为 14%。这些币被转移时的平均币龄依次为 31 天、0.7 天和 19 天。
- **F50** (critical, segment 328): “币的花费中……的占比” does not distinguish a share of bitcoin moved from a share of spending events.  
  Proposed fix: 从 100+ BTC 的币中转移的比特币总量里，来自 10,000+ BTC 的币的比例
- **F51** (critical, segment 334): “其花费和所持有的比特币” makes coins spenders and holders. The final clause substitutes an unconfirmed hypothetical drop for the English limit on attributing at least half the rate to those coins.  
  Proposed fix: 从计算中剔除这些币时，同时扣除从它们转移的比特币量和它们所含的比特币存量。这样算来，2020–22 年每枚 100 BTC 及以上这一档的周转率最多下降 47%，从 74 降至不低于 39。我们事先规定，降幅须达到一半或更多，才能说这个活跃时期依赖于这些币；这个门槛没有达到。现有记录也无法为降幅设定下限：有些币在几小时内就再次被花费，而记录只按周和按月标注时间，很难据此确定这批币的存量。因此，尽管该档被转移的比特币有一半以上来自这些币，数据仍不足以认定该时期的周转率有至少一半可归因于它们。
- **F52** (critical, segment 337): “移动速度更接近” suggests the speed of individual transfers. The finding is that the turnover rates of large and small coins were closer.  
  Proposed fix: 2023–25 年，比特币大额币与小额币的周转率更接近
- **F53** (critical, segment 338): “每年被花费的次数” can be mistaken for an event count rather than the size band’s rate relative to stock.  
  Proposed fix: 比较三个时期各金额档每年转移的比特币量相当于该档存量的多少倍
- **F54** (major, segment 339): “比特币上币的花费” and “拟合的顶底差距” leave standalone readers without a clear subject or referent for the fitted comparison.  
  Proposed fix: 折线图用对数刻度比较三个时期比特币各金额档的周转率。每枚 100 BTC 及以上的一档依次为 43.7、74.4、16.8，最小档依次为 0.66、0.65、1.95。各线在 2023–25 年明显靠拢；用全部档位拟合得到的最大档与最小档周转率之比依次为 54 倍、38 倍和 6.5 倍。
- **F55** (major, segment 349): The duplicate alt text also uses “比特币上币的花费” and the unexplained label “顶底差距”.  
  Proposed fix: 折线图用对数刻度比较三个时期比特币各金额档的周转率。每枚 100 BTC 及以上的一档依次为 43.7、74.4、16.8，最小档依次为 0.66、0.65、1.95。各线在 2023–25 年明显靠拢；用全部档位拟合得到的最大档与最小档周转率之比依次为 54 倍、38 倍和 6.5 倍。
- **F56** (critical, segment 370): “所持价值每年被花费的次数” makes the annualized flow-to-stock measure sound like a count of events.  
  Proposed fix: 各金额档每年被花费（转移）的比特币量相当于该档存量的多少倍。
- **F57** (critical, segment 372): “是两件不同的事造成的” frames the accounting breakdown as a causal finding, even though the English explicitly says it is not an explanation of why. “最小的币加快” likewise leaves the rate implicit.  
  Proposed fix: 从账面分解看，中间档和最大档周转率的下降主要对应不同的变化。……最小档的周转率上升，是因为从该档转移的比特币量增长得比该档存量快。
- **F58** (major, segment 376): “大小差距缩小了” can suggest that coin amounts converged, and “该档……被花费的频率” treats the band as something that is spent. The notes should name the Bitcoin turnover rate being plotted.  
  Proposed fix: <b>2022 年之后，比特币大额币与小额币的周转率差距缩小了。</b>每行代表一个金额档，每个点表示该档在一个时期的周转率。同一行的点相距越远，表示该档的周转率变化越大。刻度按倍数递增：1、3、10、30、100。2023–25 年（深色点），各档的周转率比以前接近得多。
- **F59** (critical, segment 377): “100 BTC 及以上的币每年被花费的次数” can describe a literal number of moves per coin rather than the annual turnover rate for the band.  
  Proposed fix: <b>2026 年，比特币大额币的周转率接近 2023–25 年，而非 2020–22 年。</b>每条线的末端表示每枚 100 BTC 及以上这一档在一个时期的年周转率。空心点是用 2026 年截至 12 月 8 日的数据折算出的年率；检验方案固定时，我们还没有查看这一年的数据。事先设定的检查是看这个年率是否降至 2020–22 年水平的一半或以下。
- **F60** (major, segment 380): “价格变化可能使相关金额落入不同的档位” can suggest that a fixed bitcoin amount crosses fixed bitcoin band boundaries. The table identifies the comparison as a given dollar amount.  
  Proposed fix: 钱包默认的选币和找零方式、批量处理、合并（把许多小额币合成一枚），以及价格变化，也都可能造成这种变化。价格变动可能使同一美元金额折算成不同数量的比特币，从而落入不同的固定金额档。
- **F61** (critical, segment 384): “它会改变什么” reads as an expected effect. The English asks what would change if the proposed explanation were correct.  
  Proposed fix: 如果这一解释成立，会改变什么？
- **F62** (major, segment 390): “最大的币的花费” makes the coins sound like spenders and does not distinguish the measured bitcoin flow from purchases.  
  Proposed fix: 从最大档的币中转移的比特币量
- **F63** (major, segment 393): “最小的币的花费” has the same ambiguity between measured bitcoin flow and expenditure by the coins.  
  Proposed fix: 从最小档的币中转移的比特币量
- **F64** (major, segment 397): “使金额在固定的比特币档位之间移位” sounds as though a fixed BTC amount moves across fixed BTC boundaries. The affected quantity is the BTC equivalent of a given dollar amount.  
  Proposed fix: 价格变动使同一美元金额对应的比特币量落入不同的固定金额档
- **F65** (critical, segment 404): “持币量较大的实体” can mean entities holding a greater amount of bitcoin. The English says entities holding more coins, a count. It also says the entities moved those coins, rather than merely reporting that the coins moved.  
  Proposed fix: 一项针对另外四条区块链的相关研究（<a href="https://arxiv.org/abs/2201.13416">Campajola、D'Errico 和 Tessone</a>）发现，在根据数据推定的实体中，持有币的枚数较多的实体转移所持币的速度更快。
- **F66** (critical, segment 405): “它的大小来自所发送的金额加上找零” says one coin contains the payment amount plus the change. The other definitions make clear that a particular coin can represent either amount.  
  Proposed fix: 币不是纸币：一枚币的大小由交易为它生成的金额决定，可以是支付金额，也可以是找零金额；一枚币移动，也可能只是所有者在自己的钱包之间转移它。
- **F67** (major, segment 409): “闪电网络等第二层上的支付完全不出现” does not identify where those payments are absent, and 第二层 is unexplained in the full limitations list.  
  Proposed fix: 闪电网络等建在比特币基础网络之上的支付网络所处理的支付，完全不会出现在本研究使用的公开记录中。
- **F68** (critical, segment 410): “抬高被快速再花费的币的周转率” can be read as a higher rate for individual coins. The bias operates on the aggregate rate because those coins contribute to the numerator but not the day-end stock.  
  Proposed fix: <b>两种方向相反的作用。</b>同一天内创建并被花费的币计入花费量，却从不计入日终存量，因此这类快速再次被花费的币会抬高所在档的周转率。丢失或长期不动的币仍计入存量，因此会压低周转率。
- **F69** (critical, segment 433): “梯度在构建检验后依然存在” makes a temporal claim about the test. The result is that the gradient persisted after adjustment for transaction construction.  
  Proposed fix: 已完成（2026 年 12 月 12 日）：按交易构建方式调整后，梯度仍然存在
- **F70** (critical, segment 442): Placing “（data/p009c_correction.json）” immediately after “机器可读输出” identifies the correction file as the original output. It is the separate correction record; the unchanged output is data/p009c_results.json.  
  Proposed fix: 分时期检验机器可读输出的更正记录（data/p009c_correction.json）是单独的文件，不是重新运行的产物，也不是用来替代原结果的确认结果。原封不动的冻结输出（data/p009c_results.json）与更正记录一同公布；H3 按书面判定规则判定。
- **F71** (critical, segment 443): “次要检查未决” does not use the fixed result label for the secondary check.  
  Proposed fix: 已完成（2026 年 12 月 12 日，运行之后）：H3 未得到支持；次要检查无定论

## Could not verify

- The destination pages were not supplied, so I could not check the official Chinese title of the related study in segment 112 or the matching destination headings and measure names in segments 422 and 451–453.
- The rendered charts and their placement were not supplied, so I could not verify which duplicate chart texts appear on each surface or whether the replacement wording fits in the images.
- Segment 201 does not explicitly say which outcome the ≤ 1.25 condition denotes. The proposed wording preserves the threshold without assigning it to an outcome.
- The wording “plus change” in segment 405 is ambiguous in isolation. The proposed fix follows the explanation in segments 23 and 266 that a coin can represent the sent amount or the change amount.

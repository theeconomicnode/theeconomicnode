# Translation review: /zh/media-kit/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d99678624f81e16a97c4cc3e82cda682ea407df39e981e5b0dd9893946e315c6`; 35627 tokens in, 19558 out; about $0.13.

## Verdict

Only after the fixes below. Several linked study titles are missing the required Chinese translation, and several findings and chart descriptions misstate what was measured: fees assigned to coins versus fees borne by owners, recorded timestamps versus actual block arrivals, and round amounts versus whole currency units. Some qualifications and number references also need correction before publication.

## Findings

- **F1** (major, segment 2): “限定条件” makes the qualifications sound like conditions for the findings to apply, rather than caveats readers need when interpreting them.  
  Proposed fix: 供记者和作者参考：我们关于比特币经济的主要发现及其解读时需注意的限定、可免费使用的图表、如何注明来源和引用我们的研究，以及媒体联系方式。
- **F2** (major, segment 12): “On Bitcoin, small coins carry far more fees than value” is left in English without the required bracketed Chinese title. This is also the page’s first use of “coin,” which needs a gloss.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [在比特币网络中，分摊给小额币的手续费份额远高于这类币所含比特币的份额（币指单独记录的一份比特币）]</a>
- **F3** (critical, segment 15): “归入不足 0.01 比特币的币的手续费份额” obscures what was assigned to what; “它们在比特币中所占份额” does not clearly identify the denominator as the total amount of bitcoin.  
  Proposed fix: 在 2018–25 年间接受检验的五个年份中，比特币网络上，分摊给所含数额不足 0.01 比特币的币的手续费占全部手续费的份额，约为这类币所含比特币占比特币总量份额的 60 至 140 倍。
- **F4** (critical, segment 16): “归入不足 0.01 比特币的币的手续费份额” obscures the fee allocation, and “在比特币中所占份额” does not clearly identify the share of the total amount of bitcoin.  
  Proposed fix: <b>发现。</b>在 2018–25 年间接受检验的五个年份中，比特币网络上，分摊给所含数额不足 0.01 比特币的币的手续费占全部手续费的份额，约为这类币所含比特币占比特币总量份额的 60 至 140 倍。
- **F5** (critical, segment 19): “币……承担了” makes the coins bear the fees. The chart concerns fees assigned to coins, not who bore the fees.  
  Proposed fix: 在比特币网络中，从 2015 年到 2026 年 12 月 20 日，所含数额不足 0.01 比特币的币在各年占比特币总量的比例都不到百分之零点五，但分摊给这类币的手续费约占全部手续费的 12% 至 57%。这里说的是币，不是币的所有者。
- **F6** (critical, segment 20): “币……承担了” turns an allocation of fees into a claim about who bore them.  
  Proposed fix: 在比特币网络中，从 2015 年到 2026 年 12 月 20 日，所含数额不足 0.01 比特币的币在各年占比特币总量的比例都不到百分之零点五，但分摊给这类币的手续费约占全部手续费的 12% 至 57%。这里说的是币，不是币的所有者。
- **F7** (critical, segment 22): “承担” implies that the coins bore the fees, and “它们所含的全部比特币的份额” blurs the distinction between the bitcoin in those coins and the total amount of bitcoin used as the denominator.  
  Proposed fix: 从 2015 年到 2026 年 12 月 20 日，逐年比较两项比例：分摊给所含数额不足 0.01 比特币的币的手续费占比特币网络全部手续费的比例，以及这类币所含比特币占比特币总量的比例。在每笔手续费中，金额较大的币分摊到的份额较大。这里说的是币，不是币的所有者。
- **F8** (critical, segment 23): “承担” implies that coins bore the fees, and “它们所含的全部比特币的份额” does not identify the total amount of bitcoin as the denominator.  
  Proposed fix: 从 2015 年到 2026 年 12 月 20 日，逐年比较两项比例：分摊给所含数额不足 0.01 比特币的币的手续费占比特币网络全部手续费的比例，以及这类币所含比特币占比特币总量的比例。在每笔手续费中，金额较大的币分摊到的份额较大。这里说的是币，不是币的所有者。
- **F9** (major, segment 32): “Do bigger Bitcoin coins have locks with more keys?” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [在比特币网络中，金额较大的币，其锁会列出更多密钥吗？]</a>
- **F10** (major, segment 34): “中等币” reads like a type of coin instead of a group defined by the amount of bitcoin in each coin.  
  Proposed fix: 四倍：中等金额的币与极小额币相比
- **F11** (major, segment 35): The first use of “花费” lacks the required movement gloss, and “其中一些可能被隐藏了” does not clearly refer to the locks.  
  Proposed fix: 在 2017–25 年的比特币网络上，在单独被花费的币中（花费指转移，不一定是支付），中等金额的币显示出列有多个密钥的锁的频率，是极小额币的四倍多；有些这类锁可能不可见。
- **F12** (major, segment 36): “其中一些可能被隐藏了” can refer to the coins or keys rather than the locks. The finding also needs to make clear that “花费” refers to movement, not necessarily payment.  
  Proposed fix: <b>发现。</b>在 2017–25 年的比特币网络上，在单独被花费的币中（花费指转移，不一定是支付），中等金额的币显示出列有多个密钥的锁的频率，是极小额币的四倍多；有些这类锁可能不可见。
- **F13** (major, segment 37): “一枚币的大小不是任何人的财富” obscures the limitation: the amount in a coin does not tell us how wealthy anyone is.  
  Proposed fix: <b>它没有显示什么。</b>一枚币的金额不能说明任何人的财富，也不能用它的锁来衡量这枚币当时有多安全。
- **F14** (critical, segment 40): “中等大小的币出现的频率” reads as the frequency with which the coins appeared, rather than how often their locks showed several keys. “其中一些” also leaves the object of “隐藏” unclear.  
  Proposed fix: 在比特币网络中，极小额币很少显示出列有多个密钥的锁。2017 年至 2025 年，中等金额的币显示出这类锁的频率是极小额币的四倍多。一种较新的格式可能使有些这类锁不可见。
- **F15** (major, segment 46): “After an hour, was bitcoin spent more often than usual?” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual? [一小时后，比特币被花费的情况比平常更常见吗？]</a>
- **F16** (major, segment 48): “每 100 个中” presents the figures as a subset of 100 countable objects. The English gives a rate per 100 without naming the denominator in this label.  
  Proposed fix: 按每 100 计：26 → 4
- **F17** (major, segment 49): “到账” suggests a credit to someone’s account, and “这一凸起” leaves a standalone reader to guess that it means the number of coins above the expected count.  
  Proposed fix: 从 2015 年起的四年里，在比特币记录中出现约一小时后被花费的币，其枚数比预期多；到 2025 年，超出预期的部分只剩下一小部分。
- **F18** (major, segment 50): “到账” adds an account-crediting implication, while “这一凸起” obscures the excess over the expected coin count.  
  Proposed fix: <b>发现。</b>从 2015 年起的四年里，在比特币记录中出现约一小时后被花费的币，其枚数比预期多；到 2025 年，超出预期的部分只剩下一小部分。
- **F19** (critical, segment 51): “现在等待得更少” can mean that people wait on fewer occasions. The limitation concerns whether anyone now waits for a shorter time.  
  Proposed fix: <b>它没有显示什么。</b>比特币记录里能看到的是币，不是人。因此，这一发现不能说明是否有人曾等过一小时，也不能说明是否有人现在等的时间更短。
- **F20** (major, segment 53): “到账” suggests an account credit, and “比刚好之前或之后多得多” does not clearly anchor the comparison to the one-hour mark in this standalone alt text.  
  Proposed fix: 2015 年至 2025 年，每年一根柱。柱子高，表示在比特币记录中出现满一小时时被花费的币，比在略早或略晚于一小时时被花费的币多得多。前四根柱很高，最后三根很矮，说明这一差异已基本消失。
- **F21** (major, segment 54): “到账” implies an account credit where the source describes when the coin appeared in the Bitcoin record.  
  Proposed fix: 2015 年至 2018 年，在比特币记录中出现约一小时后被花费的币，比在略早或略晚于这一时点被花费的币多。几年后，这一差异已基本消失。
- **F22** (critical, segment 56): “比特币的花费……上升” can be read as an increase in spending value or expenditure, not a rise in the number of coins moved around the one-hour mark. “到账” also suggests an account credit.  
  Proposed fix: 过去，币在比特币记录中出现满一小时时，被花费的枚数会增多。逐月折线显示，这一增幅从 2015 年起逐渐缩小，最后几乎消失。虚线标出 2018 年 11 月，此后增幅大多较低。
- **F23** (critical, segment 57): “额外花费” sounds like extra expenditure rather than an excess count of coins moved. “拟合得最好的单次下降出现在” also blurs the distinction between a change point estimated by a model and a directly observed drop.  
  Proposed fix: 按月看，2015 年至 2026 年，在比特币记录中出现后过了六至七个区块才被花费的币，其枚数超出预期的部分逐渐减少。若用一次阶跃式下降来拟合，最符合数据的下降时点是 2018 年 11 月。
- **F24** (major, segment 63): “Do Bitcoin amounts match round dollar figures, like $50?” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50? [比特币金额换算成美元后，会恰好落在 $50 这样的整额档位上吗？]</a>
- **F25** (critical, segment 65): “整数美元金额” implies any whole-dollar amount, not round figures such as $50. “上下相邻金额所能给出的” also obscures that nearby amounts supply the expected count.  
  Proposed fix: 我们发现，美元的整额特征很明显：在不足 10,000 美元的比特币金额中，每 100 笔里，落在 $50 这类美元整额档位上的笔数，比根据略高和略低的相邻金额估算的多约 2.7 笔。
- **F26** (critical, segment 66): “整数美元金额” and “整数欧元、日元、英镑和人民币金额” change the comparison from round figures to all whole-unit amounts.  
  Proposed fix: <b>发现。</b>2020 年以来，不足 10,000 美元的比特币金额落在美元整额档位上的次数，多于落在相邻金额上的次数；落在欧元、日元、英镑和人民币整额档位上的情况则少见得多。
- **F27** (critical, segment 69): “整数美元金额” changes the category being counted. “意味着完全没有多出” also needs to identify the yen and pound as the two results it describes.  
  Proposed fix: 柱状图，2023 年至 2026 年 11 月。每 100 笔中，落在美元整额档位上的金额比根据相邻金额估算的多 2.57 笔；欧元多 0.19 笔，人民币多 0.15 笔（差值太小，无法确定）。日元为 −0.01 笔，英镑为 −0.09 笔，两者均无超额。仅统计不足 10,000 美元的比特币金额。
- **F28** (critical, segment 70): “美元多出的整数金额约为欧元的 13 倍” can mean that the monetary amount is 13 times as large. The ratio is between excess counts at round figures, not money values or counts at all whole-unit amounts.  
  Proposed fix: 2023 年以来，在比特币金额中，落在美元整额档位上的笔数超出预期的部分，约为欧元相应超额笔数的 13 倍；日元和英镑的整额档位则完全没有超额。
- **F29** (critical, segment 72): “整数美元” changes the category counted, and “每种大小的每 100 笔” obscures that the rate is calculated separately within each amount range.  
  Proposed fix: 柱状图，2020 年至 2026 年 11 月。按金额区间统计：每 100 笔比特币金额中，落在美元整额档位上的笔数比仅凭偶然预计的多多少。不足 $3,000：2.81；$3,000 至 $10,000：1.06；$10,000 至 $30,000：1.18；$30,000 或以上：0.04。
- **F30** (critical, segment 73): “多出的整数美元金额” changes the group to whole-dollar values and makes it unclear that 97% refers to the excess count of observations.  
  Proposed fix: 在比特币金额中，落在美元整额档位上且超出预期的笔数，大多来自小额金额：其中 97% 不足 $3,000。
- **F31** (critical, segment 75): “整数美元” and “整数欧元” suggest all whole-unit amounts. “每 100 笔为 1.9 至 3.2” reads as the observed count rather than the excess above zero plotted in the chart.  
  Proposed fix: 图表按年显示 2020 年至 2026 年 11 月不足 10,000 美元的比特币金额。美元整额档位的超额笔数每年都明显高于零，每 100 笔多出 1.9 至 3.2 笔。欧元整额档位的超额笔数一直低于 0.4 笔，2020 年至 2022 年的估计不够稳定，不能作为可靠依据。
- **F32** (critical, segment 76): “偏向整数美元金额” changes round figures into whole-dollar figures and makes the observed frequency comparison less explicit.  
  Proposed fix: 2020 年以来的每一年，不足 10,000 美元的比特币金额落在美元整额档位上的次数，都比落在相邻金额上的次数多；欧元整额档位的超出幅度则小得多。
- **F33** (major, segment 78): “偶然会给出什么” leaves out what the numbers count, and “英镑低于它” gives “它” no clear referent in the standalone alt text.  
  Proposed fix: 比特币金额点图，2023 年至 2026 年 11 月。用十六种虚构货币估计单凭偶然会多出多少笔整额金额：每 100 笔最多多出 0.06 笔。欧元多出 0.19 笔，远高于这个上限。人民币和日元都在偶然所能产生的范围内；英镑低于这一范围。
- **F34** (critical, segment 79): “处于整数欧元金额的金额高于……货币” compares monetary amounts with currencies. The comparison is between their results on the same test of excess observations at round figures.  
  Proposed fix: 对比特币链（即比特币区块链）上的金额采用同一检验时，欧元整额档位的超额幅度高于全部 16 种虚构货币；人民币、日元和英镑的整额档位则没有超过全部虚构货币。
- **F35** (major, segment 85): “Bitcoin&#x27;s miners could slow it down together. Did they?” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [比特币矿工可以联手放慢出块速度。他们这么做了吗？]</a>
- **F36** (critical, segment 88): “最后一天……在其趋势的 2% 以内” makes the day itself the quantity compared, and “减去……同样比较” does not explain that the mid-period deviation is subtracted before assessing the last-day deviation.  
  Proposed fix: 这项激励为矿工所共有，每两周出现一次。但在 2009 年 12 月以来符合条件的 470 个周期中，扣除用同样方法算出的周期中段偏差后，重置前最后一天相对趋势的平均偏差，在两半数据中都不超过 2%（一半为 −0.8%，另一半为 +1.6%）。
- **F37** (critical, segment 89): “区块时间或区块上所写的时间” can name the same thing twice. The finding distinguishes the intervals between blocks from the times written on them. “足以产生影响” also suggests a causal effect rather than a pattern large enough to matter.  
  Proposed fix: <b>发现。</b>在比特币的 235 个两周周期中，从全网平均数据看，无论是出块间隔，还是区块上记载的时间，都没有呈现幅度大到具有实际意义的规律。
- **F38** (major, segment 92): “区块（比特币的成批支付）……变慢” can sound like payments took longer to process. The measured slowdown was in block production.  
  Proposed fix: 每个两周周期快结束时，比特币生成区块（一批批支付记录）的速度略有放缓：平均而言，第 14 天比平常慢 1.4%，是 14 天中最慢的一天。虚线只用来帮助读者判断幅度。
- **F39** (major, segment 93): “区块……比平常慢” does not clearly say what slowed, and can be read as a change in processing time for individual blocks.  
  Proposed fix: 在接受检验的周期中取平均，比特币在两周周期最后一天的出块速度比平常慢 1.4%。5% 的虚线仅供判断幅度。
- **F40** (critical, segment 95): “2012 年之前” excludes 2012, which “up to 2012” includes. “其时间平均晚了” also makes a later block arrival a plausible reading, whereas the measured value is the time written on the block.  
  Proposed fix: 柱状图。每个两周周期最后一个区块所记载的时间平均偏晚：截至 2012 年为 35 秒，2013 年至 2017 年为 73 秒，2018 年至 2021 年为 32 秒，2022 年至 2026 年为 131 秒。600 秒处的虚线表示偏移达到多大才具有实际意义。每根柱都远低于这条线。
- **F41** (critical, segment 96): “区块，平均晚了” reports a late block rather than a late recorded time. “没有影响” strengthens “Too small to matter” into a claim of no effect.  
  Proposed fix: 每根柱代表一组年份。一个区块是一批支付记录；每个两周周期最后一个区块上记载的时间平均偏晚 32 至 131 秒，幅度小到不具有实际意义。
- **F42** (major, segment 102): “Bitcoin sometimes ran slow. Did its fees go up when it did?” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [比特币有时出块较慢，那时手续费也更高吗？]</a>
- **F43** (major, segment 104): “区块变慢 10%” does not identify the rate that was 10% lower: the rate at which blocks arrived.  
  Proposed fix: 2016 年至 2024 年，比特币出块速度慢 10% 时，典型手续费费率（中位数）约高 36%，范围为 21% 至 46%。
- **F44** (major, segment 105): “区块变慢” can mean a slowdown in processing individual blocks, rather than blocks arriving less frequently.  
  Proposed fix: <b>发现。</b>2016 年至 2024 年，比特币出块较慢时，手续费也较高，其中最低档的手续费涨幅最大。
- **F45** (critical, segment 106): “扣留空间” does not tell the reader what miners might leave unused. “这些总数” can be read as raw counts rather than the aggregate figures that might hide one group’s behavior.  
  Proposed fix: <b>它没有显示什么。</b>我们无法表明没有矿工刻意留出区块空间不用。如果有一群矿工这样做，汇总数据也可能看不出来。
- **F46** (critical, segment 109): “每天少 10%” could refer to fewer transactions rather than fewer blocks, since the preceding sentence names both.  
  Proposed fix: 比特币大约每十分钟添加一批交易（一个区块）。每天生成的区块少 10% 时，每单位区块空间的典型手续费约高 36%。
- **F47** (critical, segment 111): “周期越慢” can refer to the length of the period. Dots farther right represent periods with fewer blocks produced per day.  
  Proposed fix: 在比特币每天生成的区块（一批批交易）较少的 124 个两周周期中，有 78 个周期的每单位区块空间典型手续费上升。点越靠右，表示那个周期每天生成的区块越少。
- **F48** (critical, segment 114): “两周周期远高于和远低于这一数字” compares periods with a block count. The quantities above and below 144 are the daily block counts within those periods.  
  Proposed fix: 比特币规则的目标是稳定在每天 144 个区块（一批批交易）。折线显示，实际的两周周期中，每日出块数有时远高于这一目标，有时远低于这一目标。
- **F49** (critical, segment 115): “两周周期曾远高于和远低于这一数字” fails to identify the quantity compared with 144: the number of blocks per day.  
  Proposed fix: 比特币规则的目标是稳定在每天 144 批交易（即 144 个区块），但在实际的两周周期中，每日出块数有时远高于目标，有时远低于目标。
- **F50** (major, segment 121): “In 2014–25, big coins were spent more, but less so lately” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [2014–25 年，比特币网络中的大额币被花费得更频繁，但近来差距缩小了]</a>
- **F51** (major, segment 123): “用一条线贯穿全部八种大小” can be read as drawing a line through eight points rather than fitting one line using all eight amount groups.  
  Proposed fix: 用全部八个金额组的数据拟合一条线后，按相同的比特币数额比较，金额最大的币中所含比特币被花费的频率，2014–19 年约为最小一组的 54 倍，2020–22 年为 38 倍，2023–25 年为 6.5 倍。
- **F52** (major, segment 127): “最大的比特币币” is hard to parse, and “两种计数方式在那里不一致” leaves the standalone reader to infer that the two methods gave differing results for 2020–22.  
  Proposed fix: 两组柱形比较两个时期：按相同的比特币数额计算，金额最大的币被花费的频率在 2014–19 年约为金额最小的币的 54 倍，2023–25 年为 6.5 倍。计算使用了全部八个金额组。未列出 2020–22 年，因为两种计数方式在这段时间得出的结果不一致。
- **F53** (critical, segment 130): “每种币的大小一列” can suggest different currencies rather than amount groups, and “106.8 倍” implies a multiplier against an unspecified comparison group rather than the peak frequency per amount of bitcoin.  
  Proposed fix: 热力图：2014 年至 2025 年每年一行，另有 2026 年已有数据的一行；每个币的金额组各占一列。颜色越深，表示按相同的比特币数额计算，被花费的次数越多。金额最大的币（所含数额为 100 比特币或以上）在大多数年份颜色最深，2022 年达到峰值 106.8 次。
- **F54** (critical, segment 131): “被花费得较少／较多” can describe the amount spent or the count of coins, rather than how often coins in each group were spent.  
  Proposed fix: 在比特币网络中，所含数额为 100 比特币或以上的币，在大多数年份被花费得最频繁。2022 年之后，中等金额的币被花费的频率降低，金额最小的币被花费的频率则升高。
- **F55** (major, segment 133): “大额币和小额币要接近得多” does not say what moved closer together. In a standalone chart description, this can sound like the coin amounts converged.  
  Proposed fix: 点图显示三个时期内，八个金额组的币每年被花费的次数。到 2023–25 年，大额币和小额币被花费的频率已接近得多。
- **F56** (major, segment 134): “币是尚未花费的比特币” does not identify a coin as one separate piece, and “被花费的速率” can suggest how quickly a move happened rather than how often.  
  Proposed fix: 一枚币是一份单独记录、尚未被花费的比特币。对比八个金额组可见，到 2023–25 年，大额币和小额币被花费的频率已接近得多。这里统计的是币，不是人。
- **F57** (critical, segment 137): “越来越少” and “越来越多” imply steady trends. The English compares endpoints over twelve years; it does not say the change was monotonic.  
  Proposed fix: 在比特币网络中，按相同的比特币数额计算，十二年间，金额最大的币被花费的频率从每年 44 次降到 17 次，而金额最小的币在期末被花费得比期初更频繁。
- **F58** (major, segment 139): “大额币全部花费” reads as expenditure by the coins. The chart concerns coins moved on Bitcoin, not expenditures made by people.  
  Proposed fix: 三列分别代表三个时期。2020–22 年，在大额币的全部花费（转移）中，金额最大的一组占一半以上；在另外两个时期，该组所占份额小得多。这里统计的是币，不是人。
- **F59** (major, segment 140): “币是尚未花费的比特币” misses the separate-piece distinction, and “大额币花费” can be read as a claim about expenditure.  
  Proposed fix: 一枚币是一份单独记录、尚未被花费的比特币。2020–22 年，在大额币的全部花费（转移）中，金额最大的一组占一半以上；这一组的币在创建后不到一天就被花费。这里统计的是币，不是人。
- **F60** (major, segment 149): “Is bitcoin spent more or less than it used to be?” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [与过去相比，比特币被花费得更多了，还是更少了？]</a>
- **F61** (critical, segment 152): “每五或六枚币每年多一次花费” drops “about.” The first use of “sats” also lacks the required definition.  
  Proposed fix: 小额币被花费得更频繁：2023–25 年，所含数额从 1,000 sats（每 sat 是一个比特币的一亿分之一）到不足 0.01 BTC 的币，比 2013–16 年已存在同样长时间的币更常被花费：每五或六枚币每年约多一次花费（平均每枚币每年 +0.18 次，范围为 +0.10 至 +0.28 次）。
- **F62** (major, segment 153): “小额比特币币” is hard to parse, and “总体上被花费的比特币更少” does not clearly contrast the amount of bitcoin with the frequency measured per coin.  
  Proposed fix: <b>发现。</b>近来，比特币网络中的小额币比 2013–16 年已存在同样长时间的币更常被花费，尽管被花费的比特币总量更少；原因尚未弄清。
- **F63** (critical, segment 157): “被花费得……更多” can refer to a larger count or amount, whereas the finding compares the frequency for coins of the same age. “四岁币” also obscures the meaning in a standalone caption.  
  Proposed fix: 比较已存在同样长时间的币，例如都已存在四年的币。所含数额不足一个比特币百分之一的币，现在比 2013–16 年已存在四年的同类币更常被花费。
- **F64** (critical, segment 162): “有近 100 个在一年内被花费” can be read as nearly 100 distinct coins spent out of 100. The figures compare the amount of bitcoin moved in a year with the total amount in existence.  
  Proposed fix: 2012 年至 2026 年的折线图，曲线整体下降。以当时每 100 个比特币的总量为基准，2016–17 年一年内被花费的比特币数额接近 100 个，2023–25 年约为 67 个。未被花费时间较长的币解释了部分下降。这里统计的是币，不是人。
- **F65** (critical, segment 165): “跳升十倍” is ambiguous between increasing by ten times and becoming ten times as large. “被花费的价值份额” also leaves the quantity being divided unclear.  
  Proposed fix: 折线图比较三个时期，按币此前未被花费的时间长短分组，显示各组所含比特币中一年内被花费的比例。相邻两条网格线中，较高的刻度值是较低刻度值的十倍。此前四至八年未被花费的币：2013–16 年每年约为 2%，2022–25 年为 22%。
- **F66** (major, segment 172): “Is anything priced in bitcoin, or is it all dollars?” is missing the required bracketed Chinese title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars? [有没有东西用比特币标价，还是都用美元标价？]</a>
- **F67** (critical, segment 174): “取整到 1,000 sats” implies that amounts were rounded, or rounded to that one value. The statistic is the share of observed amounts at round steps spaced 1,000 sats apart.  
  Proposed fix: 比以前少了：金额落在以 1,000 sats 为间隔的整额档位上的年度比例，2015–19 年平均为 21.5%，2022–26 年平均为 6.7%。
- **F68** (critical, segment 175): “以比特币计……是整数” implies whole bitcoins. The English uses “whole-dollar” for the dollar amounts but only “round” for the bitcoin amounts.  
  Proposed fix: <b>发现。</b>2025 年，价值不足 $100 的小额币，其金额常常是整数美元；按比特币计，落在整额档位上的情况也同样常见。
- **F69** (critical, segment 176): “没有……显示……是以美元还是以比特币标价的” can mean the study cannot distinguish which of the two currencies was used. The source says it does not establish pricing in either one.  
  Proposed fix: <b>它没有显示什么。</b>这里没有任何结果能表明商品或服务以美元标价，也没有任何结果能表明它们以比特币标价。
- **F70** (critical, segment 178): “整数比特币金额” says the observations were whole bitcoins, not amounts at round bitcoin steps. “整数美元金额” likewise substitutes whole-dollar values for the source’s round-dollar category.  
  Proposed fix: 三条折线，2014 年至 2026 年（2026 年为部分数据）。落在比特币整额档位的金额过去很常见，占 31% 至 37%，现在很少见，占 0.9% 至 2.5%。落在美元整额档位的比例几乎没有变化，保持在 1.7% 至 5.1% 之间。
- **F71** (major, segment 179): “整齐的美元数值” and “较粗／较细的比特币步长” leave a standalone reader to guess what was compared. The comparison is between the shares of amounts landing on round values at different spacings.  
  Proposed fix: 在最近一个完整年份，落在美元整额档位的金额占比，高于落在间隔较大的比特币整额档位的占比，却低于落在间隔较小的比特币整额档位的占比。标题中的年度平均值采用的是间隔较小的比特币档位。
- **F72** (critical, segment 181): “以十美元的比特币步长计为 2.0%” and “以一美元的步长计为 5.6%” do not say what the percentages measure. They are shares landing at round bitcoin amounts, using bitcoin intervals corresponding to ten dollars or one dollar.  
  Proposed fix: 2025 年柱状图，按金额区间比较三项比例：落在美元整额档位上的比例，以及按相当于十美元和一美元的比特币数额分别设置档位时，落在比特币整额档位上的比例。不足 $100：3.9%、2.0%、5.6%；$100 至 $10,000：3.0%、5.8%、8.4%；超过 $10,000：0.4%、10.9%、12.2%。
- **F73** (critical, segment 182): “整数比特币金额” means amounts in whole bitcoins, not round bitcoin amounts. “整数美元金额” also substitutes whole-dollar amounts for round values.  
  Proposed fix: 在大额支付中，落在比特币整额档位上的金额占比高得多。只有在小额币中，落在美元整额档位上的金额占比才领先。
- **F74** (critical, segment 184): “以十美元的比特币步长计为 1.9%” leaves it unclear that 1.9% is the share of observed amounts landing on round bitcoin values at that spacing.  
  Proposed fix: 2025 年不足 $100 的金额柱状图，按当天价格变动幅度分组。以下依次为落在美元整额档位上的比例、以及用相当于十美元的比特币数额作为档位间隔时落在比特币整额档位上的比例：变动不足 2% 的日子为 5.5% 和 1.9%；2% 至 4% 为 4.1% 和 2.1%；4% 至 8% 为 2.0% 和 2.1%；超过 8% 为 1.2% 和 2.8%。
- **F75** (critical, segment 185): “整数美元金额” substitutes any whole-dollar amount for the round-dollar category whose shares were 5.5% and 1.2%.  
  Proposed fix: 当天比特币价格几乎不变时，有 5.5% 的金额落在美元整额档位上；价格变动最大的一组日子里，这一比例为 1.2%。
- **F76** (critical, segment 187): “在所有日子里都胜过美元” says the comparison held on every individual day. “All days” is the sample with all days included, as distinguished from the calm-days sample. “整齐的美元数值” also obscures which amounts are counted.  
  Proposed fix: 2018 年至 2026 年的年度柱状图（2026 年为部分数据）：每 100 枚小额币中，落在美元整额档位上的枚数，比落在间隔较大的比特币整额档位上的枚数多多少。美元整额档位在 2021、2022、2025 和 2026 年领先。把 2025 年所有日子合在一起统计时，间隔较小的比特币整额档位占比高于美元整额档位。
- **F77** (critical, segment 188): “在所有日子里都” turns a pooled comparison into a day-by-day finding. “美元价签” can also suggest observed prices for goods rather than amounts matching round dollar values.  
  Proposed fix: 在最近一个完整年份，把所有日子合在一起统计时，落在间隔较小的比特币整额档位上的金额占比，高于落在美元整额档位上的占比。无论统计所有日子，还是只统计价格波动较小的日子，美元整额档位的占比仍高于间隔较大的比特币整额档位。
- **F78** (major, segment 198): “把研究归功于” sounds like assigning praise rather than an instruction to identify the research source in material that is republished.  
  Proposed fix: 请注明研究来源为 <b>The Economic Node</b>，并链接到所报道的那项研究，不要只链接到我们的首页。写一行如下的来源说明即可：
- **F79** (major, segment 201): “请使用……质疑我们的研究” does not clearly tell readers to submit their objection through the linked page so that the response can be published.  
  Proposed fix: 如果你认为某项发现有误，请通过<a href="/challenge/">质疑我们的研究</a>页面提出，以便公开发表答复。每一项更正都列在<a href="/corrections/">更正页面</a>上。
- **F80** (major, segment 204): “没有东西可卖” suggests a lack of anything available to sell, not the disclosure that the project does not sell the products it studies. “编辑上独立” also leaves the nature of the independence unclear.  
  Proposed fix: <b>我们不销售产品。</b>我们不出售所研究的金融、交易、托管或分析产品，也没有代币。项目由我们自行出资，编辑决定独立作出：见我们的<a href="/independence/">独立性政策</a>和<a href="/about/">关于</a>页面。
- **F81** (critical, segment 205): “以汇总的方式工作” sounds like a description of the workflow. It does not clearly disclose that the research uses public Bitcoin records in aggregate.  
  Proposed fix: <b>有日期的记录。</b>我们使用比特币公开记录的汇总数据，比较比特币历史上的不同时期。没有发现结果的研究也会发表，并说明哪些情况可以排除、哪些不能。每一项更正都有记录。
- **F82** (major, segment 206): “让改变其解读的局限保持在视线之内” is a literal rendering that obscures the promise to make limitations that affect interpretation visible. “人工编辑” is less clear than stating that a person approves each publication.  
  Proposed fix: <b>为好奇的读者而写。</b>每项研究都以一个通俗的问题和一句话概括的发现开头，同时交代会影响这一发现解读的局限。每项内容发布前都由人类编辑批准。
- **F83** (critical, segment 207): “哪些计划在运行之前还有比特币时间戳” makes it unclear whether the timestamp predates the test or the running of the plan. The disclosure is specifically about which plans were timestamped before their tests ran.  
  Proposed fix: <b>容易核查。</b>每项研究的检验计划都在检验开始前写好。<a href="/methods/timestamps/">我们计划的日期记录</a>列明，哪些计划还在相应检验开始前加盖了比特币时间戳。我们公开汇总数据和可重新计算每项结果的代码。我们不提供市场信号，不是传统的链上分析公司，也不提供投资建议。

## Could not verify

- The destination pages’ exact Chinese headings for “What it doesn't show” and “Embed this chart” were not supplied, so exact cross-page label matching could not be checked.
- Segment 48 does not identify what the denominator of 100 represents. The proposed fix preserves the rate without guessing the denominator.
- The supplied segments do not define every spacing or tolerance used to classify amounts as round. The fixes do not assume that every whole currency unit qualifies or add numerical cutoffs absent from the source.

## Minimal-diff review, 2026-12-28

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 30, 83, 86, 87, 90, 92, 95, 121, 122, 125, 126, 128, 129, 131, 132, 170, 173, 174, 176, 179, 180, 183, 192, 195, 196, 198, 199, 201, 202, 204, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several translations obscure what the charts compare, and some change the reading of a finding or limitation. The most consequential fixes concern the fee model, the basis for comparing round amounts, and the distinction between a count of coins and an amount of bitcoin.

- **F84** (major, segment 12): “新的比特币签名，会比小额币本身的价值更贵吗？” sounds as if the signature itself has a purchase price. The comparison is between the fee to move a coin using the new signature and the value the coin contains. “小额币” also loses “tiny,” and the link to the project's own study must retain its exact English title.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [采用新的比特币签名时，转移极小额币的手续费会超过这些币本身的价值吗？]</a>
- **F85** (major, segment 15): “手续费价格” can be read as a fixed fee amount rather than a fixed fee rate. “最轻的新签名” and “全都极小” leave unclear that signature size refers to block space and coin size refers to the amount of bitcoin in each coin.  
  Proposed fix: 在采用单一固定手续费费率的模型中，若使用占用区块空间最少的新签名，比特币中近一半的币（按枚数计）的转移手续费会超过各自所含比特币的价值。这些币全是极小额币。
- **F86** (major, segment 16): “固定手续费价格” can suggest a fixed fee amount, while “最轻的新签名” and “全都极小” leave both kinds of size unexplained in the standalone finding.  
  Proposed fix: <b>发现。</b> 在采用单一固定手续费费率的模型中，若使用占用区块空间最少的新签名，比特币中近一半的币（按枚数计）的转移手续费会超过各自所含比特币的价值。这些币全是极小额币。
- **F87** (critical, segment 17): “它没有显示什么。” can mean that the study did not show much or did not show anything. It does not clearly put the three specific limitations that follow under the negation.  
  Proposed fix: <b>这项研究没有说明的事项。</b> 人们会怎么做、这些币归谁所有，或手续费会如何变化。
- **F88** (major, segment 19): “固定手续费价格” does not clearly identify the fixed rate, and “会至少等于” makes the inclusive threshold harder to read. The fees are for moving the coins, and they may equal or exceed the value in each coin.  
  Proposed fix: 六种新签名类型的柱状图。在手续费费率固定的模型中，46% 至 67% 的币，其转移手续费会等于或超过各自所含比特币的价值。这些币所含的比特币很少。
- **F89** (major, segment 20): “比特币有这一占比的币” obscures what the share counts, and “固定手续费价格” can be mistaken for a fixed fee amount. The caption compares the share of coins whose transfer fees would exceed the value they contain.  
  Proposed fix: 在手续费费率固定的情况下，图中所示比例的币，其转移手续费会超过各自所含比特币的价值。各柱比较不同的新签名类型。
- **F90** (major, segment 22): “手续费占比” leaves its denominator implicit, and “最重的类型” does not tell a standalone reader what makes that signature type heavy. “固定手续费价格” also blurs the distinction between a fee rate and a fee amount.  
  Proposed fix: 七种签名类型的柱状图。在采用单一固定手续费费率的模型中，以记录中的一笔典型小额金额为例，手续费占该金额的比例为：已在使用的最新签名类型为 3%，ML-DSA 为 23%，占用区块空间最多的签名类型为 96%。
- **F91** (major, segment 23): “同一固定手续费价格” can be read as giving all seven types the same fee. The model fixes the rate; the fee as a share of the reference amount is what varies.  
  Proposed fix: 在采用单一固定手续费费率的模型中，图表比较七种签名类型下，一笔标准比特币交易的手续费占一笔典型小额金额（约 11 美元）的比例。
- **F92** (critical, segment 86): “以邻近金额估算预期笔数……比预期多” recasts the reported comparison with nearby amounts as a comparison with an estimated expected count. The alt text should state the comparison the English makes.  
  Proposed fix: 条形图，2023 年至 2026 年 11 月。每 100 笔金额中，美元整额比相邻金额多出现 2.57 笔，欧元多 0.19 笔，人民币多 0.15 笔（不视为规律：其 16 个虚构汇率中，有 3 个得出的结果达到了这一水平）。日元为 −0.01 笔，英镑为 −0.09 笔，两者均未发现整额多出的现象。仅限低于 10,000 美元的比特币金额。
- **F93** (critical, segment 92): “比偶然预期多” and “超出偶然预期” add a chance-based benchmark the English does not claim. The alt text reports where the plotted excess lies relative to zero.  
  Proposed fix: 图表按年显示 2020 年至 2026 年 11 月期间低于 10,000 美元的比特币金额。美元整额的折线每年都明显高于零，每 100 笔金额多出 1.9 至 3.2 笔。欧元整额的折线始终低于每 100 笔多出 0.4 笔的水平；2020 年至 2022 年的欧元数据点无法解读，因为该方法会使这几年的欧元结果失真。
- **F94** (critical, segment 95): “未能超过各自的虚构汇率，英镑则低于其虚构汇率” compares the observed results with the exchange rates themselves. The comparison is with results produced using those rates. The yuan and yen did not clear all their comparison results; the wording should not suggest that they cleared none.  
  Proposed fix: 点图显示 2023 年至 2026 年 11 月低于 10,000 美元的比特币金额。作为检验，每种货币都用 16 个虚构汇率重新测试。欧元每 100 笔多出 0.19 笔，高于用其全部 16 个虚构汇率得出的结果。人民币和日元各自的实际结果未能超过各自全部虚构汇率下的结果，英镑的实际结果则低于用其虚构汇率得出的结果。
- **F95** (major, segment 126): “每单位空间” leaves the denominator of the fee measure unclear in a standalone caption. It is a unit of space in a Bitcoin block, not an unspecified unit of space.  
  Proposed fix: 2016 年至 2024 年，当比特币每天新增的区块（成批的交易）比前一个周期少 10% 时，按我们的估计，每单位区块空间的典型手续费约高 36%。
- **F96** (major, segment 128): “周期越慢” can suggest that the two-week period itself takes longer. The dots indicate a slower pace of block production. “每单位空间” also leaves the fee denominator unnamed.  
  Proposed fix: 2016 年至 2024 年，在比特币每天产生的区块（成批的交易）较少的 124 个两周周期中，有 78 个周期每单位区块空间的典型手续费上升。点越靠右，表示该周期产生区块的速度越慢。
- **F97** (critical, segment 129): “当……较少时，在 124 个两周周期中的 78 个里” leaves it unclear whether all 124 periods had fewer blocks per day. The 124 are specifically the periods with fewer blocks per day; the fee measure rose in 78 of those.  
  Proposed fix: 2016 年至 2024 年，在比特币每天产生的交易批次（区块）较少的 124 个两周周期中，有 78 个周期每单位区块空间的典型手续费上升。
- **F98** (critical, segment 131): “真实两周周期远高于和远低于这一数字” compares the periods themselves with a target of 144 blocks per day. The line compares the actual daily block count in each two-week period with that target.  
  Proposed fix: 比特币的规则以每天稳定产生 144 个区块（成批的交易）为目标。折线显示，2016 年至 2024 年，有些两周周期的日均区块数远高于这一目标，有些则远低于这一目标。
- **F99** (critical, segment 132): “真实两周周期曾远高于和远低于这一数字” assigns the comparison with 144 to the periods, not to the daily number of blocks within them.  
  Proposed fix: 比特币的规则以每天稳定产生 144 个交易批次（区块）为目标，但在 2016 年至 2024 年的实际运行中，有些两周周期的日均区块数远高于这一目标，有些则远低于这一目标。
- **F100** (critical, segment 170): After a comparison of spending frequency, “已经存在的比特币被花费得更少” can be read as another frequency claim. The second result concerns how much of the bitcoin already in existence was spent.  
  Proposed fix: <b>发现。</b>2023–25 年，小额币被花费的频率高于 2013–16 年同龄的币，而当时已存在的比特币中，被花费的份额更小；原因尚未弄清。
- **F101** (major, segment 173): “不足 0.01 比特币的币从 2018 年起高于零” makes the coins, rather than the difference in spending frequency, the thing above zero. “每年 +0.18” should retain the unit of spending events per coin per year.  
  Proposed fix: 折线图，2014 年至 2026 年，按币的大小显示每枚币每年被花费的次数与 2013–16 年同龄币相比相差多少。对不足 0.01 比特币的币，这一差值从 2018 年起为正，2023–25 年约为每枚每年多 0.18 次；较大的币的差值在 2017 年达到峰值，从 2022 年起接近零或低于零。
- **F102** (critical, segment 179): “每 100 个中的 99 个……约为 63 个” reads as counts of individual coins and leaves the second denominator implicit. Both values are amounts spent per 100 units of already-existing bitcoin, with some bitcoin spent more than once.  
  Proposed fix: 折线图，2012 年至 2026 年，呈下降趋势。以当时已存在的比特币量为基准，2016–17 年每 100 份比特币对应的一年内花费量约为 99 份，2023–25 年约为 63 份。其中一部分比特币在同一年内被花费了不止一次。币龄较长的币可能是下降的部分原因。
- **F103** (major, segment 192): “在一种步长下” and “在更细的步长下” leave a standalone reader guessing what changes. Only the unit used to identify round bitcoin amounts changes, not the rule for dollar amounts.  
  Proposed fix: <b>发现。</b>2025 年，用较大的比特币金额单位来认定整额（即该单位的整数倍）时，按美元计为整额的金额更常见；换用更小的比特币金额单位后，按比特币计为整额的金额反而更常见。
- **F104** (major, segment 195): “比特币步长” does not explain how the chart decides whether an amount is round. “先为……后为……” also leaves readers to infer that the second pair refers to 2014 and 2025, not the full chart's 2014–2026 span.  
  Proposed fix: 三条折线显示 2014 年至 2026 年小额金额中整额所占的比例（2026 年仅含部分时段的数据）。按比特币计，以较大单位 0.0001 比特币的整数倍为整额：2014 年为 30.5%，2025 年为 2.0%；以较小单位 0.00001 比特币的整数倍为整额：2014 年为 37.5%，2025 年为 5.6%。按美元计，2025 年为 3.9%，始终在 1.7% 至 5.1% 之间。
- **F105** (major, segment 196): “整齐的美元数值胜过较大的比特币步长” makes it sound as if values are being compared with a step size. The comparison is between the proportions classified as round.  
  Proposed fix: 2025 年，按美元计为整额的比例，高于以较大比特币金额单位的整数倍为整额时的比例，但低于以较小单位的整数倍为整额时的比例。标题中的年度平均值采用较小的比特币金额单位。
- **F106** (major, segment 198): “以较粗的比特币步长……计为 2.0%” and its finer-step counterpart do not tell a standalone reader what the step is used for. These are shares of amounts that are exact multiples of the specified bitcoin unit.  
  Proposed fix: 2025 年的柱状图，按金额大小划分。低于 100 美元的金额中，按美元计为整额的占 3.9%，恰好是较大单位 0.0001 比特币整数倍的占 2.0%，恰好是较小单位 0.00001 比特币整数倍的占 5.6%。100 美元至 10,000 美元：依次为 3.0%、5.8%、8.4%。超过 10,000 美元：依次为 0.4%、10.9%、12.2%。
- **F107** (major, segment 199): “整额比特币金额” and “整额美元金额” can read as two sets of amounts originally denominated in different currencies. The comparison classifies the same amounts in bitcoin and in dollars, and the unexplained “较细的步长” obscures what changes.  
  Proposed fix: 2025 年，在大额金额中，按比特币计为整额的比例远高于按美元计为整额的比例。美元整额只在小额金额中更常见；如果改用更小的比特币金额单位，把它的整数倍算作整额，那么在小额金额中也是比特币整额更常见。
- **F108** (major, segment 201): “比特币按 0.0001 的步长计算” does not tell a standalone reader whether the amounts were rounded or tested for being round. The chart counts exact multiples of 0.0001 bitcoin as round.  
  Proposed fix: 柱状图按当天比特币价格的变动幅度对 2025 年的小额金额（低于 100 美元）分组。在价格变动最小的日子，5.5% 按美元计为整额，1.9% 按比特币计为整额；在价格变动最大的日子，分别为 1.2% 和 2.8%。按比特币计，以 0.0001 比特币的整数倍为整额。
- **F109** (major, segment 204): “整额美元金额比整额比特币金额更常见” can sound like a comparison of separate dollar and bitcoin records. “按 0.0001 的步长计算” does not explain the rule used to classify the same amounts as round in bitcoin.  
  Proposed fix: 2018 年至 2026 年 12 月 8 日的逐年柱状图。柱高于零，表示按美元计为整额的金额比按比特币计为整额的更常见。2025 年和 2026 年的柱高于零；如果只看价格波动较小的日子，2020 年至 2022 年的柱也高于零。按比特币计，以 0.0001 比特币的整数倍为整额。
- **F110** (critical, segment 205): “无论是在所有日子还是在平静的日子” can be read as a day-by-day claim. The finding compares two groups: all days pooled and calm days pooled. The finer bitcoin unit reverses the result for the all-days group.  
  Proposed fix: 2025 年，无论把所有日子合在一起看，还是只看价格波动较小的日子，按美元计为整额的小额金额都比按比特币计为整额的多。若改用更小的比特币金额单位，把它的整数倍算作整额，则在所有日子合计时，按比特币计为整额的小额金额更多。

## Minimal-diff review, 2026-12-28

Segments [13, 17, 19, 20, 22, 23, 50, 56, 57, 64, 65, 73, 74, 81, 86, 92, 95, 103, 109, 110, 112, 113, 120, 126, 128, 129, 131, 132, 139, 140, 145, 147, 148, 154, 157, 160, 167, 170, 173, 179, 190, 196, 198, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The changed segments need to distinguish coin counts, bitcoin amounts and spending frequencies, and several standalone chart texts need to name what is measured more clearly.

- **F111** (major, segment 19): “手续费费率固定” switches terminology for the same “fixed fee price” used in segment 16. In standalone alt text, “费率” can be read as a percentage of the coin’s value rather than the fee per unit of block space.  
  Proposed fix: 柱状图比较六种新签名类型。在每单位区块空间的手续费固定的模型中，按签名类型不同，有 46% 至 67% 的币在转移时所需的手续费会等于或超过各自所含的比特币数额。这些币所含的比特币很少。
- **F112** (major, segment 20): “图中所示比例的币” drops “Bitcoin’s,” leaving the standalone caption without its subject. “手续费费率固定” also leaves unclear what the fixed fee is charged per unit of.  
  Proposed fix: 在每单位区块空间的手续费固定的情况下，图中所示比例的比特币链上币在转移时所需的手续费会超过各自所含的比特币数额。各柱比较不同的新签名类型。
- **F113** (major, segment 22): “单一固定手续费费率” does not tell a standalone reader what is held fixed. It can be confused with the three percentages that follow, which are fees as shares of the recorded amount, not fees per unit of block space.  
  Proposed fix: 七种签名类型的柱状图。在每单位区块空间采用同一固定手续费的模型中，手续费占一笔典型的小额记录金额的比例分别为：目前使用的最新签名类型为 3%，ML-DSA 为 23%，占用区块空间最多的签名类型为 96%。
- **F114** (major, segment 23): “单一固定手续费费率” can be read as a fixed percentage of the approximately $11 amount. The model holds the fee per unit of block space fixed, and the chart measures the fee as a share of that amount.  
  Proposed fix: 在每单位区块空间采用同一固定手续费的模型中，图表比较七种签名类型下，一笔标准比特币交易的手续费占典型小额金额（约 11 美元）的比例。
- **F115** (major, segment 56): “比特币币” is malformed, and “出现指明多个密钥的锁” does not clearly tell a standalone reader that the chart counts coins whose recorded locking condition lists several keys.  
  Proposed fix: 三个时期各有两根柱。在比特币上单独被花费的币中，记录里可见列出多个密钥的锁定条件的比例，极小额币分别为 5.0%、4.1% 和 0.5%，中等金额的币分别为 21.0%、23.7% 和 11.1%。最后一个时期可能有一些锁定条件未显示在记录中。
- **F116** (critical, segment 57): “中等大小的币出现的频率是其四倍多” makes the fourfold comparison about how often mid-sized coins appeared, rather than how often their records showed a lock listing several keys.  
  Proposed fix: 2017 年至 2025 年，在比特币上单独被花费的币中，极小额币的记录很少显示列出多个密钥的锁定条件；中等金额的币显示这类条件的频率是极小额币的四倍多。较新的格式可能会隐藏其中一些锁定条件。
- **F117** (major, segment 73): “币到账” implies credit to an account, and “比特币的花费” can read as monetary expenditure. The English describes recorded activity on Bitcoin, without establishing that anyone received a payment.  
  Proposed fix: 一条折线，逐月显示 2015 年至 2026 年的数据。早些年，币在比特币链上出现约一小时后，被花费的情况明显增多。折线随时间下降，到 2026 年，这一增幅只剩下一小部分。虚线标出 2018 年 11 月。
- **F118** (major, segment 74): “币到账……比特币花费” suggests account credits and expenditure rather than activity recorded on Bitcoin. “把各月分成两个水平” also obscures that the date divides the monthly data into two stretches, each fitted at its own level.  
  Proposed fix: 在比特币链上，币出现约一小时后被花费的情况曾明显增多；到 2026 年，这一增幅比 2015 年小得多。虚线标出 2018 年 11 月：以这时为界将逐月数据分成前后两段，各用一个水平来拟合，效果最好。
- **F119** (major, segment 109): “区块……比平常慢” leaves a standalone reader to guess what was slower. The 1.4% refers to how quickly blocks were produced, not how quickly their transactions were processed.  
  Proposed fix: 在所检验的两周周期中取平均，比特币区块（成批的交易）在第 14 天产生得比平常慢 1.4%，这一天是 14 天中区块产生最慢的一天。虚线只用于帮助判断幅度。
- **F120** (major, segment 110): “比特币的区块比平常慢” does not identify block production as what slowed, so the standalone caption can be read as a statement about how slowly transactions were processed.  
  Proposed fix: 在所检验的两周周期的最后一天，比特币产生区块的速度平均比平常慢 1.4%。标在 5% 处的虚线用作幅度参照。
- **F121** (major, segment 112): “虚线显示什么会有影响” leaves the purpose of the reference line unclear and suggests an unspecified effect. The line shows how large a timestamp difference would matter.  
  Proposed fix: 600 秒处的虚线标出多大的时间偏差才有实际意义。
- **F122** (critical, segment 147): “106.8 倍” makes the 2022 peak a multiple of an unspecified benchmark. In this heatmap, it is a spending frequency normalized by the amount of bitcoin held, not a comparison with another size group. “每种币的大小一列” can also be read as referring to different currencies.  
  Proposed fix: 热力图：2014 年至 2025 年每年一行，另有一行显示 2026 年截至 12 月 8 日的数据；每列对应一档币的金额。颜色越深，表示按所含比特币数额计算，被花费的频率越高。单枚含至少 100 比特币的币在大多数年份颜色最深，2022 年达到峰值，折合每年 106.8 次。
- **F123** (critical, segment 148): “被花费得较少” and “被花费得较多” can mean that less or more bitcoin was spent. The English reports changes in spending frequency, not in the amount spent.  
  Proposed fix: 2014 年至 2025 年的 12 年中，有 8 年是单枚含至少 100 比特币的币被花费得最频繁。从 2020 年起，中等金额的币被花费的频率变低；2023–25 年，所考察的最低金额组的币被花费的频率变高。
- **F124** (critical, segment 157): “10,000 比特币及以上的币占 2020–22 年所花费比特币的一半以上” can be read as a share of all bitcoin spent in those years. The denominator is only the amount spent from coins containing at least 100 bitcoin, and the numerator is an amount of bitcoin, not a count of coins.  
  Proposed fix: 2020–22 年，单枚含至少 100 比特币的币被花费时涉及的比特币数额，有一半以上来自单枚含至少 10,000 比特币的币。后者平均在创建后不到一天就被花费。
- **F125** (critical, segment 170): “被花费的份额更小” reads as a smaller fraction of distinct existing bitcoin being moved. The measure compares the amount spent with the amount already in existence and can count the same bitcoin more than once.  
  Proposed fix: <b>发现。</b>2023–25 年，小额币被花费的频率高于 2013–16 年币龄相同的币，但以当时已存在的比特币数额为基准，花费量较低；原因尚未弄清。
- **F126** (critical, segment 179): “可能是下降的部分原因” casts older coins as a possible cause of the decline. “May explain part” leaves open whether they simply account for part of the measured decline without causing it.  
  Proposed fix: 币龄较长的币可能解释部分降幅。

## Minimal-diff review, 2026-12-28

Segments [12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 29, 30, 35, 49, 50, 52, 53, 55, 56, 57, 63, 64, 65, 69, 73, 74, 80, 81, 82, 83, 85, 86, 87, 89, 90, 92, 93, 95, 96, 102, 103, 108, 109, 110, 112, 113, 119, 120, 121, 122, 124, 125, 126, 128, 129, 131, 132, 138, 139, 140, 143, 145, 147, 148, 154, 157, 160, 166, 167, 169, 170, 172, 173, 174, 176, 179, 180, 183, 189, 190, 192, 193, 194, 195, 196, 198, 199, 201, 202, 204, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.09.

Only after the fixes below. One study’s link adds a different study’s finding, and several passages obscure what was measured, what was compared, or what the stated numbers mean.

- **F127** (major, segment 12): “新的比特币签名……更贵” makes the signature itself sound as though it has a purchase price. The question is whether the fee to move a tiny coin would exceed the bitcoin it contains. The linked citation also drops the English title required by the glossary.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [如果采用新的比特币签名，转移极小额币（币指一份单独的比特币）所需的手续费，会超过这些币各自所含的比特币数额吗？]
- **F128** (major, segment 15): “固定手续费价格” can be read as a fixed total fee, not a fixed fee rate. “全都极小” does not say that the coins are small by the amount of bitcoin they contain, and “所含的价值” leaves the basis of the comparison vague.  
  Proposed fix: 在手续费费率固定的模型中，如果采用占用区块空间最少的新签名，比特币网络上近一半的币（每枚都只含极少量比特币），其转移手续费会超过各自所含的比特币数额。
- **F129** (major, segment 16): “固定手续费价格” can be mistaken for a fixed total fee. “全都极小” and “所含的价值” obscure that the coins are classified by the bitcoin they contain and that this amount is what the fee is compared with.  
  Proposed fix: <b>发现。</b> 在手续费费率固定的模型中，如果采用占用区块空间最少的新签名，比特币网络上近一半的币（每枚都只含极少量比特币），其转移手续费会超过各自所含的比特币数额。
- **F130** (critical, segment 18): The bracketed claim beginning “在比特币上，分摊给小额币” is absent from the English and belongs to a different study. Its placement attributes that finding to the new-signature study.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">阅读研究</a><a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/press.md">复用包</a><a href="/data/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/facts.json">事实文件</a><a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/materials/#data">数据</a>
- **F131** (major, segment 20): “图中所示比例的币” drops “Bitcoin’s.” The caption no longer identifies the network when read on its own.  
  Proposed fix: 在手续费费率固定的情况下，比特币网络上有图示比例的币，其转移手续费会超过各自所含的比特币数额。各柱比较不同的新签名类型。
- **F132** (major, segment 35): The bracketed finding beginning “在比特币上，分摊给小额币” is added to a link that only says “Read the study.”  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">阅读研究</a>.
- **F133** (major, segment 52): “单独被花费……的中等大小的币……是极小额币的四倍多” attaches the sample restriction only to the mid-sized group on a literal reading. Both groups are restricted to coins spent alone, and both are grouped by the bitcoin amount they contain.  
  Proposed fix: 2017–25 年，在比特币网络上单独被花费（指被转移，不一定是付给了某人）的币中，中等额币出现列明多个密钥的锁的比例，是极小额币的四倍多。有些锁可能没有显现。
- **F134** (major, segment 53): “单独被花费……的中等大小的币……是极小额币的四倍多” can be read as comparing mid-sized coins spent alone with all tiny coins. The restriction applies to both amount groups.  
  Proposed fix: <b>发现。</b>2017–25 年，在比特币网络上单独被花费（指被转移，不一定是付给了某人）的币中，中等额币出现列明多个密钥的锁的比例，是极小额币的四倍多。有些锁可能没有显现。
- **F135** (major, segment 55): The bracketed question beginning “在比特币上，所含数额较大的币” is not part of “Read the study.”  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">阅读研究</a>.
- **F136** (major, segment 56): “比特币币” is a malformed label for the population, and “中等大小” leaves the basis of the size grouping unclear in standalone alt text.  
  Proposed fix: 三个时期各有两根柱。在比特币网络上单独被花费的币中，出现列明多个密钥的锁的比例，极小额币分别为 5.0%、4.1% 和 0.5%，中等额币分别为 21.0%、23.7% 和 11.1%。最后一个时期可能有些锁没有显现。
- **F137** (critical, segment 57): “中等大小的币出现的频率是其四倍多” says the mid-sized coins themselves appeared more than four times as often. The comparison is how often a lock naming several keys appeared in each group.  
  Proposed fix: 在比特币网络上单独被花费的币中，极小额币很少出现列明多个密钥的锁。2017 年至 2025 年，中等额币出现这种锁的比例是极小额币的四倍多。一种较新的格式可能会隐藏其中一些锁。
- **F138** (major, segment 69): The bracketed question beginning “一小时之后” is added to the navigation label “Read the study.”  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">阅读研究</a>.
- **F139** (major, segment 73): “比特币的花费……会跃升” can mean that spending amounts or the cost of using Bitcoin rose. The line concerns the excess in the number of coins moved at about one hour, not the amount spent or a fee.  
  Proposed fix: 一条折线，逐月显示 2015 年至 2026 年的数据。早些年，在比特币网络上，到账约一小时就被花费的币比预期多出一截。折线随时间下降，到 2026 年，多出的幅度只剩下一小部分。一条虚线标出 2018 年 11 月。
- **F140** (major, segment 74): “比特币花费的跃升” can mean an increase in the amount spent rather than in the number of coins moved. “把各月分成两个水平” also obscures that November 2018 is the best-fitting dividing point between two levels.  
  Proposed fix: 在比特币网络上，到账约一小时就被花费的币比预期更多，但到 2026 年，多出的幅度已比 2015 年小得多。虚线标出 2018 年 11 月：以这里为界，用前后两个水平拟合逐月数据，最贴合实际数据。
- **F141** (major, segment 82): “我们清楚地发现了美元” says that the researchers found the currency, not a clear pattern at round dollar figures. “比上下相邻金额所能给出的” does not clearly identify the count estimated from nearby amounts as the benchmark.  
  Proposed fix: 美元整额的结果很明显：在低于 10,000 美元的金额中，每 100 笔里，落在美元整额（如 $50）上的笔数，比根据上下相邻金额估算的笔数约多 2.7 笔。
- **F142** (major, segment 85): The bracketed question beginning “比特币金额会落在” is not part of “Read the study.”  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">阅读研究</a>.
- **F143** (major, segment 89): “比偶然所能给出的” makes the benchmark sound like what chance is capable of producing, rather than the count expected by chance. “每种大小” also fails to name the amount bands to which each per-100 comparison applies.  
  Proposed fix: 柱状图显示 2020 年至 2026 年 11 月的数据。按比特币金额的大小分组，每 100 笔中，落在美元整额上的笔数比随机情况下的预期多出：不足 $3,000，2.81；$3,000 至 $10,000，1.06；$10,000 至 $30,000，1.18；$30,000 或以上，0.04。
- **F144** (critical, segment 96): “处于整额欧元金额的金额高于……全部 16 种虚构货币” compares monetary amounts to currencies. The result compares the observed excess at round figures with the excess under the same test for the invented currencies.  
  Proposed fix: 在比特币链上，落在欧元整额上的金额比相邻金额多出的幅度，高于用同样方法检验全部 16 种虚构货币所得的结果；人民币、日元和英镑的整额结果则没有超过各自的全部对照结果。
- **F145** (major, segment 108): The bracketed title beginning “比特币的矿工有可能” is not part of the English navigation label.  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">阅读研究</a>.
- **F146** (major, segment 109): “区块……慢 1.4%” does not say what was slower and can be read as slower processing of individual blocks. The figure refers to how slowly blocks were produced.  
  Proposed fix: 在所检验的两周周期中，取平均后，比特币区块（一批批交易）在第 14 天的产生速度比平常慢 1.4%，是 14 天中最慢的一天。虚线只用于帮助比较幅度。
- **F147** (major, segment 110): “比特币的区块比平常慢” leaves the measured quantity unclear in a standalone caption. It is the pace of block production that was slower.  
  Proposed fix: 在所检验的两周周期中，最后一天的比特币区块产生速度平均比平常慢 1.4%。5% 的虚线只用于帮助比较幅度。
- **F148** (major, segment 112): “虚线显示什么会有影响” leaves readers guessing what the 600-second line marks. It marks the size of the timestamp deviation that would matter.  
  Proposed fix: 600 秒处的虚线标出时间偏差达到多大才算有实际意义。
- **F149** (critical, segment 119): “比特币有时会变慢” reads as a general rule about what Bitcoin does. “Bitcoin sometimes ran slow” describes past observations.  
  Proposed fix: [过去，比特币有时运行得较慢。那些时候，手续费涨了吗？]
- **F150** (major, segment 124): The bracketed title beginning “比特币有时会变慢” is not part of “Read the study.”  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">阅读研究</a>.
- **F151** (critical, segment 138): The Chinese title drops “In 2014–25.” It also says “被花费得更多,” which can mean a greater amount was spent rather than a higher frequency.  
  Proposed fix: [2014–25 年，比特币的大额币被花费得更频繁，但近来差距缩小了]
- **F152** (major, segment 140): “用一条线贯穿全部八种大小” sounds as though the line passes through each observed point. The estimate fits one line using all eight size groups.  
  Proposed fix: 用全部八个数额组拟合一条线后估计：按相同的比特币数额比较，最大额币所含的比特币被花费的频率，在 2014–19 年约为最小额币所含比特币的 54 倍，2020–22 年为 38 倍，2023–25 年为 6.5 倍。
- **F153** (major, segment 143): The bracketed finding beginning “所含比特币数额较大的币” is added to a link that only says “Read the study.”  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">阅读研究</a>.
- **F154** (critical, segment 147): “106.8 倍” makes the peak a multiplier against an unstated comparison group. It is a yearly frequency normalized by the amount of bitcoin, not a fold difference.  
  Proposed fix: 热力图，2014 年至 2025 年每年一行，另有 2026 年截至 12 月 8 日的一行；每个币的数额组各占一列。颜色越深，表示按每单位比特币折算的花费次数越多。最大额币（至少含 100 比特币）在大多数年份颜色最深，2022 年达到峰值，折算下来每单位比特币一年内被花费 106.8 次。
- **F155** (major, segment 148): “被花费得较少／较多” can refer to the quantity of bitcoin spent. “Less often” and “more often” refer to frequency.  
  Proposed fix: 从 2020 年起，中等额币被花费的频率有所下降；2023–25 年，所研究的最小额币被花费得比以前更频繁。
- **F156** (critical, segment 157): “占 2020–22 年所花费比特币的一半以上” can be read as using all bitcoin spent as the denominator. The denominator is only bitcoin spent from coins of at least 100 bitcoin.  
  Proposed fix: 2020–22 年，从至少含 100 比特币的币中花费的比特币，有一半以上来自至少含 10,000 比特币的币。平均而言，这些至少含 10,000 比特币的币在创建后不到一天就被花费了。
- **F157** (critical, segment 170): “当时” follows “2013–16 年” and can make readers assign the lower share of existing bitcoin spent to the earlier period. The lower share is a finding about 2023–25.  
  Proposed fix: <b>发现。</b>2023–25 年，小额币被花费的频率高于 2013–16 年同龄的币；但在 2023–25 年，已存在的比特币中，被花费的份额反而更小。原因尚未弄清。
- **F158** (major, segment 172): The bracketed question beginning “比特币被花费得” is not part of “Read the study.”  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/small-bitcoin-coins-are-spent-more-often/">阅读研究</a>.
- **F159** (critical, segment 179): “以当时已存在的比特币量为基准” restricts only the denominator and leaves open whether newly created bitcoin counts toward spending. The English restricts the spending itself to bitcoin that already existed.  
  Proposed fix: 折线图，2012 年至 2026 年，呈下降趋势。只看已经存在的比特币：每有 100 份，一年内被花费的量在 2016–17 年约为 99 份，在 2023–25 年约为 63 份。其中一部分比特币在同一年内被花费了不止一次。币龄较长的币可能解释部分降幅。
- **F160** (major, segment 192): “一种步长／更细的步长” leaves a standalone finding dependent on chart terminology. It does not tell a general reader that the comparison changes which multiples count as round in bitcoin.  
  Proposed fix: <b>发现。</b>2025 年，如果把某个比特币金额单位的整数倍算作整额，美元整额比比特币整额更常见；如果改用更小的比特币金额单位来判定，美元整额反而更少见。
- **F161** (critical, segment 193): “标价” narrows the limitation to the currency of a displayed price; “priced in” is about the currency in which prices are set. The heading “它没有显示什么” can also be misread as saying the study did not show much, rather than introducing a specific limitation.  
  Proposed fix: <b>这项研究没有说明的事项。</b>这里没有任何结果表明商品或服务是以美元定价的，也没有任何结果表明它们是以比特币定价的。
- **F162** (major, segment 194): The bracketed question beginning “有什么是用比特币定价的” is not part of the English navigation label.  
  Proposed fix: Replace the first link and the bracketed text after it with <a href="/research/does-anyone-price-in-bitcoin/">阅读研究</a>.
- **F163** (major, segment 195): “较大的比特币步长／较小的步长” does not explain which amounts each line counts as round. “先为……后为……” also leaves the reader to infer which years the smaller-unit percentages refer to.  
  Proposed fix: 三条折线显示 2014 年至 2026 年小额金额中整额所占的比例（2026 年仅有部分数据）。按 0.0001 比特币的整数倍判定整额，2014 年为 30.5%，2025 年为 2.0%；按 0.00001 比特币的整数倍判定，这两个年份分别为 37.5% 和 5.6%。按美元判定，2025 年为 3.9%，各年均在 1.7% 至 5.1% 之间。
- **F164** (major, segment 199): “按比特币较细的步长计算” leaves the caption’s main qualification unclear on its own: it is the definition of a round bitcoin amount that changes, not the way bitcoin amounts themselves are calculated.  
  Proposed fix: 2025 年，在大额金额中，按比特币计为整额的比例远高于按美元计为整额的比例。美元整额只在小额金额中领先；如果把更小的比特币金额单位的整数倍算作整额，美元整额在小额金额中也不领先。
- **F165** (major, segment 201): “比特币按 0.0001 的步长计算” can be read as rounding all amounts to that increment. The chart counts amounts that are exact multiples of 0.0001 bitcoin.  
  Proposed fix: 比特币金额恰好是 0.0001 比特币的整数倍时，计为整额。
- **F166** (major, segment 204): “比特币按 0.0001 的步长计算” does not tell a standalone reader what qualifies as a round bitcoin amount for the comparison.  
  Proposed fix: 比特币金额恰好是 0.0001 比特币的整数倍时，计为整额。

## Minimal-diff review, 2026-12-29

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 25, 26, 113, 115, 200] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The main issues are wording that makes paired amounts sound like identical amounts or payments, obscures what was compared across price swings, or changes the scope of a numerical claim.

- **F167** (major, segment 14): “重复出现的比特币金额” makes the standalone heading sound as though the same numerical amounts reappeared. The amounts were paired because the same address received them, not because they were already equal.  
  Proposed fix: 同一比特币地址先后收到的金额
- **F168** (major, segment 16): “在价格波动后更常保持美元价值” puts the observation after the price swing and can sound like a single amount retaining its value. The finding compares two amounts across the swing, in dollars and in bitcoin.  
  Proposed fix: <b>发现。</b> 对同一比特币地址在价格波动前后收到的两笔金额，2024–26 年按美元计值相符的情况比 2011–15 年更常见，按比特币数额相符的情况则更少见。
- **F169** (major, segment 17): “没有说明的事项” sounds like a list of topics the study did not discuss, rather than a limit on what the finding shows. “以美元思考” is also too literal to convey that the limitation concerns the unit people use when thinking about amounts.  
  Proposed fix: <b>这一发现不能说明什么。</b> 两笔金额按美元计值相符，并不表明有人在心里用美元来衡量金额。
- **F170** (major, segment 19): “在价格大幅波动后保持美元价值” makes the alt text sound as though amounts retained their value after the swing. The chart compares the dollar values of two amounts received on either side of the swing.  
  Proposed fix: 同一比特币地址在价格大幅波动前后收到的两笔金额，按美元计值相符的情况随时间变得更常见。每 100 对金额中，按美元计值相符的对数比仅凭偶然预期的多：2011–15 年约 0.2 对，2016–20 年 1.8 对，2021–23 年 2.9 对，2024–26 年 5.8 对。虚线标在每 100 对多出 1 对的位置，这是事先认定有实际意义的最小差值。
- **F171** (major, segment 20): “在两笔之间价格大幅波动的重复比特币金额中” leaves a standalone reader to work out what was paired and can imply the bitcoin amounts were already identical.  
  Proposed fix: 把同一比特币地址在价格大幅波动前后收到的两笔金额视为一对。2024–26 年，每 100 对中，按美元计值相符的比仅凭偶然预期的多约 6 对。
- **F172** (major, segment 22): “在价格大幅波动后比特币数量保持不变” suggests that a quantity stayed unchanged after the swing. The chart counts pairs whose two amounts matched in bitcoin across the swing.  
  Proposed fix: 同一比特币地址在价格大幅波动前后收到的两笔金额，按比特币数额相符的情况随时间变得更少见。每 100 对金额中，按比特币数额相符的对数比仅凭偶然预期的多：2011–15 年约 43 对，2016–20 年 29 对，2021–23 年 22 对，2024–26 年 18 对。
- **F173** (major, segment 23): “重复比特币金额” can suggest the amounts already matched in bitcoin, making “比特币数量保持不变” sound like a condition of inclusion rather than the measured outcome.  
  Proposed fix: 把同一比特币地址在价格大幅波动前后收到的两笔金额视为一对。每 100 对中，按比特币数额相符的，2011–15 年比仅凭偶然预期的多约 43 对，2024–26 年多 18 对。
- **F174** (major, segment 25): “两次收款” implies payments rather than two amounts received by an address. “每 100 笔第二笔金额中” also obscures that exactly one second amount is evaluated per pair.  
  Proposed fix: 2024–26 年，与比特币价格在同一地址收到两笔金额之间上涨 20–30% 的情况相比，价格翻倍时，每 100 对金额中，第二笔无论按比特币还是按美元计都与第一笔不相符的，多约 20 对。价格减半时则多约 24 对，但这一结果只基于 62 对金额。这些是直接计算出的比例，未与仅凭偶然预期的比例比较。
- **F175** (major, segment 26): “落在两个范围之外的金额多于 20–30% 波动之后” grammatically compares amounts with a time, rather than comparing how often amounts fell outside both ranges after different price moves.  
  Proposed fix: 2024–26 年，与价格波动 20–30% 的情况相比，价格翻倍或减半后，有更多金额同时落在按比特币计和按美元计的两个匹配范围之外；无论价格上涨还是下跌，都是如此。只有 62 对金额的两笔之间出现了价格减半。
- **F176** (critical, segment 113): “10,000 美元以下” can include exactly 10,000 dollars, which “under $10,000” excludes. “附近金额” also obscures that the comparison is with numerically similar amounts.  
  Proposed fix: 自 2020 年以来，在每一年低于 10,000 美元的比特币金额中，按美元计的整额比数值相近的其他金额更常见；按欧元计的整额相对于数值相近的其他金额，多出的幅度则小得多。
- **F177** (critical, segment 115): “各自至少有一个虚构汇率得出的结果不低于实际结果” commits to the weaker reading of “did not beat theirs”: that the yuan and yen failed to beat at least one rate each. The English does not explicitly say whether they failed to beat any rate or merely failed to beat all 16.  
  Proposed fix: 人民币和日元的实际结果没有超过各自用虚构汇率得出的结果，英镑的实际结果则低于用其虚构汇率得出的结果。
- **F178** (critical, segment 200): “已经存在的比特币中，一年内被花费的比例” can be read as the share of existing bitcoin moved at least once. The English instead puts the amount spent over the year in the numerator and the amount of bitcoin already in existence in the denominator. “统计的是币” does not make that distinction clear on its own.  
  Proposed fix: 以已有的比特币总量为分母，一年中被花费（指被转移，不一定是付给了某人）的比特币数额所占的比例，2023–25 年低于 2016–17 年。币处于未花费状态的时间更长，可能是部分原因。统计对象是币，也就是一份份独立的比特币。

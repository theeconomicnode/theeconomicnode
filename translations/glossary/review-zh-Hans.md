# Translation review: /zh/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9b06243d5012b4b4735ebe0a86265bd02cc1c2df502e7e934ae6f7fc9a2733f3`; 32789 tokens in, 11553 out; about $0.18.

## Verdict

Only after the fixes below. The translation omits the study period from five Chinese citations, obscures several measurement definitions and limitations, and does not consistently use the glossary’s explanations and result labels.

## Findings

- **F1** (major, segment 8): The first use of “花费” lacks the required gloss. Readers can take this topic label to mean purchases rather than movements recorded on Bitcoin.  
  Proposed fix: Replace the visible label “花费” with “花费（指在链上转移，即记入比特币的公开账本，不一定是支付）”.
- **F2** (major, segment 28): The first use of “币” does not say that each coin is a separate piece of bitcoin, not a currency or a whole bitcoin.  
  Proposed fix: 一种跨年份比较花费的公平方法。它让存在时间较长和较短的币（每枚币都是单独一份比特币）各自所占的比例在不同年份保持不变，这样就不会因为存在时间较长的币增多而显得花费减少。
- **F3** (major, segment 30): “仅老化” suggests deterioration of the coins. The label instead names a calculation in which only the proportions of coins in the age bands change.  
  Proposed fix: Replace “仅老化” with “仅改变年龄构成”.
- **F4** (major, segment 61): “顺序可能出现最多约两小时的错乱” does not clearly say what the two hours measure: a timestamp can go backward relative to the order in which blocks were added.  
  Proposed fix: 时间戳由矿工设定，可能不按出块顺序递增，倒退的幅度最多约两小时，相比两周很小。这个指标衡量的是出块速度，而不是区块有多满。
- **F5** (critical, segment 90): “这些年间” drops the exact 2014–25 observation period from the Chinese title and leaves its time reference undefined.  
  Proposed fix: Replace the bracketed title with “[2014–25 年间，比特币的大额币被花费得更多，但近来差距缩小了]”.
- **F6** (major, segment 93): The heading “币（输出）” does not name Bitcoin as required. In isolation, “币” can refer to a currency rather than an individual piece of bitcoin.  
  Proposed fix: Replace the visible heading with “比特币中的币（输出）”.
- **F7** (major, segment 94): “链接到 币（输出）” repeats the heading without identifying Bitcoin.  
  Proposed fix: 链接到比特币中的币（输出）
- **F8** (major, segment 98): The first appearance of “sats” is in the exclusion threshold “低于 1,000 sats”, but the unit is not explained until later on the page.  
  Proposed fix: 金额低于 1,000 sats（每个 sat 是比特币的一亿分之一）的币不纳入我们的研究。
- **F9** (major, segment 105): “币的规模等级（美元）” can be read as a ranking of currencies by overall size. The category is based on the dollar value of one piece of bitcoin.  
  Proposed fix: Replace the visible heading with “比特币单枚币的金额档位（按美元计）”.
- **F10** (major, segment 106): “链接到 币的规模等级（美元）” does not identify the linked term as a classification of individual pieces of bitcoin.  
  Proposed fix: 链接到比特币单枚币的金额档位（按美元计）
- **F11** (major, segment 119): “按规模段划分的数量周转率” does not tell readers what is counted or what determines the groups. The measure counts individual coins in each amount band.  
  Proposed fix: Replace the visible heading with “各金额区间的比特币周转率（按币的枚数计）”.
- **F12** (major, segment 120): “按规模段划分的数量周转率” in the link label leaves both the grouping and the counted unit unclear.  
  Proposed fix: 链接到各金额区间的比特币周转率（按币的枚数计）
- **F13** (major, segment 122): “该段持有的数量” treats an amount band as a holder and leaves the denominator’s unit implicit. The comparison is between two counts of coins.  
  Proposed fix: 将某个金额区间内一年中被花费的币的枚数，与该区间内的币的总枚数相比。
- **F14** (major, segment 124): “该段每天平均持有的未花费币数” makes the band sound like a holder. The denominator is the daily count of unspent coins falling within the band, averaged as specified.  
  Proposed fix: 用每年被用掉的币的枚数，除以该金额区间内未花费的币的平均枚数。分母先按年计算每日平均枚数，再对各年取平均。
- **F15** (major, segment 128): “粉尘（dust）” reads as literal dust in Chinese, and the English in parentheses does not explain that the limitation concerns very small bitcoin outputs.  
  Proposed fix: 无论价值多少，每枚币都只算一次。大量极小额的币（dust）和垃圾交易会影响这一周转率。
- **F16** (critical, segment 130): “这些年间” drops the exact 2014–25 observation period from the Chinese title.  
  Proposed fix: Replace the bracketed title with “[2014–25 年间，比特币的大额币被花费得更多，但近来差距缩小了]”.
- **F17** (critical, segment 154): “原本愿意付多少” can mean what the sender originally intended to pay. The limitation concerns what the sender would have been willing to pay, not an earlier fee choice.  
  Proposed fix: 手续费显示的是付了多少，而不是为什么付。记录并不显示发送方愿意为这笔交易支付多少手续费。
- **F18** (major, segment 164): “最小的重要效应” reads like the smallest among a set of important effects, rather than a threshold set before the test. “在……之前确定” also does not make clear that the rules are locked before the confirming run.  
  Proposed fix: 在运行确认性检验前，先锁定检验、定义、通过或不通过的规则，以及具有实际意义的最小效应。条件允许时，就在比特币区块链上为这份记录加盖时间戳。
- **F19** (critical, segment 175): “同一时段其余日子” explicitly compares the last day with all other days in the period. The English says only “the days before it”; the measurement definition specifies the five preceding days for the comparison line.  
  Proposed fix: 在一段为期两周的时间里，比特币最后一天的出块速度比此前几天慢多少。
- **F20** (critical, segment 212): “这些年间” drops the exact 2014–25 observation period from the Chinese title.  
  Proposed fix: Replace the bracketed title with “[2014–25 年间，比特币的大额币被花费得更多，但近来差距缩小了]”.
- **F21** (major, segment 220): “并对所有矿工加总” suggests adding miner-level figures or summing the timestamps themselves. The observations are pooled across blocks from all miners, not measured separately for each miner.  
  Proposed fix: 我们看到的是区块，而不是区块背后的人。我们的挖矿研究把所有矿工产出的区块放在一起，衡量出块速度和写入区块的时间。
- **F22** (critical, segment 222): “只报告总量” adds an exclusivity claim: the English says the studies report totals and do not identify individual miners, not that totals are the only results reported.  
  Proposed fix: 我们的研究报告汇总数值，不识别单个矿工。
- **F23** (critical, segment 261): “就计入” does not specify that a qualifying coin is counted as round, rather than merely included in the sample. The distinction matters because coins below $0.50 stay in the denominator.  
  Proposed fix: 如果某枚币按当日收盘价计算的价值，与 1、2、2.5 或 5 各自乘以 10ⁿ 所得的美元金额（从 $0.50 起）中的任意一个相差不超过 1%，就计为整额。我们把与这些整额相差 3–5% 的币所占比例的一半作为偶然符合条件的估计值，并将其减去。价值低于 $0.50 的币仍计入总数，但从不计为整额。
- **F24** (major, segment 265): “整齐金额” does not clearly refer back to the defined class of round dollar amounts, and “净估计值” leaves what was netted out unstated in an already unclear limitation.  
  Proposed fix: 这是扣除偶然因素后的估计值，并不是逐枚识别后得出的币的枚数。价格剧烈波动时，使用每日价格会漏掉一些整额。统计的是币，而不是支付，所以也计入找零。
- **F25** (major, segment 286): “且不是合并” leaves what is being combined unspecified. A reader could mistake this exclusion for the separate rule about batches.  
  Proposed fix: 有一个或两个输出，但不包括将多个币合在一起的归集交易。这种形态说明交易是怎样构成的，并不说明其用途。批量交易有十个或更多输出，另行报告。
- **F26** (major, segment 293): “规模段” does not tell readers that the bands are intervals of coin amounts, rather than categories based on physical size or market scale.  
  Proposed fix: Replace the visible heading with “金额区间”; use “金额区间” consistently for this term.
- **F27** (major, segment 294): “链接到 规模段” repeats the opaque term without identifying that the band is an amount interval.  
  Proposed fix: 链接到金额区间
- **F28** (critical, segment 296): “我们使用八个” leaves the counted noun unstated and can refer to eight coins. There are eight bands, and the stated bounds refer to the lowest and highest bands.  
  Proposed fix: 金额相近的币归在同一档。我们使用八个金额区间，最低一档为 1,000–10,000 sats，最高一档为 100 BTC 或以上。
- **F29** (critical, segment 302): “这些年间” drops the exact 2014–25 observation period from the Chinese title.  
  Proposed fix: Replace the bracketed title with “[2014–25 年间，比特币的大额币被花费得更多，但近来差距缩小了]”.
- **F30** (major, segment 305): “最小的重要效应” can mean the smallest effect in an already identified set of important effects. The entry names the minimum effect size that would matter.  
  Proposed fix: Replace the visible heading with “具有实际意义的最小效应”.
- **F31** (major, segment 306): “最小的重要效应” in the link label does not clearly name the threshold for an effect to matter.  
  Proposed fix: 链接到具有实际意义的最小效应
- **F32** (major, segment 308): “在检验之前就确定的……结果大小” can imply that the result size itself is decided in advance. Only the cutoff for considering a result large enough to matter is decided beforehand.  
  Proposed fix: 我们在检验前先定下一个门槛：结果的幅度至少要达到多少，才值得关注。
- **F33** (major, segment 317): “按数量计的花费率（现有币）” does not name Bitcoin or make clear that “数量” means the number of individual coins, not the amount of bitcoin.  
  Proposed fix: Replace the visible heading with “比特币花费率（按现有币的枚数计）”.
- **F34** (major, segment 318): “按数量计的花费率（现有币）” in the link label leaves the asset and the counted unit unclear.  
  Proposed fix: 链接到比特币花费率（按现有币的枚数计）
- **F35** (major, segment 326): “按期初每个币计算的比率，而不是重复花费” can be read as a separate rate for each coin. The denominator is the count of all starting coins, and the measure is not a frequency of repeated spends.  
  Proposed fix: 每枚币只能被花费一次，因此这个比率以季初的币的枚数为分母，并不衡量同一枚币被反复花费的频率。在同一季度内创建并花费的币不计入。
- **F36** (major, segment 331): “按价值计” can be read as weighting by market value in dollars, and “现有币” does not name Bitcoin. The weights are the amounts of bitcoin in the coins.  
  Proposed fix: Replace the visible heading with “比特币花费率（按现有币所含的比特币数额计）”.
- **F37** (major, segment 332): “按价值计的花费率（现有币）” in the link label leaves open whether the weights are bitcoin amounts or dollar values.  
  Proposed fix: 链接到比特币花费率（按现有币所含的比特币数额计）
- **F38** (major, segment 345): “未能确定” substitutes a prose phrase for “无定论”, the glossary’s fixed label for the unresolved result being defined.  
  Proposed fix: Replace the visible heading with “得到支持、无定论与被排除”.
- **F39** (major, segment 346): “未能确定” in the link label does not use the fixed result name “无定论”.  
  Proposed fix: 链接到得到支持、无定论与被排除
- **F40** (major, segment 350): “未能确定” renames the fixed result category. “最小的重要效应” also obscures which threshold the whole interval must stay below.  
  Proposed fix: 得到支持：结果符合我们在运行检验前写下的通过规则。无定论：区间过宽，或跨过了门槛，因此数据无法给出定论。被排除：整个区间都低于具有实际意义的最小效应。
- **F41** (major, segment 352): “未能确定” is presented as the result name in a sentence explaining what that result does not mean. It must match the fixed label “无定论”.  
  Proposed fix: “无定论”不等于没有效应，而是表示我们无法确定。
- **F42** (major, segment 361): “最便宜……最贵……支付的价格” invites readers to rank transactions by total fees and read the result as the price paid. The measure concerns fee rates for block space.  
  Proposed fix: 在一个为期两周的周期内，按交易为区块空间支付的费率看，处在最低一成的分界、中间位置或最高一成的分界的费率是多少。
- **F43** (major, segment 373): “价值周转率” can be read as turnover by dollar value. The measure uses bitcoin amounts, grouped by coin amount.  
  Proposed fix: Replace the visible heading with “各金额区间的周转率（按比特币数额计）”.
- **F44** (major, segment 374): “按规模段划分的价值周转率” in the link label does not identify the grouping and can suggest a calculation using dollar values.  
  Proposed fix: 链接到各金额区间的周转率（按比特币数额计）
- **F45** (major, segment 376): “该段的比特币总量” does not distinguish the stock in the band from a cumulative total, and “持有量” makes the band sound like a holder.  
  Proposed fix: 用某个金额区间内一年中被花费的比特币数额，除以该区间内的比特币存量。结果为 10，表示一年中被花费的比特币数额是这档存量的十倍。
- **F46** (major, segment 378): “该段……持有” and “该段花费了” turn a statistical grouping into a holder and spender. The measure compares the bitcoin spent from coins in the band with the band’s average daily stock.  
  Proposed fix: 用该金额区间内一年中被花费的 sats 数，除以该区间内以 sats 计的日均存量。周转率为 10，表示一年中被花费的数额是日均存量的十倍，并不表示每枚币都被转移了十次。
- **F47** (critical, segment 384): “这些年间” drops the exact 2014–25 observation period from the Chinese title.  
  Proposed fix: Replace the bracketed title with “[2014–25 年间，比特币的大额币被花费得更多，但近来差距缩小了]”.

## Could not verify

- Whether the bracketed Chinese study titles match the titles used on the linked study pages; those pages were not supplied.

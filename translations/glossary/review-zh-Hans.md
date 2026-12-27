# Translation review: /zh/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b5ebcc6eef6483ca8773a91b038bb8127b8aa746da0e83e4faa0cecb58f39bf2`; 37910 tokens in, 13153 out; about $0.21.

## Verdict

Only after the fixes below. Several definitions blur what is counted, what qualifies for a measure, or how a result is classified. Repeated translated study titles also change the time frame, the strength of a claim, or the distinction between on-chain movement and expenditure.

## Findings

- **F1** (major, segment 8): The first use of “花费” has no gloss. Readers can take the filter to mean purchases or payments rather than on-chain movements.  
  Proposed fix: Replace the button text “花费” with “花费（在区块链上转移，不一定是支付）”.
- **F2** (critical, segment 21): “有时会变慢” turns a past observation into a general tendency and suggests a change of speed rather than periods of slow operation.  
  Proposed fix: [比特币有时运行得较慢。那些时候，手续费涨了吗？]
- **F3** (major, segment 28): The first use of “币” does not explain that it is a separate piece of bitcoin. “老币与新币” can also suggest old and new currencies rather than pieces of bitcoin that have existed for different lengths of time.  
  Proposed fix: 这种方法让不同币龄的币（每枚币是一份单独的比特币，金额可大可小）各自所占的比例保持不变，因此不会把币龄较长的币增多误看成花费减少。
- **F4** (major, segment 30): “仅老化” names a process of ageing, not the calculation in which only the mix of coin ages changes. “配上” also leaves unclear how the actual rates and fixed mix are combined.  
  Proposed fix: 我们按币龄分组，并以 2013–16 年为基期。“仅币龄构成变化”是指：如果各币龄组保持其 2013–16 年的花费率，只有币龄构成发生变化，会算出多少花费。“固定构成”是用 2013–16 年的币龄构成对各组的实际花费率加权。剩下的部分是残差。
- **F5** (major, segment 36): “比特币的花费” can mean the cost of Bitcoin or expenditure in bitcoin. The title asks how much Bitcoin was moved, not how much people paid.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F6** (major, segment 40): “起点归档代理” reads like an archiving agent or proxy service. The term means using the start of a block interval as an approximate time.  
  Proposed fix: 用区块分组的起点估算时间
- **F7** (major, segment 41): “起点归档代理” gives the accessibility label the same misleading archiving sense as the visible heading.  
  Proposed fix: 链接到“用区块分组的起点估算时间”
- **F8** (major, segment 49): “比特币的花费” can mean cost or expenditure rather than bitcoin being moved.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F9** (critical, segment 61): “有时会变慢” replaces the past observation of slow operation with a general tendency to slow down.  
  Proposed fix: [比特币有时运行得较慢。那些时候，手续费涨了吗？]
- **F10** (critical, segment 69): “2,015 个间隔，除以” leaves the numerator open to being read as the durations of the gaps. The numerator is the count of gaps.  
  Proposed fix: 对于包含 2,016 个区块的完整难度周期，用区块间隔的个数（2,015）除以从首个区块的时间戳到末个区块的时间戳所经过的天数。
- **F11** (critical, segment 75): “有时会变慢” replaces the past observation of slow operation with a general tendency to slow down.  
  Proposed fix: [比特币有时运行得较慢。那些时候，手续费涨了吗？]
- **F12** (critical, segment 102): “这些年间” drops the 2014–25 period from the Chinese title and requires outside context. “被花费得更多” can also suggest a greater amount of bitcoin rather than more frequent spending of larger pieces.  
  Proposed fix: [2014–25 年，比特币中金额较大的币更常被花费，但近来这一差距缩小了]
- **F13** (major, segment 108): “得出的答案与此前是同一年” can make the year sound like when the answer was obtained. C1 means the recalculation identified the same year.  
  Proposed fix: C1 表示重新计数得出的年份与原先得出的年份相同。
- **F14** (critical, segment 110): “平静日中” and “平静日更早／更晚” obscure what is restricted to calm days: the data used to determine the crossover, not the year or the dates of the calm days. “修订稿” also makes the amendment sound like a draft.  
  Proposed fix: 出自方案修订中的“页面规则”：“C1：Y_calm 等于 Y_frozen”意为“可以陈述交叉年份，并注明已在平静日得到确认”。Y_frozen 是冻结的检验所报告的交叉年份；Y_calm 是仅使用平静日数据时，从该年起往后每年均为“美元领先”的最早年份。其他类别为 C2（仅用平静日数据时，交叉年份更早）、C3（仅用平静日数据时，交叉年份更晚或没有交叉）和 C4（无法识别）。
- **F15** (major, segment 115): “币（输出）” does not name Bitcoin. On its own, “币” can mean a currency rather than one separate piece of bitcoin.  
  Proposed fix: 比特币中的一枚币（交易输出）
- **F16** (major, segment 116): “链接到 币（输出）” repeats the ambiguous bare label and does not name Bitcoin.  
  Proposed fix: 链接到“比特币中的一枚币（交易输出）”
- **F17** (major, segment 118): “一个钱包通常由若干枚币组成” says coins are components of a wallet. The English says a wallet typically holds several coins.  
  Proposed fix: 一个钱包通常对应多枚币。
- **F18** (major, segment 120): The page first uses “sats” in the exclusion threshold without explaining the unit. Its definition appears much later.  
  Proposed fix: 低于 1,000 sats 的币不纳入我们的研究。一个 sat 是比特币的一亿分之一。
- **F19** (major, segment 124): “比特币的花费” can mean cost or expenditure rather than bitcoin being moved.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F20** (major, segment 127): “币的规模等级（美元）” leaves the subject unspecified and does not clearly say that the classes are based on the dollar value of individual pieces of bitcoin.  
  Proposed fix: 比特币的币按美元价值分档
- **F21** (major, segment 128): “币的规模等级（美元）” repeats the ambiguous heading in the link label.  
  Proposed fix: 链接到“比特币的币按美元价值分档”
- **F22** (critical, segment 144): “该研究的论断更少” describes a smaller number of claims. The label qualifies the scope of the conclusion, not the number of statements made.  
  Proposed fix: 我们预测的内容只有一部分成立，因此研究结论的范围更窄。
- **F23** (critical, segment 146): “按 10,000 sats 或以上计算” can be read as a minimum coin amount rather than the step used to identify round amounts. “与主要结果并列” also drops the stated placement next to the headline.  
  Proposed fix: 只有在用 10,000 sats 或更大的步长判定比特币整额时，美元领先才成立；用 1,000 sats 步长得出的结果在标题旁列出。趋势依然成立。
- **F24** (major, segment 148): “本页” points to the glossary, whereas the English describes how the study page presents its result label.  
  Proposed fix: 在该研究中，数据此前已被探索过，因此研究页面将这一类别解读为对已探索过的数据进行的预先设定检验，而不是使用留出数据的确认。
- **F25** (major, segment 153): “数量周转率” does not identify the unit being counted and can be read as turnover of a quantity of bitcoin rather than a count of pieces.  
  Proposed fix: 比特币周转率：按金额分档，以币的枚数计算
- **F26** (major, segment 154): The link label “数量周转率” likewise does not identify what is counted.  
  Proposed fix: 链接到“比特币周转率：按金额分档，以币的枚数计算”
- **F27** (major, segment 156): “该段持有的数量” makes a size band sound like a holder and does not clearly identify its stock as a count of coins.  
  Proposed fix: 将某一金额档内一年中被花费的币的枚数，与该档内未花费的币的枚数相比。
- **F28** (major, segment 158): “该段每天平均持有” makes a measurement category a holder. The denominator is the average count of unspent coins in the band.  
  Proposed fix: 用该档每年被用掉的币的枚数，除以该档未花费的币的日均枚数（先按年计算日均值，再对各年的日均值取平均）。
- **F29** (critical, segment 164): “这些年间” drops the 2014–25 period. “被花费得更多” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [2014–25 年，比特币中金额较大的币更常被花费，但近来这一差距缩小了]
- **F30** (critical, segment 177): “可能会联手” makes miners' coordination sound like something that might happen. The English states what miners could do together, then asks whether they did it.  
  Proposed fix: [比特币矿工可以联手放慢网络的运行速度。他们这样做了吗？]
- **F31** (critical, segment 190): “有时会变慢” replaces the past observation of slow operation with a general tendency to slow down.  
  Proposed fix: [比特币有时运行得较慢。那些时候，手续费涨了吗？]
- **F32** (major, segment 196): “老币与新币” can suggest two kinds of currency or newly issued bitcoin. The calculation fixes the proportions of coins in different age groups.  
  Proposed fix: 假设不同币龄的币各自所占的比例始终与 2013–16 年相同，据此推算比特币被花费的频率。
- **F33** (major, segment 198): “仅老化 M” sounds like a measure of ageing itself, rather than the component calculated by changing only the mix of coin ages.  
  Proposed fix: 仅币龄构成变化 M（本季度的币龄构成 × H）
- **F34** (major, segment 202): “比特币的花费” can mean cost or expenditure rather than bitcoin being moved.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F35** (critical, segment 214): “可能会联手” shifts from a capability to possible future or suspected coordination.  
  Proposed fix: [比特币矿工可以联手放慢网络的运行速度。他们这样做了吗？]
- **F36** (critical, segment 229): “可能会联手” shifts from a capability to possible future or suspected coordination.  
  Proposed fix: [比特币矿工可以联手放慢网络的运行速度。他们这样做了吗？]
- **F37** (critical, segment 243): “可能会联手” shifts from a capability to possible future or suspected coordination.  
  Proposed fix: [比特币矿工可以联手放慢网络的运行速度。他们这样做了吗？]
- **F38** (major, segment 247): “零基准” can mean a numerical baseline of zero. These are comparison currencies with matched exchange-rate movements, not zero-valued benchmarks.  
  Proposed fix: 匹配汇率走势的零假设对照（安慰剂货币）
- **F39** (major, segment 248): The link label repeats “零基准”, which can be read as a numerical zero.  
  Proposed fix: 链接到“匹配汇率走势的零假设对照（安慰剂货币）”
- **F40** (critical, segment 250): “像真实货币一样涨落” drops “exactly” and can suggest merely similar movements. Exact matching of exchange-rate movements is part of the comparison design.  
  Proposed fix: 每种虚构货币的汇率涨跌比例都与对应的真实货币完全相同，但没有人使用它，因此按它换算时出现的整额都只是偶然。
- **F41** (critical, segment 252): “任何整数都不会映射到另一个整数附近” changes the rule from round figures to all integers. The study's round figures can include noninteger amounts.  
  Proposed fix: 出自方案：“该货币对应的 16 个匹配汇率走势的零假设对照（该货币自身的汇率 × 固定常数；选取常数时，要使任何一个整额换算后都不会接近另一个整额）”。将该货币下整额比例超出偶然预期的部分，与其 16 个对照下分别算出的同一指标比较。
- **F42** (critical, segment 270): “这些年间” drops the 2014–25 period. “被花费得更多” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [2014–25 年，比特币中金额较大的币更常被花费，但近来这一差距缩小了]
- **F43** (major, segment 278): “并对所有矿工加总” can imply that results are calculated separately for individual miners and then summed. The study pools observed blocks across miners.  
  Proposed fix: 我们看到的是区块，而不是区块背后的人。挖矿研究将所有矿工产生的区块合在一起，衡量出块速度和写入区块的时间。
- **F44** (critical, segment 282): “可能会联手” shifts from a capability to possible future or suspected coordination.  
  Proposed fix: [比特币矿工可以联手放慢网络的运行速度。他们这样做了吗？]
- **F45** (critical, segment 301): “若干个一千 sats 整数” does not clearly state that 1,000 sats is the step and that the coin amount must be an integer multiple of it.  
  Proposed fix: 金额恰好是 1,000 sats 的整数倍的币所占的比例。一个 sat 是比特币的一亿分之一。
- **F46** (critical, segment 315): “金额为整万 10,000 sats” can be read as requiring exactly 10,000 sats rather than any integer multiple of that amount.  
  Proposed fix: 金额恰好是 10,000 sats 的整数倍的币所占的比例，例如金额恰好为 50,000 sats 或 120,000 sats 的币。一个 sat 是比特币的一亿分之一。
- **F47** (critical, segment 329): “超出单靠运气所能达到的部分” can imply exceeding the maximum possible by chance. The measure subtracts an estimate of the share expected by chance, not a maximum.  
  Proposed fix: 美元价值接近 $20 这类整额的币所占的比例，扣除仅由偶然因素预计会产生的比例。
- **F48** (critical, segment 331): “就计入” can mean inclusion in the sample rather than classification as round, which matters because coins below $0.50 remain in the denominator. “以此” also leaves unclear whether the chance estimate is the subtracted share or the result after subtraction.  
  Proposed fix: 如果一枚币按当日收盘价计算的价值，与 1、2、2.5 或 5 各自乘以 10ⁿ 所得的任一美元整额（从 $0.50 起）相差不超过 1%，就计为整额。我们用偏离整额 3–5% 的币所占比例的一半来估计偶然因素造成的比例，并将这一估计值扣除。低于 $0.50 的币仍计入总数，但不计为整额。
- **F49** (critical, segment 354): “也就是记录在比特币网络上的一笔或两笔金额” equates a transaction with the amounts it records. “整数金额数字” also changes round amounts into integer amounts.  
  Proposed fix: 指有一个或两个输出的交易，也就是在比特币网络上记录一项或两项金额的交易。我们主要的整额统计采用这类交易。
- **F50** (major, segment 358): “提现” can suggest conversion to or withdrawal of cash. The limitation includes withdrawal of bitcoin, which need not be a payment or a cash-out.  
  Proposed fix: 简单交易可以用于一笔支付、一次比特币提取，或在同一个人自己的钱包之间转移比特币。
- **F51** (critical, segment 366): “我们使用八个” does not identify what there are eight of and can attach to “币”. The number refers to size bands, not coins.  
  Proposed fix: 每个规模段是一组比特币数额相近的币。我们使用八个规模段，最低档为 1,000–10,000 sats，最高档为 100 BTC 或以上。
- **F52** (critical, segment 372): “这些年间” drops the 2014–25 period. “被花费得更多” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [2014–25 年，比特币中金额较大的币更常被花费，但近来这一差距缩小了]
- **F53** (critical, segment 384): “可能会联手” shifts from a capability to possible future or suspected coordination.  
  Proposed fix: [比特币矿工可以联手放慢网络的运行速度。他们这样做了吗？]
- **F54** (major, segment 387): “按数量计” is ambiguous between the number of coins and the quantity of bitcoin. The heading also does not name Bitcoin.  
  Proposed fix: 现有比特币的花费率（按币的枚数计算）
- **F55** (major, segment 388): The link label repeats “按数量计” without identifying the unit being counted.  
  Proposed fix: 链接到“现有比特币的花费率（按币的枚数计算）”
- **F56** (major, segment 401): “按价值计” can suggest dollar valuation. The measure weights by the amount of bitcoin, not its fiat value, and the heading does not name Bitcoin.  
  Proposed fix: 现有比特币的花费率（按比特币数额计算）
- **F57** (major, segment 402): The link label repeats “按价值计” without distinguishing bitcoin amount from fiat value.  
  Proposed fix: 链接到“现有比特币的花费率（按比特币数额计算）”
- **F58** (major, segment 415): “未能确定” replaces the glossary's fixed result label “无定论”. This heading names the label, rather than paraphrasing it in prose.  
  Proposed fix: 得到支持、无定论与被排除
- **F59** (major, segment 416): The link label repeats “未能确定” instead of the fixed result label “无定论”.  
  Proposed fix: 链接到“得到支持、无定论与被排除”
- **F60** (major, segment 420): “未能确定” is presented as the formal result label, departing from the glossary's “无定论”.  
  Proposed fix: 无定论：区间过宽或跨过了门槛，因此数据不足以得出定论。
- **F61** (major, segment 422): “未能确定” again names the wrong result label. The sentence defines what “无定论” means and distinguishes it from no effect.  
  Proposed fix: “无定论”不等于没有效应，而是表示我们无法确定。
- **F62** (critical, segment 424): “有时会变慢” replaces the past observation of slow operation with a general tendency to slow down.  
  Proposed fix: [比特币有时运行得较慢。那些时候，手续费涨了吗？]
- **F63** (major, segment 443): “最便宜／最贵的……交易” and “支付的价格” can be read as grouping by total fees or purchase prices. The measure concerns the fee rate paid for block space.  
  Proposed fix: 在为期两周的周期内，按交易为占用区块空间所付的手续费率排序，取最低一成的分界处、中间位置或最高一成的分界处所对应的费率。
- **F64** (critical, segment 451): “有时会变慢” replaces the past observation of slow operation with a general tendency to slow down.  
  Proposed fix: [比特币有时运行得较慢。那些时候，手续费涨了吗？]
- **F65** (major, segment 455): “价值周转率” can imply turnover based on market valuation. This measure uses the amount of bitcoin, in sats.  
  Proposed fix: 比特币周转率：按金额分档，以比特币数额计算
- **F66** (major, segment 456): The link label “价值周转率” repeats the ambiguity between market value and bitcoin amount.  
  Proposed fix: 链接到“比特币周转率：按金额分档，以比特币数额计算”
- **F67** (major, segment 458): “该段的比特币总量” can suggest a cumulative total rather than the stock in that band. “持有量” then makes the band sound like a holder.  
  Proposed fix: 用某一金额档内一年中被花费的比特币数额除以该档的比特币存量。结果为 10，表示被花费的比特币数额是该档存量的十倍。
- **F68** (major, segment 460): “该段……持有” and “该段花费了” turn a measurement category into an actor. The numerator and denominator are amounts of bitcoin moved and present in the band.  
  Proposed fix: 用该档一年内被花费的 sats 数除以该档的日均存量（以 sats 计）。周转率为 10，表示被花费的比特币数额是该档平均存量的十倍，并不表示每枚币都移动了十次。
- **F69** (critical, segment 466): “这些年间” drops the 2014–25 period. “被花费得更多” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [2014–25 年，比特币中金额较大的币更常被花费，但近来这一差距缩小了]

## Could not verify

- The cited pages and protocols were not supplied, so the exact published Chinese titles, quoted headings, and quoted wording on those pages could not be checked against this glossary.
- Segment 110's English does not unambiguously say whether the first year itself must be “dollars ahead” or only every later year. The proposed fix leaves that point open.

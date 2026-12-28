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

## Minimal-diff review, 2026-12-28

Segments [1, 4, 8, 10, 11, 15, 21, 28, 36, 40, 41, 42, 43, 45, 47, 49, 51, 52, 53, 55, 57, 59, 61, 63, 67, 75, 90, 93, 94, 96, 98, 100, 102, 104, 105, 106, 107, 108, 110, 112, 114, 118, 124, 138, 141, 142, 143, 144, 146, 148, 150, 152, 156, 164, 171, 177, 181, 182, 184, 186, 188, 190, 192, 193, 194, 195, 196, 198, 200, 202, 204, 206, 207, 208, 209, 210, 212, 214, 216, 218, 222, 224, 228, 235, 243, 249, 257, 261, 262, 263, 264, 266, 268, 270, 272, 276, 284, 287, 288, 290, 292, 294, 296, 298, 300, 301, 302, 303, 305, 307, 309, 311, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 337, 339, 343, 351, 357, 365, 371, 379, 390, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 416, 419, 420, 421, 422, 424, 426, 428, 430, 432, 442, 445, 446, 447, 448, 450, 452, 454, 456, 458, 468, 474, 482, 488, 496, 502, 508, 512, 513, 514, 515, 517, 519, 521, 523, 527, 533, 535, 542, 550, 553, 554, 555, 557, 559, 561, 563, 565] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.11.

Only after the fixes below. The changed segments include errors in study periods, measurement definitions, claim strength, and what the linked titles say. The most consequential are the change from fee share to absolute fees, the treatment of chance as a ceiling rather than an expectation, and the loss of the 2014–25 scope in several translated titles.

- **F13** (major, segment 21): “比特币有时会变慢” reads as a general tendency and leaves unclear what slows down; the English describes past operation of the network.  
  Proposed fix: Replace the bracketed translation with “[比特币网络有时运行得较慢。那时手续费涨了吗？]”.
- **F14** (major, segment 28): “老币与新币” can read as old versus newly issued currencies, rather than pieces of bitcoin of different ages. “花费” is not distinguished here from purchases.  
  Proposed fix: 这是一种让不同年份的花费情况可以公平比较的方法。这里的花费指币在链上转移，不一定是支付。比较时让币龄较长和较短的币各占固定比例，以免币龄较长的币增多时，看起来像是花费减少了。
- **F15** (major, segment 36): “比特币的花费” can mean the cost of Bitcoin or expenditures made with it, rather than bitcoin being moved.  
  Proposed fix: Replace the bracketed translation with “[与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]”, consistent with segments 482 and 496.
- **F16** (major, segment 40): “起点归档代理” suggests an archiving operation or agent. The term names an approximation that uses the start of a group of blocks to date a coin.  
  Proposed fix: Replace the visible heading “起点归档代理” with “以区块分组起点估算时间”, leaving the anchor unchanged.
- **F17** (major, segment 41): “链接到 起点归档代理” repeats the incorrect archiving label in the accessible link text.  
  Proposed fix: 链接到以区块分组起点估算时间
- **F18** (major, segment 43): “为币确定时间” does not say which time is being assigned, and “花费研究” can be read as a study of expenditures. The method estimates when the coins were created.  
  Proposed fix: 我们研究比特币在链上的花费情况时，最初用这种简便方法估算币的创建时间，后来改用了别的方法。
- **F19** (major, segment 49): “比特币的花费” can mean costs or expenditures, not bitcoin being moved.  
  Proposed fix: Replace the bracketed translation with “[与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]”.
- **F20** (major, segment 61): “比特币有时会变慢” makes a past observation sound like a general tendency and does not identify the network as the subject.  
  Proposed fix: Replace the bracketed translation with “[比特币网络有时运行得较慢。那时手续费涨了吗？]”.
- **F21** (major, segment 75): “比特币有时会变慢” makes a past observation sound like a general tendency and does not identify the network as the subject.  
  Proposed fix: Replace the bracketed translation with “[比特币网络有时运行得较慢。那时手续费涨了吗？]”.
- **F22** (critical, segment 102): “这些年间” drops the stated 2014–25 period from the Chinese title and makes it depend on surrounding text. “大额的币” also leaves Bitcoin unnamed.  
  Proposed fix: Replace the bracketed translation with “[2014–25 年间，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]”.
- **F23** (critical, segment 110): “平静日中” makes it sound as if the year is selected from individual days, rather than computed using data from those days. In C3, “或没有交叉” can also be read as no crossover in the full data; the English limits both alternatives to calm days.  
  Proposed fix: Replace the passage from “Y_frozen 是” onward with “Y_frozen 是冻结的检验所报告的交叉年份；只用价格平稳日的数据计算时，Y_calm 是最早满足下列条件的年份：此后每一年都是‘美元领先’。其他类别为 C2（仅用价格平稳日的数据时，交叉更早）、C3（仅用价格平稳日的数据时，交叉更晚或没有交叉）和 C4（无法识别）。”
- **F24** (major, segment 118): “一个钱包通常由若干枚币组成” says a wallet is made up of coins. The English says it usually holds several coins.  
  Proposed fix: Replace the last sentence with “一个钱包通常管理多枚币。”
- **F25** (major, segment 124): “比特币的花费” can mean costs or expenditures, not bitcoin being moved.  
  Proposed fix: Replace the bracketed translation with “[与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]”.
- **F26** (critical, segment 144): “该研究的论断更少” is about how many claims the study makes. The label limits the scope of the claim to the part of the prediction that held.  
  Proposed fix: 这是我们第一项研究使用的结果标签：我们的预测只有一部分成立，因此研究结论的范围更窄。
- **F27** (critical, segment 146): “按 10,000 sats 或以上计算” can be read as counting all amounts at or above that threshold, not using 10,000 sats or more as the rounding unit. “与主要结果并列” also removes the explicit requirement to state the 1,000-sat result next to the headline.  
  Proposed fix: Replace the last quotation with “只有以 10,000 sats 或更大的单位统计比特币整额时，美元领先才成立；1,000 sats 的结果在标题旁说明。趋势依然成立。”
- **F28** (major, segment 156): “规模段” does not clearly identify a band by the amount in each coin, and “该段持有的数量” presents the band as a holder rather than identifying its coin count as the denominator.  
  Proposed fix: 比较同一金额档中一年内被花费的币的枚数与该档币的总枚数。
- **F29** (critical, segment 164): “这些年间” drops the 2014–25 period, and “大额的币” does not identify Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with “[2014–25 年间，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]”.
- **F30** (critical, segment 177): “可能会联手让它变慢” suggests the miners might actually act together, potentially in the future. The English states that they had the ability to slow the network together and asks whether they exercised it.  
  Proposed fix: Replace the bracketed translation with “[比特币矿工当时有能力联手放慢出块速度。他们这么做了吗？]”.
- **F31** (major, segment 190): “比特币有时会变慢” makes a past observation sound like a general tendency and does not identify the network as the subject.  
  Proposed fix: Replace the bracketed translation with “[比特币网络有时运行得较慢。那时手续费涨了吗？]”.
- **F32** (major, segment 193): “按币的大小划分的手续费份额与持有份额之比” can be read as a ratio involving ownership. It does not identify Bitcoin or say that size and the denominator are based on the amount of bitcoin in the coins.  
  Proposed fix: Replace the visible heading with “按币所含比特币数额分组：手续费占比与比特币存量占比之比”, leaving the anchor unchanged.
- **F33** (major, segment 194): “持有份额” carries the same ownership reading into the accessible link text.  
  Proposed fix: 链接到“按币所含比特币数额分组：手续费占比与比特币存量占比之比”
- **F34** (critical, segment 196): “一组币持有每 100 个比特币中的 1 个” casts the group as an owner and makes the share of the total amount sound like a count of whole bitcoins. “你会预期” also drops the tentativeness of “you might expect”.  
  Proposed fix: 如果一组币包含的比特币占总量的每 100 份中的 1 份，你可能会预期这组币也占手续费总额的每 100 份中的 1 份。这个指标表示实际手续费占比是这一预期占比的多少倍：100 表示 100 倍。
- **F35** (critical, segment 198): “0.01 比特币以下” can include exactly 0.01, which the English excludes. “所持价值” also obscures that the denominator is the stock of bitcoin in the coins, not anyone’s reported holdings.  
  Proposed fix: 对每个日历年：以该年交易手续费中分摊给金额低于 0.01 比特币的币的占比，除以这些币所含的比特币占全部比特币存量的比例。每笔交易的手续费按各枚被花费的币所含比特币的数额比例分摊。存量在每个区块结束时统计，再取全年平均值。
- **F36** (critical, segment 202): “持有一侧计的是存放” suggests a deliberate act of storage. That side measures the bitcoin present in the coins, not anyone’s decision to store it.  
  Proposed fix: 币不是所有者，手续费归于交易。手续费一侧统计币被花费时分摊到的手续费，存量一侧统计各时点币中所含的比特币。因此，这个比值不是按人计算的手续费账单。
- **F37** (critical, segment 204): “小额币承担的手续费远多于其价值” says absolute fees exceed the coins’ value. The finding compares their share of fees with their share of bitcoin value. The citation also replaces, rather than retains, the English title.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [在比特币网络中，分摊到小额币的手续费占比远高于这些币所含的比特币占比]
- **F38** (major, segment 210): “老币与新币” can be read as older and newer currencies or issuance cohorts, rather than bitcoin coins grouped by age.  
  Proposed fix: 假设币龄较长和较短的比特币币份各自所占比例一直与 2013–16 年相同，据此推算比特币被花费的频率。
- **F39** (major, segment 216): “比特币的花费” can mean costs or expenditures, not bitcoin being moved.  
  Proposed fix: Replace the bracketed translation with “[与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]”.
- **F40** (critical, segment 224): “在这一日期前” can exclude the stated date, whereas “by that date” includes it. “最小的重要效应” also obscures that the plan sets a threshold for the smallest effect that would matter.  
  Proposed fix: 在运行确认性检验之前，我们会确定检验、定义、通过或不通过的规则，以及仍有实际意义的最小效应。在可能的情况下，我们还会在比特币的公开记录中留下方案的时间戳，以表明该方案最迟在所标日期就已存在。
- **F41** (critical, segment 228): “可能会联手” turns past capability into a suggestion that the miners might act together.  
  Proposed fix: Replace the bracketed translation with “[比特币矿工当时有能力联手放慢出块速度。他们这么做了吗？]”.
- **F42** (critical, segment 235): “之前几天” can mean just the few days immediately before the last day. The reference is the preceding days of the same two-week stretch.  
  Proposed fix: 与同一段两周时间内前面各天相比，最后一天比特币的出块速度慢了多少。
- **F43** (critical, segment 243): “可能会联手” turns past capability into a suggestion that the miners might act together.  
  Proposed fix: Replace the bracketed translation with “[比特币矿工当时有能力联手放慢出块速度。他们这么做了吗？]”.
- **F44** (critical, segment 257): “可能会联手” turns past capability into a suggestion that the miners might act together.  
  Proposed fix: Replace the bracketed translation with “[比特币矿工当时有能力联手放慢出块速度。他们这么做了吗？]”.
- **F45** (major, segment 261): “零基准” suggests a benchmark with value zero. Here the nulls are comparison series built from matched exchange rates.  
  Proposed fix: Replace the visible heading with “汇率匹配的对照基准（安慰剂货币）”, leaving the anchor unchanged.
- **F46** (major, segment 262): “匹配汇率零基准” repeats the misleading zero-benchmark label in the accessible link text.  
  Proposed fix: 链接到汇率匹配的对照基准（安慰剂货币）
- **F47** (critical, segment 264): “像真实货币一样涨落” allows merely similar fluctuations. The English says each comparison currency follows exactly the same rises and falls as its real counterpart.  
  Proposed fix: 我们虚构这些货币作为对照。每一种都与其对应的真实货币按完全相同的幅度涨跌，但没有人使用，所以其中出现的整额都只是偶然。
- **F48** (critical, segment 266): “任何整数都不会映射到另一个整数附近” changes the rule from round figures to all integers. “零基准” also makes the simulated comparisons sound like benchmarks fixed at zero.  
  Proposed fix: 出自方案：“其 16 个汇率匹配的对照基准（该货币自身的汇率 × 固定常数；这些常数的选取使任何一个整额都不会映射到另一个整额附近）”。把该货币的整额超额与其 16 个对照基准各自算出的同一指标作比较。
- **F49** (critical, segment 284): “这些年间” drops the 2014–25 period, and “大额的币” does not identify Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with “[2014–25 年间，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]”.
- **F50** (major, segment 292): “衡量……写入区块的时间，并对所有矿工加总” can be read as summing the timestamps themselves. The measurements pool blocks across all miners.  
  Proposed fix: 我们看到的是区块，而不是区块背后的人。我们的挖矿研究把所有矿工的区块合在一起，衡量出块速度和区块中写入的时间。
- **F51** (critical, segment 296): “可能会联手” turns past capability into a suggestion that the miners might act together.  
  Proposed fix: Replace the bracketed translation with “[比特币矿工当时有能力联手放慢出块速度。他们这么做了吗？]”.
- **F52** (major, segment 312): “多重签名揭示份额” can mean the share of multisignatures that get revealed. The denominator is spending events, and the heading also needs to identify Bitcoin.  
  Proposed fix: Replace the visible heading with “按币所含比特币数额分组：显露多重签名锁定条件的花费占比”, leaving the anchor unchanged.
- **F53** (major, segment 313): “多重签名揭示份额” repeats the ambiguous denominator in the accessible link text.  
  Proposed fix: 链接到“按币所含比特币数额分组：显露多重签名锁定条件的花费占比”
- **F54** (major, segment 315): “锁定脚本涉及多个密钥” is broader than saying that the lock named several keys. The English defines the lock as a spending rule; the translation immediately narrows it to a script.  
  Proposed fix: 在同一金额档内单独被花费的币中，锁定条件列出多个密钥的币占多少。锁定条件是花费一枚币时必须满足的规则。
- **F55** (major, segment 317): “币的比特币价值” does not clearly say that the bands use the amount of bitcoin in a coin, rather than its market value. “锁定脚本” also narrows the lock terminology used in the definition.  
  Proposed fix: 对每个时期和每个金额档，统计只花费一枚币的记录中，显露的锁定条件被该研究的冻结分类器判为多重签名（2-of-2、2-of-3 或其他 m-of-n 模式）的比例。按每枚币所含的比特币数额分档：低于 0.01、0.01 至 0.1、0.1 至 1、1 至 10、10 至 100，以及 100 或以上。每次花费只计一次。
- **F56** (critical, segment 321): “币不等于持有” does not convey the limitation that an individual coin is not a holding. “可能隐藏” also makes the capability to conceal multisig sound like uncertainty about whether Taproot can do so.  
  Proposed fix: 这个指标读取的是写明的锁定条件，而不是实际有多少个密钥参与签名。Taproot 可以隐藏多重签名花费，2023 至 2025 年间最为明显。一枚币不代表某个持有者的持仓，而且只能看到已被花费的币。
- **F57** (major, segment 323): “比特币的大额币” changes the comparative “bigger” into a fixed group of large coins.  
  Proposed fix: Replace the translation after the link with “ [金额较大的比特币币份，其锁定条件列出的密钥会更多吗？]”.
- **F58** (critical, segment 329): “整数金额” extends the measure to any whole-number amount. The English refers to round figures such as 500 and 5,000.  
  Proposed fix: 在每 100 枚纳入统计的币中，按某种货币计值，有多少枚的金额接近 500 或 5,000 这类整额？这个数字已扣除预计仅由偶然因素产生的枚数。
- **F59** (critical, segment 331): “接近整数美元” changes the exclusion rule: it would exclude coins near any whole dollar, not just those near a round dollar figure.  
  Proposed fix: 对于美元以外的货币，先排除换算后金额接近美元整额的币，以及所含比特币数额接近 0.001 比特币的整数倍的币。
- **F60** (critical, segment 335): “与美元相似的币” does not identify the excluded observations. These are coins whose dollar-equivalent values resemble round dollar amounts.  
  Proposed fix: Replace the last sentence with “剔除换算成美元后接近美元整额的币，会去掉每种货币用于判定接近整额的区间的一部分；偶然水平的估计会对此作出校正。”
- **F61** (major, segment 337): “整数美元数额” means any whole-dollar amount, and the translated title drops the $50 example that shows what “round” means.  
  Proposed fix: Replace the translation after the link with “ [比特币金额换算成美元后，是否与 $50 这类美元整额相符？]”.
- **F62** (critical, segment 343): “若干个一千 sats 整数” does not clearly define which amounts qualify. The criterion is an integer multiple of one thousand sats.  
  Proposed fix: 金额恰好是一千 sats 的整数倍的币所占的比例。sat 是比特币的一亿分之一。
- **F63** (critical, segment 357): “金额为整万 10,000 sats” can read as requiring exactly 10,000 sats. The examples show that the criterion is an integer multiple of 10,000 sats.  
  Proposed fix: 金额恰好是 10,000 sats 的整数倍的币所占的比例，例如恰好为 50,000 或 120,000 sats。sat 是比特币的一亿分之一。
- **F64** (critical, segment 371): “单靠运气所能达到的部分” suggests a ceiling on what chance can produce. The English subtracts what chance alone would be expected to produce.  
  Proposed fix: 先计算美元价值接近 $20 这类整额的币所占的比例，再扣除预计仅由偶然因素产生的比例。
- **F65** (major, segment 393): “加入成本高于自身价值” does not tell a standalone reader what is being added or what cost is compared. The heading also fails to identify Bitcoin.  
  Proposed fix: Replace the visible heading with “比特币：作为输入加入交易时，额外手续费高于币内金额的币占比”, leaving the anchor unchanged.
- **F66** (major, segment 394): “加入成本高于自身价值” leaves the object of “加入” and the relevant cost unclear in the accessible link text.  
  Proposed fix: 链接到“比特币：作为输入加入交易时，额外手续费高于币内金额的币占比”
- **F67** (critical, segment 396): “按同一固定手续费率定价” and “按 Taproot 或各自当前类型定价” suggest that the coins themselves are assigned a price. The calculation varies or fixes the cost of adding an input, not the value of the coins.  
  Proposed fix: 对每种签名类型和手续费率，基于某一区块处的未花费输出集合，统计币值不高于加入一个该类型输入所需手续费的币的占比。这笔手续费等于手续费率乘以输入的虚拟大小，每枚币的输入成本均按同一固定费率计算。另统计这些币所含的比特币占全部比特币的比例，以及相对于以下两种基准新达到这一条件的币的占比：所有币的输入成本均按 Taproot 计算，或每枚币的输入成本按各自当前类型计算。
- **F68** (critical, segment 398): “定价” again implies that the fee rate and signature type set coin prices, rather than the cost of adding an input.  
  Proposed fix: 对每种签名类型和手续费率，基于某一区块处的未花费输出集合，统计币值不高于加入一个该类型输入所需手续费的币的占比。这笔手续费等于手续费率乘以输入的虚拟大小，每枚币的输入成本均按同一固定费率计算。另统计这些币所含的比特币占全部比特币的比例，以及相对于以下两种基准新达到这一条件的币的占比：所有币的输入成本均按 Taproot 计算，或每枚币的输入成本按各自当前类型计算。
- **F69** (major, segment 400): The inline code beginning “share(scheme, fee rate)” was translated as “占比(方案, 手续费率)”. Inline code must remain unchanged.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F70** (major, segment 402): “固定的手续费价格” can be read as a fixed total fee, while the calculation fixes the fee rate. “花费结构” can be read as expenditure composition rather than the assumed layout of a spending transaction.  
  Proposed fix: Replace “一个固定的手续费价格；草案中的签名大小和假设的花费结构” with “采用一个固定的手续费率；采用草案中的签名大小和假定的花费交易结构”.
- **F71** (major, segment 404): The link replaces the required exact English title with Chinese alone. “小额币” also broadens “tiny coins” to small coins generally.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [如果采用新的比特币签名，成本会超过极小额币所含的比特币数额吗？]
- **F72** (major, segment 410): “一笔或两笔金额” can suggest one or two payments, not the separate pieces of bitcoin created by the transaction. “整数金额” also changes round amounts into any integer amounts.  
  Proposed fix: 这类交易产生一个或两个金额，分别对应它转出的一份或两份比特币。我们关于整额的主要统计数字以这类交易为基础。
- **F73** (critical, segment 422): “在被创建后 六个或七个区块被花费的币” makes the six or seven blocks difficult to parse as the elapsed interval. “两侧账龄” uses an accounting term and obscures which observations supply the comparison.  
  Proposed fix: 在币创建后相隔六个或七个区块时，实际被花费的币比根据两侧相邻区块间隔的花费枚数推算的预期多出多少，以百分点计。
- **F74** (major, segment 424): “账龄五个和八个” omits the block unit in the comparison and uses a term normally associated with the age of accounts or receivables. The comparison is based on how many blocks have passed since coin creation.  
  Proposed fix: 对每一年或每个月，先计算币创建后相隔六个或七个区块时的花费次数，比根据相隔五个和八个区块时的次数推算的预期多出多少；再减去在相隔 4、9、10 和 11 个区块时用同样方法测得的超额。这些对照间隔是预期不会出现集中花费的间隔。
- **F75** (critical, segment 442): “这些年间” drops the 2014–25 period, and “大额的币” does not identify Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with “[2014–25 年间，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]”.
- **F76** (critical, segment 448): “整数金额” changes the population being classified from round amounts to all whole-number amounts.  
  Proposed fix: Replace the opening with “一个整额按当日收盘时的美元价值，归入以下四个美元金额档之一：”. Keep the ranges and example unchanged.
- **F77** (major, segment 456): “整数美元数额” means any whole-dollar amount, and the translated title drops the $50 example.  
  Proposed fix: Replace the translation after the link with “ [比特币金额换算成美元后，是否与 $50 这类美元整额相符？]”.
- **F78** (critical, segment 468): “可能会联手” turns past capability into a suggestion that the miners might act together.  
  Proposed fix: Replace the bracketed translation with “[比特币矿工当时有能力联手放慢出块速度。他们这么做了吗？]”.
- **F79** (major, segment 502): “小到不值得在意” reads as advice to dismiss the result, rather than a label saying the measured effect is too small to matter in practice.  
  Proposed fix: 检验结果的通俗标签：通过了我们的检验、无法确定，或效应太小，没有实际意义。
- **F80** (major, segment 508): “比特币有时会变慢” makes a past observation sound like a general tendency and does not identify the network as the subject.  
  Proposed fix: Replace the bracketed translation with “[比特币网络有时运行得较慢。那时手续费涨了吗？]”.
- **F81** (major, segment 527): “空间的价格” and “便宜一端、中间位置或昂贵一端” can be read as prices for different parts of a block. The low, middle and high levels are fee rates for block space.  
  Proposed fix: 在两周内，比特币区块空间的手续费率通常是多少，分别看较低、中等和较高的水平。
- **F82** (critical, segment 533): “一笔大交易比一笔小交易占的分量更大” can be read as weighting by transaction amount. The comparison is weighted by the block space a transaction occupies.  
  Proposed fix: 这个指标显示的是为区块空间报出的手续费率，不是任何用户支付的手续费总额。低费率和高费率的分界点按区块空间划定，因此占用区块空间较多的交易权重更大。
- **F83** (major, segment 535): “比特币有时会变慢” makes a past observation sound like a general tendency and does not identify the network as the subject.  
  Proposed fix: Replace the bracketed translation with “[比特币网络有时运行得较慢。那时手续费涨了吗？]”.
- **F84** (major, segment 542): “该段的比特币总量” does not clearly distinguish the stock in the band from a cumulative total. “一个规模段一年内花费” also makes the band itself the spender.  
  Proposed fix: 用某一金额档一年内被花费的比特币数额，除以该档币中所含的比特币存量。数值为 10，表示一年内被花费的比特币数额是该档存量的十倍。
- **F85** (critical, segment 550): “这些年间” drops the 2014–25 period, and “大额的币” does not identify Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with “[2014–25 年间，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]”.

## Minimal-diff review, 2026-12-28

Segments [43, 102, 110, 144, 146, 156, 164, 177, 196, 198, 202, 204, 224, 228, 235, 243, 257, 264, 266, 284, 296, 312, 313, 314, 321, 329, 331, 335, 343, 357, 371, 396, 398, 402, 421, 422, 424, 442, 448, 468, 533, 542, 550] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The Chinese titles need to preserve the study period and the miners’ conditional claim, and several definitions need to distinguish more clearly what was counted, how it was counted, and what the result does not establish.

- **F86** (major, segment 102): “在此期间” replaces the explicit 2014–25 period with a reference that makes sense only beside the English title.  
  Proposed fix: Replace the square-bracketed translation with [2014–25 年间，比特币网络上的大额币比小额币更常被花费（即在链上转移），但近来差距缩小了].
- **F87** (critical, segment 110): “价格平稳日” narrows the protocol’s “calm days” to price stability without support in the supplied text and alternates with “平静日” for the same test population. “方案修订稿” also makes the amendment sound like a draft.  
  Proposed fix: Use “方案修订” for “protocol amendment” and “平静日” for “calm days” throughout, including in the definitions of Y_calm, C2 and C3.
- **F88** (critical, segment 146): “以 10,000 sats 或更大的单位统计比特币整额” can be read as a unit for reporting the results. The numerical condition is the increment used to decide which bitcoin amounts count as round.  
  Proposed fix: “只有在用 10,000 sats 或更大的步长判定比特币金额是否为整额时，美元领先才成立；按 1,000 sats 的步长得出的结果在标题旁列出。趋势依然成立。”
- **F89** (major, segment 164): “这些年间” leaves the 2014–25 period unstated, “大额的币” does not name Bitcoin, and “被花费得更多” can be read as a greater amount spent rather than more frequent spending.  
  Proposed fix: Replace the square-bracketed translation with [2014–25 年间，比特币网络上的大额币比小额币更常被花费（即在链上转移），但近来差距缩小了].
- **F90** (critical, segment 177): “当时有能力” presents the miners’ capacity as a definite historical fact rather than preserving the possibility expressed by “could.”  
  Proposed fix: Replace the square-bracketed translation with [比特币矿工如果联手，可能让新区块生成得更慢。他们这么做了吗？].
- **F91** (major, segment 224): “会确定” does not clearly say the rules are fixed before the run. “留下方案的时间戳……（时间戳）” repeats the label without making clear that the public record contains evidence that the plan already existed.  
  Proposed fix: 在运行确认性检验之前，检验、定义、通过或不通过的规则，以及有实际意义的最小效应都已事先定好。在可能的情况下，我们还会在比特币的公开记录中留下该方案的存在凭证（时间戳），表明该方案最迟在所标日期就已存在。
- **F92** (critical, segment 228): “可能会联手” makes the cooperation itself the possibility, whereas “could” concerns what miners could do if they cooperated. “让它变慢” also leaves the Chinese reader guessing what slows down.  
  Proposed fix: Replace the square-bracketed translation with [比特币矿工如果联手，可能让新区块生成得更慢。他们这么做了吗？].
- **F93** (critical, segment 243): “可能会联手让它变慢” suggests the miners might team up, rather than saying what they could achieve together. “它” leaves the thing being slowed unclear.  
  Proposed fix: Replace the square-bracketed translation with [比特币矿工如果联手，可能让新区块生成得更慢。他们这么做了吗？].
- **F94** (critical, segment 257): “可能会联手让它变慢” shifts the possibility to whether miners would team up and does not clearly say what would slow down.  
  Proposed fix: Replace the square-bracketed translation with [比特币矿工如果联手，可能让新区块生成得更慢。他们这么做了吗？].
- **F95** (major, segment 264): “按完全相同的幅度涨跌” can imply equal absolute changes. The fixed-multiplier construction in segment 266 preserves proportional changes, not absolute ones.  
  Proposed fix: 每种虚构货币的汇率都与其对应的真实货币汇率同步涨跌，涨跌比例完全相同。
- **F96** (major, segment 266): “整额超额” is unclear about what is excessive: it can sound as though the amounts themselves exceed a cutoff, rather than that round amounts occur more often than expected by chance.  
  Proposed fix: 把该货币中整额出现频率超出偶然预期的程度，与按其 16 个对照基准分别算出的同一指标作比较。
- **F97** (major, segment 284): “这些年间，大额的币被花费得更多” omits the years and Bitcoin from the Chinese title and can suggest greater spending volume rather than greater frequency.  
  Proposed fix: Replace the square-bracketed translation with [2014–25 年间，比特币网络上的大额币比小额币更常被花费（即在链上转移），但近来差距缩小了].
- **F98** (critical, segment 296): “可能会联手” makes the miners’ cooperation the possibility, rather than what cooperation could achieve. “它” does not name what would slow down.  
  Proposed fix: Replace the square-bracketed translation with [比特币矿工如果联手，可能让新区块生成得更慢。他们这么做了吗？].
- **F99** (major, segment 312): “多重签名揭示份额” can be read as the share of all multisig that was revealed, rather than the share of spent coins that reveal a multisig lock. “币的大小” also leaves the grouping variable unclear and the heading does not name Bitcoin.  
  Proposed fix: 按币所含比特币数额分组：已花费的币中显露多重签名锁定条件的占比<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F100** (major, segment 313): “花费占比” leaves the denominator unclear and can be read as a share of the amount spent. The accessible link label should name the same measure as the corrected heading.  
  Proposed fix: 链接到“按币所含比特币数额分组：已花费的币中显露多重签名锁定条件的占比”
- **F101** (critical, segment 321): “2023 至 2025 年间最为明显” turns a qualification about when Taproot hides multisig spends into a claim about when the effect was most apparent. “某个持有者的持仓” also adds a specific holder where the English simply distinguishes a coin from a holding.  
  Proposed fix: Taproot 可以使多重签名花费不显露出来，主要是在 2023 至 2025 年间。单枚币不等同于持仓，而且只能看到已被花费的币。
- **F102** (critical, segment 331): “1、2、2.5 或 5 × 10ⁿ” can be read as applying the power of ten only to 5. “再除以全部符合条件的币” also fails to specify that the denominator is the number of eligible coins, not their value.  
  Proposed fix: 针对某种货币，按币的金额档统计：按当日价格，先数出金额与某个整额相差不超过 1% 的币，再减去预计仅因偶然因素出现的枚数，最后除以全部符合条件的币的枚数。整额是将 1、2、2.5 或 5 中的任一数值乘以 10ⁿ 后得到的货币金额。
- **F103** (critical, segment 396): “加入一个该类型输入所需手续费” omits what the input is added to. The threshold is the additional fee for adding one input to a transaction, not the total fee for a transaction that includes that input.  
  Proposed fix: 统计币的金额不高于在一笔交易中增加一个该类型的输入所需额外手续费的币的占比。
- **F104** (critical, segment 398): “每枚币都按同一固定手续费率定价” and “按 Taproot 或各自当前类型定价” imply that the coins themselves are priced. What changes is the estimated fee to add an input, not the bitcoin amount in the coin.  
  Proposed fix: 每枚币的输入成本都按同一固定手续费费率计算；同时给出这些币所含的比特币占全部比特币的比例，以及相对于以下两种基准新符合上述条件的币的占比：所有币的输入成本均按 Taproot 计算，或每枚币的输入成本按各自当前类型计算。
- **F105** (critical, segment 424): “花费次数” can be read as a count of spending events or transactions. The measure counts spent coins, as segment 422 makes explicit.  
  Proposed fix: 对每一年或每个月，先计算在创建后相隔六个或七个区块时被花费的币的枚数，比根据相隔五个和八个区块时被花费的币的枚数推算出的预期多出多少；再减去在相隔 4、9、10 和 11 个区块时用同样方法测得的超额。这些对照间隔是预期不会出现集中花费的间隔。
- **F106** (major, segment 442): “这些年间，大额的币被花费得更多” depends on the English for the period and subject, and “更多” can be read as an amount rather than a frequency.  
  Proposed fix: Replace the square-bracketed translation with [2014–25 年间，比特币网络上的大额币比小额币更常被花费（即在链上转移），但近来差距缩小了].
- **F107** (critical, segment 468): “可能会联手让它变慢” reads as a possibility that miners might team up, not as a possibility that coordinated action could slow block production. “它” is also unclear.  
  Proposed fix: Replace the square-bracketed translation with [比特币矿工如果联手，可能让新区块生成得更慢。他们这么做了吗？].
- **F108** (major, segment 533): “低费率和高费率的分界点” reads like one boundary separating low and high rates. The English describes separate cutoffs at the two ends of the block-space distribution.  
  Proposed fix: 低费率端和高费率端各自的界值都按区块空间划定，因此占用区块空间较多的交易权重更大。
- **F109** (major, segment 550): “这些年间，大额的币被花费得更多” does not state the years or name Bitcoin, and makes the comparison sound as though it may be about the amount spent.  
  Proposed fix: Replace the square-bracketed translation with [2014–25 年间，比特币网络上的大额币比小额币更常被花费（即在链上转移），但近来差距缩小了].

## Minimal-diff review, 2026-12-28

Segments [1, 4, 8, 10, 11, 15, 21, 28, 36, 40, 41, 42, 43, 45, 47, 49, 51, 52, 53, 55, 57, 59, 61, 63, 67, 75, 90, 93, 94, 96, 98, 100, 102, 104, 105, 106, 107, 108, 110, 112, 114, 118, 124, 138, 141, 142, 143, 144, 146, 148, 150, 152, 156, 164, 171, 177, 181, 182, 184, 186, 188, 190, 192, 193, 194, 195, 196, 198, 200, 202, 204, 206, 207, 208, 209, 210, 212, 214, 216, 218, 222, 224, 228, 235, 243, 249, 257, 261, 262, 263, 264, 266, 268, 270, 272, 276, 284, 287, 288, 290, 292, 294, 296, 298, 300, 301, 302, 303, 305, 307, 309, 311, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 337, 339, 343, 351, 357, 365, 371, 379, 390, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 416, 419, 420, 421, 422, 424, 426, 428, 430, 432, 442, 445, 446, 447, 448, 450, 452, 454, 456, 458, 468, 474, 482, 488, 496, 502, 508, 512, 513, 514, 515, 517, 519, 521, 523, 527, 533, 535, 542, 550, 553, 554, 555, 557, 559, 561, 563, 565] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.10.

仅在完成下列修正后，才适合以标明为译文的形式发布。现译文有几处改变了研究的时间范围、检验条件或统计口径，也有重复出现的研究标题未保留原文的时态或限定。

- **F110** (critical, segment 21): “有时会变慢”把过去观察到的情况写成一般规律，也未说清变慢的是出块速度。  
  Proposed fix: [比特币过去有时出块较慢。出块较慢时，手续费上涨了吗？]
- **F111** (major, segment 28): “老币与新币”容易被理解为老币种和新币种，或存量币和新发行的币；这里按每枚币已存在的时间分组。  
  Proposed fix: 一种跨年份比较花费的方法，使各币龄组的占比保持不变，从而避免存在时间较长的币增多时，看起来像是花费减少了。
- **F112** (major, segment 36): “比特币的花费”可被理解为使用比特币的支出或成本；原题问的是比特币本身在链上被花费得更多还是更少。  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F113** (major, segment 40): “起点归档代理”把分档起点估算误写成归档或代理机制，没有说明用什么来估算。  
  Proposed fix: 将标题中的“起点归档代理”改为“用区块分档起点估算币的创建时间”，保留后面的标签不变。
- **F114** (major, segment 41): “链接到 起点归档代理”沿用了误译的条目名，使无障碍链接标签指向含义不明的概念。  
  Proposed fix: 链接到“用区块分档起点估算币的创建时间”
- **F115** (major, segment 49): “比特币的花费”可被理解为使用比特币的支出或成本，而不是比特币在链上的转移。  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F116** (critical, segment 61): “有时会变慢”把过去的观察写成一般规律，也未说清变慢的是出块速度。  
  Proposed fix: [比特币过去有时出块较慢。出块较慢时，手续费上涨了吗？]
- **F117** (critical, segment 75): “有时会变慢”把过去的观察写成一般规律，也未说清变慢的是出块速度。  
  Proposed fix: [比特币过去有时出块较慢。出块较慢时，手续费上涨了吗？]
- **F118** (critical, segment 102): “在此期间”使中文标题依赖前文，丢失了 2014–25 年的范围；“更常”又把原文的“spent more”限定为频次。  
  Proposed fix: [2014–25 年，比特币中金额较大的币被花费得更多，但近来差距缩小了]
- **F119** (critical, segment 108): “得出的答案与此前是同一年”可能被读成两次得出答案的时间在同一年；C1 比较的是两次计算所得到的交叉年份。  
  Proposed fix: C1 表示重新计数得出的交叉年份与此前相同。
- **F120** (major, segment 110): “方案修订稿”把修订写成了草稿；“已在平静日得到确认”容易被读成确认工作是在那些日子进行，而不是确认依据仅来自那些日子的数据。  
  Proposed fix: 出自方案修订中的“页面规则”：“C1：Y_calm 等于 Y_frozen”意为“可以报告交叉年份，并注明该年份已用价格平稳日的数据确认”。Y_frozen 是冻结的检验所报告的交叉年份；只用价格平稳日的数据计算时，Y_calm 是最早满足下列条件的年份：此后每一年都是“美元领先”。其他类别为 C2（仅用价格平稳日的数据时，交叉更早）、C3（仅用价格平稳日的数据时，交叉更晚或没有交叉）和 C4（无法识别）。
- **F121** (major, segment 118): “钱包通常由若干枚币组成”把钱包管理的对象写成了钱包的组成部分。  
  Proposed fix: 一个钱包通常管理多枚币。
- **F122** (major, segment 124): “比特币的花费”可被理解为使用比特币的支出或成本，而不是比特币在链上的转移。  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F123** (critical, segment 164): “这些年间”没有交代原文的 2014–25 年范围；“大额的币”也没有在独立使用的中文标题里点明比特币。  
  Proposed fix: [2014–25 年，比特币中金额较大的币被花费得更多，但近来差距缩小了]
- **F124** (critical, segment 177): “当时有能力”把在矿工联手这一条件下的可能性写成了对当时能力的直接断言。  
  Proposed fix: [比特币矿工如果联手，就可能放慢出块速度。他们这么做了吗？]
- **F125** (critical, segment 190): “有时会变慢”把过去的观察写成一般规律，也未说清变慢的是出块速度。  
  Proposed fix: [比特币过去有时出块较慢。出块较慢时，手续费上涨了吗？]
- **F126** (major, segment 193): “币的大小”没有说明是所含比特币的数额；“持有份额”容易被理解为持有者的份额，没有交代分母是该组币占比特币存量的比例。  
  Proposed fix: 将标题改为“按币所含的比特币数额分组：手续费占比与比特币存量占比之比”，保留后面的标签不变。
- **F127** (major, segment 194): “币的大小”和“持有份额”在独立的链接标签中没有说明分组依据和比值的分母。  
  Proposed fix: 链接到“按币所含的比特币数额分组：手续费占比与比特币存量占比之比”
- **F128** (major, segment 210): “老币与新币”容易被理解为老币种和新币种，或存量币和新发行的币；这里固定的是按币已存在时间划分的各组占比。  
  Proposed fix: 假设按币已存在时间划分的各组占比始终与 2013–16 年相同，据此推算比特币被花费的频率。
- **F129** (major, segment 216): “比特币的花费”可被理解为使用比特币的支出或成本，而不是比特币在链上的转移。  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F130** (critical, segment 224): “会确定”没有保留确认性运行前就锁定规则的要求；“留下方案的时间戳”也没有说清公开记录留存的是能证明方案届时已存在的凭证。  
  Proposed fix: 在运行确认性检验之前，我们会锁定检验、定义、通过与否的规则，以及具有实际意义的最小效应。在可行时，我们还会在比特币的公开记录中留下凭证，证明该方案最迟在所标日期已经存在（时间戳）。
- **F131** (critical, segment 228): “可能会联手让它变慢”把联手后可能产生的效果改成了矿工可能采取行动的预测，“它”也没有指明出块速度。  
  Proposed fix: [比特币矿工如果联手，就可能放慢出块速度。他们这么做了吗？]
- **F132** (critical, segment 243): “可能会联手让它变慢”把联手后可能产生的效果改成了矿工可能采取行动的预测，“它”也没有指明出块速度。  
  Proposed fix: [比特币矿工如果联手，就可能放慢出块速度。他们这么做了吗？]
- **F133** (critical, segment 257): “可能会联手让它变慢”把联手后可能产生的效果改成了矿工可能采取行动的预测，“它”也没有指明出块速度。  
  Proposed fix: [比特币矿工如果联手，就可能放慢出块速度。他们这么做了吗？]
- **F134** (major, segment 261): “匹配汇率零基准”容易让人以为基准值或汇率为零；这里的 nulls 是用来作比较的对照基准。  
  Proposed fix: 将标题改为“汇率匹配的对照基准（安慰剂货币）”，保留后面的标签不变。
- **F135** (major, segment 262): “匹配汇率零基准”在链接标签里也会让人误以为基准值或汇率为零。  
  Proposed fix: 链接到“汇率匹配的对照基准（安慰剂货币）”
- **F136** (critical, segment 264): “按完全相同的幅度涨跌”可被理解为绝对变动量相等；这些对照汇率是以真实汇率乘固定常数得到的，保持相同的是涨跌比例。  
  Proposed fix: 每一种的汇率都与相应的真实货币汇率同步、按完全相同的比例涨跌，但没有人使用它，所以其中出现的整额都只是偶然。
- **F137** (major, segment 266): “整额超额”容易被读成金额本身超出某个整额；比较的是整额出现得超出基准多少。  
  Proposed fix: 将该货币中整额出现的超额量，与其 16 个对照基准下用同样方法算出的超额量逐一比较。
- **F138** (critical, segment 284): “这些年间”没有交代原文的 2014–25 年范围；“大额的币”也没有在独立使用的中文标题里点明比特币。  
  Proposed fix: [2014–25 年，比特币中金额较大的币被花费得更多，但近来差距缩小了]
- **F139** (major, segment 292): “并对所有矿工加总”容易让人以为先识别每个矿工再求和，或把区块上的时间相加；原文说的是将所有矿工的区块合在一起衡量。  
  Proposed fix: 我们看到的是区块，而不是区块背后的人。我们的挖矿研究把所有矿工产生的区块合在一起，衡量出块速度和区块上记录的时间。
- **F140** (major, segment 294): “只报告总量”增加了排他性，容易被理解为研究不报告出块速度等汇总指标，而原文的限制是不识别单个矿工。  
  Proposed fix: 我们的研究报告的是汇总结果，不识别单个矿工。
- **F141** (critical, segment 296): “可能会联手让它变慢”把联手后可能产生的效果改成了矿工可能采取行动的预测，“它”也没有指明出块速度。  
  Proposed fix: [比特币矿工如果联手，就可能放慢出块速度。他们这么做了吗？]
- **F142** (major, segment 312): “多重签名揭示份额”容易被理解为所有多重签名中被揭示的比例；实际分母是同一金额组内的单币花费。  
  Proposed fix: 将标题改为“按币所含的比特币数额分组：显露多重签名锁定条件的单币花费占比”，保留后面的标签不变。
- **F143** (major, segment 313): “显露多重签名锁定条件的花费占比”没有限定分母为单币花费，也没有和可见标题使用同一标签。  
  Proposed fix: 链接到“按币所含的比特币数额分组：显露多重签名锁定条件的单币花费占比”
- **F144** (major, segment 315): “大小组”没有说明按币的金额分组；“锁定脚本”又比原文所定义的“锁定条件”更窄，不能泛指花费时须满足的规则。  
  Proposed fix: 在同一金额档内单独被花费的币中，锁定条件列明了多个密钥的币所占的比例。锁定条件是花费一枚币时必须满足的规则。
- **F145** (major, segment 317): “揭示出的锁定脚本”把分类对象收窄为脚本；原文说分类的是花费时显露的锁定条件。  
  Proposed fix: 对每个时期和每个金额档：在单币花费中，显露的锁定条件被该研究已冻结的分类器判为多重签名（2-of-2、2-of-3 或其他 m-of-n 模式）的比例。
- **F146** (critical, segment 321): “2023 至 2025 年间最为明显”说的是隐藏现象何时最显眼，而不是多重签名花费主要在哪一时期被隐藏。  
  Proposed fix: Taproot 可以隐藏多重签名花费，这种隐藏主要发生在 2023 至 2025 年间。
- **F147** (major, segment 323): “大额币”把相对比较写成了一个固定金额类别；“锁定脚本”也比原标题的“锁定条件”更窄。  
  Proposed fix: [在比特币网络中，金额较大的币，其锁定条件是否列明更多密钥？]
- **F148** (major, segment 326): “计为整额”容易被理解为主动取整；“扣除偶然”也没有说明扣除的是预期由偶然产生的部分。  
  Proposed fix: 将标题改为“按某种货币计值时接近整额（扣除偶然因素的预期贡献）”，保留后面的标签不变。
- **F149** (major, segment 327): “计为整额（扣除偶然）”在链接标签中也容易被理解为取整，而不是衡量接近整额的程度并扣除偶然水平。  
  Proposed fix: 链接到“按某种货币计值时接近整额（扣除偶然因素的预期贡献）”
- **F150** (critical, segment 331): “币，减去……数量，再除以全部符合条件的币”没有明确分子和分母都按枚数计算，可能被理解为按比特币数额计算占比。  
  Proposed fix: 对某种货币和各金额档：按当日价格，统计价值与整额（1、2、2.5 或 5 乘以 10ⁿ 个货币单位）相差不超过 1% 的币的枚数，减去预计仅由偶然因素产生的枚数，再除以全部符合条件的币的枚数。
- **F151** (critical, segment 337): “整数美元数额”把特定的美元整额扩大为任意整数美元金额，中文标题还漏掉了 $50 的例子。  
  Proposed fix: [比特币金额是否与 50 美元这类美元整额相符？]
- **F152** (major, segment 393): “加入成本”没有说明是把币作为输入加入交易的成本；标题里的“币”也没有点明比特币。  
  Proposed fix: 将标题改为“比特币中，作为输入加入交易的成本超过自身价值的币所占比例”，保留后面的标签不变。
- **F153** (major, segment 394): “加入成本高于自身价值的币”在链接标签中同样没有交代加入什么，也没有点明是比特币。  
  Proposed fix: 链接到“比特币中，作为输入加入交易的成本超过自身价值的币所占比例”
- **F154** (major, segment 396): “加入一个该类型输入所需手续费”漏掉了加入的对象是交易，未明确这里计算的是为交易多加一个输入的手续费。  
  Proposed fix: 统计自身价值不高于向交易中加入一个该类型输入所需手续费的币的占比。
- **F155** (critical, segment 398): “每枚币……定价”以及“按 Taproot 或各自当前类型定价”把对新增输入手续费的估算写成了给币本身定价，混淆了比较的两侧。  
  Proposed fix: 对每种签名类型和手续费率：从某一区块的未花费输出集合中，统计自身价值不高于向交易中加入一个该类型输入所需手续费的币的占比。该手续费等于手续费率乘以输入的虚拟大小；每枚币的输入成本均按同一固定手续费率计算。另统计这些币所含的比特币占全部比特币的比例，以及相对于两种基准分别新增的符合该条件的币的占比：一种基准将所有币的输入成本都按 Taproot 计算，另一种按每枚币当前的类型计算。
- **F156** (major, segment 400): 译文改写了必须原样保留的行内代码；“在对数刻度上均匀分布”还容易把公式采用的放置规则读成观测到的分布。  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F157** (major, segment 404): 链接中用中文替换了应保留的英文研究标题；“更贵”也没有说清比较的是采用新签名所需的费用和极小额币所含比特币的价值。  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [如果采用新的比特币签名，所需费用会超过极小额币所含比特币的价值吗？]
- **F158** (critical, segment 410): “整数金额数字”把涉及特定整额的主要统计写成了涉及任意整数金额的数字，改变了使用这类交易的指标。  
  Proposed fix: 产生一个或两个金额的交易。这里的金额指交易转出的各份比特币。我们的主要整额统计使用这类交易。
- **F159** (critical, segment 424): “花费次数”及“五个和八个区块时的次数”可被理解为交易或操作次数；这里的计数单位是被花费的币。  
  Proposed fix: 对每一年或每个月，先计算创建后相隔六个或七个区块时被花费的币有多少枚，比根据相隔五个和八个区块时被花费的币的枚数推算的预期多出多少；再减去在相隔 4、9、10 和 11 个区块时用同样方法测得的超额。这些对照间隔是预期不会出现集中花费的间隔。
- **F160** (critical, segment 442): “这些年间”没有交代原文的 2014–25 年范围；“大额的币”也没有在独立使用的中文标题里点明比特币。  
  Proposed fix: [2014–25 年，比特币中金额较大的币被花费得更多，但近来差距缩小了]
- **F161** (critical, segment 456): “整数美元数额”把特定的美元整额扩大为任意整数美元金额，中文标题还漏掉了 $50 的例子。  
  Proposed fix: [比特币金额是否与 50 美元这类美元整额相符？]
- **F162** (critical, segment 468): “可能会联手让它变慢”把联手后可能产生的效果改成了矿工可能采取行动的预测，“它”也没有指明出块速度。  
  Proposed fix: [比特币矿工如果联手，就可能放慢出块速度。他们这么做了吗？]
- **F163** (major, segment 502): “小到不值得在意”把效应小到没有实际意义的结果标签写成了劝读者不必关注的主观评价。  
  Proposed fix: 检验结果的通俗标签：通过了我们的检验、无法确定，或效应小到没有实际意义。
- **F164** (critical, segment 508): “有时会变慢”把过去的观察写成一般规律，也未说清变慢的是出块速度。  
  Proposed fix: [比特币过去有时出块较慢。出块较慢时，手续费上涨了吗？]
- **F165** (major, segment 527): “便宜一端、中间位置或昂贵一端”紧接“区块中的空间”，容易被读成区块内的位置；原文区分的是价格分布中的价位。  
  Proposed fix: 在两周内，比特币区块空间在较低、中间和较高价位上的典型价格分别是多少。
- **F166** (critical, segment 535): “有时会变慢”把过去的观察写成一般规律，也未说清变慢的是出块速度。  
  Proposed fix: [比特币过去有时出块较慢。出块较慢时，手续费上涨了吗？]
- **F167** (critical, segment 550): “这些年间”没有交代原文的 2014–25 年范围；“大额的币”也没有在独立使用的中文标题里点明比特币。  
  Proposed fix: [2014–25 年，比特币中金额较大的币被花费得更多，但近来差距缩小了]

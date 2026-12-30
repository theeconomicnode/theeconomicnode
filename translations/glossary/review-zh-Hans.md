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

Only after the fixes below. Several translated study titles lose their time period or change what the study asked, and several glossary entries could mislead readers about what was counted, compared, or confirmed.

- **F86** (major, segment 102): “在此期间” leaves the Chinese title without a time period of its own. The English title names 2014–25.  
  Proposed fix: [2014–25 年间，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]
- **F87** (major, segment 110): “方案修订稿” makes the amendment sound like a draft. The quoted rule also says “在平静日得到确认”, which can sound like the confirmation happened on those days rather than that it used the “价格平稳日” data defined immediately afterward.  
  Proposed fix: 将“出自方案修订稿”改为“出自方案修订”，将引文改为“可以说明交叉年份，并注明该年份已用价格平稳日的数据确认”。
- **F88** (major, segment 164): “这些年间” omits 2014–25, “大额的币” does not identify Bitcoin, and “被花费得更多” can mean a larger amount was spent rather than that larger coins were spent more often.  
  Proposed fix: [2014–25 年间，比特币中金额较大的币更常被花费，但近来差距缩小了]
- **F89** (major, segment 198): “以……除以……” makes the order of division harder to parse. After “全部比特币存量”, the bare “存量” can also be read as saying that only the total, not the amount in the specified group, is measured at each block and averaged.  
  Proposed fix: 对每个日历年：用该年交易手续费中分摊给金额低于 0.01 比特币的币的比例，除以这些币所含比特币占全部比特币存量的比例。每笔交易的手续费在该交易花费的各枚币之间，按各枚币所含的比特币数额分摊。每个区块结束时统计该组币所含的比特币数额和全部比特币存量，再分别取全年平均值。
- **F90** (critical, segment 224): “留下方案的时间戳，以表明” omits that the public record contains proof tied to the plan, and describes showing prior existence as a purpose rather than what that evidence establishes.  
  Proposed fix: 在可能的情况下，我们还会在比特币的公开记录中留下该方案的存在证明（即时间戳），表明方案最迟在所标日期已经存在。
- **F91** (critical, segment 228): “可能会联手” suggests miners might do it, rather than saying they could do it. “让它变慢” also leaves the Chinese title unclear about what would slow.  
  Proposed fix: [比特币矿工当时可以联手放慢出块速度。他们这么做了吗？]
- **F92** (critical, segment 243): “可能会联手让它变慢” turns past capability into possible behavior and leaves what would slow unclear.  
  Proposed fix: [比特币矿工当时可以联手放慢出块速度。他们这么做了吗？]
- **F93** (critical, segment 257): “可能会联手让它变慢” turns past capability into possible behavior and leaves what would slow unclear.  
  Proposed fix: [比特币矿工当时可以联手放慢出块速度。他们这么做了吗？]
- **F94** (major, segment 264): “按完全相同的幅度涨跌” can imply equal absolute changes. The comparison uses a scaled copy of the real exchange rate, so the changes match in proportion, not necessarily in absolute size.  
  Proposed fix: 每一种虚构货币都与对应的真实货币同步涨跌，涨跌比例完全相同。
- **F95** (major, segment 284): “这些年间，大额的币被花费得更多” drops the dates and Bitcoin from the translated title, and can be read as a claim about the amount spent rather than how often the coins were spent.  
  Proposed fix: [2014–25 年间，比特币中金额较大的币更常被花费，但近来差距缩小了]
- **F96** (critical, segment 296): “可能会联手让它变慢” turns past capability into possible behavior and leaves what would slow unclear.  
  Proposed fix: [比特币矿工当时可以联手放慢出块速度。他们这么做了吗？]
- **F97** (major, segment 312): “按币的大小划分的多重签名揭示份额” does not clearly say what the share is of; it can read as the share of multisignature locks that are revealed. “币的大小” also leaves the grouping variable unclear, and the heading does not name Bitcoin.  
  Proposed fix: Replace only the heading before the anchor with: 比特币：各金额档中，花费时显露多重签名锁定条件的币占已花费币的比例
- **F98** (major, segment 313): “链接到‘按币所含比特币数额分组：显露多重签名锁定条件的花费占比’” does not reproduce the visible heading it names. The accessible link label should identify the same heading.  
  Proposed fix: 链接到“比特币：各金额档中，花费时显露多重签名锁定条件的币占已花费币的比例”
- **F99** (critical, segment 321): “2023 至 2025 年间最为明显” says the hiding was most apparent then, rather than preserving the source’s qualification about where most of the hiding falls. “某个持有者的持仓” also makes the limitation sound specific to an individual’s market position.  
  Proposed fix: Taproot 可以隐藏多重签名花费，这主要涉及 2023 至 2025 年间的花费。一枚币不等于一笔持有量，而且只能看到已被花费的币。
- **F100** (critical, segment 331): “1、2、2.5 或 5 × 10ⁿ 个单位” can be read as applying the multiplier only to 5. The wording “币，减去……数量，再除以……币” also leaves the units of the calculation implicit: both the numerator and denominator use coin counts.  
  Proposed fix: 针对某种货币，按币的金额分组：按当日价格换算，统计金额与整额［（1、2、2.5 或 5）× 10ⁿ 个货币单位］相差不超过 1% 的币的枚数，减去预计由偶然因素产生的枚数，再除以符合条件的币的总枚数。
- **F101** (major, segment 396): “加入一个该类型输入所需手续费” drops the reference to adding the input to a transaction, which locates the measured cost.  
  Proposed fix: 将“币值不高于加入一个该类型输入所需手续费”改为“所含比特币数额不高于向一笔交易加入一个该类型的输入所需的手续费”。
- **F102** (critical, segment 398): “每枚币都按同一固定手续费率定价” and “把所有币都按 Taproot 或各自当前类型定价” make it sound as though the fee rate and signature type determine the coins’ value. They determine the input cost. “新越过这条线” also leaves the direction of the comparison unclear.  
  Proposed fix: 对每种签名类型和手续费率，按某一区块的未花费输出集合统计：币所含的比特币数额不高于向一笔交易加入一个该类型输入所需手续费的币的占比。这笔手续费等于手续费率乘以输入的虚拟大小；每枚币的输入成本都按同一固定手续费率计算。另统计这些币所含的比特币占全部比特币的比例，以及相对于两种基准分别新满足上述条件的币的占比：一种基准按 Taproot 计算所有币的输入成本，另一种按各枚币当前的类型计算。
- **F103** (critical, segment 424): “花费次数” can be read as a count of spending events or transactions. The measure counts individual coins spent at each age; one transaction can spend several coins.  
  Proposed fix: 对每一年或每个月，先统计创建后相隔六个或七个区块时被花费的币的枚数，减去根据相隔五个和八个区块时被花费的币的枚数推算出的预期枚数；再减去在相隔 4、9、10 和 11 个区块时用同样方法测得的超额。这些对照间隔是预期不会出现集中花费的间隔。
- **F104** (major, segment 442): “这些年间，大额的币被花费得更多” drops the dates and Bitcoin from the translated title, and can be read as a claim about the amount spent rather than how often the coins were spent.  
  Proposed fix: [2014–25 年间，比特币中金额较大的币更常被花费，但近来差距缩小了]
- **F105** (critical, segment 468): “可能会联手让它变慢” turns past capability into possible behavior and leaves what would slow unclear.  
  Proposed fix: [比特币矿工当时可以联手放慢出块速度。他们这么做了吗？]
- **F106** (major, segment 533): “低费率和高费率的分界点” can be read as one boundary dividing low from high rates. The source refers to separate cutoffs at the low and high ends, both weighted by block space.  
  Proposed fix: 费率分布的低端和高端各有一个按占用的区块空间划定的界点，因此占用区块空间较多的交易权重更大。
- **F107** (major, segment 550): “这些年间，大额的币被花费得更多” drops the dates and Bitcoin from the translated title, and can be read as a claim about the amount spent rather than how often the coins were spent.  
  Proposed fix: [2014–25 年间，比特币中金额较大的币更常被花费，但近来差距缩小了]

## Minimal-diff review, 2026-12-28

Segments [1, 4, 8, 10, 11, 15, 21, 28, 36, 40, 41, 42, 43, 45, 47, 49, 51, 52, 53, 55, 57, 59, 61, 63, 67, 75, 90, 93, 94, 96, 98, 100, 102, 104, 105, 106, 107, 108, 110, 112, 114, 118, 124, 138, 141, 142, 143, 144, 146, 148, 150, 152, 156, 164, 171, 177, 181, 182, 184, 186, 188, 190, 192, 193, 194, 195, 196, 198, 200, 202, 204, 206, 207, 208, 209, 210, 212, 214, 216, 218, 222, 224, 228, 235, 243, 249, 257, 261, 262, 263, 264, 266, 268, 270, 272, 276, 284, 287, 288, 290, 292, 294, 296, 298, 300, 301, 302, 303, 305, 307, 309, 311, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 337, 339, 343, 351, 357, 365, 371, 379, 390, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 416, 419, 420, 421, 422, 424, 426, 428, 430, 432, 442, 445, 446, 447, 448, 450, 452, 454, 456, 458, 468, 474, 482, 488, 496, 502, 508, 512, 513, 514, 515, 517, 519, 521, 523, 527, 533, 535, 542, 550, 553, 554, 555, 557, 559, 561, 563, 565] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.09.

Only after the fixes below. Several translated citations lose the study period, turn a past observation into a general claim, or change what the research question asks. The glossary also needs corrections to several measurement definitions, one limitation, and an inline formula that must remain unchanged.

- **F108** (critical, segment 21): “有时会变慢” turns the past observation “sometimes ran slow” into a general tendency and leaves unclear what slowed.  
  Proposed fix: Replace the bracketed translation with [比特币网络过去有时生成新区块较慢。那些时候，手续费上涨了吗？]
- **F109** (major, segment 28): “老币与新币” can mean old and new currencies or coins issued at different times. The comparison fixes the mix by how long each piece of bitcoin has existed.  
  Proposed fix: 一种跨年份比较花费（即在链上转移，不一定是支付）的方法，使不同年份的结果可比。每枚币是一份独立的比特币。比较时，让创建时间距统计时点较久和较近的币各占固定比例，以免把较早创建的币变多误读为花费减少。
- **F110** (major, segment 36): “比特币的花费” can mean expenditure in bitcoin or the cost of using it. The title asks how much bitcoin is spent in the on-chain sense, not how much people pay.  
  Proposed fix: Replace the bracketed translation with [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F111** (major, segment 40): “起点归档代理” suggests an archiving agent. The proxy substitutes the start of a block interval for the creation time.  
  Proposed fix: 以区间起点代替创建时间<a class="perm" href="#bin-start-proxy" aria-label="Link to Bin-start proxy">#</a>
- **F112** (major, segment 41): “起点归档代理” names an archiving agent rather than the method that uses the interval start in place of the creation time.  
  Proposed fix: 链接到“以区间起点代替创建时间”
- **F113** (major, segment 49): “比特币的花费” can be read as expenditure or cost rather than bitcoin being moved on-chain.  
  Proposed fix: Replace the bracketed translation with [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F114** (critical, segment 61): “有时会变慢” changes a past observation about block production into a general tendency.  
  Proposed fix: Replace the bracketed translation with [比特币网络过去有时生成新区块较慢。那些时候，手续费上涨了吗？]
- **F115** (critical, segment 75): “有时会变慢” changes a past observation about block production into a general tendency.  
  Proposed fix: Replace the bracketed translation with [比特币网络过去有时生成新区块较慢。那些时候，手续费上涨了吗？]
- **F116** (critical, segment 102): “在此期间” drops the explicit 2014–25 study period from the Chinese title and makes it depend on the English title.  
  Proposed fix: Replace the bracketed translation with [2014–25 年，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]
- **F117** (major, segment 108): “得出的答案与此前是同一年” can be read as saying the two analyses produced their answers in the same calendar year. C1 means they identified the same crossover year.  
  Proposed fix: 这是我们第一项研究使用的标签。我们只用比特币价格平稳的日子重新统计。C1 表示这次重算得出的交叉年份与此前相同。
- **F118** (major, segment 118): “一个钱包通常由若干枚币组成” says the coins are components of the wallet. The English says that a wallet usually holds several coins.  
  Proposed fix: 一枚币是由一笔交易创建的一份独立的比特币。它只能整枚被花费（即在链上转移，不一定是支付），不能只花费其中一部分。一个钱包通常管理着多枚币。
- **F119** (major, segment 124): “比特币的花费” can be read as expenditure or cost rather than bitcoin being moved on-chain.  
  Proposed fix: Replace the bracketed translation with [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F120** (critical, segment 164): “这些年间” omits the 2014–25 study period. “大额的币” also fails to name Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with [2014–25 年，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]
- **F121** (critical, segment 177): “当时有能力” presents a time-specific assertion of ability in place of the hypothetical effect of miners acting together.  
  Proposed fix: Replace the bracketed translation with [比特币矿工如果联手，可能放慢出块速度。他们这么做了吗？]
- **F122** (critical, segment 188): “原本愿意付多少” can make the limitation sound like missing information about the sender’s original intended payment. The record does not reveal what the sender would have been willing to pay.  
  Proposed fix: 手续费显示的是付了多少，而不是为什么付。记录并不显示发送方会愿意付多少。
- **F123** (critical, segment 190): “有时会变慢” changes a past observation about block production into a general tendency.  
  Proposed fix: Replace the bracketed translation with [比特币网络过去有时生成新区块较慢。那些时候，手续费上涨了吗？]
- **F124** (major, segment 193): “币的大小” does not say that the groups are based on the amount of bitcoin, and “持有份额” can suggest an ownership share rather than the group’s share of the bitcoin stock.  
  Proposed fix: 按币所含的比特币数额分组：手续费占比与比特币存量占比之比<a class="perm" href="#fee-share-to-held-share-ratio" aria-label="Link to Fee share to held share, by coin size">#</a>
- **F125** (major, segment 194): “币的大小” and “持有份额” leave the grouping and the denominator unclear in the accessible link label.  
  Proposed fix: 链接到“按币所含的比特币数额分组：手续费占比与比特币存量占比之比”
- **F126** (major, segment 210): “老币与新币” can be read as a distinction between older and newer currencies or issuance, rather than between pieces of bitcoin that have existed for different lengths of time.  
  Proposed fix: 假定创建时间距统计时点较久和较近的币所占的比例始终与 2013–16 年相同，据此推算比特币被花费的频率。
- **F127** (major, segment 216): “比特币的花费” can be read as expenditure or cost rather than bitcoin being moved on-chain.  
  Proposed fix: Replace the bracketed translation with [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F128** (major, segment 224): “留下方案的时间戳” omits what is recorded: evidence of the plan’s existence. The English does not say that the plan itself is placed in Bitcoin’s public record.  
  Proposed fix: Replace the second sentence with: 在可行的情况下，我们还会在比特币的公开记录中留下一份凭证，以证明该方案最迟在所标日期已经存在（即为方案加盖时间戳）。
- **F129** (critical, segment 228): “可能会联手让它变慢” puts the uncertainty on whether miners will act together. The English asks whether they exercised the ability to slow block production by acting together.  
  Proposed fix: Replace the bracketed translation with [比特币矿工如果联手，可能放慢出块速度。他们这么做了吗？]
- **F130** (critical, segment 243): “可能会联手让它变慢” suggests possible future coordination instead of asking whether miners used a possible way to slow block production.  
  Proposed fix: Replace the bracketed translation with [比特币矿工如果联手，可能放慢出块速度。他们这么做了吗？]
- **F131** (critical, segment 257): “可能会联手让它变慢” suggests possible future coordination instead of asking whether miners used a possible way to slow block production.  
  Proposed fix: Replace the bracketed translation with [比特币矿工如果联手，可能放慢出块速度。他们这么做了吗？]
- **F132** (major, segment 261): “零基准” suggests a benchmark fixed at zero. These are matched-rate comparison baselines, each of which can yield a nonzero result.  
  Proposed fix: 汇率匹配的对照基准（安慰剂货币）<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F133** (major, segment 262): “匹配汇率零基准” suggests a zero-valued benchmark rather than the matched-rate comparison baselines.  
  Proposed fix: 链接到“汇率匹配的对照基准（安慰剂货币）”
- **F134** (major, segment 264): “按完全相同的幅度涨跌” can imply identical absolute changes. Multiplying by a fixed constant preserves proportional exchange-rate changes, not absolute changes.  
  Proposed fix: 我们虚构这些货币作为对照。每一种的汇率都与对应真实货币的汇率按完全相同的比例涨跌，但没有人使用这些虚构货币，所以其中出现的整额都只是偶然。
- **F135** (major, segment 266): “整额超额” can be read as the amount by which a value exceeds a round figure. The comparison is about how much more often round amounts occur than expected by chance.  
  Proposed fix: Replace the final sentence with: 将该货币的整额出现频率超出偶然预期的程度，与其 16 个对照基准各自算出的同一指标作比较。
- **F136** (critical, segment 284): “这些年间” omits the 2014–25 study period. “大额的币” also fails to name Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with [2014–25 年，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]
- **F137** (major, segment 292): “并对所有矿工加总” can be read as adding up miner-level rates or timestamps. The research pools block observations across miners without identifying them.  
  Proposed fix: 我们看到的是区块，而不是区块背后的人。我们的挖矿研究把所有矿工产出的区块放在一起，衡量出块速度和写入区块的时间。
- **F138** (critical, segment 296): “可能会联手让它变慢” suggests possible future coordination instead of asking whether miners used a possible way to slow block production.  
  Proposed fix: Replace the bracketed translation with [比特币矿工如果联手，可能放慢出块速度。他们这么做了吗？]
- **F139** (major, segment 312): “多重签名揭示份额” can mean the fraction of all multisig locks that are revealed. The measure is the share of single-coin spends that reveal a multisig lock, grouped by the bitcoin amount in the coin.  
  Proposed fix: 按币所含比特币数额分组：单币花费中显露多重签名锁定条件的占比<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F140** (major, segment 313): “显露多重签名锁定条件的花费占比” does not identify the denominator as single-coin spends, so the accessible label can suggest a share of all spends.  
  Proposed fix: 链接到“按币所含比特币数额分组：单币花费中显露多重签名锁定条件的占比”
- **F141** (major, segment 315): “锁定脚本涉及多个密钥” broadens the criterion from a lock that names several keys to a script in which several keys are involved in any way. It also substitutes a technical term for the plain-language rule being defined.  
  Proposed fix: 在同一金额档内，单独被花费的币中，锁定条件列出多个密钥的币所占的比例。锁定条件是一枚币被花费前必须满足的规则。
- **F142** (critical, segment 321): “2023 至 2025 年间最为明显” says the hiding was most apparent then. The limitation concerns when hidden multisig spends were most prevalent, not when the hiding was easiest to see.  
  Proposed fix: Taproot 可以隐藏多重签名花费，这种情况在 2023 至 2025 年间最多。
- **F143** (critical, segment 331): “1、2、2.5 或 5 × 10ⁿ 个单位” can be read as applying the power-of-ten multiplier only to 5. It also leaves the subtraction and division worded as operations on coins rather than counts.  
  Proposed fix: Replace the first sentence with: 对某种货币和若干金额档，按当日价格统计与整额相差不超过 1% 的币的枚数；整额以该货币为单位，由 1、2、2.5 或 5 分别乘以 10ⁿ 得出。从实际枚数中减去预期仅由偶然因素产生的枚数，再除以所有符合条件的币的总枚数。
- **F144** (critical, segment 337): “整数美元数额” broadens the question to any whole-dollar amount, and the Chinese title omits the $50 example that identifies the kind of round figure meant.  
  Proposed fix: Replace the bracketed translation with [比特币金额换算成美元后，是否与 50 美元这类整额相符？]
- **F145** (major, segment 393): “加入成本” does not say what the coin is being added to. It can be read as the cost of adding a coin to the network rather than the extra fee for adding it to a transaction as an input.  
  Proposed fix: 加入交易作输入时，新增手续费高于所含比特币数额的币的占比<a class="perm" href="#share-of-coins-costing-more-than-they-hold" aria-label="Link to Share of coins costing more to add than they hold">#</a>
- **F146** (major, segment 394): “加入成本” leaves the accessible label unclear about the cost being measured: the additional fee for adding a transaction input.  
  Proposed fix: 链接到“加入交易作输入时，新增手续费高于所含比特币数额的币的占比”
- **F147** (major, segment 396): “加入一个该类型输入所需手续费” drops “to a transaction” from the definition. The comparison is to the additional fee for adding one input to a transaction, not a fee for an input in isolation.  
  Proposed fix: Replace that phrase with “在一笔交易中加入一个该类型输入所需的额外手续费”.
- **F148** (critical, segment 398): “每枚币都按同一固定手续费率定价” and “把所有币都按 Taproot 或各自当前类型定价” suggest that the coin values are repriced. The fixed fee rate and signature types are used to calculate input costs, not coin values.  
  Proposed fix: 对每种签名类型和手续费率，按某一区块的未花费输出集合统计：币值不高于在交易中加入一个该类型输入所需额外手续费的币占多少。该手续费等于手续费率乘以输入的虚拟大小，各枚币的输入成本均按同一固定手续费率计算。另统计这些币所含比特币占全部比特币的比例，以及相对两种基准新达到这一条件的币的占比：一种基准是所有币的输入成本均按 Taproot 计算，另一种是各币的输入成本按各自当前类型计算。
- **F149** (critical, segment 400): The inline formula was translated instead of preserved. In particular, “在对数刻度上均匀分布” can read as an observed distribution rather than a placement assumption used in the calculation.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F150** (major, segment 404): The translation replaces the linked English title with Chinese, contrary to the rule for citations of The Economic Node’s own pages.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [如果比特币采用新的签名类型，成本会不会超过小额币所含的比特币数额？]
- **F151** (critical, segment 410): “整数金额” substitutes any integer amount for a round amount. “一笔或两笔金额” can also suggest one or two payments rather than the distinct amounts the transaction creates.  
  Proposed fix: 一种生成一个或两个独立金额的交易，每个金额对应它转出的一份比特币。我们的主要整额统计采用这类交易。
- **F152** (critical, segment 424): “花费次数” can be read as counting transactions or episodes of spending. The measure counts coins spent at each age, as the preceding definition specifies.  
  Proposed fix: 对每一年或每个月，先计算创建后相隔六个或七个区块时被花费的币，比根据相隔五个和八个区块时的枚数推算的预期多出多少；再减去在相隔 4、9、10 和 11 个区块时用同样方法测得的超额。这些对照间隔是预期不会出现花费集中的间隔。
- **F153** (critical, segment 442): “这些年间” omits the 2014–25 study period. “大额的币” also fails to name Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with [2014–25 年，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]
- **F154** (critical, segment 456): “整数美元数额” broadens the question to any whole-dollar amount, and the Chinese title omits the $50 example.  
  Proposed fix: Replace the bracketed translation with [比特币金额换算成美元后，是否与 50 美元这类整额相符？]
- **F155** (critical, segment 468): “可能会联手让它变慢” suggests possible future coordination instead of asking whether miners used a possible way to slow block production.  
  Proposed fix: Replace the bracketed translation with [比特币矿工如果联手，可能放慢出块速度。他们这么做了吗？]
- **F156** (major, segment 502): “小到不值得在意” reads as advice to dismiss a result. The label says the measured effect was too small to have practical significance.  
  Proposed fix: 检验结果的通俗标签：通过了我们的检验、无法确定，或效应小到不具实际意义。
- **F157** (critical, segment 508): “有时会变慢” changes a past observation about block production into a general tendency.  
  Proposed fix: Replace the bracketed translation with [比特币网络过去有时生成新区块较慢。那些时候，手续费上涨了吗？]
- **F158** (major, segment 527): “便宜一端、中间位置或昂贵一端” can be read as positions within a block. The comparison is between low, middle, and high fee rates for block space.  
  Proposed fix: 在两周内，比特币区块空间的手续费率通常是多少，分别看费率较低、居中和较高的情况。
- **F159** (critical, segment 535): “有时会变慢” changes a past observation about block production into a general tendency.  
  Proposed fix: Replace the bracketed translation with [比特币网络过去有时生成新区块较慢。那些时候，手续费上涨了吗？]
- **F160** (critical, segment 550): “这些年间” omits the 2014–25 study period. “大额的币” also fails to name Bitcoin in the Chinese title.  
  Proposed fix: Replace the bracketed translation with [2014–25 年，比特币中金额较大的币更常被花费（即在链上转移），但近来差距缩小了]

## Minimal-diff review, 2026-12-29

Segments [11, 146, 180, 181, 182, 183, 185, 187, 189, 191, 193, 308] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation obscures what the glossary measure compares, describes recurring outputs as receipts of payment, and turns an observation about unchanged amounts into a claim about what caused them to stay unchanged.

- **F161** (major, segment 180): “价格波动后” puts the measurement only after the price swing, rather than comparing amounts across it. “超出部分” can be read as an excess amount of money; the measure is the difference between each observed share and its chance baseline.  
  Proposed fix: 比特币价格波动前后，重复出现的金额保持美元价值或比特币数额的比例与各自随机基准的差值<a class="perm" href="#recurring-amount-dollar-excess" aria-label="Link to Dollar-kept and bitcoin-kept excess of repeated amounts through price swings">#</a>
- **F162** (major, segment 181): The standalone link label repeats “价格波动后” and “超出部分”, obscuring both the before-and-after comparison and the fact that the excess is a difference in shares.  
  Proposed fix: 链接到“比特币价格波动前后，重复出现的金额保持美元价值或比特币数额的比例与各自随机基准的差值”
- **F163** (major, segment 183): “同一接收脚本反复收款” describes repeated receipts of payment. The source groups outputs by a recurring receiving script without classifying the outputs as payments.  
  Proposed fix: Replace “对于同一接收脚本反复收款的序列” with “对于按同一接收脚本归组的输出序列”.
- **F164** (major, segment 185): “同一接收脚本反复收款” again treats outputs grouped by script as receipts of payment.  
  Proposed fix: Replace “对于同一接收脚本反复收款的序列” with “对于按同一接收脚本归组的输出序列”.
- **F165** (major, segment 185): “这一幅度的所有波动” can mean moves of one exact size rather than all moves meeting the stated thresholds. “以占波动对的百分点计” does not clearly identify the pairs as output pairs spanning those price moves or say that percentage points are the unit of the difference.  
  Proposed fix: Replace the final sentence with “按日历年份、序列存续时间、两个输出的时间间隔和价格变动幅度档对输出对分层；达到上述涨跌幅门槛的价格变动都归入同一档。在每一层内的输出对之间随机打乱价格变动，共置换 100 次。用各自的观测比例减去同一比例在置换中的均值（即随机基准）。对于经历上述幅度价格变动的输出对，所得比例差以百分点表示。”
- **F166** (major, segment 187): The translation rewrites the inline formula, including the notation “share”, “mean_perm” and “price”. Inline code must remain unchanged.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F167** (critical, segment 189): “没有任何因素改变过的金额” claims that no factor acted to change the amounts. The limitation is observational: the Bitcoin side includes pairs whose amount in sats simply did not change.  
  Proposed fix: Replace “而比特币一侧也包含没有任何因素改变过的金额” with “而比特币一侧也包括以 sats 计的金额没有变化的输出对”.
- **F168** (major, segment 308): “汇总结果” could include averages or other summary statistics. The English specifically says the studies report totals.  
  Proposed fix: 我们的研究报告总计值，不识别单个矿工。

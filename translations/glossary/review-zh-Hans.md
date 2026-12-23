# Translation review: /zh/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `84bd59cc23b7226e337c02ab66262c5ca0f5cd21bde0ec6ec1d12ff7ba580f9b`; 22835 tokens in, 8187 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to clarify what two measurements use as inputs, what the eight categories refer to, and what the cited study found no evidence of.

## Findings

- **F1** (critical, segment 46): “2,015 个间隔，除以” can be read as dividing the time intervals themselves. The numerator is the count of intervals, not their duration.  
  Proposed fix: 对于一个完整的、包含 2,016 个区块的难度周期，用相邻区块之间的间隔数（2,015）除以首尾区块的时间戳相差的天数。
- **F2** (critical, segment 50): “最多约两小时的错乱” reads as disorder that can last for about two hours. The English gives the maximum approximate time difference when timestamps are out of order.  
  Proposed fix: 时间戳由矿工设定。后出区块的时间戳可能早于先出区块的时间戳，最多相差约两小时；与两周相比，这个差距很小。该指标衡量的是出块速度，而不是区块有多满。
- **F3** (major, segment 73): “一块独立的比特币” can sound like one bitcoin as a denomination. A coin here is a separate portion of bitcoin and need not be worth 1 BTC.  
  Proposed fix: 一份独立的比特币。
- **F4** (major, segment 114): “矿工写入区块的时间” can mean the time when miners write the blocks. The reset uses the time values that miners record inside the blocks.  
  Proposed fix: 重设难度时，使用的是矿工在区块中记录的时间戳。
- **F5** (major, segment 120): “他们真的这样做” can refer to miners carrying out the reset itself. The title says there is no sign that miners acted on the incentive created by the reset.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F6** (major, segment 133): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F7** (major, segment 148): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F8** (major, segment 154): “与不推时本应所在的位置相比” can be read as a comparison with the block’s expected position in the sequence. The comparison is between the recorded time and the time that would otherwise have been recorded.  
  Proposed fix: 最后一个区块记录的时间，比未发生偏移时本应记录的时间晚了多少。
- **F9** (major, segment 162): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F10** (critical, segment 249): After “一组大小相近的币”, the bare “八个” can be read as eight coins. It refers to eight size bands, and the stated amounts describe the lowest and highest bands.  
  Proposed fix: 由金额相近的币组成的一组。我们共划分八个规模段，最低一段为 1,000–10,000 sats，最高一段为 100 BTC 或以上。
- **F11** (major, segment 267): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F12** (major, segment 314): “最便宜……最贵的……交易” and “支付的价格” can be read as ranking transactions by the total fee paid. The entry describes the fee rate per unit of block space.  
  Proposed fix: 在一个为期两周的周期内，按手续费率从低到高排列交易，看处于最低十分之一、中间或最高十分之一的交易为每单位区块空间支付了多少手续费。

## Could not verify

- The segment pairs do not show whether the separately translated accessibility labels are inserted into the final page’s aria-label attributes.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.10.

Only after the fixes below. The changed segments omit the study period from five translated titles, shift several past-tense or hypothetical claims, and obscure what some glossary measures count.

- **F13** (critical, segment 21): “有时会变慢” turns a past observation into a general tendency and suggests that Bitcoin slowed down, rather than that it sometimes ran slowly.  
  Proposed fix: [比特币曾有过出块较慢的时候。那些时候，手续费上涨了吗？]
- **F14** (major, segment 28): “老币与新币” can be read as old versus newly issued bitcoin, rather than coins that have existed for longer or shorter periods.  
  Proposed fix: 一种公平比较不同年份花费情况的方法。它让存在时间较长和较短的币各自所占的比例在不同年份保持不变，这样就不会因为存在时间较长的币增多而显得花费减少。
- **F15** (major, segment 36): “比特币的花费” can mean expenses paid in bitcoin rather than bitcoin being moved on-chain. The translated title needs to make that distinction on its own.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F16** (critical, segment 49): “有时会变慢” turns a past observation into a general tendency and suggests that Bitcoin slowed down, rather than that it sometimes ran slowly.  
  Proposed fix: [比特币曾有过出块较慢的时候。那些时候，手续费上涨了吗？]
- **F17** (critical, segment 63): “有时会变慢” turns a past observation into a general tendency and suggests that Bitcoin slowed down, rather than that it sometimes ran slowly.  
  Proposed fix: [比特币曾有过出块较慢的时候。那些时候，手续费上涨了吗？]
- **F18** (critical, segment 90): “这些年间” leaves the 2014–25 study period out of the Chinese title. “大额的币” also leaves the standalone title without an explicit reference to Bitcoin.  
  Proposed fix: [2014–25 年，比特币的大额币被花费得更多，但近来与小额币的差距缩小了]
- **F19** (major, segment 96): “一个钱包通常由若干枚币组成” says a wallet is made up of coins. The English says a wallet usually holds several coins.  
  Proposed fix: 一个钱包里通常有几枚这样的币。
- **F20** (major, segment 102): “比特币的花费” can mean expenses paid in bitcoin rather than bitcoin being moved on-chain. The translated title needs to make that distinction on its own.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F21** (major, segment 122): “规模段” does not make clear that the coins are grouped by their individual amounts, and “该段持有的数量” makes the group sound like a holder rather than specifying the total number of coins in it.  
  Proposed fix: 比较同一金额档中一年内被花费的币的枚数与该档币的总枚数。
- **F22** (critical, segment 130): “这些年间” leaves the 2014–25 study period out of the Chinese title. “大额的币” also leaves the standalone title without an explicit reference to Bitcoin.  
  Proposed fix: [2014–25 年，比特币的大额币被花费得更多，但近来与小额币的差距缩小了]
- **F23** (critical, segment 143): “可能会联手” suggests that miners might choose to act together. The English says that, by acting together, they could slow Bitcoin down; it then asks whether they did.  
  Proposed fix: [比特币矿工如果联手，就有可能放慢出块速度。他们这么做了吗？]
- **F24** (critical, segment 156): “有时会变慢” turns a past observation into a general tendency and suggests that Bitcoin slowed down, rather than that it sometimes ran slowly.  
  Proposed fix: [比特币曾有过出块较慢的时候。那些时候，手续费上涨了吗？]
- **F25** (critical, segment 168): “可能会联手” suggests that miners might choose to act together. The English says that, by acting together, they could slow Bitcoin down; it then asks whether they did.  
  Proposed fix: [比特币矿工如果联手，就有可能放慢出块速度。他们这么做了吗？]
- **F26** (critical, segment 175): “之前几天” can limit the comparison to a few immediately preceding days, rather than the earlier days of the same two-week stretch.  
  Proposed fix: 在一段为期两周的时间里，比特币最后一天的出块速度比同一时段其余日子的出块速度慢多少。
- **F27** (critical, segment 183): “可能会联手” suggests that miners might choose to act together. The English says that, by acting together, they could slow Bitcoin down; it then asks whether they did.  
  Proposed fix: [比特币矿工如果联手，就有可能放慢出块速度。他们这么做了吗？]
- **F28** (critical, segment 197): “可能会联手” suggests that miners might choose to act together. The English says that, by acting together, they could slow Bitcoin down; it then asks whether they did.  
  Proposed fix: [比特币矿工如果联手，就有可能放慢出块速度。他们这么做了吗？]
- **F29** (critical, segment 212): “这些年间” leaves the 2014–25 study period out of the Chinese title. “大额的币” also leaves the standalone title without an explicit reference to Bitcoin.  
  Proposed fix: [2014–25 年，比特币的大额币被花费得更多，但近来与小额币的差距缩小了]
- **F30** (critical, segment 224): “可能会联手” suggests that miners might choose to act together. The English says that, by acting together, they could slow Bitcoin down; it then asks whether they did.  
  Proposed fix: [比特币矿工如果联手，就有可能放慢出块速度。他们这么做了吗？]
- **F31** (critical, segment 231): “若干个一千 sats 整数” does not clearly state the counting rule: a coin qualifies if its amount is an integer multiple of one thousand sats.  
  Proposed fix: 金额为一千 sats 的整数倍的币所占的比例。一个 sat 是比特币的一亿分之一。
- **F32** (critical, segment 245): “金额为整万 10,000 sats” can be read as requiring exactly 10,000 sats. The examples show that 10,000 sats is the multiple used to classify amounts.  
  Proposed fix: 金额为 10,000 sats 的整数倍的币所占的比例，例如金额恰好为 50,000 或 120,000 sats 的币。一个 sat 是比特币的一亿分之一。
- **F33** (critical, segment 259): “单靠运气所能达到” implies a ceiling on what chance can produce, rather than the share expected by chance alone.  
  Proposed fix: 美元价值接近 20 美元这类整额的币所占的比例，减去仅凭偶然因素预期会出现的比例。
- **F34** (major, segment 284): “也就是记录在比特币网络上的一笔或两笔金额” can equate the transaction itself with the recorded amounts. “整数金额数字” also suggests statistics for all integer amounts, not round amounts.  
  Proposed fix: 有一个或两个输出的交易，也就是在比特币网络上记录一笔或两笔金额的交易。我们关于整额的主要统计数据以这类交易为依据。
- **F35** (critical, segment 302): “这些年间” leaves the 2014–25 study period out of the Chinese title. “大额的币” also leaves the standalone title without an explicit reference to Bitcoin.  
  Proposed fix: [2014–25 年，比特币的大额币被花费得更多，但近来与小额币的差距缩小了]
- **F36** (critical, segment 314): “可能会联手” suggests that miners might choose to act together. The English says that, by acting together, they could slow Bitcoin down; it then asks whether they did.  
  Proposed fix: [比特币矿工如果联手，就有可能放慢出块速度。他们这么做了吗？]
- **F37** (major, segment 328): “比特币的花费” can mean expenses paid in bitcoin rather than bitcoin being moved on-chain. The translated title needs to make that distinction on its own.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F38** (major, segment 342): “比特币的花费” can mean expenses paid in bitcoin rather than bitcoin being moved on-chain. The translated title needs to make that distinction on its own.  
  Proposed fix: [与过去相比，比特币被花费（即在链上转移，不一定是支付）得更多还是更少？]
- **F39** (major, segment 348): “小到不值得在意” sounds like advice to disregard the result, rather than a result label describing a magnitude too small to matter in practice.  
  Proposed fix: 小到不具实际意义
- **F40** (critical, segment 354): “有时会变慢” turns a past observation into a general tendency and suggests that Bitcoin slowed down, rather than that it sometimes ran slowly.  
  Proposed fix: [比特币曾有过出块较慢的时候。那些时候，手续费上涨了吗？]
- **F41** (critical, segment 369): “有时会变慢” turns a past observation into a general tendency and suggests that Bitcoin slowed down, rather than that it sometimes ran slowly.  
  Proposed fix: [比特币曾有过出块较慢的时候。那些时候，手续费上涨了吗？]
- **F42** (major, segment 376): “一个规模段一年内花费的比特币” makes the group sound like a spender, and “持有量” sounds like someone's holdings. The measure compares the bitcoin amount spent from an amount band with the total bitcoin amount in that same band.  
  Proposed fix: 用某一金额档中一年内被花费的比特币数额，除以该档的比特币总量。结果为 10，表示前者是后者的十倍。
- **F43** (critical, segment 384): “这些年间” leaves the 2014–25 study period out of the Chinese title. “大额的币” also leaves the standalone title without an explicit reference to Bitcoin.  
  Proposed fix: [2014–25 年，比特币的大额币被花费得更多，但近来与小额币的差距缩小了]

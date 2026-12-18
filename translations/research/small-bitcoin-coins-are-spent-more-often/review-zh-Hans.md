# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `889ad4abfa7ee91ed836b3a658354f5853245b4ada4059892be156bc59116282`; 37222 tokens in, 9436 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish individual coin outputs from whole bitcoins, preserve the scope of the unresolved result, and clarify several measurement and validation statements.

## Findings

- **F1** (major, segment 1): “单枚小额比特币” can be read as a single whole bitcoin of low value, rather than a class of separate pieces of bitcoin. “整体转移得更少” can also be read as fewer transfers rather than less BTC moved.  
  Proposed fix: 比特币的小额币更常转移，但整体转移量减少
- **F2** (major, segment 2): “单枚金额低于 0.01 BTC 的比特币” makes “比特币” itself the countable unit. The threshold applies to each separate coin, not to a whole bitcoin.  
  Proposed fix: 比特币的小额币（金额低于 0.01 BTC）比2013-16年同币龄的币更常被花费。比特币整体的花费量减少；其中有多少只是因为币变老，目前尚无定论。
- **F3** (major, segment 4): “单枚小额比特币” can be read as a single whole bitcoin of low value, rather than a class of separate pieces of bitcoin. “整体转移得更少” can also be read as fewer transfers rather than less BTC moved.  
  Proposed fix: 比特币的小额币更常转移，但整体转移量减少
- **F4** (major, segment 8): “单枚小额比特币” obscures the distinction between a separate coin and a whole bitcoin. “整体被花费得更少” can be read as a frequency claim parallel to the first clause, rather than a decrease in the amount spent.  
  Proposed fix: <b>比特币的小额币比过去同币龄的币更常被花费，而比特币整体的花费量减少；其中有多少只是因为币变老，目前尚无定论。</b>
- **F5** (critical, segment 40): “价值约相当于这些币的总和” does not clearly identify the denominator as the total BTC contained in the existing coins, rather than the number of coins or their market value.  
  Proposed fix: 按比特币金额计，2016–17年每年从已有币中花费的比特币，约相当于这些币所含比特币的总量（0.99 倍）。2023–25年约为这一总量的三分之二（0.63 倍）。
- **F6** (critical, segment 61): “只有它们的币龄发生了变化” can imply following the same individual coins as they age. The comparison changes the stock's age mix while holding the spending rate for each age fixed.  
  Proposed fix: <b>第一，只改变币龄构成</b>（第二个问题，即币的存量是否变老）：假设各币龄的币被花费的频率始终与2013–16年完全相同，只有存量的币龄构成发生变化。
- **F7** (critical, segment 99): “是否至少解释了一半的放缓也变得无法判定” narrows the English's unresolved result to the half-threshold test. This recap leaves the estimated share itself unresolved.  
  Proposed fix: 当我们精确统计每个期间开始时存在哪些币之后，这一占比估计降至约一半，但究竟占多少已无法确定。
- **F8** (critical, segment 105): “2022–25年每年 22%” presents 22% as exact by attaching “约” to the first period alone. The article explicitly describes both figures as approximate.  
  Proposed fix: 币龄四至八年的币：2013–16年每年约 2%，2022–25年每年约 22%。
- **F9** (critical, segment 113): “2022–25年每年 22%” presents 22% as exact by attaching “约” to the first period alone. The article explicitly describes both figures as approximate.  
  Proposed fix: 币龄四至八年的币：2013–16年每年约 2%，2022–25年每年约 22%。
- **F10** (critical, segment 136): “是否至少解释了一半也变得无法判定” replaces the uncertainty in “an unresolved half” with a specific question about crossing the half threshold.  
  Proposed fix: 精确统计每个期初存在哪些币之后，由币龄变老解释的占比估计降至约一半，但具体占比仍无法确定。
- **F11** (critical, segment 152): “是否至少解释了一半也变得无法判定” narrows “made it unresolved” to a threshold decision. In this answer, “it” refers to the share of the slowdown explained by older coins.  
  Proposed fix: 精确统计每个期初存在哪些币之后，由币龄变老解释的占比估计从约四分之三降至约一半，但究竟占多少仍无定论。
- **F12** (critical, segment 154): “公布的结果不会指明” limits the assurance to what appears in published results. The English separately says without that qualification that no address, transaction or holder is identified.  
  Proposed fix: 不会。我们只公布每个三个月期间、币龄组和大小组的总量，不识别任何地址、交易或持有者。
- **F13** (major, segment 180): “按2013–16年各币龄比率的预测” does not say which rates are used and can be mistaken for a prediction based on the proportions of the stock in each age group. The prediction uses spending rates by age. “较大的输出则不然” also risks being read as establishing the opposite for larger outputs.  
  Proposed fix: （低于 0.01 BTC 的输出被花费的频率高于根据2013–16年各币龄花费率得出的预测；金额较大的输出未显示出同样的结果）
- **F14** (critical, segment 183): “区块头时间并不总是按高度排序” can be read as saying the data were not always sorted by block height. The limitation is that the timestamps themselves do not always follow chronological order when the blocks are placed in height order.  
  Proposed fix: 季度边界是根据区块头时间确定的，但按区块高度排列时，区块头时间并不总是按时间先后排列；缺失的前序输出被跳过而不是计入。
- **F15** (major, segment 230): “把比特币链与交易所及其他中介机构联系起来” can read as a general association. The cited work linked on-chain records to identified types of intermediaries, which is the basis for the volume attribution that follows.  
  Proposed fix: <a href="https://www.nber.org/papers/w29396">Makarov 和 Schoar</a>（2021）将比特币链上的记录与交易所及其他中介机构相匹配：
- **F16** (major, segment 277): “30 秒速览” names a different section from “30 秒了解” in segment 10, even though the revision log is referring to that same section.  
  Proposed fix: &quot;30 秒了解&quot;缩短为四点
- **F17** (major, segment 285): “手写的” suggests literal handwriting. The contrast is between a manually entered website date and one generated from the revision log.  
  Proposed fix: 手动填写的&quot;最近重新评估&quot;日期已删除；页面现在显示根据本记录生成的&quot;最后修订&quot;日期。
- **F18** (critical, segment 289): “精确季度起点归属” does not identify what was assigned and can be read as referring to the placement of quarter boundaries. The withdrawn claim was about exactly which outputs belonged in each quarter's starting stock.  
  Proposed fix: 删去了能够精确确定哪些输出应计入各季度期初存量的说法，改为说明验证的局限；

## Could not verify

- The rendered charts, linked materials, and the “What survives the alternatives” table itself were not supplied. Their contents and displayed labels could not be checked against the translated references.

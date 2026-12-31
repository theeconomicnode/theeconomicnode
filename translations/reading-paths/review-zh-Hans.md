# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `429d63112b62c238de04af6541fd760b370176cfb8f851326e59c9398c0dcd9e`; 16507 tokens in, 7587 out; about $0.11.

## Verdict

Only after the fixes below. The Chinese translation changes what counts as a round amount, obscures the distinction between the number of coins and the amount of bitcoin, and alters the scope or strength of several claims.

## Findings

- **F1** (major, segment 2): In the standalone description, “被花费” can be read as being used to pay for something. The explanation in segment 19 does not travel with the description.  
  Proposed fix: 刚来这里？可以从一个关于货币的简单问题开始：比如，比特币是被花费（即在区块链上移动，不一定是支付），还是被存下来？看看我们的研究发现了什么，又有哪些问题是研究无法回答的。
- **F2** (major, segment 8): “被花费” is the first use of the term in the visible page text, but the explanation comes later. A reader choosing a question can mistake it for a question about purchases.  
  Proposed fix: <a href="#spent">比特币是被花费还是被存下来？</a>（这里的“花费”指在区块链上移动，不一定是支付。）
- **F3** (critical, segment 21): “以比特币计也同样常常是整数” changes round bitcoin amounts into whole numbers of BTC, excluding round fractional BTC values.  
  Proposed fix: 2025 年，价值低于 100 美元的小额币，其金额按美元计常常是整美元数；按比特币计，金额呈整齐数值的情况也同样常见。
- **F4** (major, segment 22): “以美元计为整额，还是以比特币计为整额” suggests a test for whole currency units rather than for round values in either unit.  
  Proposed fix: <b>为什么列入此路径：</b>它考察金额是如何写出的：按美元计是整齐的数值，还是按比特币计是整齐的数值。
- **F5** (critical, segment 24): The Chinese title replaces the exact study period “2014–25” with “在多年间” and leaves “被花费得更多” open to a reading about the total amount spent rather than how often the coins moved.  
  Proposed fix: Replace the bracketed translation with: ［2014–25 年，比特币中的大额币更常被花费，但近来差距缩小了］
- **F6** (critical, segment 25): “比特币数量相同” can mean the same number of coins. The comparison is for equal amounts of bitcoin, not equal coin counts.  
  Proposed fix: 近来差距已经缩小，但在这十二年里，按相同的比特币数额比较，大额币比小额币更常被花费。
- **F7** (major, segment 28): “比特币的花费” can mean expenditure on or in bitcoin. The title asks whether bitcoin itself was spent more or less than before.  
  Proposed fix: Replace the bracketed translation with: ［与以前相比，比特币被花费得更多了，还是更少了？］
- **F8** (major, segment 29): “小额比特币币” is a malformed name for the coins being compared. “原因尚无定论” also uses the glossary’s result-label wording in prose instead of simply saying that the reason is not known.  
  Proposed fix: 近来，比特币中的小额币比 2013–16 年存在时间相同的币更常被花费，尽管被花费的比特币总额更少；原因尚未弄清。
- **F9** (major, segment 30): “这是否只是因为” makes the frequency measurement itself the thing to be explained. The English separately says that the study measures frequency and asks whether coins simply got older.  
  Proposed fix: <b>为什么列入此路径：</b>它考察现有比特币整体被花费的频率，并探讨币是否只是存在得更久了。
- **F10** (major, segment 33): “整额” can be read as a whole-unit amount even though 0.001 BTC is an example of a round value. “谁在想什么” also introduces the question of who it was, rather than just what anyone was thinking.  
  Proposed fix: 人们倾向于用自己算账时采用的货币选取数值整齐的金额。像 50 美元这样的整齐数值，换成比特币就显得别扭；0.001 BTC 换成美元也显得别扭。数值整齐的金额可以提示它是以什么单位设定的，但不能证明任何人当时在想什么，也不能证明任何东西的价格。
- **F11** (major, segment 35): “以美元计为整额的频率，以及以比特币计为整额的频率” can make both measurements sound like counts of whole-unit values.  
  Proposed fix: <b>为什么列入此路径：</b>它衡量金额按美元计呈整齐数值的频率，以及按比特币计呈整齐数值的频率。
- **F12** (major, segment 37): “整美元数” makes the title sound as though the study tests all whole-dollar amounts, rather than round dollar figures such as $50. The Chinese title also spells out the digit-written example as “五十美元”.  
  Proposed fix: Replace the bracketed translation with: ［比特币金额换算成美元后，会落在 50 美元这样的整齐数值上吗？］
- **F13** (critical, segment 38): “整美元数” and “整欧元、整日元、整英镑和整人民币” change the comparison from round figures to whole currency units. That changes which amounts the finding is about.  
  Proposed fix: 2020 年以来，价值低于 10,000 美元的比特币金额，按美元计落在整齐数值上的情况比落在相邻数值上的更常见；按欧元、日元、英镑或人民币计落在整齐数值上的情况则少得多。
- **F14** (critical, segment 44): “比特币有时会变慢” reads as a general claim about what Bitcoin sometimes does. The English title refers to past slowdowns and asks what happened to fees on those occasions.  
  Proposed fix: Replace the bracketed translation with: ［比特币网络曾有过运行较慢的时候。那时手续费涨了吗？］
- **F15** (major, segment 45): “区块变慢” can be read as individual blocks taking longer to process. The finding concerns blocks arriving less often and the accompanying higher fees.  
  Proposed fix: 2016 至 2024 年间，区块出得较慢时，手续费较高，其中最低的手续费涨幅最大。
- **F16** (major, segment 46): “最便宜的交易涨幅最大” leaves it unclear what rose most: the cost of those transactions or their fee rates. The English specifies fee rates, for which the glossary gives “手续费费率”.  
  Proposed fix: <b>为什么列入此路径：</b>它显示，区块出得比平常慢时，手续费费率上升，其中手续费最低的交易费率涨幅最大。
- **F17** (major, segment 47): “扣留区块空间” suggests seizing or reserving space rather than deliberately leaving capacity unused. The limitation is that one group's behavior might not be visible in the aggregate figures.  
  Proposed fix: <b>它没有说明的：</b>它无法说明各矿工群体从未故意让区块空间闲置；如果只有一个群体这样做，汇总数据中可能看不出来。
- **F18** (major, segment 48): “比特币的花费” can mean expenditure on or in bitcoin. The title asks whether bitcoin itself was spent more or less than before.  
  Proposed fix: Replace the bracketed translation with: ［与以前相比，比特币被花费得更多了，还是更少了？］
- **F19** (critical, segment 54): “可以联手拖慢它” turns “could” into a flat statement of ability, and “它” leaves the Chinese title unclear about what might have slowed.  
  Proposed fix: Replace the bracketed translation with: ［比特币矿工如果联手，就有可能拖慢比特币网络。他们当时这样做了吗？］
- **F20** (critical, segment 55): “区块时间” can itself mean the time written on a block, obscuring the distinction between actual block timing and recorded times. “显示……均没有” also reads as an assertion of absence rather than a report of what the network-wide average revealed.  
  Proposed fix: 在比特币网络的 235 个为期两周的时段里，从全网平均结果看，无论是区块实际出现的时间，还是区块上记录的时间，都未显现出幅度大到足以视为有意义的规律。
- **F21** (critical, segment 57): “小于我们事先设定的重要程度的影响” makes the preset threshold a degree of importance. The English says it was an effect-size threshold and that smaller effects cannot be ruled out.  
  Proposed fix: <b>它没有说明的：</b>它无法排除单个矿工或一组矿工单独行动的可能，也无法排除幅度小于我们事先认定为有意义的阈值的影响。
- **F22** (critical, segment 58): “比特币有时会变慢” reads as a general claim about what Bitcoin sometimes does. The English title refers to past slowdowns and asks what happened to fees on those occasions.  
  Proposed fix: Replace the bracketed translation with: ［比特币网络曾有过运行较慢的时候。那时手续费涨了吗？］

## Could not verify

- Whether the cited titles and repeated section labels match the exact wording on the destination pages, which were not supplied.
- Whether the rendered buttons use the Chinese tooltips from segments 13–15 in place of the English title attributes shown in segment 12.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation changes several comparisons and limitations, including what is measured in the small-coin fee study and whether the threshold of 0.01 bitcoin is included.

- **F23** (critical, segment 15): “决定了” asks whether rewards and rules determine what happens. “Shape” asks whether they influence it, without implying that they determine the outcome.  
  Proposed fix: 奖励和规则会影响比特币系统中发生的事情吗？
- **F24** (major, segment 21): “步长” and “更细的步长” leave readers of this standalone summary to guess what the step controls: the amount interval used to decide what counts as round.  
  Proposed fix: 2025 年，按一种金额间隔判断哪些金额是整额时，以美元计为整额的金额比以比特币计为整额的金额更常见；改用更小的间隔时，以美元计为整额的金额反而更少见。
- **F25** (critical, segment 29): “已经存在的比特币被花费得更少” can be read as another statement about how often coins were spent. The second finding is about how much of the already-existing bitcoin was spent, not how often.  
  Proposed fix: 2023–25 年，小额币被花费的频率高于 2013–16 年同龄的币，但当时已存在的比特币中，被花费的部分更少；原因尚未弄清。
- **F26** (major, segment 32): “大额币” turns the relative comparison “bigger” into a fixed large-coin category, and “锁定脚本” adds jargon to a title that uses the plain word “locks.”  
  Proposed fix: Replace the bracketed title with “［在比特币上，金额较大的币，锁里的密钥也更多吗？］”.
- **F27** (critical, segment 33): “中等大小的币” and “微小币” do not make clear that the groups are defined by the amount of bitcoin in each coin. “涉及多个密钥” also loses the measured feature: the lock explicitly names several keys. “有些可能被隐藏了” leaves the referent unclear and can imply deliberate concealment.  
  Proposed fix: 2017–25 年，在比特币上单独被花费的币中，金额中等的币带有列出多个密钥的锁的比例，是金额极小的币的四倍多；有些这样的锁可能无法从记录中看出来。
- **F28** (major, segment 34): “大额币” replaces the relative “bigger” with a large-coin category. “涉及多个密钥的锁定脚本” does not specify that the lock lists the keys.  
  Proposed fix: <b>为什么列入此路径：</b>它检验这样一个问题：在比特币上，金额较大的币是否更常带有列出多个密钥的锁？
- **F29** (critical, segment 35): “币的大小” can mean data size rather than the amount of bitcoin in the coin. “其安全程度” also drops the past reference in “how safe it was.”  
  Proposed fix: <b>它没有说明的：</b>一枚币所含的比特币数额不代表任何人的财富，它的锁也不是衡量这枚币当时有多安全的指标。
- **F30** (critical, segment 42): “欧元、日元、英镑和人民币整额上多出的则少得多” does not make clear what the excess refers to. It is the excess in occurrences at round amounts over occurrences at neighboring amounts, not a difference in monetary value.  
  Proposed fix: 2020 年至 2026 年 11 月，价值低于 10,000 美元的比特币金额，按美元计时，落在整额上的比落在相邻金额上的多；按欧元、日元、英镑和人民币计时，整额在出现次数上比相邻金额多出的幅度要小得多。
- **F31** (major, segment 49): “添加交易批次的速度较慢” can read as slower processing of individual batches. The comparison concerns how frequently Bitcoin recorded batches of transactions.  
  Proposed fix: 2016 年至 2024 年，比特币一批批记录交易的频率较低时，手续费往往较高，其中低手续费按百分比计算涨幅最大。
- **F32** (major, segment 50): “其中便宜一端” does not identify what is cheaper. The largest percentage rise was at the low end of the fee-rate distribution, not among transactions with smaller amounts.  
  Proposed fix: <b>为什么列入此路径：</b>它显示，2016 年至 2024 年，在区块生成速度低于上一周期的两周周期内，手续费费率往往较高，其中较低的费率按百分比计算涨幅最大。
- **F33** (critical, segment 56): “到账” suggests a credit to an account or receipt of a payment, neither of which the English establishes. “这一隆起” also obscures what remained by 2025: a small part of the original excess over the expected count.  
  Proposed fix: 自 2015 年起的四年间，在比特币记录中出现约一小时后被花费的币比预期多；到 2025 年，超出预期的幅度只剩下原先的一小部分。
- **F34** (critical, segment 59): “小额币承担的手续费远多于其价值” says the fees exceed the coins’ value and makes the coins the fee bearers. The finding compares the share of fees assigned to small coins with their share of bitcoin.  
  Proposed fix: Replace the bracketed title with “［在比特币上，归到小额币的手续费份额远高于小额币所占的比特币份额］”.
- **F35** (critical, segment 60): “0.01 比特币以下” can include exactly 0.01 bitcoin; “under” excludes it.  
  Proposed fix: Replace “0.01 比特币以下的币” with “所含比特币不足 0.01 的币”.
- **F36** (major, segment 60): “这些币所持比特币份额” treats the coins as holders. The denominator is the share of bitcoin those coins account for.  
  Proposed fix: Replace “这些币所持比特币份额” with “这些币所占的比特币份额”.
- **F37** (critical, segment 61): “0.01 比特币以下” can include coins of exactly 0.01 bitcoin, which “under 0.01 bitcoin” excludes.  
  Proposed fix: Replace “0.01 比特币以下的币” with “所含比特币不足 0.01 的币”.
- **F38** (critical, segment 61): “承担的手续费是否超过其应占的份额” turns the comparison into a judgment about what coins ought to pay. It compares the fee share assigned to those coins with their share of bitcoin.  
  Proposed fix: Replace “的币承担的手续费是否超过其应占的份额” with “的币所分摊到的手续费份额，是否高于这类币所占的比特币份额”.
- **F39** (major, segment 63): “新的比特币签名……更贵” can be read as the purchase price of a signature rather than the fee incurred if it is used. “小额币” also loses the distinction between “tiny” and “small.” The link replaces the exact English title rather than retaining it with a bracketed translation, as required for cited pages.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a>［若采用新的比特币签名，所需手续费会超过极小额币所含的比特币数额吗？］
- **F40** (major, segment 64): “固定手续费价格” can be read as a fixed total fee rather than a fixed price used to calculate fees. “最轻” does not tell a standalone reader what is smaller, and “全都极小” does not say that the coins are tiny in the amount of bitcoin they contain.  
  Proposed fix: 在按同一固定单价计算手续费的模型中，若采用占用区块空间最少的新签名，比特币上近一半的币所需的手续费会超过各自所含的比特币数额；这些币的金额都极小。
- **F41** (major, segment 65): “它本身所含的价值” can be read as a market valuation. The comparison is with the amount of bitcoin the coin contains.  
  Proposed fix: <b>为什么列入此路径：</b>它检验这个问题：如果采用新的比特币签名，把一枚小额币加入交易所需的手续费会超过这枚币所含的比特币数额吗？
- **F42** (critical, segment 67): “决定了” changes the question from whether rewards and rules influence what happens to whether they determine it.  
  Proposed fix: 奖励和规则会影响比特币系统中发生的事情吗？
- **F43** (critical, segment 73): “小于我们预先设定的重要程度” compares effects with a level of importance. The limitation is about effects whose magnitude falls below the threshold set in advance for what would matter.  
  Proposed fix: <b>本研究未显示的：</b>本研究无法排除某一位矿工或某一组矿工单独行动的情况。我们事先定下了影响要达到多大才算重要；本研究也无法排除幅度低于这一门槛的影响。

## Minimal-diff review, 2026-12-28

Segments [15, 29, 33, 35, 42, 50, 57, 59, 60, 61, 64, 67, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to preserve which period and unit the findings refer to, distinguish what the records show from what may exist, and keep the final question from overstating the role of rewards and rules.

- **F44** (critical, segment 29): “当时” can point to 2013–16, the period just mentioned, rather than 2023–25. “被花费的部分更少” can also be read as a smaller absolute quantity rather than a smaller share of the bitcoin that already existed.  
  Proposed fix: 2023–25 年，小额币被花费的频率高于 2013–16 年存在时间相同的币；但与较早时期相比，已有比特币中被花费的比例更低。原因尚未弄清。
- **F45** (critical, segment 33): “带有列出多个密钥的锁的比例” states how often the coins had such a lock, but the finding is about how often the record showed one. The distinction matters because some locks may not be visible.  
  Proposed fix: 2017–25 年，研究统计了比特币上单独被花费的币中，记录显示其锁定脚本列有多个密钥的比例。金额中等的币的这一比例是金额极小的币的四倍多；有些这样的锁定脚本可能无法从记录中看出来。
- **F46** (major, segment 35): “它的锁” switches from the study’s “锁定脚本” to a generic lock, making it unclear which security feature the limitation concerns.  
  Proposed fix: <b>它没有说明的：</b>一枚币所含的比特币数额不代表任何人的财富，它的锁定脚本也不是衡量这枚币当时有多安全的指标。
- **F47** (major, segment 42): “按美元计时” and “按欧元、日元、英镑和人民币计时” can read as references to timing. Bare “整额” can also be mistaken for any whole-unit amount rather than the round figures compared with nearby amounts.  
  Proposed fix: 2020 年至 2026 年 11 月，价值低于 10,000 美元的比特币金额折算成美元后，落在整十、整百等整额上的频次高于落在相邻金额上的频次；折算成欧元、日元、英镑或人民币后，整额和相邻金额之间的这一频次差距则小得多。
- **F48** (major, segment 57): “到账” implies that funds were credited to someone’s account. The English asks how soon bitcoin moved after it appeared on the chain, without identifying an account or a recipient.  
  Proposed fix: <b>为什么列入此路径：</b>它检验这样一个问题：比特币在链上出现一小时后，被花费的频率是否异常偏高？这种现象是否持续了下去？
- **F49** (critical, segment 60): “所含比特币不足 0.01” leaves the threshold’s unit implicit. The English explicitly measures the amount in each coin in bitcoin.  
  Proposed fix: 在比特币上，2018–25 年间接受检验的五个年份中，分摊到金额不足 0.01 比特币的币上的手续费份额，约为这些币所占比特币份额的 60 至 140 倍。
- **F50** (critical, segment 61): “所含比特币不足 0.01” again leaves the unit implicit. The question sets a threshold of 0.01 bitcoin per coin, not a threshold on the number of coins.  
  Proposed fix: <b>为什么列入此路径：</b>它检验这样一个问题：在比特币上，分摊到金额不足 0.01 比特币的币上的手续费份额，是否高于这些币所占的比特币份额？
- **F51** (major, segment 64): “币所需的手续费” does not say what incurs the fee and can read as a cost of holding the coins. The modeled cost is the fee to spend them.  
  Proposed fix: 在按同一固定单价计算手续费的模型中，若采用占用区块空间最少的新签名，比特币上近一半的币被花费时，所需的手续费会超过各枚币所含的比特币数额；这些币的金额都极小。
- **F52** (critical, segment 67): “决定了” asks whether rewards and rules determine what happens, a stronger and more settled causal claim than the English question about whether they shape what happens. The identical question in segment 15 already uses “影响”.  
  Proposed fix: 奖励和规则会影响比特币系统中发生的事情吗？

## Minimal-diff review, 2026-12-28

Segments [15, 21, 25, 29, 33, 35, 41, 42, 49, 50, 57, 59, 60, 61, 63, 64, 65, 66, 70, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to make clear what is being compared, distinguish fees assigned in the analysis from fees actually borne, and restore the English title in segment 63.

- **F53** (major, segment 21): “一种步长” and “更细的步长” leave a standalone reader guessing what the steps measure. They are the intervals used to decide which amounts count as round.  
  Proposed fix: 2025 年，按一种金额间隔判断什么算整额时，以美元计为整额的比特币金额比以比特币计为整额的更常见；改用更小的金额间隔时，情况相反。
- **F54** (critical, segment 25): “在所含比特币数额相同的情况下” can be read as saying the individual large and small coins contained the same amount. The comparison is between groups containing equal total amounts of bitcoin.  
  Proposed fix: 近来这一差距已缩小，但纵观这十二年，按相同的比特币总量比较，大额币被花费的频率高于小额币。
- **F55** (major, segment 41): “与整额美元相符” does not clearly convey that the bitcoin amount itself comes to a round figure when expressed in dollars. The translated title also spells out the example as “五十” instead of retaining the digits.  
  Proposed fix: <span class="badge b-study">研究</span> <span class="muted">2026年12月19日</span>
<a class="pt" href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [比特币金额换算成美元后，是否恰好是 50 美元这样的整额？]
- **F56** (major, segment 42): “按美元计时” and “按欧元、日元、英镑和人民币计时” can be misread as referring to timing. The comparison is between round figures and neighboring amounts after expressing the same bitcoin amounts in each currency.  
  Proposed fix: 2020 年至 2026 年 11 月，在价值低于 10,000 美元的比特币金额中，换算成美元后，整额比相邻金额更常见；换算成欧元、日元、英镑或人民币后，整额相对于相邻金额多出的幅度要小得多。
- **F57** (major, segment 49): “比特币添加交易批次” can sound like a reference to a transaction-batching feature. The English means that Bitcoin recorded successive groups of transactions more slowly.  
  Proposed fix: 2016 年至 2024 年，比特币把一批批交易记入区块链的速度较慢时，手续费往往较高，其中较低的手续费按百分比计算涨幅最大。
- **F58** (major, segment 57): “到账” suggests that someone received bitcoin into an account. The study question concerns when bitcoin arrived in the on-chain record and was then moved, not whether anyone received a payment.  
  Proposed fix: <b>为什么列入此路径：</b>它检验这样一个问题：一笔比特币记入区块链后一小时，被花费（即在链上被转移，不一定是支付）的频率是否异常高？这种情况持续了吗？
- **F59** (major, segment 60): “分摊到……的币” can read as saying those coins bore a share of the fees. The finding concerns the fees assigned to those coins in the analysis.  
  Proposed fix: 在比特币网络上，2018–25 年间纳入检验的五个年份里，分析把一部分手续费归到每枚所含比特币不足 0.01 BTC 的币。这部分手续费占总手续费的份额，约为这类币所占比特币份额的 60 至 140 倍。
- **F60** (major, segment 61): “所分摊到的手续费份额” blurs the distinction between assigning fees to coins in the analysis and determining who actually bore those fees.  
  Proposed fix: <b>为什么列入此路径：</b>它检验这样一个问题：在比特币网络上，分析中归到每枚所含比特币不足 0.01 BTC 的币的手续费份额，是否高于这类币所占的比特币份额？
- **F61** (major, segment 63): The link replaces the required English title rather than retaining it and appending the translation. The Chinese also broadens “tiny” to “小额” and makes “签名……更贵” sound like a price for the signature itself rather than the fee required to use it.  
  Proposed fix: <span class="badge b-study">研究</span> <span class="muted">2026 年 12 月 26 日</span>
<a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [若采用新的比特币签名，花费金额极小的币所需的手续费，会超过这些币各自所含的比特币数额吗？]
- **F62** (major, segment 65): “成本超过它本身所含的价值” leaves both sides of the comparison vague: the reader could take it to mean general costs versus market value. The question is whether the fee for adding a coin to a transaction would exceed the bitcoin it contains.  
  Proposed fix: <b>为什么列入此路径：</b>它检验这样一个问题：若采用新的比特币签名，把一枚小额币加入交易所需的手续费，会超过这枚币所含的比特币数额吗？
- **F63** (major, segment 70): “有可能联手拖慢它” can sound like speculation about whether miners might cooperate, rather than a statement that they could do so. “拖慢它” also leaves a standalone reader unsure what would slow down.  
  Proposed fix: <span class="badge b-study">研究</span> <span class="muted">2026年12月17日</span>
<a class="pt" href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [比特币矿工可以联手让区块来得更慢。他们这样做了吗？]

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation shifts the main finding from what happened through price swings to what happened afterward, narrows the study question, and obscures the distinction between recorded values and how people think about them.

- **F64** (critical, segment 37): “在价格波动后” means after the price swings. The finding compares how often amounts kept their value through the swings, not what happened afterward.  
  Proposed fix: 在价格波动中
- **F65** (major, segment 37): “比特币数量” can be read as a count. The English refers to the amount denominated in bitcoin, for which the glossary specifies “比特币数额”.  
  Proposed fix: 比特币数额
- **F66** (major, segment 38): “价格大幅波动时” restricts the question to large price swings. The English does not specify a magnitude.  
  Proposed fix: 比特币价格波动时
- **F67** (major, segment 38): “比特币数量” can be read as a count. The question contrasts dollar value with the amount denominated in bitcoin, not with a count of coins.  
  Proposed fix: 比特币数额
- **F68** (major, segment 39): “以美元思考” is a literal rendering that obscures the limitation: an unchanged dollar value does not show that anyone uses dollars as their mental unit for judging value.  
  Proposed fix: <b>它没有说明的：</b>美元价值保持不变，并不能说明有人在心里用美元来衡量价值。

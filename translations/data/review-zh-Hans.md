# Translation review: /zh/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d6b0b2d7da9a4251a71521db4427b18c25248fb3f7d1675aa43824b9c91d4e62`; 26046 tokens in, 13516 out; about $0.09.

## Verdict

Only after the fixes below. The Chinese page needs to restore the study-title translations, clarify what several measurements count or compare, and correct material errors in the definitions of the fee and rounding variables. The six truncated rounding definitions also need to be checked against the complete English source before publication.

## Findings

- **F1** (major, segment 1): “开放的比特币经济学数据” adds a subject restriction and an open-data claim to the standalone title “Data.” The description, not the English title, supplies that scope and licensing information.  
  Proposed fix: 数据
- **F2** (major, segment 2): “每个都附有其问题” can read as saying each dataset comes with its own problems. The description means that each dataset states the question it answers.  
  Proposed fix: 面向经济学和统计学课程的免费 CC0 比特币经济学数据集：每个数据集都列出它要回答的问题，解释每一列，并附有 Python 和 R 代码。
- **F3** (major, segment 8): The linked study title is English-only. It needs the Chinese title in square brackets, with the first-use gloss for “币” and a clear comparison of fee share with value share.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [在比特币网络中，分摊给小额币（单独记录的小额比特币份额）的手续费占比远高于这些币的价值占比]</a>
- **F4** (major, segment 9): “所承担的手续费……多于其应占的份额” suggests a judgment about what the coins ought to pay and compares fees with an unspecified share. The question compares the share of fees allocated to these coins with their share of value.  
  Proposed fix: <strong>问题。</strong>在比特币网络中，金额低于 0.01 比特币的币，分摊到的手续费占比是否高于其价值占比？
- **F5** (major, segment 10): The first use of “被花费” is not glossed, so it can be read as referring only to outputs used for purchases or payments. The measured population includes outputs moved on the blockchain whether or not a payment occurred.  
  Proposed fix: <strong>衡量的内容。</strong>按价值区间划分的币（已花费的交易输出；这里的“花费”指在比特币区块链上转移，不一定是支付）；每笔交易的手续费按价值比例分摊给该交易花费的各枚币；每个日历年计算一个比率
- **F6** (major, segment 31): “可复现该研究图表的笔记本” can be read as a paper notebook or a laptop, rather than a runnable code notebook supplied with the Kaggle dataset.  
  Proposed fix: 将“附带可复现该研究图表的笔记本”改为“附有可运行代码以复现该研究图表的 Notebook 文件”。
- **F7** (major, segment 32): “Do bigger Bitcoin coins have locks with more keys?” is left English-only. The Chinese title must preserve the question about how many keys the lock names, not how many are required to unlock it.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [在比特币网络中，金额较大的币，其锁定条件列出的密钥更多吗？]</a>
- **F8** (major, segment 33): “较大的比特币币” does not clearly identify monetary size, and “有指明多个密钥的锁” reads like a physical-lock description. The question is whether higher-value coins more often have a locking condition that names multiple keys.  
  Proposed fix: <strong>问题。</strong>在比特币网络中，金额较大的币是否更常由列出多个密钥的条件锁定？
- **F9** (major, segment 34): “单输入交易的输入（即花费一枚币）” attaches the explanation to the input itself. The measurement is of inputs from transactions that spend one coin, and “大小区间” should identify the coin’s amount as the grouping variable.  
  Proposed fix: <strong>衡量的内容。</strong>只有一个输入的交易（每笔交易花费一枚币）中的输入，按币的金额区间和时期划分
- **F10** (major, segment 64): “多重签名锁中与大小相关的规律” leaves it unclear whether size refers to the lock or the coin. It refers to the coin’s amount.  
  Proposed fix: 在比特币网络中，多重签名锁的使用情况随币的金额而异，其中有多少可归因于为许多人保管币的交易所和其他服务？
- **F11** (major, segment 65): “可复现该研究图表的笔记本” does not identify the Kaggle resource as a runnable code notebook.  
  Proposed fix: 将“附带可复现该研究图表的笔记本”改为“附有可运行代码以复现该研究图表的 Notebook 文件”。
- **F12** (major, segment 66): “Bitcoin’s miners could slow it down together. Did they?” is left English-only. The translation needs to preserve the distinction between what miners could do and whether they did it.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [比特币矿工可以联手放慢出块速度。他们这么做了吗？]</a>
- **F13** (major, segment 67): “接近两周末尾的区块，所带的时间” does not clearly say that the study compares times recorded on blocks near the end of a difficulty period, rather than when those blocks actually arrived.  
  Proposed fix: <strong>问题。</strong>在为期两周的难度周期快结束时，区块上记录的时间是否比预期更晚？
- **F14** (critical, segment 87): “而这些差异被全网平均值掩盖了” reads as asserting that the differences exist and are hidden. The English asks whether there are differences of that kind.  
  Proposed fix: 在每两周一次的难度重置前后，不同矿池安排出块时间或设置时间戳的做法，是否存在全网平均值看不出来的差异？
- **F15** (critical, segment 88): “时间戳……前移” can mean that the timestamp became earlier. The forward shift here is toward a later recorded time.  
  Proposed fix: 是什么使一个难度周期的最后一个时间戳略微偏晚：挖矿软件、矿池时钟，还是其他原因？
- **F16** (major, segment 89): “可复现该研究图表的笔记本” does not identify the Kaggle resource as a runnable code notebook.  
  Proposed fix: 将“附带可复现该研究图表的笔记本”改为“附有可运行代码以复现该研究图表的 Notebook 文件”。
- **F17** (major, segment 90): “Bitcoin sometimes ran slow. Did its fees go up when it did?” is left English-only. The Chinese title needs to identify slower block production and keep the fee increase as a question.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [比特币有时出块较慢。出块变慢时，手续费也上涨了吗？]</a>
- **F18** (major, segment 91): “出块（成批的交易）” makes a batch of transactions the definition of the act of producing a block. The English parenthesis defines blocks, and the question concerns how often they are produced.  
  Proposed fix: <strong>问题。</strong>比特币生成区块（每个区块是一批交易）的频率降低时，人们支付的手续费是否上升？
- **F19** (major, segment 92): “每虚拟字节的 sats” introduces sats without the required first-use explanation. This leaves the reader without the monetary unit of the measured fee rate.  
  Proposed fix: 将“每虚拟字节的 sats，所有交易”改为“单位为每虚拟字节的 sats，每 sat 为一亿分之一比特币；纳入所有交易”。
- **F20** (major, segment 93): “手续费下限” can mean a floor on the total fee or a prescribed minimum. Here it is the lowest observed fee rate, as defined in segment 122.  
  Proposed fix: <strong>时期。</strong>2016–2024（检验时段）；2025–26（仅描述观测到的最低手续费费率）
- **F21** (major, segment 103): “从第一个区块到最后一个区块的时间戳之间” does not clearly specify a timestamp at both ends of the denominator. The span is between the first block’s timestamp and the last block’s timestamp.  
  Proposed fix: 每天的区块数：2,015 个间隔 ÷ 第一个区块的时间戳与最后一个区块的时间戳之间的天数
- **F22** (major, segment 105): “重量” reads as physical weight, and “主要的已满定义” does not explain what is classified as full. The threshold is a block-weight criterion for classifying blocks.  
  Proposed fix: 该周期内，区块权重 ≥ 3,998,000 WU 的区块占比（判定区块已满的主要口径）
- **F23** (major, segment 107): “重量 ≥ 3,990,000 WU 的份额” does not identify what the share counts and can be read as a share of weight. The denominator is the period’s blocks.  
  Proposed fix: 该周期内，区块权重 ≥ 3,990,000 WU 的区块占比（用于敏感性检验）
- **F24** (major, segment 121): “区块变慢” does not say what becomes slower. The proposed test concerns blocks being produced less often, not individual blocks changing speed.  
  Proposed fix: 如果用尚无人见过的 2027 年难度周期数据来检验，出块变慢时，手续费是否仍会上升？
- **F25** (major, segment 122): “手续费处于下限” blurs fee amounts and fee rates, and “高于它的那些交易” leaves the comparison implicit. The transactions are above the floor in fee rate.  
  Proposed fix: 当手续费费率处于观测到的最低水平时，有多少区块空间未被使用？手续费费率高于这一水平的交易提供了什么？
- **F26** (major, segment 123): “可复现该研究图表的笔记本” does not identify the Kaggle resource as a runnable code notebook.  
  Proposed fix: 将“附带可复现该研究图表的笔记本”改为“附有可运行代码以复现该研究图表的 Notebook 文件”。
- **F27** (major, segment 124): “In 2014–25, big coins were spent more, but less so lately” is left English-only. The comparison is spending frequency, and what narrowed recently was the gap between large and small coins.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [2014–25 年，在比特币网络中，大额币比小额币更常被花费，但近期差距缩小了]</a>
- **F28** (major, segment 125): “大额比特币币” obscures that “large” and “small” refer to the amounts in individual coins, not different currencies or quantities of whole bitcoins.  
  Proposed fix: <strong>问题。</strong>在比特币网络中，大额币在这十二年间是否比小额币更常被花费？现在是否仍然如此？
- **F29** (major, segment 126): “价值周转和数量周转” does not make clear that the second measure counts individual coins rather than measuring the amount of bitcoin.  
  Proposed fix: 将“价值周转和数量周转，花费时的平均币龄”改为“按比特币数额计算的周转率、按币的枚数计算的周转率，以及花费时的平均币龄”。
- **F30** (major, segment 141): “花费它的区块” makes the block the entity that spends the output. The two heights locate the spending and creation events.  
  Proposed fix: 对这些已花费的输出，逐个计算其被花费时的区块高度减去其创建时的区块高度，再将差值相加。
- **F31** (critical, segment 147): “这么多比特币” drops the comparison in “so much more bitcoin.” The question is about the increase after 2020, not just the large amount in those coins.  
  Proposed fix: 为什么 2020 年以后，金额在 0.001 至 1 BTC 之间的币所包含的比特币量比以前多了这么多？
- **F32** (major, segment 148): “最小额的币加快了” does not identify what sped up. The question concerns the turnover of coins in the smallest amount group.  
  Proposed fix: 2022 年之后，金额最小的币周转加快，是因为手续费条件使这些币得以转移，还是因为这些币的创建方式？
- **F33** (major, segment 149): “可复现该研究图表的笔记本” does not identify the Kaggle resource as a runnable code notebook.  
  Proposed fix: 将“附带可复现该研究图表的笔记本”改为“附有可运行代码以复现该研究图表的 Notebook 文件”。
- **F34** (major, segment 150): “Is bitcoin spent more or less than it used to be?” is left English-only. In context this asks about the amount of bitcoin spent, not the frequency of spending.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [与以前相比，被花费的比特币量是增加了，还是减少了？]</a>
- **F35** (major, segment 152): “每年按价值（sats）加权和按数量加权的花费速度” can attach “每年” to the weighting rather than the rate and does not specify what is counted. The spending rates are per year, weighted by value and by output count, respectively.  
  Proposed fix: 将“每年按价值（sats）加权和按数量加权的花费速度”改为“以年为单位的花费速率，分别按输出价值（sats）和输出个数加权”。
- **F36** (critical, segment 167): “sats 的 0 至 2 个数量级” reads as a range of differences in magnitude. The numbers identify the decimal bands numbered 0 through 2.  
  Proposed fix: 将“不足 1,000 sats（0-2：sats 的 0 至 2 个数量级）”改为“不足 1,000 sats（0-2：按 sats 计的第 0 至第 2 个十进制数量级）”。
- **F37** (major, segment 177): “扣除了 2009 年做出的花费” reads as deducting expenses, not removing output spends made in 2009. Leaving “Loader-corrected” unexplained also obscures the narrow scope of the correction.  
  Proposed fix: <b>此文件有何不同：</b>这份文件由相同的分组数据文件生成，采用相同的汇总方式，但扣除了 2009 年发生的输出花费记录。列相同；共 3,499 行（2010 年第一季度有一行是该错误造成的）。存量不再超过计划发行量。“加载程序校正版”（Loader-corrected）仅指这一项修正：对季度边界、先前输出和完整快照的节点级核对（见 Validation）仍未完成。
- **F38** (critical, segment 190): “sats 的 0 至 2 个数量级” reads as a range of differences in magnitude. The numbers identify the decimal bands numbered 0 through 2.  
  Proposed fix: 将“不足 1,000 sats（0-2：sats 的 0 至 2 个数量级）”改为“不足 1,000 sats（0-2：按 sats 计的第 0 至第 2 个十进制数量级）”。
- **F39** (major, segment 201): “花费……发生了转移” can be read as expenditure moving elsewhere, and “后几个月” can mean the last few months of the year. The question is whether the timing shifted from the first weeks after creation to later months within the first year.  
  Proposed fix: 在币创建后的第一年里，花费时间是否从最初几周推移到了随后几个月？
- **F40** (major, segment 202): “可复现该研究图表的笔记本” does not identify the Kaggle resource as a runnable code notebook.  
  Proposed fix: 将“附带可复现该研究图表的笔记本”改为“附有可运行代码以复现该研究图表的 Notebook 文件”。
- **F41** (major, segment 203): “Is anything priced in bitcoin, or is it all dollars?” is left English-only. It needs a Chinese title that preserves the question rather than asserting which currency is used.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars? [有没有东西用比特币标价，还是都用美元标价？]</a>
- **F42** (critical, segment 205): “以美元计为整数” changes the measurement to exact whole-dollar amounts. Segment 234 shows that it counts outputs near specified dollar price points, including non-integer amounts.  
  Proposed fix: 将“以美元计为整数的份额（扣除偶然因素）”改为“按美元计的金额接近指定价位的输出占比（扣除偶然落入这些价位附近的部分）”。
- **F43** (critical, segment 205): “不含创币（coinbase）” suggests excluding only newly issued bitcoin. The exclusion applies to outputs in coinbase transactions, including outputs that also carry transaction fees.  
  Proposed fix: 将“不含 OP_RETURN，不含创币（coinbase）”改为“排除 OP_RETURN 输出和 coinbase 交易的输出；coinbase 交易用于向矿工发放区块补贴和手续费”。
- **F44** (critical, segment 218): “最大的整数比特币单位” suggests whole-bitcoin units rather than the largest listed sats unit that divides the amount exactly. The sentence also ends at “再加上,” leaving the calculation incomplete.  
  Proposed fix: 对每个输出，在所列单位（1,000；10,000；100,000；1,000,000；10,000,000；100,000,000 sats）中，找出能整除其金额的最大单位。各列互不重叠，每个输出只计入该最大单位对应的一列。“10,000 sats 的倍数”是从 10,000 这一列起各列之和；“1,000 sats 的倍数”在此基础上再加上 btc_round_1000 列。
- **F45** (critical, segment 220): “最大的整数比特币单位” obscures the exact divisibility rule, and “再加上” leaves out the last column in the sum.  
  Proposed fix: 对每个输出，在所列单位（1,000；10,000；100,000；1,000,000；10,000,000；100,000,000 sats）中，找出能整除其金额的最大单位。各列互不重叠，每个输出只计入该最大单位对应的一列。“10,000 sats 的倍数”是从 10,000 这一列起各列之和；“1,000 sats 的倍数”在此基础上再加上 btc_round_1000 列。
- **F46** (critical, segment 222): “最大的整数比特币单位” obscures the exact divisibility rule, and “再加上” leaves out the last column in the sum.  
  Proposed fix: 对每个输出，在所列单位（1,000；10,000；100,000；1,000,000；10,000,000；100,000,000 sats）中，找出能整除其金额的最大单位。各列互不重叠，每个输出只计入该最大单位对应的一列。“10,000 sats 的倍数”是从 10,000 这一列起各列之和；“1,000 sats 的倍数”在此基础上再加上 btc_round_1000 列。
- **F47** (critical, segment 224): “最大的整数比特币单位” obscures the exact divisibility rule, and “再加上” leaves out the last column in the sum.  
  Proposed fix: 对每个输出，在所列单位（1,000；10,000；100,000；1,000,000；10,000,000；100,000,000 sats）中，找出能整除其金额的最大单位。各列互不重叠，每个输出只计入该最大单位对应的一列。“10,000 sats 的倍数”是从 10,000 这一列起各列之和；“1,000 sats 的倍数”在此基础上再加上 btc_round_1000 列。
- **F48** (critical, segment 226): “最大的整数比特币单位” obscures the exact divisibility rule, and “再加上” leaves out the last column in the sum.  
  Proposed fix: 对每个输出，在所列单位（1,000；10,000；100,000；1,000,000；10,000,000；100,000,000 sats）中，找出能整除其金额的最大单位。各列互不重叠，每个输出只计入该最大单位对应的一列。“10,000 sats 的倍数”是从 10,000 这一列起各列之和；“1,000 sats 的倍数”在此基础上再加上 btc_round_1000 列。
- **F49** (critical, segment 228): “最大的整数比特币单位” obscures the exact divisibility rule, and “再加上” leaves out the last column in the sum.  
  Proposed fix: 对每个输出，在所列单位（1,000；10,000；100,000；1,000,000；10,000,000；100,000,000 sats）中，找出能整除其金额的最大单位。各列互不重叠，每个输出只计入该最大单位对应的一列。“10,000 sats 的倍数”是从 10,000 这一列起各列之和；“1,000 sats 的倍数”在此基础上再加上 btc_round_1000 列。
- **F50** (critical, segment 230): “创币（coinbase）交易” can be read as excluding only newly issued amounts. The criterion excludes any output in a coinbase transaction.  
  Proposed fix: 符合条件的输出：金额至少为 1,000 sats，既不是 OP_RETURN 输出，也不属于 coinbase 交易。
- **F51** (critical, segment 232): “净美元份额” sounds like a share of dollars or of dollar value. The formula divides by the number of eligible outputs and estimates a corrected share of outputs near the specified dollar price points.  
  Proposed fix: 落在与这些美元价位相差 3–5% 的背景区间内的输出（区间宽度约为近价区间的两倍），用于校正偶然落入近价区间的部分：校正后接近指定美元价位的输出占比 = (usd_near − usd_bg / 2) / n
- **F52** (critical, segment 234): “1、2、2.5 或 5 × 10ⁿ 美元” can be read as applying × 10ⁿ only to 5. That changes the set of price points used to count outputs.  
  Proposed fix: 按当天收盘价折算为美元后，金额落在指定价位的 ±1% 范围内（在对数尺度上对称）的输出；指定价位为（1、2、2.5 或 5）× 10ⁿ 美元，从 $0.50 起。
- **F53** (major, segment 236): “随金额缩放的比特币取整检验，讲述的是同样的故事吗” sounds like checking a mathematical rounding operation. The question is whether a test for round bitcoin amounts reaches the same conclusion when its criterion varies with the amount.  
  Proposed fix: 如果让判断比特币金额是否为整额的检验标准随金额大小调整，得出的结论会一样吗？
- **F54** (major, segment 237): “定期支付” adds regular scheduling, and “固定以美元计” can mean the denomination stays fixed. The question is whether the amount of a recurring payment stays constant when measured in dollars or in bitcoin.  
  Proposed fix: 重复发生的支付，其金额是以美元计保持不变，还是以比特币计保持不变？
- **F55** (major, segment 238): “可复现该研究图表的笔记本” does not identify the Kaggle resource as a runnable code notebook.  
  Proposed fix: 将“附带可复现该研究图表的笔记本”改为“附有可运行代码以复现该研究图表的 Notebook 文件”。

## Could not verify

- Segments 218, 220, 222, 224, 226 and 228: the English ends at “adds bt.” The listed columns and the aggregation rule point to btc_round_1000, but the missing ending cannot be verified from the excerpt.
- Segment 177: the heading referred to as “Validation” is not included, so its exact Chinese wording could not be checked.
- Segment 200: “do fee conditions change when they move?” can ask whether fee conditions affect when coins move or whether fee conditions themselves change at the time of movement. The Chinese takes the first reading; the English alone does not settle which was intended.

## Minimal-diff review, 2026-12-28

Segments [2, 6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 71, 95, 129, 150, 151, 153, 154, 155, 187, 188, 210, 213, 214, 230, 253, 266, 267, 268] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The changed segments include a study title that drops the English citation and another that drops the finding’s date range. Several passages also blur what was measured, what was hypothetical, or what was counted.

- **F56** (major, segment 6): In “这些数字来自公开记录，由……验证并存储”, the implied object of verification and storage can be read as “这些数字”. Bitcoin Core checks and stores the public record, not the derived figures.  
  Proposed fix: 这些数字以公开记录为基础；免费的开源软件 <a href="https://bitcoincore.org/">Bitcoin Core</a> 在我们自己的电脑上验证并存储这份记录。
- **F57** (major, segment 9): “新的比特币签名，会比小额币本身的价值更贵吗？” replaces the English title instead of preserving it and appending the Chinese title. It also leaves “小额币” unexplained at its first supplied occurrence and makes the comparison sound like a comparison of purchase prices.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a>［使用新的比特币签名，成本会超过极小额的币（即单独记录的一份比特币）所含的价值吗？］
- **F58** (major, segment 11): “每枚币按……固定手续费定价” reads as assigning a price to the coin itself. The fixed fee is the cost assigned to adding the coin as one more transaction input, not the coin’s value.  
  Proposed fix: <strong>衡量的内容。</strong> 币（未花费的交易输出；“花费”指在比特币区块链上转移，并不一定是支付），按输出类型和价值区间划分；每枚币作为额外输入加入交易的成本按固定手续费计算；已记录的输出金额，按形态和金额区间划分
- **F59** (major, segment 69): “逐枚迁移……要花多少” can ask for the total cost of moving the coins one by one. “Coin by coin” asks for the one-time cost per coin. “迁移到新签名” also makes the signature sound like the destination.  
  Proposed fix: 如果转移旧币以改用新签名，每枚币的一次性转移成本是多少？
- **F60** (major, segment 71): “小额币……承担的手续费” can sound as if the coins themselves incur or pay fees. The finding compares the share of fees allocated to small coins with their share of value.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a>［在比特币上，分摊给小额币（单独记录的小额比特币）的手续费占比，远高于这些币所含金额的占比］
- **F61** (major, segment 95): “锁列出的密钥” adds a claim that the locks explicitly list the keys. The English asks whether the locks have more keys, without saying how the keys are represented or how many are needed to unlock.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a>［在比特币上，金额较大的币，其锁定条件涉及的密钥更多吗？］
- **F62** (critical, segment 129): “可能联手放慢” can mean the miners may actually have coordinated. The English first says that coordination could slow block production, then separately asks whether the miners did it.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a>［比特币矿工有办法联手放慢出块速度。他们这么做了吗？］
- **F63** (major, segment 150): “安排其区块” drops the timing in “time their blocks” and can be read as arranging or ordering blocks rather than choosing when to produce them.  
  Proposed fix: 在每两周一次的重置前后，各个矿池选择出块时机或设置时间戳的方式，是否存在全网平均值看不出的差异？
- **F64** (major, segment 154): “出块（成批的交易）” attaches the explanation to the act of producing blocks. The English explains what blocks are: batches of transactions.  
  Proposed fix: <strong>问题。</strong> 当比特币生成区块（每个区块是一批交易）的频率较低时，手续费会上升吗？
- **F65** (critical, segment 155): “百分位按区块权重计算” can be read as using each block’s total weight to weight the period statistic. The percentiles are calculated over weight within each block; the median is then taken across the blocks in each period, separately for each percentile.  
  Proposed fix: <strong>衡量的内容。</strong> 每个包含 2,016 个区块的完整难度周期；每天的区块数；在每个周期内，分别对各区块的第 10、第 50 和第 90 百分位手续费率取中位数（手续费率以每虚拟字节的 sats 计；按区块内累计权重取百分位，不含用于发放矿工奖励的 coinbase 交易）；相邻周期的对数变化
- **F66** (critical, segment 187): The Chinese title omits “In 2014–25”, so it loses the finding’s time scope when read on its own. “被花费得更多” can also suggest a larger amount of bitcoin was spent rather than that large coins were spent more often.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a>［2014–25 年，比特币的大额币比小额币更常被花费，但这一差距在后期缩小了］
- **F67** (major, segment 188): “大额比特币币” garbles the distinction between bitcoin as a currency and a coin as a separately recorded piece of bitcoin.  
  Proposed fix: <strong>问题。</strong> 比特币的大额币是否比小额币更常被花费？这一差异持续了吗？
- **F68** (major, segment 210): “币中包含的比特币增长了” does not clearly identify what grew. The question is about the combined amount of bitcoin in the specified coins, not their count or market value.  
  Proposed fix: 为什么 2016 年至 2025 年间，单枚金额在 0.001 至 1 BTC 之间的币所含的比特币总量增长了这么多？
- **F69** (major, segment 213): “比特币被花费得更多还是更少” can be read as asking how often spending occurs. The title asks how much of the bitcoin overall is spent compared with before.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a>［与过去相比，被花费的比特币是更多了，还是更少了？］
- **F70** (critical, segment 214): “现有比特币被花费得比以前少” can make the first finding sound like a decrease in spending frequency. The English contrasts less of the existing bitcoin being spent with small coins being spent more frequently for their age.  
  Proposed fix: <strong>问题。</strong> 现有比特币中，被花费的部分比以前少了。那么，按币龄比较，为什么小额币被花费得更频繁？
- **F71** (critical, segment 268): “以美元计为整数” turns “round in dollars” into an exact whole-dollar rule that the English does not specify. “扣除偶然因素” also obscures that the expected chance share is subtracted, and “份额” does not clearly identify outputs as the denominator.  
  Proposed fix: <strong>衡量的内容。</strong> 1,000 sats 或以上的交易输出（不含 OP_RETURN 输出，也不含创币（coinbase）交易的输出）；按美元计符合圆整金额判定标准的输出占比（扣除随机情况下的预期占比），以及金额为 10,000 或 1,000 sats 的倍数的输出占比

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below.

- **F72** (major, segment 70): “附带可复现该研究图表的笔记本” uses “笔记本” without identifying it as a runnable code notebook. Readers unfamiliar with Kaggle could mistake it for a paper notebook or a laptop.  
  Proposed fix: （附有一份代码笔记本，运行其中的代码会复现该研究的图表）

# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4b18c629d1b513536542d8087821e70d234c4ce9d7af9834410c1ad793515ff3`; 45081 tokens in, 13277 out; about $0.11.

## Verdict

Only after the fixes below. The translation can be published as a labelled translation once it distinguishes spending frequency from the amount of bitcoin moved, makes the standalone summaries and charts clear about what was measured, and preserves the study’s formal outcome labels and disclosures.

## Findings

- **F1** (critical, segment 1): “被花费的频率” narrows the title to frequency. The English asks about spending generally, and the study distinguishes frequency from the amount of bitcoin spent.  
  Proposed fix: 和过去相比，比特币被花费得更多了，还是更少了？
- **F2** (major, segment 2): The standalone description introduces “小额币” and “花费” without explaining that a coin is a separate piece of bitcoin and spending means movement, not necessarily payment. “只是币变老” also leaves the reader guessing that this is about a shift in the age mix.  
  Proposed fix: 比特币的小额币（每枚是独立的一份比特币，金额低于 0.01 BTC）被花费的频率高于2013–16年同币龄的币。这里的花费指移动，不一定是支付。比特币整体被花费得更少；其中有多少仅仅是因为币的整体币龄变长，尚未弄清。
- **F3** (critical, segment 4): The repeated headline again adds “频率,” making the economic question narrower than in English.  
  Proposed fix: 和过去相比，比特币被花费得更多了，还是更少了？
- **F4** (major, segment 5): “每一枚币” is the first use in the article body, before the text explains that a 币 is an individual piece of bitcoin, not a whole bitcoin or a type of currency.  
  Proposed fix: 在比特币网络中，这一点可以核实：每一枚币，也就是独立的一份比特币，每一次移动都有公开记录。
- **F5** (major, segment 6): “花费的部分确实放缓了” makes a portion of bitcoin what slowed, rather than the spending of bitcoin already in existence. This is also the first analytical use of “花费” in the article body, but the movement-versus-payment distinction comes later.  
  Proposed fix: 所以我们查了一下。已有比特币的花费确实放缓了，但并未停止。这里的“花费”指比特币被移动，不一定是支付。而小额币被花费得更频繁。
- **F6** (major, segment 11): As a standalone finding, “频率高于2013–16年同龄的币” compares a frequency to coins rather than to their spending frequency. “有多少只是币变老” does not clearly say what share is unresolved.  
  Proposed fix: <b>2023–25年，比特币小额币被移动（即被花费，不一定是支付）的频率高于2013–16年同币龄的币；同期，已有比特币的花费减少了，但降幅中有多少仅由币龄构成变化解释，尚未弄清。</b>
- **F7** (critical, segment 14): “比2013–16年同龄的小额币约多 18 枚” compares the number spent with the earlier coins themselves, rather than with the number spent among 100 comparable coins. The added “并不等于一个比特币” can also be read as ruling out a coin of exactly one bitcoin.  
  Proposed fix: <b>比特币的小额币被花费得更频繁。</b>比特币以一份份独立的金额存在，每一份称为一枚币。设想 100 枚已经存在的小额币，每枚都低于 0.01 比特币，不计低于 0.00001 比特币的最小额币。2023–25年，这些币中一年内被花费的枚数，比2013–16年同样多、同币龄的小额币中一年内被花费的枚数约多 18 枚。金额较大的币没有显示出明确变化。这一结果通过了我们设定的检验，但只是勉强通过。
- **F8** (critical, segment 16): “币龄越大的币被花费得越少” turns the comparison into a claim that spending falls progressively with age and leaves open whether it means frequency or amount. The English says older coins were spent less often.  
  Proposed fix: 币龄较长的币被花费的频率较低，而比特币的币龄构成也逐渐偏向币龄较长的币。如果只有币龄构成发生变化，按估算，这会解释放缓幅度的约一半。
- **F9** (critical, segment 18): “为何能……还有什么可以解释” promises a reason for the observed pattern and reads more definitively than the English, which says the two measurements can coexist and asks what else could explain the result.  
  Proposed fix: 下文说明：小额币被花费得更频繁，如何能与比特币整体移动减少同时发生；以及除了花费频率上升，还有哪些因素可能解释小额币的结果。
- **F10** (major, segment 25): “每年每枚币……频率……多多少” sounds as though the chart tracks repeated spends of each individual coin. It shows an annual difference in the rate per coin, by amount category, relative to a same-age baseline.  
  Proposed fix: 2014年至2026年，按币额分组：每枚比特币币平均每年的花费次数，比2013–16年同币龄的币多多少
- **F11** (major, segment 26): The alt text leaves “计数残差” unexplained and then says the coins themselves were “高于零.” The plotted difference, not the coins, is above zero.  
  Proposed fix: 比特币花费频率折线图，2014年至2026年，按币额分组：每枚币每年的花费次数减去2013–16年同币龄的水平。低于 0.01 BTC 的币自2018年起差值为正，2023–25年约为每枚每年 +0.18 次；金额较大的币差值接近零或低于零。
- **F12** (major, segment 31): The repeated alt text again leaves “计数残差” unexplained and attaches “高于零” to the coins rather than to their rate difference.  
  Proposed fix: 比特币花费频率折线图，2014年至2026年，按币额分组：每枚币每年的花费次数减去2013–16年同币龄的水平。低于 0.01 BTC 的币自2018年起差值为正，2023–25年约为每枚每年 +0.18 次；金额较大的币差值接近零或低于零。
- **F13** (critical, segment 47): “其价值约相当于所有这些币的总和” can be read as a market-value comparison. The measure compares the amount of bitcoin spent with the amount of bitcoin contained in the starting coins.  
  Proposed fix: 现在不再按币的枚数计，而改按比特币数额衡量。2016–17年，每年从已有币中花费的比特币数额，约等于这些币所含的比特币总量。2023–25年，每年花费的数额约为同期这些币所含总量的三分之二。
- **F14** (critical, segment 49): “现有币的价值每年被花费的次数” reads as a count of spend events. The plotted unit is a multiple of the starting amount of bitcoin per year.  
  Proposed fix: 每年从已有币中花费的比特币，相当于这些币所含比特币总量的多少倍：实际值和两种对照
- **F15** (major, segment 50): “实际价值流通速度” and “仅按币龄变老的预测值” do not tell a reader encountering the alt text alone what the lines measure or what changes in the first comparison.  
  Proposed fix: 比特币花费折线图，2012年至2026年：每年从已有币中花费的比特币，占这些币所含比特币总量的比例。实际值从约 0.99（2016–17年）降至 0.63（2023–25年）；若只改变币龄构成，估算值从 0.79 降至 0.60；币龄构成固定时，降幅较小。
- **F16** (major, segment 55): The repeated alt text again leaves the measure “实际价值流通速度” and the comparison “仅按币龄变老” unexplained.  
  Proposed fix: 比特币花费折线图，2012年至2026年：每年从已有币中花费的比特币，占这些币所含比特币总量的比例。实际值从约 0.99（2016–17年）降至 0.63（2023–25年）；若只改变币龄构成，估算值从 0.79 降至 0.60；币龄构成固定时，降幅较小。
- **F17** (critical, segment 67): “花费的价值，除以这些币的价值” does not name the measured unit and can suggest prices or market values. Both sides of the ratio are amounts of bitcoin.  
  Proposed fix: 每年从已有币中花费的比特币数额，除以这些币所含的比特币总量。
- **F18** (major, segment 70): “小额币种类” can be read as types of currency, and “被花得更快” can suggest purchases. The alternative explanation is about the mix of newly created small pieces of bitcoin, not faster spending of comparable pieces.  
  Proposed fix: 小额币的结果可能来自新创建的小额比特币输出在类型上的变化，而不是同类输出更快被花费。
- **F19** (major, segment 79): The first use of “链上” does not identify the chain as Bitcoin’s public blockchain.  
  Proposed fix: <b>币龄不是持有时间。</b>在同一所有者自己的钱包之间移动的币，币龄会重新从零开始。比特币的公开区块链（简称“链”）并不显示任何人持有比特币的时间。
- **F20** (critical, segment 80): “盲目预测” means a rash or uninformed prediction. The limitation is the opposite: this was not a blind prediction because the researchers had already seen rough estimates.  
  Proposed fix: 我们是在看过粗略估计之后才确定这项检验的门槛，所以这不是一次在未看过初步结果的情况下作出的预测。
- **F21** (major, segment 85): “币的第一年” can mean the first year of a currency’s existence. The window is the first year after each individual coin was created.  
  Proposed fix: 在一枚比特币币创建后的第一年内，花费是否从最初几周转移到了随后几个月？
- **F22** (critical, segment 95): “具体占多少仍无定论” implies that the result was already unresolved and stayed that way. The correction changed its status to unresolved.  
  Proposed fix: 精确确定每个三个月期间开始时已经存在哪些币后，币龄变老所能解释的占比从约四分之三降至约一半，结果也变为无定论。
- **F23** (major, segment 106): “最小币种” means a type of currency, not the lowest amount categories of individual bitcoin coins.  
  Proposed fix: 2022年之后，金额最小的几组比特币币周转加快，与小额币被花费的频率高于按币龄预测的水平，是同一种变化吗？
- **F24** (major, segment 119): “季度区块自助法” and “每块四个季度的自助法区块” can be confused with blockchain blocks in a paragraph that discusses both. The resampling units are groups of quarters.  
  Proposed fix: Use “按季度分组进行分块自助重抽样所得的 95% 区间为 0.39–0.96” and “若改为每四个季度一组进行分块自助重抽样，下限会降至 0.042（无定论）”.
- **F25** (major, segment 119): “未解决” is not the glossary’s outcome label; here it can read as an outstanding problem rather than an evidentiary classification. “外部审查的第 11 项发现” also risks confusing a reviewer’s point with a study finding.  
  Proposed fix: Use “无定论” for all three unresolved classifications and “外部审查指出的第 11 个问题” for the review point.
- **F26** (major, segment 121): “两项价值结果均未解决” does not use the glossary’s formal outcome label and can read as an unfinished analysis.  
  Proposed fix: 按比特币数额衡量的两项结果均为无定论
- **F27** (major, segment 122): The definition of the outcome classes introduces “未解决” as the formal label instead of the glossary’s “无定论.”  
  Proposed fix: “得到支持”“无定论”和“不支持”是方案在运行前设定的结果类别。
- **F28** (critical, segment 123): “各自独立的 95% 区间” asserts statistical independence. The English says that each interval is 95% on its own, not that the intervals are independent or jointly cover at 95%.  
  Proposed fix: 没有做多重检验校正；95% 的覆盖水平只针对单个区间。
- **F29** (major, segment 125): “区块长度 2” does not name the unit and can suggest Bitcoin blocks. “外部审查的第 3 项发现” is a review point, and “未解决” is the wrong formal classification.  
  Proposed fix: Use “对季度采用循环移动分块自助法（每组 2 个季度）”, “见外部审查指出的第 3 个问题”, and “采用四季度一组时下限为 0.042，按此结果会判为无定论”.
- **F30** (major, segment 126): “创币（coinbase）标记” can suggest any creation of coins. Here the flag identifies outputs from coinbase transactions, the special first transaction in a block.  
  Proposed fix: 扫描的最终余额与区块 979,718 处的 UTXO 快照按创建区段、输出金额以及是否来自 coinbase 交易（区块中的首笔交易）进行了比较。
- **F31** (critical, segment 133): “输出……持有其价值” makes outputs holders and leaves “其” unclear. The percentages are the shares of all bitcoin in the existing stock contained in outputs aged four years or more.  
  Proposed fix: 币龄四年及以上的输出所含比特币占现有存量中比特币总量的比重，2016 年为 21%，2025 年为 39%。
- **F32** (major, segment 134): “未解决” is used as the formal classification instead of “无定论.”  
  Proposed fix: <b>无定论</b>
- **F33** (major, segment 135): “未解决” is used as the formal classification instead of “无定论.”  
  Proposed fix: <b>无定论</b>
- **F34** (major, segment 136): The status attached to 0.54 is labelled “未解决” instead of “无定论.”  
  Proposed fix: 该占比降至 0.54（无定论）
- **F35** (major, segment 138): “协议 P016c” suggests a technical or network protocol rather than the study’s test plan, which this page calls “方案” elsewhere.  
  Proposed fix: 这项检验在研究文件中对应方案 P016c。
- **F36** (major, segment 142): “95% 下限” does not say explicitly that this is the lower bound of a 95% interval. The fallback outcome is also mislabelled “未解决.”  
  Proposed fix: 若 95% 区间的下限 ≥ 0.5，则得到支持；若该区间的上限 &lt; 0.5，则不支持；其余情况为无定论。
- **F37** (major, segment 143): The table uses “未解决” instead of the fixed outcome label.  
  Proposed fix: 0.54（0.39–0.96）；12/27；<b>无定论</b>，不稳健
- **F38** (major, segment 145): The fallback outcome “未解决” does not match the defined label.  
  Proposed fix: 否则为无定论
- **F39** (major, segment 146): The table uses “未解决” instead of the fixed outcome label.  
  Proposed fix: 0.82（0.68–0.99）；27/27（仅点估计）；<b>无定论</b>
- **F40** (major, segment 148): The fallback outcome “未解决” does not match the defined label.  
  Proposed fix: 否则为无定论
- **F41** (major, segment 152): “抽取四个区块” can be read as sampling four Bitcoin blocks. Each draw selects four groups of two quarters.  
  Proposed fix: 区间来自对季度进行分块自助重抽样，每两个季度为一组（2,000 次重抽样），说明估计值在多大程度上取决于纳入哪些季度。前期时间段只有 8 个季度，因此每次重抽样抽取四组。
- **F42** (critical, segment 181): “验证结果与原扫描相同” adds that the validation results were identical. The English does not distinguish results from procedure in “validation identical to the original scan,” and the context does not establish identical results. “季度起点归属” also obscures that the issue was which outputs counted in the starting stock.  
  Proposed fix: Use “外部审查 study-16-v1-r1（指出 17 个问题；第 11 个涉及哪些输出计入季度期初存量）”, “每个区段都在各季度起点切分，沿用原扫描的验证方式”, and “结果：H1 和 H2 均为无定论，H3 得到支持”.
- **F43** (major, segment 183): The heading “花费减少了，还是币变老了？” does not name Bitcoin. In isolation, “币” can be read as ordinary currency rather than separate pieces of bitcoin.  
  Proposed fix: 比特币花费减少：是花费频率降低，还是整体币龄变长？
- **F44** (critical, segment 186): “一年内花费的比特币将相当于” presents the annualisation example in the future tense. The English gives a conditional calculation, not a prediction.  
  Proposed fix: 按这个速度折算，一年的花费会相当于这些币所含比特币总量的 40%。
- **F45** (major, segment 187): The heading uses “小额币” without naming Bitcoin, so on its own it can be read as a statement about low-denomination currency.  
  Proposed fix: 比特币的小额币比以前更常被花费
- **F46** (major, segment 190): “小额币的行为不同” makes the coins the actors and obscures that the observed difference is in their spending pattern, not anyone’s behaviour or motives.  
  Proposed fix: 这表明小额币被花费的模式不同，但不能说明原因。
- **F47** (major, segment 195): The standalone alt text says “在2016年占价值的 21%” without naming the denominator, and “价值占比” can suggest a market valuation. The chart shows shares of the bitcoin amount in the starting stock.  
  Proposed fix: 2012年至2026年比特币堆叠面积图：按币龄显示各组所含比特币占期初存量的比例。每个季度开始时统计金额为 1,000 sats 及以上的币。币龄四年及以上的币所含比特币占比，2016年为 21%，2025年为 39%。
- **F48** (major, segment 203): The repeated alt text again leaves the denominator of “占价值的 21%” unclear.  
  Proposed fix: 2012年至2026年比特币堆叠面积图：按币龄显示各组所含比特币占期初存量的比例。每个季度开始时统计金额为 1,000 sats 及以上的币。币龄四年及以上的币所含比特币占比，2016年为 21%，2025年为 39%。
- **F49** (critical, segment 210): “币所含比特币占比” does not say what the 21% and 39% are shares of. They are shares of the bitcoin amount in existing coins, not shares of all coins by count.  
  Proposed fix: 币龄 4 年及以上的币所含比特币占已有币所含比特币总量的比例：21%（2016），39%（2025）。
- **F50** (major, segment 223): The quoted chart name “币变老解释了放缓的一部分” does not match either the chart heading in segment 48 or the corresponding chart-note heading in segment 292. The reference should identify the actual destination.  
  Proposed fix: If the reference points to the article chart in segment 48, use: 文章中的图表“在比特币上，币被花费得更少，部分原因是币变老了”展示了这两种对照。 If it points to the chart-note heading in segment 292, copy that heading instead.
- **F51** (major, segment 224): The standalone heading “有多少只是因为币变老？” does not say what changed or that the coins are pieces of bitcoin.  
  Proposed fix: 比特币花费放缓，有多少只是因为整体币龄变长？还没有确定
- **F52** (major, segment 225): “答案是未解决” uses the wrong formal result label and reads as though the analysis is unfinished.  
  Proposed fix: 这个区间的下端远低于一半，所以结果为<b>无定论</b>。
- **F53** (major, segment 226): “这一项也是未解决” uses the wrong formal result label.  
  Proposed fix: 这个区间从超过门槛的降幅一直延伸到几乎没有下降，所以这一项也为<b>无定论</b>。
- **F54** (critical, segment 235): “三个起始时间段” can be read as three early comparison windows. The dots vary the reference period used to calculate the estimate, as segment 242 clarifies.  
  Proposed fix: 圆点对应三个不同的基期。阴影表示币龄不足三个月单独成组时的 95% 区间。
- **F55** (critical, segment 241): The repeated legend again says “三个起始时间段,” rather than three reference periods.  
  Proposed fix: 圆点对应三个不同的基期。阴影表示币龄不足三个月单独成组时的 95% 区间。
- **F56** (critical, segment 256): “究竟占多少已无法确定” suggests that the correction made the exact share unknowable. The source says the estimate fell and its formal status changed to unresolved.  
  Proposed fix: 精确确定每个期间开始时已经存在哪些币后，估计占比降至约一半，结果也变为无定论。
- **F57** (major, segment 258): “老币” in the heading can mean an older currency or an older cryptocurrency. The source is referring to pieces of bitcoin grouped by time since creation.  
  Proposed fix: 币龄较长的比特币币，其所含比特币被花费的比例比过去高
- **F58** (critical, segment 260): “老币……被花费得更多，但远少于年轻的币” can mean more or fewer individual coins or spend events. The chart compares annual shares of the bitcoin amount in each age group.  
  Proposed fix: 比特币中，币龄较长的币每年被花费的比特币占比比以前高，但仍远低于币龄较短的币
- **F59** (major, segment 262): “每年花费价值除以其价值” does not identify the denominator, and the wording is hard to parse as standalone alt text. The ratio is the annual amount spent divided by the amount of bitcoin in the corresponding age group.  
  Proposed fix: 比特币花费折线图，使用对数刻度，对比2013–16年、2017–21年和2022–25年：按币龄显示每年花费的比特币占该组比特币总量的比例。币龄四至八年的币，2013–16年每年约为 2%，2022–25年为 22%。
- **F60** (major, segment 270): The repeated alt text again leaves “其价值” without a clear referent.  
  Proposed fix: 比特币花费折线图，使用对数刻度，对比2013–16年、2017–21年和2022–25年：按币龄显示每年花费的比特币占该组比特币总量的比例。币龄四至八年的币，2013–16年每年约为 2%，2022–25年为 22%。
- **F61** (critical, segment 277): “每年被花费 2%” can be taken as the percentage of coins spent. The percentages refer to the bitcoin amount contained in those coins.  
  Proposed fix: 币龄 4–8 年的币所含比特币中，每年被花费的比例为 2%（2013–16）和 22%（2022–25）。
- **F62** (critical, segment 288): “币每年花费的价值，除以所持有的价值” makes coins the agents spending and holding value, and obscures the two amounts used in the ratio.  
  Proposed fix: 按币龄分组：每组每年被花费的比特币数额，除以该组币所含的比特币总量。
- **F63** (major, segment 291): The chart-note heading uses “小额币” without naming Bitcoin, and “频率高于过去同龄的币” compares a frequency to coins rather than to their frequency.  
  Proposed fix: <b>比特币的小额币被花费的频率，比过去同币龄的币更高。</b>
- **F64** (critical, segment 308): “具体占多少仍无定论” again implies the result was unresolved before the correction. The first run supported the claim that ageing explained most of the slowdown.  
  Proposed fix: 第一次运行显示，放缓主要来自整体币龄变长；精确确定各期初已存在的币后，估计占比降至约一半，结果也变为无定论。
- **F65** (critical, segment 318): “在……加载程序修正版配套结果……上运行” says the rebuild runs the test on corrected results rather than corrected input data. “与已公布的输出核对” also fails to specify that each run is checked against its own published output.  
  Proposed fix: 脚本分别使用已公布的汇总数据、修正加载程序后生成的配套数据，以及首次运行的数据来运行冻结的检验，并将每次运行的结果与各自已公布的输出核对。
- **F66** (major, segment 333): “17 项发现” can be mistaken for 17 research findings. The count is of issues or points raised in the AI review.  
  Proposed fix: 已完成（2026年12月13日）：“仅限于范围更窄的表述”；审查提出 17 个问题，回应已公布
- **F67** (major, segment 335): The result summary uses “未解决” instead of the fixed outcome label.  
  Proposed fix: 已完成（2026年12月13日）：H1、H2 均为无定论；H3 得到支持
- **F68** (major, segment 337): “9 项和 6 项发现” can be mistaken for findings of the study. These are counts of points raised by the two checks.  
  Proposed fix: 已完成（2026年12月13日）：两项审查都发现加载程序漏扣了 2009 年的花费；分别指出 9 个和 6 个问题；回应已公布；已在版本 2.1 中更正

## Could not verify

- Segment 136’s English wording, “Dating outputs at the start of their 1,000-block bin instead of exactly at quarter starts moved … from 0.74 … to 0.54,” appears to reverse the direction established by the surrounding segments. The translation follows those surrounding segments: 0.74 for the proxy and 0.54 for the correction.
- In segment 181, the material does not establish whether “validation identical to the original scan” refers to the procedure, the results, or both. The proposed fix avoids asserting identical results; the authors should confirm the intended reading.
- The rendered chart destination for segment 223 and the exact translated heading of the table cited in segment 179 were not supplied. The available text gives different chart headings in segments 48 and 292.
- For the captions of the two cited Economic Node pages and the linked measure names, only the link text is available; the published headings on the destination pages could not be checked.

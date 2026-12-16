# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `19e79729fc1804ce80d8a22051451973d45d59da49f2a7b804adac5d9e441157`; 32651 tokens in, 11445 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish individual Bitcoin outputs from aggregate amounts, identify what the reported ratios compare, and preserve the limits on what the tests and the held-out data establish.

## Findings

- **F1** (major, segment 4): “大额比特币流动更快” can mean that larger aggregate amounts of bitcoin circulate faster. The title is about the amounts of individual outputs.  
  Proposed fix: 金额较大的比特币输出周转更快，但差距已缩小
- **F2** (critical, segment 19): “大额币可能不那么活跃” makes the recorded directional prediction sound like a possibility and does not say what the larger coins were predicted to be less active than.  
  Proposed fix: 参考现金的使用情况，我们预测大额币的周转会比小额币慢。这项预测是在查看数据之前写下的，但按这个指标并未成立：币的金额越大，被花费得越频繁。
- **F3** (critical, segment 19): “八个档按大小依次排列” reads as a description of how the bands were arranged, rather than the finding that their turnover ranked in the same order as their size.  
  Proposed fix: 在整个时期内，八个档的周转率随金额档位逐档上升，最大一档的周转率约为最小一档的 39 倍。
- **F4** (major, segment 20): “强烈的大小差距” reads as a difference in coin amounts. The heading is about the persistent difference in turnover between size bands.  
  Proposed fix: 各金额档的周转率年年都有明显差距
- **F5** (major, segment 21): “单币发送” does not identify the transaction restriction: the send uses one coin as its input. It can be read as sending one coin to the recipient.  
  Proposed fix: 在 2023–25 年，在最简单的、只使用一枚币作为输入的发送中，小额币被花费时的币龄已不再更高。
- **F6** (major, segment 53): “大小差距缩小了” can be read as saying that the coin amounts themselves became more similar. What narrowed was the gap in turnover across size bands.  
  Proposed fix: 2022 年之后，各金额档之间的周转率差距缩小了
- **F7** (major, segment 78): “最大的币” loses the distinction between the largest band (100 BTC or more) and the very largest coins (10,000 BTC or more). The chart concerns the latter.  
  Proposed fix: 超大额币：一波快速再花费
- **F8** (critical, segment 80): “来自 10,000 BTC 及以上的币所占份额” makes the coins, rather than the bitcoin spent from them, the apparent numerator of the percentages.  
  Proposed fix: 柱形：在从 100+ BTC 档花费的比特币总量中，从 10,000 BTC 及以上的币中花费的比特币所占比例：2014-19 年 5%，2020-22 年 54%，2023-25 年 14%，2026 年截至12月8日 22%。这些超大额币被花费时的平均币龄：31 天、0.7 天、19 天、11 天。
- **F9** (critical, segment 85): “来自 10,000 BTC 及以上的币所占份额” leaves the percentages open to being read as shares of coins rather than shares of the amount spent.  
  Proposed fix: 柱形：在从 100+ BTC 档花费的比特币总量中，从 10,000 BTC 及以上的币中花费的比特币所占比例：2014-19 年 5%，2020-22 年 54%，2023-25 年 14%，2026 年截至12月8日 22%。这些超大额币被花费时的平均币龄：31 天、0.7 天、19 天、11 天。
- **F10** (major, segment 90): “来自 10,000 BTC 及以上的币所占的份额” puts the emphasis on a share of coins. Each bar measures a share of the bitcoin amount spent, not a share of the output count.  
  Proposed fix: <b>如何阅读：</b>每根柱表示，在从 100 BTC 及以上的币中花费的比特币总量中，从 10,000 BTC 及以上的币中花费的比特币所占的比例。每根柱下方是这些超大额币被花费时的平均币龄（每枚币等权）。
- **F11** (critical, segment 92): “至少占该时期花费率的一半” makes the result sound like a share of an additive total. The test asks whether removing the coins from both spending and holdings would lower the rate by at least half.  
  Proposed fix: 所以，从这些币中花费的比特币占花费总量的一半以上，但数据无法证实，同时剔除这些币的花费和持有量后，该时期的花费率会下降至少一半。
- **F12** (critical, segment 97): “顶部与底部差距” does not identify the endpoints of the fitted comparison and can be read as the vertical spread of the plotted lines. The numbers are fitted turnover ratios for the largest and smallest size bands.  
  Proposed fix: 各条线在 2023-25 年靠拢：根据拟合结果，最大金额档的周转率依次是最小金额档的 54 倍、38 倍和 6.5 倍。
- **F13** (critical, segment 106): “拟合的顶部与底部差距” can be read as the spread between the top and bottom plotted values. The multiples compare the fitted turnover at the largest and smallest coin sizes.  
  Proposed fix: 根据拟合结果，最大金额档的周转率是最小金额档的：2014–19 年 54×，2020–22 年 38×，2023–25 年 6.5×。
- **F14** (critical, segment 107): “顶部与底部差距” leaves it unclear that the multiples compare fitted turnover at the two ends of the size scale, not the highest and lowest observed lines.  
  Proposed fix: 各条线在 2023-25 年靠拢：根据拟合结果，最大金额档的周转率依次是最小金额档的 54 倍、38 倍和 6.5 倍。
- **F15** (critical, segment 116): “拟合的顶部与底部差距” does not identify the measures or bands to which the three multiples refer.  
  Proposed fix: 根据拟合结果，最大金额档的周转率依次是最小金额档的 54×、38×、6.5×。
- **F16** (major, segment 134): “谁持有某个大小档……它为什么移动” makes the size band itself the thing held and moved. The limitation concerns the coins within each band.  
  Proposed fix: 我们无法判断谁持有各金额档里的币，也无法判断这些币为何移动；我们也不尝试识别任何人。
- **F17** (critical, segment 136): “它无法说明是谁做了这两件事” suggests that the breakdown cannot name a person who did both. The English says it cannot identify who was behind either change.  
  Proposed fix: 但这种拆解既不能说明是谁增加了中间档的持有量，也不能说明是谁减少了最大档的花费。
- **F18** (major, segment 138): “比特币各种大小的币并不是这样排列的” sounds like a statement about how coins are ordered or grouped. The contrast is that Bitcoin does not show the cash pattern linking denomination to use.  
  Proposed fix: 比特币输出的金额与其用途并不呈现现金的这种对应关系。
- **F19** (critical, segment 141): “在我们查阅的研究中” narrows the scope of the novelty disclosure to research, whereas “the work we reviewed” also covers other material reviewed, such as commercial dashboards.  
  Proposed fix: 在我们查阅的资料中，未发现有覆盖比特币历史、按各金额档的持有量衡量其花费频率的测量；
- **F20** (critical, segment 177): “2026 年截至12月8日保留” can mean merely that the data were retained. It omits that they were set aside from the earlier analysis.  
  Proposed fix: P009c（时期为 2014–19、2020–22、2023–25；2026 年截至12月8日的数据留出，检验前未查看）
- **F21** (critical, segment 179): “一直保留到检验时的数据” states that the data were kept, but not that they were withheld from earlier analysis. The following colon also makes the three-test list look as if it describes those data.  
  Proposed fix: 只有 H4 使用了留出且在检验前未查看的 2026 年数据。三项检验的结果分别是：P09（基于钞票的预测未得到支持，实际方向相反）、P009b（按交易构建方式调整后，梯度依然存在）和 P009c（分时期检验：H1、H2、H4 得到支持，H3 未得到支持）。
- **F22** (critical, segment 189): “顺序是严格递增的” does not say what increased. This qualification is about turnover rising at every successive size band, not the bands being listed in size order.  
  Proposed fix: 每年最小档的周转率都最低，最大档都高于最小档；只有在 2016、2017 和 2019 年，周转率才随金额档位逐档严格上升（探索性）。
- **F23** (critical, segment 194): “顶部与底部周转比” could be read as a ratio between the highest and lowest observed turnover rates. F7 instead reports the fitted ratio between the largest and smallest size bands.  
  Proposed fix: 根据拟合结果，最大金额档与最小金额档的周转率之比分别为 53.9（2014–19）、38.5（2020–22）和 6.5（2023–25）；这三个比值中的最大值除以最小值为 8.3（5.9–11.3）。
- **F24** (critical, segment 195): “按币加权平均币龄” does not make clear that each coin counts equally. In a sentence about spent value it can be mistaken for an average weighted by coin amount.  
  Proposed fix: （每枚币等权计算的平均币龄为 0.7 天）
- **F25** (critical, segment 198): “按币加权” leaves the weighting of the age figures unclear. These are simple averages over coins, not averages weighted by their amounts.  
  Proposed fix: 年价值周转率；被花费时的平均币龄，以天计（每枚币等权）。
- **F26** (critical, segment 234): “按币加权” leaves it unclear whether larger coins have more weight in the three mean ages. Each spent coin has equal weight.  
  Proposed fix: 按每枚币等权计算，被花费时的平均币龄分别为 31、0.7 和 19 天。
- **F27** (critical, segment 239): After “而 2014–19 年为 49.4–57.0” the pronoun in “但它没有有限的上界” can attach to the earlier period. The unbounded quantity is 2020–22 turnover after the exclusion.  
  Proposed fix: 去掉这些币后，2020–22 年的周转率至少为 39.3，且没有有限的上界；2014–19 年的周转率为 49.4–57.0。
- **F28** (critical, segment 244): “没有任何档位日为负值” makes a band-day itself sound like the quantity tested. The stopping rule checks whether reconstructed stock is negative in any band on any day.  
  Proposed fix: T0：在区块高度 979,414，重建存量须介于发行量的 99.9% 与 100% 之间，且任何档位在任何一天的存量都不得为负；否则停止。结果：通过（99.9996%）。
- **F29** (critical, segment 292): “没有发现有人在比特币的整个历史中测量过” can make the historical span refer to when someone did the measuring rather than what the measurement covered. “研究” also narrows the reviewed material relative to “work.”  
  Proposed fix: 在我们查阅的资料中，未发现有覆盖比特币历史、以各金额档自身存量为基准衡量其周转率的测量；
- **F30** (critical, segment 293): “被高估五到十倍” can be read as an excess of five to ten times the true value. Five to ten is the ratio of the overstated transfer value to the actual value, not the excess alone.  
  Proposed fix: 仅找零输出就可能使计算出的转移价值达到实际值的五到十倍
- **F31** (critical, segment 308): “当时尚未在比特币上加盖时间戳” says only that the timestamp was absent at the time. “Bitcoin timestamp to follow” says it was to be added later, a distinction in the audit trail.  
  Proposed fix: 分时期检验 P009c 在运行前通过版本控制提交冻结（随后再在比特币上加盖时间戳）；仅运行一次
- **F32** (major, segment 313): “每一项问题均已回应” reduces “every finding answered” to a statement about problems raised, rather than accounting for every finding from the outside AI review.  
  Proposed fix: 已完成（2026年12月10–11日）；本版本的外部 AI 审查（2026年12月12日）中的每一项发现均已得到回应。

## Could not verify

- In segment 236, “outside review” could attribute the post-run check to an external review or say that the check was outside the scope of review. The translation chooses the first reading; the English alone does not settle which is intended.

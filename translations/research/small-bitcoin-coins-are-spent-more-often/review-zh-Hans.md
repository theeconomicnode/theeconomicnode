# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `445848f8c0d4348bd59bb666c9e6226faf77bdab727022aa86b9ea0ff6e4684c`; 36906 tokens in, 9538 out; about $0.08.

## Verdict

Only after the fixes below. The title and summaries can be read as reporting a fall in the absolute amount of bitcoin moved, rather than a fall relative to the existing stock. Several chart texts obscure what their percentages measure, and Finding 5 reverses the direction of the measurement correction.

## Findings

- **F1** (critical, segment 1): “比特币整体的转移量更少” states that the absolute amount transferred was lower. The study's overall comparison is relative to the existing stock.  
  Proposed fix: 小额比特币更常被转移，但比特币整体的转移比例下降
- **F2** (critical, segment 2): “比特币整体的花费量减少” makes the result a decline in absolute spending volume, not in the share spent.  
  Proposed fix: 金额低于 0.01 BTC 的小额比特币份额，比 2013–16 年币龄相同的份额更常被花费。比特币整体被花费的比例下降，但其中有多少仅仅是因为现有比特币份额的币龄增长，尚无定论。
- **F3** (critical, segment 4): “比特币整体的转移量更少” makes the overall finding about the absolute amount transferred rather than the share of the stock.  
  Proposed fix: 小额比特币更常被转移，但比特币整体的转移比例下降
- **F4** (critical, segment 8): “比特币整体的花费量减少” presents the headline finding as a decline in absolute volume. The finding is about the share spent.  
  Proposed fix: <b>小额比特币份额比过去币龄相同的份额更常被花费，而比特币整体被花费的比例下降；其中有多少仅仅是因为现有比特币份额的币龄增长，尚无定论。</b>
- **F5** (major, segment 19): “逐年比较” suggests the comparisons were carried out year by year. The source says the method compares like-aged coins across years, without specifying that comparison schedule.  
  Proposed fix: 为了区分这两者，我们比较不同年份中币龄相同的币
- **F6** (major, segment 26): “按币龄划分的花费” suggests the lines represent age groups, and “计数残差” leaves a standalone reader without the baseline or the unit of +0.18. The lines represent size groups, with spending compared at the same age.  
  Proposed fix: 2014 至 2026 年比特币花费频率折线图，按币额分组，显示与 2013–16 年币龄相同的币相比，每枚币每年的花费次数相差多少。低于 0.01 BTC 的一组自 2018 年起高于零，2023–25 年的差值约为每枚币每年 +0.18 次；币额较大的各组接近或低于零。
- **F7** (major, segment 31): “按币龄划分的花费……计数残差折线图” does not tell a standalone reader that the lines represent size groups or what the values are differences from.  
  Proposed fix: 2014 至 2026 年比特币花费频率折线图，按币额分组，显示与 2013–16 年币龄相同的币相比，每枚币每年的花费次数相差多少。低于 0.01 BTC 的一组自 2018 年起高于零，2023–25 年的差值约为每枚币每年 +0.18 次；币额较大的各组接近或低于零。
- **F8** (critical, segment 38): “残差每年比……高 +0.22” reads as a gap observed in every year. The +0.22 is the estimated gap in annual spending frequency, not a claim that the gap was the same each year.  
  Proposed fix: （按每枚币每年的花费次数计，小额币的残差与另外两组中残差较高的一组相比，差值为 +0.22 次，区间为 +0.14 至 +0.33）
- **F9** (critical, segment 43): “按币龄划分的花费” makes a chart of the existing stock sound like a chart of spending. “持有 21% 的价值” also leaves it unclear that the percentage refers to the amount of bitcoin in that stock.  
  Proposed fix: 2012 至 2026 年比特币存量构成的堆叠面积图：每个季度开始时，将当时已存在、币额为 1,000 sats 及以上的币按币龄分组，显示各组所含比特币占这些币所含比特币总量的比例。币龄四年及以上的一组在 2016 年占 21%，2025 年占 39%。
- **F10** (critical, segment 50): “占价值的 21%” does not identify the denominator and can be read as a share of market value. The denominator is the BTC amount in the existing stock.  
  Proposed fix: 币龄 4 年及以上的币所含比特币占现有币所含比特币总量的比例：2016 年为 21%，2025 年为 39%。图中标注的是 2026 年的数据。
- **F11** (critical, segment 51): “按币龄划分的花费……持有 21% 的价值” obscures that the chart shows the age composition of the existing BTC stock, not spending or a market valuation.  
  Proposed fix: 2012 至 2026 年比特币存量构成的堆叠面积图：每个季度开始时，将当时已存在、币额为 1,000 sats 及以上的币按币龄分组，显示各组所含比特币占这些币所含比特币总量的比例。币龄四年及以上的一组在 2016 年占 21%，2025 年占 39%。
- **F12** (major, segment 58): “4+ 年” drops the source's explicit reference to age and can be read as a time span. The note also gives no indication of what the percentages describe.  
  Proposed fix: 币龄 4 年及以上的币所含比特币占现有币所含比特币总量的比例：21%（2016 年），39%（2025 年）。
- **F13** (major, segment 64): In standalone alt text, “实际价值流通速度” does not tell readers that 0.99 and 0.63 are ratios of BTC spent to BTC in the existing stock. It can suggest the broader circulation measure the study explicitly excludes.  
  Proposed fix: 2012 至 2026 年比特币花费情况折线图，共三条线。每年从现有币中花费的比特币占这些币所含比特币总量的实际比例，从约 0.99（2016–17 年）降至 0.63（2023–25 年）；仅按币龄构成变化推算的比例从 0.79 降至 0.60；币龄构成保持不变时，降幅较小。
- **F14** (major, segment 69): “实际价值流通速度” leaves the measure behind 0.99 and 0.63 unexplained and can be mistaken for the circulation rate of all bitcoin.  
  Proposed fix: 2012 至 2026 年比特币花费情况折线图，共三条线。每年从现有币中花费的比特币占这些币所含比特币总量的实际比例，从约 0.99（2016–17 年）降至 0.63（2023–25 年）；仅按币龄构成变化推算的比例从 0.79 降至 0.60；币龄构成保持不变时，降幅较小。
- **F15** (critical, segment 105): “每年花费的价值除以持有的价值” leaves the standalone reader with a possible market-value or holder-based measure. The ratio is the BTC amount spent per year divided by the BTC amount in the corresponding coins.  
  Proposed fix: 按币龄分组的比特币花费比例折线图，使用对数刻度。三条线分别对应 2013–16 年、2017–21 年和 2022–25 年，显示各组每年被花费的比特币占该组所含比特币总量的比例。币龄四至八年的一组在 2013–16 年每年约为 2%，2022–25 年为 22%。
- **F16** (critical, segment 112): “每年花费其价值的 2%” can be read as spending 2% of the coins' market value. The percentages refer to the amount of BTC contained in those coins.  
  Proposed fix: 币龄 4–8 年的币所含比特币中，2013–16 年每年有 2% 被花费，2022–25 年为 22%。
- **F17** (critical, segment 113): “每年花费的价值除以持有的价值” does not identify the numerator and denominator as BTC amounts in the corresponding age group.  
  Proposed fix: 按币龄分组的比特币花费比例折线图，使用对数刻度。三条线分别对应 2013–16 年、2017–21 年和 2022–25 年，显示各组每年被花费的比特币占该组所含比特币总量的比例。币龄四至八年的一组在 2013–16 年每年约为 2%，2022–25 年为 22%。
- **F18** (major, segment 120): “4–8 年” drops the source's explicit indication that this is the coins' age. It can be mistaken for a reporting period rather than the group to which the two figures apply.  
  Proposed fix: 币龄 4–8 年的币所含比特币中，每年被花费的比例为 2%（2013–16 年）和 22%（2022–25 年）。
- **F19** (critical, segment 144): “某个年龄段的币是否被花费得更少” can mean a smaller amount was spent. The English explicitly asks whether coins of a given age were spent less often.  
  Proposed fix: 这让我们可以把两个问题分开：给定币龄的币是否比过去更少被花费，以及币的整体币龄是否增长了。
- **F20** (critical, segment 182): “有 2,776 个键不一致” reads as a mismatch in the keys themselves. The comparison found differences in terminal balances for 2,776 keys.  
  Proposed fix: 并且有 2,776 个键对应的余额不一致
- **F21** (critical, segment 192): “把输出的创建时间记为……区段的起点，而不是精确地取各季度起点，会使……从 0.74……变为 0.54” assigns the drop to adopting the proxy. The English construction is ambiguous, but the correction history and results table identify 0.74 as the proxy result and 0.54 as the result after switching to exact quarter-start data.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">发现 5</a> · 解读 · <b>得到支持</b></span><br>以输出所在的 1,000 个区块区段的起点近似其创建时间时，由币龄增长解释的占比为 0.74（得到支持）；改用精确确定各季度期初存量的数据后，该占比降至 0.54（尚无定论）。按比特币金额计算的结果应如何解读，取决于这一测量选择。
- **F22** (major, segment 244): “仅限范围更窄的版本” makes the review verdict sound as though it applies to a particular document version. The quoted verdict calls for a narrower form and does not name a version.  
  Proposed fix: 已完成（2026年12月13日）：“仅限于范围更窄的表述”，17 项审查意见；回应已公布

## Could not verify

- Segment 100: The English placement of “more than all the bitcoin ever created” leaves its attachment ambiguous. The translation applies it to the inflated stock totals; segments 177 and 227 support that reading.
- Segment 180 gives December 9, 2026 for block 979,718, while segment 214 gives December 11. Both translations preserve their respective English dates; the correct date cannot be established from the supplied material.

# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `d05e5691eca9f258a7a98146dcd6f3c50c3abb7d871287c9203a78ce1e95ef19`; 38418 tokens in, 9419 out; about $0.09.

## Verdict

Only after the fixes below. The main results and their qualifications are largely preserved, but some passages blur what is being compared or measured, several chart texts are unclear on their own, and one audit label adds an attribution the English does not make.

## Findings

- **F1** (major, segment 24): “各币大小档” is unclear in a standalone chart text: it does not plainly say that the groups are defined by the amount of bitcoin in each coin.  
  Proposed fix: 按单份比特币的金额分档：各档每年花费的比特币相当于该档持有量的多少倍。涵盖 2014 至 2025 年及 2026 年截至12月8日；颜色越深，周转率越高。
- **F2** (major, segment 25): “比特币按币大小划分的花费：八个币大小档年周转率的热力图” is hard to parse on its own and can be read as a breakdown of expenses rather than a chart of spending relative to holdings.  
  Proposed fix: Replace the opening sentence with: 这张热力图按单份比特币的金额分为八档，显示各档的年周转率，涵盖 2014 至 2025 年及 2026 年截至12月8日（2026 年数据已年化）。
- **F3** (major, segment 37): “比特币按币大小划分的花费：八个币大小档年周转率的热力图” repeats the unclear opening of segment 25.  
  Proposed fix: Replace the opening sentence with: 这张热力图按单份比特币的金额分为八档，显示各档的年周转率，涵盖 2014 至 2025 年及 2026 年截至12月8日（2026 年数据已年化）。
- **F4** (major, segment 53): “大小差距” can mean a difference in the amounts of the coins themselves. The difference that narrowed, and whose maximum and minimum are compared, is the turnover gap associated with coin size.  
  Proposed fix: Replace “大小差距在最后一个时期急剧缩小” with “大额币与小额币的周转率差距在最后一个时期急剧缩小”, and “各时期拟合得到的大小差距” with “各时期拟合得到的大额币与小额币的周转率差距”.
- **F5** (major, segment 55): “各币大小档” leaves the basis for grouping unclear when the chart text is reused on its own.  
  Proposed fix: 按单份比特币的金额分档，比较三个时期内各档每年花费的比特币相当于该档持有量的多少倍。
- **F6** (critical, segment 56): The added explanation “每个点是一档的年周转率” leaves out the period for each dot and can imply that there is only one rate per band across the three periods.  
  Proposed fix: 这张点图按单份比特币的金额分档，每个点表示某一档在某一时期的年周转率。2023–25 年，各档的点比以前靠得近得多。
- **F7** (critical, segment 65): The added explanation “每个点是一档的年周转率” again fails to say that each dot is for one band in one period.  
  Proposed fix: 这张点图按单份比特币的金额分档，每个点表示某一档在某一时期的年周转率。2023–25 年，各档的点比以前靠得近得多。
- **F8** (major, segment 76): “大小差距并不是这个系统的固定特征” can be read as a claim about differences in coin amounts. The conclusion concerns how much more often large coins were spent.  
  Proposed fix: 但大额币的周转率比小额币高出多少，随时期变化很大，因此这种周转率差距并不是比特币系统的固定特征。
- **F9** (critical, segment 78): “10,000 BTC 及以上的币占……全部比特币的 54%” names the coins themselves as the numerator. Both sides of this percentage refer to amounts of bitcoin spent, not coin counts or holdings. “被花费的这些币” also leaves the group behind the 0.7-day average unclear.  
  Proposed fix: 这三年里，从 10,000 BTC 及以上的币中花费的比特币，占从 100 BTC 及以上的币中花费的比特币总量的 54%；2014–19 年的这一比例为 5%。这些被花费的超大额币在花费前平均已存在 0.7 天。这是以每枚币为单位算出的简单平均值，不能据此判断有多少枚是在一天内被花费的。
- **F10** (major, segment 79): “创建后不久即被花费的一波” reads as if the wave itself was spent. The title is about a burst of quick re-spending activity.  
  Proposed fix: 超大额比特币：曾出现一波创建后不久就再次花费的活动
- **F11** (major, segment 81): “比特币按币大小划分的花费：柱形：” is hard to parse as standalone alt text. It does not lead clearly into what the bars measure, and “平均币龄” is less accessible than saying how long the coins had existed when spent.  
  Proposed fix: 柱状图显示：从单份金额为 100 BTC 及以上的比特币中花费的总量里，来自单份金额为 10,000 BTC 及以上的比特币的比例，2014-19 年为 5%，2020-22 年为 54%，2023-25 年为 14%。这些超大额比特币在被花费时平均已存在的时间，分别为 31 天、0.7 天和 19 天。
- **F12** (major, segment 86): “比特币按币大小划分的花费：柱形：” repeats the unclear standalone opening of segment 81.  
  Proposed fix: 柱状图显示：从单份金额为 100 BTC 及以上的比特币中花费的总量里，来自单份金额为 10,000 BTC 及以上的比特币的比例，2014-19 年为 5%，2020-22 年为 54%，2023-25 年为 14%。这些超大额比特币在被花费时平均已存在的时间，分别为 31 天、0.7 天和 19 天。
- **F13** (major, segment 97): “各币大小档” leaves the basis for grouping unclear when the chart text is reused on its own.  
  Proposed fix: 按单份比特币的金额分档，比较三个时期内各档每年花费的比特币相当于该档持有量的多少倍。
- **F14** (major, segment 98): “比特币按币大小划分的花费：三个时期中按币大小划分的年周转率斜率图” is hard to parse on its own. It first suggests a breakdown of spending amounts, then names a turnover-rate chart.  
  Proposed fix: Replace the opening sentence with: 这张斜率图按单份比特币的金额分档，用线段连接各档在三个时期的年周转率，采用对数刻度。
- **F15** (major, segment 108): “比特币按币大小划分的花费：三个时期中按币大小划分的年周转率斜率图” repeats the unclear standalone opening of segment 98.  
  Proposed fix: Replace the opening sentence with: 这张斜率图按单份比特币的金额分档，用线段连接各档在三个时期的年周转率，采用对数刻度。
- **F16** (major, segment 124): “币每年被花费多少次（相对于持有量）” can be read on its own as how many times each coin is spent. The chart compares annual spending with holdings for the band as a whole.  
  Proposed fix: 单份金额为 100 BTC 及以上的比特币：每年花费的总量相当于该档持有量的多少倍
- **F17** (major, segment 125): “比特币按币大小划分的花费：100 BTC 及以上的币年周转率的棒棒糖图” suggests that the chart breaks spending down across sizes. It shows one size band across periods.  
  Proposed fix: Replace the text before the figures with: 这张棒棒糖图显示单份金额为 100 BTC 及以上的比特币在各时期的年周转率：
- **F18** (major, segment 128): “比特币按币大小划分的花费：100 BTC 及以上的币年周转率的棒棒糖图” again suggests a breakdown across sizes rather than a comparison of one size band across periods.  
  Proposed fix: Replace the text before the figures with: 这张棒棒糖图显示单份金额为 100 BTC 及以上的比特币在各时期的年周转率：
- **F19** (major, segment 146): “把大小差距报告为……一个数字” does not identify the reported quantity as the turnover gap between large and small coins.  
  Proposed fix: 我们最初用一个数字概括 2014 至 2025 年大额币与小额币的周转率差距。
- **F20** (major, segment 147): “大小差距在 2023–25 年大幅缩小” can be read as saying the amounts of large and small coins became closer, rather than their turnover rates.  
  Proposed fix: 表明大额币与小额币的周转率差距在 2023–25 年大幅缩小
- **F21** (major, segment 239): “它们的存量只能在界限之内确定” can suggest that an exact stock can be determined within the range. The English says only the bounds are known.  
  Proposed fix: 它们的存量只能确定上下界，无法得出确切数值
- **F22** (major, segment 241): “源于外部审查” says the external review prompted the check. The English parenthetical “outside review” does not specify that causal relationship.  
  Proposed fix: <b>运行后的界限检查（外部审查）：</b>
- **F23** (major, segment 297): “大小差距在 2023–25 年大幅缩小” again leaves it unclear whether the finding is about coin amounts or turnover rates.  
  Proposed fix: 表明大额币与小额币的周转率差距在 2023–25 年大幅缩小

## Could not verify

- Segment 241: The supplied English does not specify whether the outside reviewer carried out the post-run check or prompted the authors to carry it out.

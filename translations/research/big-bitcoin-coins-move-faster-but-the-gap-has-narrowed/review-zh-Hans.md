# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `6338a1b4baf619fa4ef52ea02ed79e6dd560f336bb621b25beacf7fa8413d76f`; 38290 tokens in, 9097 out; about $0.08.

## Verdict

Only after the fixes below. The standalone text needs to distinguish individual pieces of bitcoin from balances and from payments, and some passages need to state more clearly what the turnover figures measure. The authors also need to clarify whether the post-run check was part of an external review or outside the scope of review.

## Findings

- **F1** (major, segment 1): “比特币中的大额币” sounds like a category of currency within Bitcoin, rather than individual pieces containing larger amounts of bitcoin. The headline does not make that distinction on its own.  
  Proposed fix: 单份金额较大的比特币周转更快，但与小额的差距已缩小
- **F2** (major, segment 2): “比特币中，币的金额” does not identify the unit being compared. In a search result, readers could take it to mean the size of a bitcoin balance rather than the amount in one separately recorded piece.  
  Proposed fix: 单份比特币的金额能预测它在链上被动用的频率吗？2014–2025 年，大额的单份比特币周转快得多，但与小额的差距从约 54 倍缩小到 2023–25 年的 6.5 倍。
- **F3** (major, segment 4): “比特币中的大额币” makes the repeated headline sound as if it compares different types of currency within Bitcoin.  
  Proposed fix: 单份金额较大的比特币周转更快，但与小额的差距已缩小
- **F4** (major, segment 8): In the standalone finding, “大额币中的比特币被花费的频率” can be read as the spending frequency of individual coins rather than turnover measured relative to what each group held.  
  Proposed fix: <b>按各金额档的持有量计算，单份金额较大的比特币周转远快于金额较小的，但这一差距自 2014–19 年以来已大幅缩小。</b>
- **F5** (critical, segment 11): “币越大，被花费得越频繁” states a rule about each coin. The English bullet gives a comparison between two amount bands, normalized by the bitcoin held in each band.  
  Proposed fix: <b>大额的单份比特币周转更快：</b>2014–2025 年，按各档持有量计算，100 BTC 及以上一档的周转率约为 1,000–10,000 sats 一档的 39 倍。（一个 sat 是一个比特币的一亿分之一。）
- **F6** (major, segment 12): “拟合一条直线” introduces unexplained test vocabulary in a standalone bullet, and “约为最小币的 54 倍” makes the denominator sound like a coin rather than the smallest band's estimated turnover rate.  
  Proposed fix: <b>但比特币各金额档的周转差距已经缩小：</b>用一条直线概括全部八个金额档的周转率，按这条线估算，2014–19 年最大一档的周转率约为最小一档的 54 倍。这一比值在 2020–22 年降至 38 倍，在 2023–25 年降至 6.5 倍。
- **F7** (major, segment 18): “它们来自所发送的任意金额，再加上找零” reads as if each coin's amount is the amount sent plus the change. The preceding sentence specifies that change is a separate new coin.  
  Proposed fix: 币的金额不像钞票面额那样固定：每枚币的金额取决于交易中实际发送或找零的金额。
- **F8** (major, segment 24): “每个币大小档每年被花费多少次” makes the band sound like something repeatedly spent, and “颜色越深越快” does not say what is faster. The caption needs to identify what the cells measure.  
  Proposed fix: 2014 至 2025 年及 2026 年截至12月8日，比特币各金额档每年花费的比特币相当于该档持有量的多少倍；颜色越深，周转率越高。
- **F9** (major, segment 25): “比特币按币大小划分的支出” suggests economic outlays, not movements of recorded pieces of bitcoin. The final clause also leaves 106.8 and 12.7–19.1 without an explicit measure.  
  Proposed fix: 比特币各金额档的年周转率热力图，共八档，涵盖 2014 至 2025 年，以及 2026 年截至12月8日的数据（已年化）。颜色越深，周转率越高。100 BTC 及以上一档在 12 个完整年份中有 8 年周转率最高，排名从未低于第三；从 2020 年起，中间档（0.01 至 1 BTC）的颜色变浅，最小的几档略微变深。100 BTC 及以上一档的年周转率在 2022 年达到峰值 106.8 次，2023 年起为每年 12.7 至 19.1 次。
- **F10** (major, segment 37): The repeated alt text uses “支出” for on-chain coin movement and leaves the peak and subsequent range without an explicit measure.  
  Proposed fix: 比特币各金额档的年周转率热力图，共八档，涵盖 2014 至 2025 年，以及 2026 年截至12月8日的数据（已年化）。颜色越深，周转率越高。100 BTC 及以上一档在 12 个完整年份中有 8 年周转率最高，排名从未低于第三；从 2020 年起，中间档（0.01 至 1 BTC）的颜色变浅，最小的几档略微变深。100 BTC 及以上一档的年周转率在 2022 年达到峰值 106.8 次，2023 年起为每年 12.7 至 19.1 次。
- **F11** (major, segment 55): “每个币大小档每年被花费多少次” makes it sound as if a band is itself repeatedly spent. The caption needs to name the group-level ratio.  
  Proposed fix: 分三个时期比较：比特币各金额档每年花费的比特币相当于该档持有量的多少倍。
- **F12** (major, segment 56): “比特币按币大小划分的支出” describes economic outlays, while “每年周转点图” obscures what the dots measure.  
  Proposed fix: 比特币各金额档年周转率的点图，比较三个时期；2023–25 年各档的点比此前靠得近得多。
- **F13** (major, segment 65): The repeated alt text uses “支出” for on-chain coin movement and does not plainly say that each dot represents an annual turnover rate.  
  Proposed fix: 比特币各金额档年周转率的点图，比较三个时期；2023–25 年各档的点比此前靠得近得多。
- **F14** (major, segment 79): “一波快速再花费” is opaque on its own and can suggest that the same coin was spent repeatedly. The chart concerns very large pieces of bitcoin spent soon after creation.  
  Proposed fix: 超大额比特币曾集中在创建后不久就被花费
- **F15** (major, segment 81): “比特币按币大小划分的支出：柱形” frames the chart as economic spending. Its bars instead show a share of the bitcoin value counted as spent on-chain, not a share of payments or coins.  
  Proposed fix: 柱状图显示：在 100 BTC 及以上一档被花费的比特币总量中，来自 10,000 BTC 及以上的币的比特币占比，2014-19 年为 5%，2020-22 年为 54%，2023-25 年为 14%。这些超大额币被花费时的平均币龄分别为 31 天、0.7 天和 19 天。
- **F16** (major, segment 86): The repeated alt text introduces the bars as “支出”, which suggests economic outlays rather than a share of the bitcoin value counted as spent on-chain.  
  Proposed fix: 柱状图显示：在 100 BTC 及以上一档被花费的比特币总量中，来自 10,000 BTC 及以上的币的比特币占比，2014-19 年为 5%，2020-22 年为 54%，2023-25 年为 14%。这些超大额币被花费时的平均币龄分别为 31 天、0.7 天和 19 天。
- **F17** (critical, segment 93): “它们占该时期花费率的至少一半” presents the rate as if it had additive shares, like the total amount spent. The limitation concerns the drop in turnover after removing both the spending and the holdings of those coins.  
  Proposed fix: 所以，这些币占了该档所花费比特币的一半以上，但数据无法证实，扣除这些币的花费和持有量后，该档在这一时期的周转率会下降至少一半。
- **F18** (major, segment 96): “大额币与小额币” does not name Bitcoin and can sound like a comparison between types of currency when the chart title appears on its own.  
  Proposed fix: 单份金额较大和较小的比特币，周转率更接近了
- **F19** (major, segment 97): As in segment 55, “每个币大小档每年被花费多少次” obscures the distinction between a band's annual turnover rate and the number of times a coin was spent.  
  Proposed fix: 分三个时期比较：比特币各金额档每年花费的比特币相当于该档持有量的多少倍。
- **F20** (major, segment 98): “支出” suggests economic outlays, “三个时代” makes the study's three historical periods sound like named eras, and “100 BTC 及以上的币依次为” leaves the following values without an explicit measure.  
  Proposed fix: 比特币各金额档在三个时期的年周转率，以斜率图呈现，采用对数刻度。100 BTC 及以上一档的年周转率依次为 43.7、74.4、16.8 次，最小一档为 0.66、0.65、1.95 次。各条线在 2023-25 年彼此靠近：根据各档周转率拟合，最大档与最小档的周转率之比依次为 54 倍、38 倍和 6.5 倍。
- **F21** (major, segment 108): The repeated alt text uses “支出” for on-chain coin movement and leaves the two sets of turnover values unlabeled after “依次为”.  
  Proposed fix: 比特币各金额档在三个时期的年周转率，以斜率图呈现，采用对数刻度。100 BTC 及以上一档的年周转率依次为 43.7、74.4、16.8 次，最小一档为 0.66、0.65、1.95 次。各条线在 2023-25 年彼此靠近：根据各档周转率拟合，最大档与最小档的周转率之比依次为 54 倍、38 倍和 6.5 倍。
- **F22** (major, segment 125): “支出” suggests economic outlays, and “该年在检验前一直保留未看” points to the whole year rather than the data through December 8.  
  Proposed fix: 100 BTC 及以上的单份比特币的年周转率，按时期用带圆点的线段表示：2014-19 年为 43.7 次，2020-22 年为 74.4 次，2023-25 年为 16.8 次，2026 年截至12月8日为 18.0 次。最后一段数据留到检验时才查看。
- **F23** (major, segment 128): The repeated alt text uses “支出” for on-chain coin movement and refers to the held-out data as “该年” rather than the partial-year record.  
  Proposed fix: 100 BTC 及以上的单份比特币的年周转率，按时期用带圆点的线段表示：2014-19 年为 43.7 次，2020-22 年为 74.4 次，2023-25 年为 16.8 次，2026 年截至12月8日为 18.0 次。最后一段数据留到检验时才查看。
- **F24** (major, segment 153): “它的大小来自所发送的金额加上找零” tells readers to add the sent amount and change to obtain the amount of one coin. The study describes the sent amount and change as sources of separate coins.  
  Proposed fix: 币不是纸币：每枚币的金额取决于交易中实际发送或找零的金额；一枚币发生移动，也可能只是所有者在自己的钱包之间转移它。
- **F25** (critical, segment 241): “（外部审查）” implies that the post-run check was part of an external review. The English “(outside review)” could also mean the check was outside the scope of review. Those readings give the check different review status.  
  Proposed fix: Confirm the intended scope. If the check was outside the review, use <b>运行后对界限的检查（不在审查范围内）：</b>. If it was performed as part of an external review, use <b>外部审查在运行后对界限所作的检查：</b>.
- **F26** (major, segment 298): “较富有的主体流通速度更高” reads as if the clustered agents themselves circulate. The cited finding concerns the velocity of the coins they hold.  
  Proposed fix: Replace “在通过聚类划分出的主体中，较富有的主体流通速度更高” with “在通过聚类识别出的主体中，较富有的主体所持的币周转更快”.
- **F27** (major, segment 318): “外部 AI 审查……中的每一项发现” blurs the distinction between research findings and points raised by the reviewer. The disclosure says the authors responded to every review point.  
  Proposed fix: 已完成（2026年12月10–11日）；本版本的外部 AI 审查（2026年12月12日）提出的每一条意见均已得到回应。

## Could not verify

- Segment 241: The supplied text does not establish whether “outside review” means the post-run check was part of an external review or outside the scope of review.

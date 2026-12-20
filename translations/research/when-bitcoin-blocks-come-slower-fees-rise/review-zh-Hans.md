# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `fa40b7f0406bf730579abc8660ffda387f026b7127dbcd9607a94aa4a266d0fa`; 30445 tokens in, 10048 out; about $0.08.

## Verdict

Only after the fixes below. The translation sometimes turns a finding from a defined period into a general rule, obscures that a 10% slowdown means 10% fewer blocks per day, or leaves readers unsure what a chart value or statistical result refers to.

## Findings

- **F1** (critical, segment 1): “比特币出块较慢时，手续费更高” reads as a general rule in a standalone title. The English reports what happened during the period studied.  
  Proposed fix: 2016 至 2024 年，比特币出块较慢时，手续费较高
- **F2** (major, segment 2): “低费率端的变化最大” can sound like the lower endpoint of a numerical range moved. The standalone description should identify the transactions whose fee rates changed most.  
  Proposed fix: Replace “低费率端的变化最大” with “费率最低的交易，费率变化最大”.
- **F3** (critical, segment 4): “比特币出块较慢时，手续费更高” does not mark the result as historical, unlike “came slower” and “were higher.”  
  Proposed fix: 2016 至 2024 年，比特币出块较慢时，手续费较高
- **F4** (major, segment 8): “其中费率最低的交易变化最大” says the transactions themselves changed, without clearly saying that it was their fee rates that changed most.  
  Proposed fix: <b>2016 至 2024 年间，比特币每日出块数少 10% 时，典型的手续费费率约高 36%；费率最低的交易，费率变化最大。</b>
- **F5** (major, segment 12): “在市场便宜的一端……在昂贵的一端” does not clearly identify what is cheap or expensive. In a summary bullet, the percentages should be tied directly to the fee rates of the two groups of transactions.  
  Proposed fix: <b>费率最低的交易，费率变化最大：</b>比特币每天少出 10% 的区块时，费率最低的一组交易的手续费费率约高 79%（<dfn>95% 区间</dfn>：46% 至 104%），费率最高的一组约高 16%（<dfn>95% 区间</dfn>：8% 至 24%）。
- **F6** (major, segment 21): “难度周期” introduces a protocol term where the English chart title says only “period.” A reader seeing the Chinese title on its own has to know what a difficulty period is.  
  Proposed fix: 比特币平均每天产生的区块数随时段波动
- **F7** (major, segment 22): “每个两周难度周期内的每日区块数” can be read as a series of daily counts within each period. The chart shows one blocks-per-day rate for each period.  
  Proposed fix: 各两周难度周期的日均区块数，2016–2024 年
- **F8** (major, segment 23): “各周期约为每天 104 至 175 个区块” can give the impression that each period had this range. The endpoints describe the range across periods of one daily rate per period.  
  Proposed fix: 比特币区块供给与手续费费率：折线图显示 2016 至 2024 年各两周难度周期的日均区块数，并与每天 144 个区块的目标对照；各周期的日均区块数最低约为 104，最高约为 175。
- **F9** (major, segment 25): “各周期约为每天 104 至 175 个区块” can give the impression that each period had this range. The endpoints describe the range across periods of one daily rate per period.  
  Proposed fix: 比特币区块供给与手续费费率：折线图显示 2016 至 2024 年各两周难度周期的日均区块数，并与每天 144 个区块的目标对照；各周期的日均区块数最低约为 104，最高约为 175。
- **F10** (major, segment 32): “区块更慢” does not say that Bitcoin was producing blocks less often. In a standalone chart title, it could refer to the speed of processing or transmitting individual blocks.  
  Proposed fix: 2016–2024 年，比特币出块较慢时，手续费较高
- **F11** (major, segment 34): “越往右越少” can be read as a smaller change rather than a slower block rate, and “点向右上方倾斜” assigns a slope to individual points instead of describing their collective trend.  
  Proposed fix: 比特币区块供给与手续费费率：散点图涵盖 2016 至 2024 年的 241 对相邻难度周期。横轴为两周期之间每日区块数的变化，越靠右表示出块越慢；纵轴为手续费费率中位数的变化。散点整体从左下向右上分布：出块放缓伴随着手续费费率中位数上升。
- **F12** (major, segment 40): “越往右越少” can be read as a smaller change rather than a slower block rate, and “点向右上方倾斜” assigns a slope to individual points instead of describing their collective trend.  
  Proposed fix: 比特币区块供给与手续费费率：散点图涵盖 2016 至 2024 年的 241 对相邻难度周期。横轴为两周期之间每日区块数的变化，越靠右表示出块越慢；纵轴为手续费费率中位数的变化。散点整体从左下向右上分布：出块放缓伴随着手续费费率中位数上升。
- **F13** (major, segment 46): “从左到右，区块比前一周期来得更慢” can be read as saying that blocks were slower than in the previous period everywhere on the plot, rather than explaining what moving to the right means.  
  Proposed fix: <b>阅读方法：</b>每个点代表一对相邻周期。横轴表示每日区块数相对前一周期的变化：越靠右，表示出块相对越慢。纵轴表示手续费费率中位数相对前一周期的变化：越靠上，表示费率变化越偏向上涨。散点整体从左下向右上分布：出块放缓伴随着手续费较高。曲线表示考虑比特币价格后拟合出的关系。
- **F14** (major, segment 52): “手续费市场中便宜的一端涨得最多” leaves a standalone reader guessing what rose. It was the fee rate for transactions at the low end, not the size of that market segment.  
  Proposed fix: 比特币交易中，原本费率最低的交易费率涨幅最大
- **F15** (critical, segment 53): “区块变慢 10%” does not identify the measured quantity. The 10% refers to fewer blocks per day, not to a 10% increase in elapsed time between blocks.  
  Proposed fix: 2016–2024 年，比特币每天少出 10% 的区块时，手续费市场三个价位的费率各高出多少
- **F16** (critical, segment 54): “区块变慢 10%” leaves the 10% without a clear denominator. “最便宜的十分之一” and “最贵的十分之一” also leave a standalone reader unsure whether the tenths are based on transaction counts, total fees or block space.  
  Proposed fix: 比特币区块供给与手续费费率：点图及其 95% 区间显示，每天少出 10% 的区块时，手续费费率高出多少。按费率划分区块空间，最低的十分之一为 +79%（46% 至 104%），中位数为 +36%（21% 至 46%），最高的十分之一为 +16%（8% 至 24%）。
- **F17** (critical, segment 58): “区块变慢 10%” leaves the 10% without a clear denominator. “最便宜的十分之一” and “最贵的十分之一” also leave a standalone reader unsure whether the tenths are based on transaction counts, total fees or block space.  
  Proposed fix: 比特币区块供给与手续费费率：点图及其 95% 区间显示，每天少出 10% 的区块时，手续费费率高出多少。按费率划分区块空间，最低的十分之一为 +79%（46% 至 104%），中位数为 +36%（21% 至 46%），最高的十分之一为 +16%（8% 至 24%）。
- **F18** (major, segment 62): “最便宜的十分之一费率” does not clearly identify the group, and “最贵的十分之一最少” leaves out that it was the increase that was smallest.  
  Proposed fix: <b>阅读方法：</b>每个点表示比特币每天少出 10% 的区块时，手续费费率高出多少，并标出相应区间。点越靠右，反应越强。按手续费费率划分区块空间，费率最低的十分之一涨幅最大，约为 79%；费率最高的十分之一涨幅最小，约为 16%。
- **F19** (critical, segment 65): “数据没有回答” can imply that the data provided no answer at all. “Did not settle” means the evidence did not resolve the questions, not that it gave no indication.  
  Proposed fix: 数据未能给出定论的两个问题
- **F20** (critical, segment 68): “挖矿越集中，反应反而越弱” states a graded relationship. The English gives only a tentative direction of the estimates under greater concentration.  
  Proposed fix: Replace “如果说估计显示出什么倾向，那就是挖矿越集中，反应反而越弱” with “如果说估计值显示出什么倾向，那就是挖矿较集中时，反应反而较弱”.
- **F21** (major, segment 70): “以通常反应的比例表示” leaves it unclear what the numerator is. The chart expresses the change in the response as a share of the usual response.  
  Proposed fix: 手续费反应的变化量占通常反应的比例，并标出各估计值的区间
- **F22** (critical, segment 107): “区块一直来得慢” can imply uninterrupted slow block production, and “这是一种规律” makes the observed pattern sound like a general rule. The English limits the claim to what was observed in the study period.  
  Proposed fix: 在所研究的年份里，出块较慢时，手续费费率较高，费率最低的交易变化最明显。这是研究期间观察到的现象，并不是对你下一笔交易费用的预测。这并不说明任何矿工的意图，也不是对比特币作为投资的看法。
- **F23** (critical, segment 149): “每变动一个对数点……变动 -2.89 个对数点” can be read as applying the negative change to either direction of movement in daily block count. The negative slope gives the fee-rate change for a positive one-log-point change in blocks per day.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">发现 1</a> · 观察 · <b>得到支持</b></span><br>2016–2024 年，在控制价格收益率后，相邻难度周期之间的每日区块数每增加一个对数点，区块手续费费率中位数的估计变化为 -2.89 个对数点（-3.62 至 -1.82）。
- **F24** (critical, segment 151): “中位数斜率” can be read as the median of several slopes. The denominator for -49% is the absolute value of the regression slope for the median fee rate, as specified in the H2 rule.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">发现 3</a> · 分类 · <b>尚未解决</b></span><br>较满周期组的斜率减去较空周期组的斜率，所得差值占中位手续费费率回归斜率绝对值的比例为 -49%（-144% 至 +14%）。
- **F25** (critical, segment 152): The bare “下界” and “上界” can be mistaken for bounds of one estimate. +44% and +28% are separate estimates under two concentration assignment scenarios, each with its own interval. “占斜率的比例” also leaves out that the denominator is the magnitude of the corresponding slope, as specified in the H3 rule.  
  Proposed fix: <span class="fmeta"><a href="#finding-N2">发现 4</a> · 分类 · <b>尚未解决</b></span><br>集中度上升一个四分位距时，斜率的变化占相应回归斜率绝对值的比例为：集中度下界情景 +44%（-13% 至 +148%），集中度上界情景 +28%（+12% 至 +199%，方向与限制供给的预测相反）。按事先确定的规则，总体仍无定论。

## Could not verify

- The supplied segments do not show which charts are marked page-only or how the translated text renders in the chart images.
- The English wording in segment 166 does not uniquely specify whether one H3 scenario classified as “opposite” and the other as “no material interaction” jointly qualify as “not supported.” The full P020 rule was not supplied.

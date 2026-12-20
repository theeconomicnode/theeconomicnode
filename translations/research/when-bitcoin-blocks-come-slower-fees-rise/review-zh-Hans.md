# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `2c4473dd8240b9e99d728eeb31a1b5659005cf85d98297781e0f06f6303f5292`; 30508 tokens in, 9624 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to keep the historical scope of the headline, distinguish changes in fee-rate percentiles from changes to individual transactions, and make several chart labels and statistical qualifications clearer.

## Findings

- **F1** (critical, segment 1): “出块较慢时，手续费更高” reads on its own as a general rule. The English title reports a past association.  
  Proposed fix: 2016–2024 年，比特币区块生成较慢时，手续费较高
- **F2** (major, segment 2): “费率最低的交易，费率变化最大” shifts the comparison from the low end of the fee market to individual transactions.  
  Proposed fix: 把“费率最低的交易，费率变化最大”改为“手续费市场的低费率端变化最大”。
- **F3** (critical, segment 4): “出块较慢时，手续费更高” does not preserve the past scope of the English headline and can be read as a standing rule.  
  Proposed fix: 2016–2024 年，比特币区块生成较慢时，手续费较高
- **F4** (major, segment 5): “比特币的市场” can lead a newcomer to think the article is about the market where bitcoin is bought and sold, rather than the market for space in blocks.  
  Proposed fix: 很少有市场能让我们观察到供给变化时会发生什么。比特币的区块空间市场就是一个例子。
- **F5** (critical, segment 12): “费率最低的一组交易” and “费率最高的一组” make the 79% and 16% estimates sound like changes measured for two groups of transactions. They refer to points at the low and high ends of the fee-rate distribution, defined by shares of block space.  
  Proposed fix: <b>手续费市场的低费率端变化最大：</b>低费率端的手续费费率约高 79%（<dfn>95% 区间</dfn>：46% 至 104%），高费率端约高 16%（<dfn>95% 区间</dfn>：8% 至 24%）。
- **F6** (major, segment 32): In a standalone chart title, “区块更慢” does not clearly say that blocks were produced less frequently; it can suggest that individual blocks took longer to process.  
  Proposed fix: 比特币出块较慢时，手续费较高
- **F7** (major, segment 34): “点向右上方倾斜” describes individual points as tilting. The English describes the overall pattern of the scatterplot.  
  Proposed fix: 把“点向右上方倾斜：区块来得更慢时，手续费费率中位数上升”改为“散点整体呈从左下到右上的趋势：出块放缓时，手续费费率的中位数上升”。
- **F8** (major, segment 40): “点向右上方倾斜” describes individual points as tilting rather than describing the overall trend of the scatterplot.  
  Proposed fix: 把“点向右上方倾斜：区块来得更慢时，手续费费率中位数上升”改为“散点整体呈从左下到右上的趋势：出块放缓时，手续费费率的中位数上升”。
- **F9** (major, segment 46): “从左到右，区块比前一周期来得更慢” can be read as saying that blocks slowed in every pair. The horizontal axis includes both speedups and slowdowns. “这些点……倾斜” also obscures that the association is a trend across the dots.  
  Proposed fix: <b>阅读方法：</b>每个点代表一对相邻周期。点越靠右，表示日均区块数相对前一周期的变化越偏向减少；点越靠上，表示手续费费率中位数的变化越偏向上升。散点整体呈从左下到右上的趋势：出块放缓往往伴随手续费升高。图中的线表示控制比特币价格变动后拟合出的关系。
- **F10** (major, segment 49): “低费率端的交易费率” introduces the specialist label “低费率端” and can make “交易费率” sound like a separate measure. The English heading refers plainly to the fees for the cheapest transactions.  
  Proposed fix: 费率较低的交易，手续费费率变化最大
- **F11** (major, segment 52): “费率最低的交易，费率涨得最多” makes the chart sound as if it tracks changes to individual transactions. The English title describes a rise at the low end of the fee market.  
  Proposed fix: 比特币手续费市场的低费率端涨幅最大
- **F12** (major, segment 54): “最便宜的十分之一” and “最贵的十分之一” leave the standalone alt text unclear about what is divided into tenths. These are shares of block space ranked by fee rate, not shares of the transaction count or rankings by total fee.  
  Proposed fix: 比特币区块供给与手续费费率：点图及其 95% 区间显示，日均区块数少 10% 时，区块空间中费率最低的十分之一对应的费率高出 79%（46% 至 104%），中位费率高出 36%（21% 至 46%），费率最高的十分之一对应的费率高出 16%（8% 至 24%）。
- **F13** (major, segment 55): “最便宜的十分之一” can be read as a tenth of transactions ranked by total fee rather than a tenth of block space ranked by fee rate.  
  Proposed fix: 区块空间中费率最低的十分之一
- **F14** (major, segment 57): “最贵的十分之一” can be read as a tenth of transactions ranked by total fee rather than a tenth of block space ranked by fee rate.  
  Proposed fix: 区块空间中费率最高的十分之一
- **F15** (major, segment 58): “最便宜的十分之一” and “最贵的十分之一” do not identify what is divided into tenths in the standalone alt text. The chart compares fee rates at percentiles defined by shares of block space.  
  Proposed fix: 比特币区块供给与手续费费率：点图及其 95% 区间显示，日均区块数少 10% 时，区块空间中费率最低的十分之一对应的费率高出 79%（46% 至 104%），中位费率高出 36%（21% 至 46%），费率最高的十分之一对应的费率高出 16%（8% 至 24%）。
- **F16** (major, segment 59): “最便宜的十分之一” can be read as ranking transactions by total fee rather than ranking shares of block space by fee rate.  
  Proposed fix: 区块空间中费率最低的十分之一
- **F17** (major, segment 61): “最贵的十分之一” can be read as ranking transactions by total fee rather than ranking shares of block space by fee rate.  
  Proposed fix: 区块空间中费率最高的十分之一
- **F18** (major, segment 62): “费率最低的十分之一涨幅最大” and “费率最高的十分之一涨幅最小” do not identify what is divided into tenths and can be read as estimates for groups of transactions rather than for fee rates defined by shares of block space.  
  Proposed fix: 把最后一句改为“区块空间中费率最低的十分之一所对应的费率涨幅最大，约为 79%；费率最高的十分之一所对应的费率涨幅最小，约为 16%。”
- **F19** (major, segment 71): “以通常的手续费反应为基准的比例表示” can be read as applying only to the 95% intervals, not to the plotted estimates. “没有一个区间能解决其问题” also leaves the statistical conclusion unclear.  
  Proposed fix: 比特币区块供给与手续费费率：点图比较区块较满时、矿池集中度下界情景和上界情景下手续费反应的变化。各点及其 95% 区间均以通常的手续费反应为基准，按比例表示；阴影区为 -25% 至 +25%。这些区间均不足以对各自对应的问题作出判定。
- **F20** (major, segment 77): “以通常的手续费反应为基准的比例表示” can be read as applying only to the 95% intervals. The dots use the same comparison scale, and “没有一个区间能解决其问题” does not clearly convey that the questions remain unresolved.  
  Proposed fix: 比特币区块供给与手续费费率：点图比较区块较满时、矿池集中度下界情景和上界情景下手续费反应的变化。各点及其 95% 区间均以通常的手续费反应为基准，按比例表示；阴影区为 -25% 至 +25%。这些区间均不足以对各自对应的问题作出判定。
- **F21** (major, segment 103): “区块变慢” can be read as a slowdown in processing or confirming a block. The proposed test concerns how often new blocks are produced.  
  Proposed fix: 用尚无人看过的 2027 年各周期的数据检验时，比特币区块生成较慢是否仍伴随手续费上涨？
- **F22** (major, segment 136): “混合” does not clearly state the mixed outcome, and “区块满载” can suggest a binary comparison of individual full and non-full blocks rather than the study's measure of fullness.  
  Proposed fix: <b>部分结论得到支持，部分问题仍无定论：区块供给与手续费费率之间的关系得到支持，手续费市场低费率端反应更强这一发现也得到支持。区块满载程度或矿池集中度是否会改变这种反应，仍无定论。</b>
- **F23** (major, segment 166): “负值 = 限制预测” can be read as saying that the restriction hypothesis predicts a particular negative value. The English identifies the predicted direction; the decision rule separately requires the effect in that direction to be material.  
  Proposed fix: 把“（负值 = 限制预测）”改为“（负值表示方向与限制供给的预测一致）”，把“只有两者都是实质性的限制方向时总体才为‘一致’”改为“只有两种情景的结果都与限制供给的预测方向一致且达到实质性门槛时，总体才判为‘一致’”。

## Could not verify

- In segment 90, the English does not uniquely identify the two things meant by “both.” The Chinese retains that ambiguity with “两者.”
- In segments 151 and 152, the English summaries omit the absolute-value notation shown in the corresponding formal rules in segments 163 and 166. The translation follows those formal rules; the material does not establish whether the omission in the summaries was intentional.
- In segment 166, the English does not unambiguously specify whether one concentration scenario classified as opposite and the other as having no material interaction jointly qualify as “not supported.” The Chinese does not settle that case either.

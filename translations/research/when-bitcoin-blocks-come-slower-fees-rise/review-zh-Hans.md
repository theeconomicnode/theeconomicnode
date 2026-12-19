# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6161ad4a7db09bdaa07db113db91e76a4a59d6bcb3a8b400ff0b0ed4cc86bcc5`; 27829 tokens in, 10483 out; about $0.08.

## Verdict

Only after the fixes below. The headline can be read as a general rule rather than a historical finding, two chart descriptions present point estimates as if they were intervals, and several technical passages obscure what was measured or how the result was classified.

## Findings

- **F1** (critical, segment 1): “比特币出块较慢时，手续费更高” reads as a timeless rule. The English past tense limits the headline to what happened in the years studied.  
  Proposed fix: 在所研究的年份里，比特币出块较慢时，手续费更高
- **F2** (critical, segment 4): “比特币出块较慢时，手续费更高” loses the historical scope of “came slower” and “were higher.”  
  Proposed fix: 在所研究的年份里，比特币出块较慢时，手续费更高
- **F3** (major, segment 19): “矿工大多优先选取” can mean that most miners make this choice. “Miners mostly take” describes the kinds of transactions miners generally include, not the share of miners who follow a policy.  
  Proposed fix: 每个区块容量有限，矿工主要选取按所用区块空间计算、单位空间手续费最高的交易。
- **F4** (critical, segment 54): “手续费费率反应的 95% 区间：最便宜的十分之一 -5.5%……” presents the three numbers as intervals. They are point estimates; the chart shows a separate interval for each.  
  Proposed fix: 比特币区块供给与手续费费率：点图显示每日区块数增加 1% 时手续费费率的估计变化及其 95% 区间。点估计为：费率最低的十分之一 -5.5%，中位数 -2.9%，费率最高的十分之一 -1.4%。
- **F5** (critical, segment 58): The colon after “95% 区间” makes the three point estimates look like the intervals themselves.  
  Proposed fix: 比特币区块供给与手续费费率：点图显示每日区块数增加 1% 时手续费费率的估计变化及其 95% 区间。点估计为：费率最低的十分之一 -5.5%，中位数 -2.9%，费率最高的十分之一 -1.4%。
- **F6** (critical, segment 107): “这是一种规律” upgrades an observed pattern to a rule. “区块一直来得慢” also suggests uninterrupted slow arrivals rather than a period of slower block production.  
  Proposed fix: 在所研究的年份里，出块较慢时，手续费费率较高，且低费率交易的费率涨幅最大。这是数据中观察到的现象，并不是对你下一笔交易手续费的预测。它不能说明任何矿工的意图，也不是对比特币作为投资的看法。
- **F7** (major, segment 118): “每个两周周期的总量” suggests that the publication provides a single total volume for each period. In context, “totals” refers to the period-level aggregates, which include statistics other than sums.  
  Proposed fix: 我们公布按每个两周周期汇总的数据。
- **F8** (major, segment 145): “交易所的批量处理” does not identify Bitcoin transaction batching. It can be read as general batch processing by an exchange rather than combining payments in one transaction.  
  Proposed fix: 交易所将多笔支付合并到同一笔交易中的做法，以及服务需求
- **F9** (critical, segment 152): “占中位数斜率的比例” suggests the denominator is the median of a set of slopes. It is the slope for the median fee rate, taken in absolute value as specified in the H2 rule in segment 164.  
  Proposed fix: 较满周期组的斜率减去较空周期组的斜率，所得差值占中位手续费费率回归斜率绝对值的比例：-49%（-144% 至 +14%）。
- **F10** (critical, segment 153): “下界 +44%……上界 +28%” can be read as lower and upper bounds on the estimated effect. These are separate estimates under the lower- and upper-bound concentration assignment scenarios, each with its own interval.  
  Proposed fix: 集中度下界情景：+44%（-13% 至 +148%）；集中度上界情景：+28%（+12% 至 +199%，方向与限制供给的预测相反）
- **F11** (major, segment 167): “实质性的限制方向” makes materiality sound like a property of the direction. The rule requires both a material interaction and a direction consistent with the restriction prediction in each scenario.  
  Proposed fix: 只有两种集中度情景下的交互效应均被判定为达到实质性门槛，且方向均与限制供给的预测一致时，总体才判为“一致”
- **F12** (critical, segment 235): “所研究年份中的规律” calls the result a rule in the very revision entry that says the wording was limited to a historical pattern.  
  Proposed fix: “这对你意味着什么”现在描述的是所研究年份中观察到的现象，而不是预测
- **F13** (critical, segment 239): The quoted “出块较慢时，手续费更高” has no historical marker, so the quotation does not show the distinction between a past finding and a general rule that the entry describes.  
  Proposed fix: 标题现在说的是所研究年份中发生的事（“在所研究的年份里，比特币出块较慢时，手续费更高”），而不是陈述一条一般规律。
- **F14** (critical, segment 244): “所有输出都能逐字节重新生成” can describe the process of generating the outputs byte by byte. “Rebuilds byte for byte” says the rebuilt outputs are identical to the originals.  
  Proposed fix: 所有输出重新生成后都与原输出逐字节一致。

## Could not verify

- The chart images were not supplied, so their embedded text and actual axis labels could not be checked. Segment 38 describes changes on the axes, whereas segment 44 describes levels; each translation follows its own English source.
- Segment 185 gives the median slope as 2.9 in a comparison of steepness, while segments 135 and 150 give the signed estimate as -2.89. The comparison suggests a magnitude, but the English does not explicitly say so.

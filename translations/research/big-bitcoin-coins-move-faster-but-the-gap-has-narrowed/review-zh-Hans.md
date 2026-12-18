# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f433d3f4a0a957f083ad6923591f46fb114120f2b0c16b18fa6c753a9693cd49`; 35743 tokens in, 7902 out; about $0.08.

## Verdict

Only after the fixes below. The main publication blockers are wording that can change how readers understand the fitted turnover ratio, the adjustment for transaction construction, and the comparison after removing the largest coins.

## Findings

- **F1** (major, segment 56): “按币大小分三个时期” reads as if coin size determines the division into periods. The plot compares annual turnover by size band across three periods.  
  Proposed fix: 三个时期各金额档年周转率的点图；2023–25 年，各档的点比此前密集得多。
- **F2** (major, segment 65): “按币大小分三个时期” reads as if coin size determines the division into periods. The plot compares annual turnover by size band across three periods.  
  Proposed fix: 三个时期各金额档年周转率的点图；2023–25 年，各档的点比此前密集得多。
- **F3** (major, segment 141): “批量支付” narrows “batching” to payments. The source names a way of constructing transactions without assuming the outputs represent payments.  
  Proposed fix: Replace “批量支付” with “批量交易”.
- **F4** (major, segment 163): “不识别任何地址、交易或持有者” can be read as saying the analysis does not recognize or process addresses or transactions. In context, the disclosure is that no individual address, transaction or holder is identified.  
  Proposed fix: 不会。我们只公布按金额档划分的每日总量，不指明任何具体地址、交易或持有者。
- **F5** (major, segment 168): “小额比特币的币移动更多” obscures both the unit being compared and the comparison: it is the smaller outputs that move more often, not a larger quantity of bitcoin moving.  
  Proposed fix: <b>为以下研究提供背景：</b><a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less [小额比特币输出移动更频繁；比特币整体移动更少]</a>。
- **F6** (critical, segment 183): “ln 周转斜率” can be read as the logarithm of the turnover slope. The test instead fits a slope to log turnover across all eight bands, multiplies that slope by 7, and exponentiates.  
  Proposed fix: （对 b1–b8 各档的 ln（周转率）拟合直线，将拟合斜率乘以 7 后取 exp）
- **F7** (critical, segment 185): “2026 年与 2023–25 年一致” can read as a finding that the periods match. The source says only that the 2026 result is consistent with the earlier period.  
  Proposed fix: 2026 年的结果与 2023–25 年的情况相符。
- **F8** (major, segment 197): “经交易构建调整” can suggest that the transactions themselves were modified. The adjustment is statistical: the age comparison is standardized to a common mix of transaction types.  
  Proposed fix: 按统一的交易类型构成调整后，币龄之比从 2014–2022 年的 9.63 倍降至 2023–2025 年的 1.98 倍（两时期该比值之比为 0.21，95% 区间为 0.15–0.30）。
- **F9** (critical, segment 231): “各时期分别拟合最大档与最小档的周转率之比” suggests fitting the two end bands directly. The tested ratio uses a fit across b1–b8, not a fit to just the two end bands or their observed ratio.  
  Proposed fix: H2 时期依赖性：对各时期 b1–b8 各档的 ln（周转率）拟合直线，取 exp（7 × 拟合斜率）作为最大档与最小档的拟合周转率之比；这些比值的最大值除以最小值，其 95% 区间下界须 ≥ 2。
- **F10** (critical, segment 245): The separate clause “2014–19 年的周转率为 49.4–57.0” can read as the unadjusted comparison value. The largest coins are removed from both periods for this comparison.  
  Proposed fix: 在两个时期都去掉这些币后，2020–22 年的周转率至少为 39.3，且没有有限的上界；2014–19 年为 49.4–57.0。
- **F11** (major, segment 296): “在交易构建调整后” can suggest an intervention that changed how transactions were built. The outcome label means the gradient remains after accounting for the mix of transaction types.  
  Proposed fix: 事先固定的结果类别：<b>按交易类型构成调整后，梯度仍然存在</b>。
- **F12** (critical, segment 299): “通过聚类识别出的主体……所持的币流通得更快” recasts an entity-level velocity finding as a claim about individual coins circulating faster. The entities were inferred by clustering, not identified as individual holders.  
  Proposed fix: 在另外四条区块链上发现，在通过聚类推定的实体中，财富较多的实体周转率较高。
- **F13** (major, segment 309): “梯度在交易构建调整后依然存在” can suggest that transaction construction itself was changed. The result concerns adjustment for the mix of transaction types.  
  Proposed fix: 已完成（2026年12月12日，19:08 UTC）：按交易类型构成调整后，梯度仍然存在。

## Could not verify

- Whether the rendered chart shows the 2026 spending share and mean age for the 10,000+ BTC group. The English descriptions in segments 81 and 86 list those values, while segment 242 says the page does not show them. The translation follows each passage, but the chart itself was not supplied.

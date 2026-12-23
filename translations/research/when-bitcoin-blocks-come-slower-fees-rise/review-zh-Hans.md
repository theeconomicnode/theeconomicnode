# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4c70da2b0f3afdc2c96a7947ccc52343d35bdaacfabbc594394a6401be7004b8`; 13820 tokens in, 6570 out; about $0.09.

Segments reviewed this round: [87, 141, 164, 197, 235, 242, 245, 246, 248, 251, 252, 261, 263, 271, 274] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The alt text must preserve the inconclusive result, the chart labels must not introduce an estimation method, and the methods and discussion need the specific corrections listed below.

## Findings

- **F1** (major, segment 141): “上调已发出交易的手续费” suggests that fee-bumping always raises the original transaction’s own fee. The English also covers methods that raise the effective fee by adding a related transaction.  
  Proposed fix: 为加快交易确认而加费
- **F2** (critical, segment 141): “市场波动性或市场状态的变化” limits two uncontrolled factors to market volatility and market regimes. The English leaves both factors unqualified.  
  Proposed fix: 波动性或状态变化
- **F3** (major, segment 164): “重建从周期表运行，而不是从逐区块数据运行” obscures which data the rebuild uses as input, rather than where the process starts.  
  Proposed fix: 重建以周期表而非逐区块数据为输入；提取数据与构建周期表是两个分开的步骤。
- **F4** (major, segment 235): “可能提高了出价” reads as a conjecture that some senders already raised their bids. The English describes what senders might do under the conditions being discussed.  
  Proposed fix: 另一种可能是，有些发送者可能会提高出价，让自己的交易被纳入区块。
- **F5** (critical, segment 242): “不论……手续费都没有明显涨得更多” can read as a finding that neither condition produced a noticeably larger rise. “确定这一点” then points back to that negative finding. The English says the ranges leave it unclear whether fees rose more.  
  Proposed fix: 图中的点表示 2016–2024 年的估计值，线段表示我们有 95% 把握的范围。当比特币区块（每个区块是一批交易）更满，或大部分区块由少数大型矿工生成时，手续费是否涨得更多？图中没有哪个范围足以回答这个问题。
- **F6** (major, segment 245): “按集中度下界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（下限）
- **F7** (major, segment 246): “按集中度上界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（上限）
- **F8** (critical, segment 248): “不论……手续费都没有明显涨得更多” can read as a finding that neither condition produced a noticeably larger rise. “确定这一点” then points back to that negative finding. The English says the ranges leave it unclear whether fees rose more.  
  Proposed fix: 图中的点表示 2016–2024 年的估计值，线段表示我们有 95% 把握的范围。当比特币区块（每个区块是一批交易）更满，或大部分区块由少数大型矿工生成时，手续费是否涨得更多？图中没有哪个范围足以回答这个问题。
- **F9** (major, segment 251): “按集中度下界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（下限）
- **F10** (major, segment 252): “按集中度上界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（上限）
- **F11** (major, segment 261): “按集中度下界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（下限）
- **F12** (major, segment 263): “按集中度上界估算” adds an estimation method and names concentration as the quantity bounded. The English label states neither.  
  Proposed fix: 大型矿工群体（上限）
- **F13** (major, segment 271): “按冻结方案运行检验” specifically claims that the protocol was frozen. “The frozen run” identifies the analysis run without specifying that the protocol was what had been frozen.  
  Proposed fix: 原始计数是在按冻结版本完成那次分析后补充的，仅用于描述数据，并非新增检验。
- **F2@r3** (major, segment 136): “满载分组”和“固定的满载划分” can be read as referring only to full blocks, rather than a split by how full blocks were. “满载分组斜率相对差异的区间” also expands the source label “relative-fullness intervals” into a specific definition involving slope differences that the supplied text does not give.  
  Proposed fix: Use “按区块填充程度分组所得的点估计” for the point estimates of the split, “固定的区块填充程度分组” for the fixed split, and “相对填充程度（relative fullness）所对应的区间” for the interval label without expanding its definition.

## Could not verify

- Segment 197: “median slope” could mean the slope for the median fee rate or the median of several slope estimates. Segment 271 supports the first reading, which the translation uses, but the excerpts do not conclusively establish what the 2.9 refers to.
- Segments 245, 246, 251, 252, 261 and 263: the English labels do not identify the quantity to which the bounds apply. The excerpts cannot establish whether another chart label explains it.

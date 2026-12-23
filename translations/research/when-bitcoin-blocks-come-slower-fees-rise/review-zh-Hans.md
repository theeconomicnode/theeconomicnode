# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `08815a9cec93f61a77cd8d66f8a04ea57a512e354086a33d58e83ddbcf1ce2d5`; 14897 tokens in, 7241 out; about $0.10.

Segments reviewed this round: [87, 95, 136, 141, 151, 164, 197, 235, 239, 242, 245, 246, 248, 251, 252, 261, 263, 271, 274] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. In the supplied segments, some wording obscures what was measured, how to read the charts, or how the proposed explanations differ from the findings.

## Findings

- **F1** (major, segment 87): “便宜的一端” does not tell readers that the comparison is between fee-rate levels, not total transaction fees. “限制区块空间的供给” can also mean a general capacity limit, whereas the proposed mechanism is withholding space that could have been made available.  
  Proposed fix: 一种解读是通常的供给紧张：区块供应紧张时，手续费费率上升，其中低费率端升幅最大。出价、筛选哪些交易能纳入区块，以及留出一部分可用的区块空间不予使用，都可能是造成这一结果的机制；本研究没有观测到其中任何一种。
- **F2** (major, segment 136): “满载分组”和“固定的满载划分” can be read as referring only to full blocks, rather than a split by how full blocks were. “满载分组斜率相对差异的区间” also expands the source label “relative-fullness intervals” into a specific definition involving slope differences that the supplied text does not give.  
  Proposed fix: Use “按区块填充程度分组所得的点估计” for the point estimates of the split, “固定的区块填充程度分组” for the fixed split, and “相对填充程度（relative fullness）所对应的区间” for the interval label without expanding its definition.
- **F3** (major, segment 141): “批量处理” can mean generic exchange back-office processing, and “手续费加价” can mean a surcharge rather than an increase to the fee on an already-sent transaction. “便宜的一端” again leaves the reader unsure whether the comparison is by total fee or fee rate.  
  Proposed fix: 钱包的默认手续费设置和重新定价、交易所将多笔转账合并到一笔交易中及其服务需求、上调已发出交易的手续费和选择交易包，以及 SegWit 等协议变更，都可能改变已确认交易的手续费费率分布或一个区块所容纳的交易数据量；其中一些因素主要影响低费率端。
- **F4** (critical, segment 164): “按区块权重计算” can be read as using the block's total weight to calculate the percentiles. The percentiles are weighted by the contributions of the included transactions to block weight.  
  Proposed fix: 手续费费率百分位数（按区块内各笔交易的权重计算，不计区块的第一笔交易（coinbase 交易），以 sats／虚拟字节为单位；一个 sat 是一个比特币的一亿分之一）
- **F5** (major, segment 197): “便宜和昂贵的两端” does not specify what is ranked and can be read as comparing transactions with low and high total fees. The two ends are those of the fee-rate distribution.  
  Proposed fix: 并且分别测量手续费费率分布的低端和高端。
- **F6** (critical, segment 235): “留下来的交易的手续费费率也会因此抬高” can imply that the remaining transactions' own fee rates go up. The proposed mechanism is a change in which transactions are included, so the remaining transactions have higher fee rates as a group even without changed bids. “可能提高了出价” also frames the second mechanism as a possibly completed action rather than a hypothetical response.  
  Proposed fix: 一种可能是，区块空间紧张时，出价最低的交易可能最先被挤出去；这样一来，即使没有人改变出价，留下来的交易整体上的手续费费率也会更高。另一种可能是，有些发送者可能会提高出价，争取让交易被纳入区块。
- **F7** (major, segment 235): “服务商的批量处理” does not identify the alternative as batching transfers in transactions and can be read as generic service processing.  
  Proposed fix: 服务商将多笔转账合并到一笔交易中
- **F8** (major, segment 242): “数据仍容许的范围（95% 区间）” leaves a standalone reader guessing what the 95% applies to. The translation also gives only the conclusion that the ranges do not settle the question, omitting the explicit observation that neither comparison showed a clearly larger rise.  
  Proposed fix: 2016–2024 年比特币数据：点表示估计值，线段表示按 95% 的置信水平算出的不确定范围。不论是区块（每个区块包含一批交易）更满，还是少数大型矿工生成了大部分区块，数据都没有清楚显示手续费涨得更多；没有哪条线段所示的范围足以确定这一点。
- **F9** (major, segment 245): “大型矿工群体（下界）” can be read as a group of individually large miners and does not say what the lower bound applies to. The label refers to large mining groups under the lower bound for mining concentration.  
  Proposed fix: 大型矿池（按挖矿集中度下限估算）
- **F10** (major, segment 246): “大型矿工群体（上界）” can be read as a group of individually large miners and does not say what the upper bound applies to. The label refers to large mining groups under the upper bound for mining concentration.  
  Proposed fix: 大型矿池（按挖矿集中度上限估算）
- **F11** (major, segment 248): “数据仍容许的范围（95% 区间）” leaves a standalone reader guessing what the 95% applies to. The translation also gives only the conclusion that the ranges do not settle the question, omitting the explicit observation that neither comparison showed a clearly larger rise.  
  Proposed fix: 2016–2024 年比特币数据：点表示估计值，线段表示按 95% 的置信水平算出的不确定范围。不论是区块（每个区块包含一批交易）更满，还是少数大型矿工生成了大部分区块，数据都没有清楚显示手续费涨得更多；没有哪条线段所示的范围足以确定这一点。
- **F12** (major, segment 251): “大型矿工群体（下界）” can be read as a group of individually large miners and leaves the quantity being bounded unnamed.  
  Proposed fix: 大型矿池（按挖矿集中度下限估算）
- **F13** (major, segment 252): “大型矿工群体（上界）” can be read as a group of individually large miners and leaves the quantity being bounded unnamed.  
  Proposed fix: 大型矿池（按挖矿集中度上限估算）
- **F14** (major, segment 261): “大型矿工群体（下界）” can be read as a group of individually large miners and leaves the quantity being bounded unnamed.  
  Proposed fix: 大型矿池（按挖矿集中度下限估算）
- **F15** (major, segment 263): “大型矿工群体（上界）” can be read as a group of individually large miners and leaves the quantity being bounded unnamed.  
  Proposed fix: 大型矿池（按挖矿集中度上限估算）
- **F16** (major, segment 271): “从左到右，区块比前一个周期来得更慢……；向上，手续费费率中位数上升” does not clearly tell a standalone reader that the axes show the direction and size of changes within each pair. It can be read as saying that all pairs show a slowdown and a fee-rate increase.  
  Proposed fix: 每个点代表一对连续的周期。点越靠右，表示相对前一周期，日均区块数降得越多或增得越少；点越靠上，表示手续费费率中位数升得越多或降得越少。
- **F17** (major, segment 274): “便宜的一端” does not tell readers that the comparison is between fee-rate levels, not total transaction fees. “限制区块空间的供给” can mean a general capacity limit rather than withholding available space.  
  Proposed fix: 一种解读是通常的供给紧张：区块供应紧张时，手续费费率上升，其中低费率端升幅最大。出价、筛选哪些交易能纳入区块，以及留出一部分可用的区块空间不予使用，都可能是造成这一结果的机制；本研究没有观测到其中任何一种。

## Could not verify

- Segment 136: The supplied excerpts do not define the relative-fullness interval, so they do not establish whether it is specifically an interval for a relative difference in slopes.

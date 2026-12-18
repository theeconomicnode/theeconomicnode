# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8c5e656b63751dc4087f0d577e5c23852ad2ba4d98daceccd9a930af300d818c`; 27219 tokens in, 8114 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between collective behavior and deliberate cooperation, make clear which results came from confirmation rather than exploration, and clarify what the reported estimates measure.

## Findings

- **F1** (critical, segment 8): “矿工联手这样做” implies that miners deliberately joined forces. “Miners did it together” describes collective behavior without specifying how it arose.  
  Proposed fix: 我们没有发现矿工一起这样做的迹象
- **F2** (major, segment 12): “会出现的时间” can be read as when the timestamp appeared. The comparison is between the value recorded in the timestamp and its estimated value absent the shift.  
  Proposed fix: 各周期最后一个时间戳所记录的时间，平均比我们估计未发生这种偏移时会记录的时间晚 74 秒，约为 600 秒门槛的八分之一。
- **F3** (critical, segment 79): In “再减去在周期中段所取的同一度量（+1.6%）”, the parenthesis reads as the value of the mid-period measure. +1.6% is the test result after subtracting that measure.  
  Proposed fix: 在检验中，则先将最后一天的用时与此前五天的趋势比较，再减去在周期中段按同样方法算出的值，所得结果为 +1.6%。
- **F4** (major, segment 85): “这太稳定” suggests that the shift was stable over time. The English is making a claim about consistency as evidence against chance, not about temporal stability.  
  Proposed fix: 这一结果的一致性太强，不能归因于偶然。
- **F5** (major, segment 127): “这十七年相互竞争、身份匿名的矿工” can read as though the same miners competed for seventeen years. Seventeen years is the span of the evidence, not the tenure of the miners.  
  Proposed fix: 在这十七年里，矿工彼此竞争，身份匿名。平均而言，这种诱因并未产生具有经济意义的集体反应。
- **F6** (major, segment 136): “矿工自己是否在塑造出块时间” sounds like a question only about when blocks are produced. In context, “shape the timing” also covers how miners date blocks.  
  Proposed fix: 本研究问的则是，矿工自己是否会影响出块的快慢或区块记录的时间。
- **F7** (major, segment 142): “本研究没有发现，平均而言，矿工……” obscures what was averaged and drops the explicit “no sign” formulation. The claim is about what the aggregate results show, not about what any individual miner did.  
  Proposed fix: 从平均结果看，本研究没有发现矿工为自身利益操纵这条规则并产生具有经济意义的影响的迹象。
- **F8** (major, segment 153): “区块……变慢” makes the blocks themselves sound slower, and “其他放慢” leaves the comparator unclear. Both refer to slowdowns in block production.  
  Proposed fix: 如果在周期临近结束时，出块因矿工无法控制的原因而放缓，手续费会不会像其他出块放缓之后那样上升？
- **F9** (critical, segment 168): “用窗口 1 至 5 拟合的直线在窗口 6 处的值” and its 1-based counterpart describe the fitted values alone. The English shorthand refers to the placebo calculation: the target window’s excess over its fitted trend.  
  Proposed fix: 所以，方案和代码中“以窗口 1 至 5 的趋势为基准计算窗口 6 的超额”，对应本页的“以窗口 2 至 6 的趋势为基准计算窗口 7 的超额”
- **F10** (critical, segment 182): “从全网平均来看……未见” adds an averaging qualification and changes the stated interpretation from “No … coordination” to “no coordination was seen.” The English leaves unresolved whether offsetting behavior hides smaller or isolated effects.  
  Proposed fix: 围绕难度时钟没有出现具有经济意义的系统性协调；个别矿池的行为是否相互抵消，从而掩盖了更小或孤立的影响，仍无定论。
- **F11** (major, segment 237): “两半在两项检验上都判为‘已排除’” reads as a formal decision on each half. The exploration results fit the same classification rule but did not constitute a second test.  
  Proposed fix: 按同一判定规则看，两半数据在两项检验中都对应“已排除”；但探索数据不构成第二次检验。

## Could not verify

- Rendered charts, table cells not included in the numbered segments, and the contents of linked pages and files were not available for review.

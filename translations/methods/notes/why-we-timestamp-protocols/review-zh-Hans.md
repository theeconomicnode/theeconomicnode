# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `d2a1a88df51721712a144c5e47b77fb452f35939bb72fc0336cab3fbb5025124`; 7603 tokens in, 3855 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve what the project had not yet demonstrated, distinguish an internal record from evidence that a protocol was followed, and identify the objects and records referred to in the December 13 update.

## Findings

- **F1** (major, segment 2): “我们在哪些地方没有做到” suggests that certain steps were not done at all. “Where we have fallen short” also covers steps that were done but did not meet the standard, such as timestamping after the run.  
  Proposed fix: 以及我们的做法在哪些地方未达到应有的标准。
- **F2** (critical, segment 36): “尚未得到外部验证” narrows “Not yet demonstrated” to a lack of outside verification. The source says the procedure had not yet been demonstrated in a published study that outsiders could check.  
  Proposed fix: <b>尚未通过已发表的研究展示这一流程的实际执行情况：</b>
- **F3** (major, segment 39): “小额比特币更常被花出” can be read as a claim about small amounts being spent. The English title makes the claim about coins of smaller value, not the size of the payments in which they are spent.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins are spent more often</a> [金额较小的比特币单元更常被花费]
- **F4** (critical, segment 39): “按方案执行检验” adds that the run followed the protocol. The English says only when and how the protocol was frozen relative to the run; it does not claim that the protocol was followed.  
  Proposed fix: 在该轮检验开始前十秒，我们通过内部记录中一次注明日期的提交冻结了该方案。但当时无法加盖时间戳，因此该方案是在该轮检验结束后才在比特币上加盖时间戳的。
- **F5** (major, segment 39): “公开方案登记表” renders “public protocol ledger” as a registration table rather than the protocol ledger that records the actual dates and timestamp timing. It also departs from the fixed term “账本”.  
  Proposed fix: 我们把冻结过的每一份方案都列入了公开的方案账本

## Could not verify

- The two OpenTimestamps commands mentioned in segments 24–25 were not supplied, so their preservation could not be checked.

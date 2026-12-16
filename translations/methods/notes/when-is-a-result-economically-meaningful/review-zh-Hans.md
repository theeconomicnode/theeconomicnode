# Translation review: /zh/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `1f6356d854cf7d03a5342281bcac192e44acf424be9f3407ca45c14c723bf505`; 6571 tokens in, 5273 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish statistical evidence from proof that an effect is real, tie the non-detection rule to the preset effect size, and make clear what the worked example measures and what the editor judges.

## Findings

- **F1** (critical, segment 2): “统计上真实的结果” can be read as a result whose truth has been established. Here “statistically real” means the statistical evidence supports the existence of an effect, not that the test proves it is real.  
  Proposed fix: 为什么仅有统计证据支持效应存在还不够：我们的研究如何在查看数据之前，确定有意义的最小效应，并明确检验能够检出什么。
- **F2** (critical, segment 10): “一个结果必须不只是统计上真实” repeats the implication that the effect has been established as real. The contrast is between evidence that an effect exists and whether it is large enough to matter.  
  Proposed fix: 这就把问题的重点从“效应存在吗？”转为“效应是否大到有实际意义？”。仅有统计证据支持效应存在还不够。
- **F3** (critical, segment 14): “无法发现有意义的效应” can be read as an inability to detect any meaningful effect. “Cannot detect the meaningful effect” refers to the preset minimum: the rule applies even if the test can detect larger effects.  
  Proposed fix: 如果检验无法检出预先设定的最小有经济意义的效应，那么没有检出效应就不能被解读为效应不存在的证据。
- **F4** (major, segment 15): “事先固定这些数字的重要性，与事先固定检验的理由相同” equates the importance of one practice with the reason for the other. The English says the two practices have the same rationale.  
  Proposed fix: 事先确定这两个数字和事先确定检验，理由是一样的（<a href="/methods/notes/why-we-timestamp-protocols/">我们为什么为所用的检验加盖时间戳</a>）：
- **F5** (major, segment 17): “大额比特币流动更快” can be read as saying that large transfers move faster. The cited title refers to individual coins holding larger amounts of bitcoin, and the study measures how quickly the bitcoin in those coins is spent.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [金额较大的币周转更快，但差距已经缩小]
- **F6** (major, segment 27): “它是否改变了已知的东西” can suggest that the result changes the underlying facts. The editor is judging whether it changes what is known about the subject.  
  Proposed fix: 它是否改变了我们对这一问题已有的认识？

## Could not verify

Nothing listed.

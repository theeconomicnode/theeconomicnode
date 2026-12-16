# Translation review: /zh/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `6d2b2e32fd0c8852bd1a0b14e12f0149faae06fe4e1bc34c7a19796b4b0e1a0f`; 8315 tokens in, 2756 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows the stated use of the framework, obscures two rules for using outside evidence, and blurs distinctions about what the data establishes and what counts as a round amount.

## Findings

- **F1** (major, segment 2): “判断任何链上说法涉及哪些局限” narrows “apply it to any on-chain claim” to identifying limitations. The framework also covers what the record can establish.  
  Proposed fix: 一张四类划分图：比特币的公开记录能回答什么、不能回答什么，我们如何在设计研究之前使用这套分类，以及如何把它应用于任何有关链上数据的说法。
- **F2** (critical, segment 29): “上市公司” narrows “public company” to exchange-listed companies, while “私人公司” can mean privately owned companies rather than all non-public companies. The latter reading narrows the stated rule against linking outside evidence to particular on-chain activity.  
  Proposed fix: 外部证据有时可以补充这一点。例如，一家公众公司自行披露的信息可以告诉我们它持有什么。但要把这类证据与特定的链上活动联系起来，需要独立的证据支持，而且这种关联未必能建立。对于个人或非公众公司，我们从不建立这种关联。
- **F3** (major, segment 38): “实质性推进一个关于比特币的问题” obscures the condition for using outside data: it must make a material contribution toward answering the question, not merely help bring the question forward.  
  Proposed fix: 只有在外部数据能为回答某个比特币问题提供实质性帮助时，我们才使用它
- **F4** (critical, segment 43): “用数据展示” can mean illustrating a limitation with data rather than establishing that it exists. That weakens the paragraph’s distinction between demonstrated and suspected limitations.  
  Proposed fix: 一项局限可以通过论证提出，也可以用数据证实。我们区分这两种情况。有些局限可以用数据证实，例如在已知正确答案的合成数据上应用该测量方法，或将样本与完整的区块链进行比较。
- **F5** (major, segment 49): “按美元计为整额” can be read as meaning any whole-dollar amount. The English refers to round dollar amounts, the same measurement category called “圆整金额” in segment 40.  
  Proposed fix: 按美元计为圆整金额的输出可以借助外部价格来测量（第三类）

## Could not verify

Nothing listed.

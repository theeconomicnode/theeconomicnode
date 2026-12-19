# Translation review: /zh/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f36f50a1d05c62e70df55a5a7252f5366affc1952a3c6baa8634e00edf528316`; 7600 tokens in, 5506 out; about $0.04.

## Verdict

Only after the fixes below. The translation risks misreading the scale of the research operation, overstates what has been demonstrated, leaves the verification target unclear, and narrows the no-sales disclosure.

## Findings

- **F1** (major, segment 17): “让雄心勃勃的实证研究以小得多的规模成为可能” reads as though the research itself would be scaled down. The English says AI may make ambitious research feasible with a much smaller operation.  
  Proposed fix: 我们认为，AI 可以让规模小得多的研究项目也能开展目标远大的实证研究，但前提是证据标准始终严格：
- **F2** (critical, segment 18): “已经得到证实的” reads as claims that have been verified as true. In this progress report, “what has been demonstrated” refers to what has been shown to work in practice.  
  Proposed fix: 我们区分三个阶段：哪些已有设计，哪些已经建成，哪些已经展示了实际运作。
- **F3** (major, segment 27): “说明如何验证” drops “one,” so the sentence no longer says that the methods explain how to verify an individual item.  
  Proposed fix: <a href="/methods/">我们的方法</a>说明如何核验其中一项。
- **F4** (critical, segment 35): “交易所类产品” narrows “exchange products” to exchange-platform products. The English does not limit the no-sales disclosure to that type of exchange product.  
  Proposed fix: The Economic Node 不出售其所研究的金融产品、交易兑换类产品、托管产品或分析产品。

## Could not verify

- Segment 27: The English does not unambiguously identify whether “one” refers to a timestamp, a proof, or a protocol. The proposed wording retains the individual reference without choosing among them.

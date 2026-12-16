# Translation review: /zh/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `90efb6f51cdf7f7bffcb828db05b9ba2946d28afa0d4f9349fd6013c17c17bfb`; 6558 tokens in, 3332 out; about $0.02.

## Verdict

Only after the fixes below. The translation should preserve what the dollar-rounding measure counts, make clear that the visibility limitation concerns two types of payments, and align the citation heading with the guidance that follows.

## Findings

- **F1** (critical, segment 22): “按美元计为整额” reads as exact round-dollar amounts. In context, F1 reports the chance-adjusted share of outputs near a round dollar amount, as defined in segment 19.  
  Proposed fix: 按美元计接近整额的比例为3.9%（扣除偶然因素后）
- **F2** (major, segment 34): “看不到 Lightning 或托管支付” can be read as referring to Lightning as a whole and, separately, to custodial payments. The limitation concerns Lightning payments and custodial payments.  
  Proposed fix: 无法观测 Lightning 支付或托管支付
- **F3** (major, segment 35): “引用你构建的成果” tells readers how to cite their own work. The English heading is ambiguous in isolation, but segment 36 explains how to cite the dataset in work that uses it.  
  Proposed fix: 使用这些数据时如何引用

## Could not verify

- The translated study was not supplied, so I could not verify whether “它没有表明什么” in segment 34 matches the section heading readers will see there.

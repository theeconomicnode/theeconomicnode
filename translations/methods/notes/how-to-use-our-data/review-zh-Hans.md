# Translation review: /zh/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `765f6a99d14fc6f0d4ca02245b0c15031c5f1073cd7889d73b78227414906573`; 8318 tokens in, 1379 out; about $0.02.

## Verdict

Only after the fix below. The translation of F1 makes the 3.9% figure sound like a share of outputs with exactly round dollar amounts, rather than a chance-adjusted share of outputs near round dollar amounts.

## Findings

- **F1** (critical, segment 22): “有3.9%按美元计为整额（扣除偶然因素后）” reads as exact dollar roundness. The English uses “round in dollars (net of chance)” for the near-round measure defined in segment 19.  
  Proposed fix: 按美元计，金额接近整额的输出在扣除偶然因素后的净份额为3.9%

## Could not verify

- The runnable code examples are not included in the supplied segments, so their preservation could not be checked.

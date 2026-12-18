# Translation review: /zh/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3f4ec3fdba1f163ae94f70c34ee2357b7188bd95c9271be9a10d7560ce20b899`; 8312 tokens in, 3077 out; about $0.02.

## Verdict

Only after the fixes below. The translation makes F1’s dollar-roundness measure sound like a count of exact round amounts and leaves two filter changes open to being read as column renames.

## Findings

- **F1** (critical, segment 22): “有3.9%按美元计为整额” implies that 3.9% of the outputs had exactly round dollar amounts. As defined in segment 19, F1 reports the share near round dollar amounts after subtracting the estimated chance contribution.  
  Proposed fix: 在2025年简单交易中的小额输出（低于100美元）里，按美元计接近整额的净占比为3.9%（已扣除偶然因素造成的占比），金额为10,000 sats的整数倍的占比为2.0%。
- **F2** (major, segment 34): “把 <code>size</code> 改为 <code>large</code>” and “把 <code>shape</code> 改为 <code>batch</code>” read as instructions to replace the column names, especially after the preceding instruction to replace a code fragment. The intended changes are to the values used to filter those columns.  
  Proposed fix: 将 <code>size</code> 的筛选值改为 <code>large</code>，可以看到大额输出中相反的模式（发现 F4）。将 <code>shape</code> 的筛选值改为 <code>batch</code>，可以看到批量交易有何不同（<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [当一笔交易不是一次支付]解释了这为什么重要）。

## Could not verify

- The executable examples referred to in the text were not supplied, so their preservation could not be checked.
- The study’s translated page was not supplied, so the section title cited in segment 37 could not be checked against its heading there.

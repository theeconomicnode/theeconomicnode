# Translation review: /zh/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `dbac23203ba163f2ebadd1fce04329232c3c1952d3e1c7ef9f60bc100334906e`; 8383 tokens in, 4709 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear that the study uses a single table tabulated by day and that grouping transactions by shape does not establish which real-world activities each group contains.

## Findings

- **F1** (major, segment 17): “该研究的每日表格” can read as a table issued each day. The English refers to one published table with data tabulated by day, which the note then aggregates by year.  
  Proposed fix: 该研究的逐日统计表根据交易形态对每个合格输出（1,000 sats 或以上，不是数据承载输出，也不在 coinbase 交易中）进行分类：
- **F2** (major, segment 26): “缩小各组所含实际活动的范围” makes the narrowing explicitly about the real-world activities contained in each group. The English says grouping by shape narrows the mix without identifying what the transactions were for.  
  Proposed fix: 按交易形态分组可以缩小所考察的交易范围，但不能据此确定交易的目的。

## Could not verify

- The table’s data rows and the Python script body were not included in the supplied segments.

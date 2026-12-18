# Translation review: /pt/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2364f6b2624a603fab89788ffe5b77e978caa9697aa8d0e1ec94e805554ee408`; 8389 tokens in, 3407 out; about $0.03.

## Verdict

Only after the fixes below. The translation should distinguish the practice of batching payments from the transaction-shape label and avoid implying that shape alone rules out particular purposes within each group.

## Findings

- **F1** (major, segment 2): “Lotes” names batches rather than the practice of grouping payments. It also reads as the structural category called “lote” later in the note.  
  Proposed fix: Replace “troco, lotes, consolidação e autotransferências” with “troco, agrupamento de pagamentos em lote, consolidação e autotransferências”.
- **F2** (major, segment 12): “Lotes” labels the resulting batches, but the heading introduces the practice of combining payments in one transaction, not the later structural category.  
  Proposed fix: <b>Agrupamento de pagamentos em lote.</b>
- **F3** (major, segment 26): “O formato restringe a variedade de operações em cada grupo” implies that each shape class contains fewer kinds of operations. The English says that grouping by shape narrows the mix under analysis, without establishing which purposes are present or absent in a class.  
  Proposed fix: Separar as transações pelo formato permite analisar uma combinação mais restrita de operações. Isso não identifica a finalidade de cada transação.

## Could not verify

- The table body was not included; only its column headings and surrounding text could be reviewed.
- The Python script referenced in segments 37–38 was not included; only its description and the command could be reviewed.

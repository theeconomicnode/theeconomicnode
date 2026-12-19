# Translation review: /pt/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d5b79b03cfef51bddd6287b121c3b69c0bb051b4ed14b38f035d4c4f209ab4ee`; 8401 tokens in, 2903 out; about $0.02.

## Verdict

Only after the fixes below. The description omits the role of the studies, and two passages need to preserve the distinction between what a transaction looks like on-chain and what it represents.

## Findings

- **F1** (major, segment 2): "Como os tratamos" omits that the note explains how the studies themselves handle these patterns. "Pagamentos em lote" also narrows the general practice of batching to payments.  
  Proposed fix: Por que as saídas registradas na cadeia não são pagamentos: troco, agrupamento em lote, consolidação e autotransferências; como esses padrões distorcem as medidas do Bitcoin e como nossos estudos os tratam.
- **F2** (major, segment 14): "Entre contas de um serviço" can suggest accounts owned by the service rather than accounts held at it. "Aparece na cadeia exatamente como" adds emphasis that can be read as exact equivalence of the records, rather than sameness in how the activity looks on-chain.  
  Proposed fix: <b>Autotransferências.</b> Na cadeia, mover moedas entre as próprias carteiras, para armazenamento a frio ou entre contas mantidas em um serviço tem a mesma aparência que um pagamento a um desconhecido.
- **F3** (major, segment 26): "Separar as transações pelo formato permite analisar uma combinação mais restrita de operações" replaces a statement about what the structural class tells us with a statement about what analysts can do after grouping transactions. The point is that shape narrows the mix without identifying purpose.  
  Proposed fix: O formato restringe a variedade de operações no grupo. Não identifica a finalidade da transação.

## Could not verify

- The body of the annual table and the Python script itself were not supplied, so they could not be compared.

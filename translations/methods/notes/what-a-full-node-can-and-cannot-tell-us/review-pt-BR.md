# Translation review: /pt/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6666be467a7a0804f08f92e68941bb2376d56bacc6f2cca536ba648540e1436a`; 8074 tokens in, 2775 out; about $0.02.

## Verdict

Only after the fixes below. The description must preserve the limit on what a full node can observe, and the payments section should not narrow the meaning of batching.

## Findings

- **F1** (critical, segment 2): “O que nunca observa” says what the node never observes, but the English says what it can never observe. The translation drops the distinction between what does not happen and what the node cannot do.  
  Proposed fix: o que ele nunca pode observar
- **F2** (major, segment 20): “Agrupamento de pagamentos em uma única transação” specifies that the items being batched are payments. The English says only “batching” and does not make that classification in a paragraph that distinguishes payments from outputs.  
  Proposed fix: agrupamento em uma única transação

## Could not verify

- In segment 35, the English “the machine it runs on” could refer to the machine running the full node or the machine running the data extraction. The Portuguese “a máquina em que ela roda” selects the data extraction; the English does not settle that choice.

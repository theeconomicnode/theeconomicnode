# Translation review: /es/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c59ebbfcd3c08c3638749d4f843c468cea614839eeb5c6e42bfd0003204bf16e`; 8076 tokens in, 1905 out; about $0.02.

## Verdict

Only after the fixes below. The title and description should preserve the scope and limits of the evidence, and the off-chain example should make clear that payments move from on-chain to off-chain.

## Findings

- **F1** (major, segment 1): “Los registros de Bitcoin” omits “own,” blurring the distinction between Bitcoin’s own records and records about Bitcoin from other sources.  
  Proposed fix: Lo que los propios registros de Bitcoin pueden y no pueden decirnos
- **F2** (critical, segment 2): “Lo que solo se infiere” describes what is inferred rather than what can only be inferred. “Lo que nunca ve” states what the node does not see without making explicit that it cannot observe it.  
  Proposed fix: Lo que un nodo completo de Bitcoin registra con exactitud, lo que solo se puede inferir y lo que el nodo nunca puede observar, y cómo nuestros estudios etiquetan cada tipo de evidencia.
- **F3** (major, segment 28): “Un desplazamiento de los pagos pequeños fuera de la cadena” can be read as a shift among payments already made off-chain. The English describes payments moving from on-chain to off-chain, which makes it look as though small payments have fallen.  
  Proposed fix: Cuando algunos pagos pequeños pasan de realizarse en la cadena a realizarse fuera de ella, en la cadena parece que hay menos pagos pequeños.

## Could not verify

Nothing listed.

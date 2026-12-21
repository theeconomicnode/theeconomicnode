# Translation review: /es/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a0d5113605713a48078a686c6ee6486a91269afd60e7d8cd1d168f8c138c594a`; 8079 tokens in, 2552 out; about $0.02.

## Verdict

Only after the fixes below. The title should retain the distinction between Bitcoin’s own records and records about Bitcoin, and the description and body should preserve the limits on what the node can observe and what its timestamps establish.

## Findings

- **F1** (major, segment 1): “Los registros de Bitcoin” drops “own,” leaving the title open to a reading that includes records about Bitcoin rather than only Bitcoin’s own records.  
  Proposed fix: Lo que los propios registros de Bitcoin pueden y no pueden decirnos
- **F2** (critical, segment 2): “Lo que solo se infiere, lo que nunca ve” describes what is inferred or seen rather than preserving the limits on what can be inferred or observed.  
  Proposed fix: lo que solo se puede inferir y lo que nunca puede observar
- **F3** (major, segment 2): “Cómo etiquetamos la evidencia” omits “each kind,” so it no longer says that the studies label each type of evidence.  
  Proposed fix: y cómo etiquetamos cada tipo de evidencia en nuestros estudios.
- **F4** (critical, segment 16): “Pero no es exacto” can be read as saying that every timestamp is inexact. The English says the rules constrain the timestamp without ensuring its exactness.  
  Proposed fix: pero no garantizan su exactitud.
- **F5** (major, segment 21): “Su precisión cambia con el tiempo” can be read as referring to the consistency of the grouping rules. “Their accuracy” refers to how often the rules group coins correctly.  
  Proposed fix: y el grado de acierto de esas reglas cambia con el tiempo.

## Could not verify

Nothing listed.

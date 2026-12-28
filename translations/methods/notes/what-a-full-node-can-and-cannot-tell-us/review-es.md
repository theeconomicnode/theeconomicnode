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

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. Use the fixed term for a quantity of bitcoin in segments 6 and 38, and make sure the page explains that an output marked as spent does not necessarily represent a payment.

- **F6** (major, segment 6): «Un importe de bitcoin» can read as a monetary value rather than a quantity of bitcoin. The distinction matters here: the record shows how much bitcoin moved, but not whether it was a purchase. The glossary and segment 13 use «cantidad de bitcoin» for this meaning.  
  Proposed fix: Replace «un importe de bitcoin» with «una cantidad de bitcoin».
- **F7** (major, segment 16): «Salidas gastadas» can sound like outputs used to make purchases. None of the supplied earlier passages explains that spending an output does not necessarily mean making a payment.  
  Proposed fix: If the page has not already given the required gloss, use «salidas gastadas (es decir, utilizadas como entradas de otra transacción, no necesariamente para hacer un pago)» here.
- **F8** (major, segment 38): «Cada importe de bitcoin sin gastar» can suggest a monetary value left over after purchases. The study reconstructed each unspent quantity of bitcoin; the glossary and segment 13 use «cantidad de bitcoin» for the quantity itself.  
  Proposed fix: Replace «Reconstruyó a partir de este registro cada importe de bitcoin sin gastar» with «A partir de este registro, reconstruyó cada cantidad de bitcoin que seguía sin gastarse».

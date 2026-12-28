# Translation review: /es/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `714204ffec00612f6ca863648a2b2f58104b8bca7e54284516ad068319db44e5`; 7848 tokens in, 2270 out; about $0.02.

## Verdict

Only after the fixes below. The description omits both the subject of the studies and the fact that the note explains why the stated practices matter.

## Findings

- **F1** (major, segment 2): «Nuestros estudios» omits «Bitcoin», which specifies what the studies are about.  
  Proposed fix: Replace «nuestros estudios» with «nuestros estudios sobre Bitcoin».
- **F2** (major, segment 2): The description ends at «afirmaciones más acotadas» and omits «and why they matter».  
  Proposed fix: Replace «afirmaciones más acotadas.» with «afirmaciones más acotadas, y por qué todo ello importa.»

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation should make clear that the failed prediction remains visible, that the first test’s rules were fixed in advance, and that the comparisons concern monetary value rather than physical size.

- **F3** (major, segment 6): «Los billetes pequeños» and «los grandes» can be read as referring to the physical dimensions of the notes. The cash analogy is about denominations.  
  Proposed fix: donde los billetes de baja denominación pasan de mano en mano con frecuencia y los de alta denominación se quedan guardados en cajones.
- **F4** (major, segment 6): In «El estudio informó de la predicción fallida, y sigue en la página», the unstated subject of «sigue» reads as «el estudio». The English «it» is ambiguous, but in context most naturally refers to the failed prediction that the study reported.  
  Proposed fix: El estudio informó que la predicción había fallado, y esa predicción fallida sigue figurando en la página del estudio.
- **F5** (major, segment 18): The cited title’s «monedas grandes» does not use the required «monedas de bitcoin» and does not make clear that «grandes» refers to the amount of bitcoin in each coin.  
  Proposed fix: [Las monedas de bitcoin de mayor importe se mueven más rápido, pero la brecha se ha reducido]
- **F6** (major, segment 18): «Los billetes pequeños» and «los grandes» can refer to the size of the paper rather than the denominations being compared.  
  Proposed fix: los billetes de baja denominación cambian de manos a menudo y los de alta denominación se quedan en los cajones.
- **F7** (major, segment 18): «Su primera prueba congelada» can suggest the test was suspended. What was frozen in advance was the set of rules for the test.  
  Proposed fix: En su primera prueba con reglas congeladas de antemano, la predicción para bitcoin fue la misma:
- **F8** (major, segment 18): «Las monedas de tamaños más pequeños» does not identify monetary amount as the basis for comparison or explain that a coin is a separate piece of bitcoin, not a whole bitcoin.  
  Proposed fix: que las monedas (piezas separadas de bitcoin) de menor importe se gastarían más a menudo que las de mayor importe.
- **F9** (major, segment 22): «En la cadena» leaves the reference unexplained at the first use shown in the supplied material. It means that the amounts were recorded on Bitcoin’s blockchain.  
  Proposed fix: los importes pequeños registrados en la cadena de bloques de Bitcoin
- **F10** (major, segment 34): In the linked reading recommendation, «monedas grandes» does not use the required «monedas de bitcoin» or make clear that the study compares coins by their monetary value.  
  Proposed fix: [Las monedas de bitcoin de mayor importe se mueven más rápido, pero la brecha se ha reducido]

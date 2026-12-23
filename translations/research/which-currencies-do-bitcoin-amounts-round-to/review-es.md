# Translation review: /es/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `657237d5a9a4b97bbe49c36e8a635e9840ea9be813668dbc8287292480c9103d`; 15716 tokens in, 5519 out; about $0.09.

Segments reviewed this round: [1, 2, 4, 17, 23, 46, 53, 79, 102, 106, 126, 129, 145, 155, 158, 300, 329, 330, 368] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Publish as a labelled translation only after the fixes below. The standalone title omits Bitcoin, the description turns non-detection into absence, and the translation of the linked study title omits its date range. The other fixes clarify the comparison method, the units of the threshold, and the distinction between testing for a pattern and proving one.

## Findings

- **F1** (major, segment 1): «Los importes» omits Bitcoin, so the standalone title does not identify what is being measured. «Como 50 dólares» gives a dollar example but does not say that dollars are the basis of the comparison.  
  Proposed fix: ¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como 50 dólares?
- **F2** (critical, segment 2): «Sin patrón en yen, libra ni yuan» states that no pattern existed. The English says that no pattern was detected.  
  Proposed fix: Los importes redondos en unos mil millones de transacciones de Bitcoin entre 2020 y 2026 apuntan sobre todo al dólar de EE. UU.; no se detectó ningún patrón en yenes, libras ni yuanes.
- **F3** (major, segment 79): In «para que no heredaran sin más el carácter redondo del dólar», the nearest subject is the amounts being set aside. The point is to stop dollar rounding from appearing as rounding in the other currencies.  
  Proposed fix: Para el euro, el yen, la libra y el yuan, primero apartamos los importes que también eran redondos en dólares o en bitcoin, para que el redondeo observado en esas divisas no fuera un mero reflejo del redondeo en dólares.
- **F4** (critical, segment 106): «En ese periodo» replaces «In 2014–25» with a reference that has no antecedent in the Spanish text. The date range appears only in the English link.  
  Proposed fix: Replace «En ese periodo» in the bracketed translation with «En 2014–25».
- **F5** (major, segment 106): «Las monedas grandes» in the bracketed title does not identify the coins as pieces of bitcoin and can suggest physical size rather than value.  
  Proposed fix: Replace «las monedas grandes» in the bracketed translation with «las monedas de bitcoin de mayor importe».
- **F6** (major, segment 145): «Sus cifras redondas» can be read as referring to the numerical values of the control rates themselves. The English is about the amounts that come out round when those rates are applied.  
  Proposed fix: Replace «los tipos de control varían exactamente igual que el tipo de la divisa, pero sus cifras redondas no tienen ningún significado de número redondo» with «los tipos de control varían exactamente igual que el tipo de cambio de la divisa, pero los importes que resultan redondos al aplicar esos tipos no tienen el significado de un importe redondo en la divisa real».
- **F7** (major, segment 155): «Umbral mínimo de 0.1 puntos» leaves the unit unclear: the threshold is measured in percentage points, as specified in segment 158.  
  Proposed fix: Replace «umbral mínimo de 0.1 puntos» with «umbral mínimo de 0.1 puntos porcentuales».
- **F8** (major, segment 300): «0.099 puntos» and «0.1 puntos» leave the unit unclear. The estimate and the threshold are both in percentage points.  
  Proposed fix: Use «0.099 puntos porcentuales» and «umbral mínimo de 0.1 puntos porcentuales».
- **F9** (critical, segment 330): «Prueba del patrón» and «aporta esa prueba» can read as proof that the pattern exists. The English says that the study adds a test, not that it proves a pattern.  
  Proposed fix: Entre los trabajos que revisamos, no encontramos ninguno que examinara si los importes de Bitcoin coincidían con cifras redondas en varias divisas nacionales, usando tipos de cambio diarios y tipos de cambio inventados para la comparación. Este estudio realiza ese análisis para el periodo de 2020 a 2026 y aparta los importes redondos en dólares al analizar cada una de las demás divisas.

## Could not verify

- In segment 46, the English parenthetical could qualify either 2020–22 or the 0.22% result that includes those years. Segment 158 confirms that the euro result for 2020–22 is not interpretable, but the surrounding table is needed to verify the scope of the note in segment 46.
- The omitted segments prevent verification of page-wide first-use glosses.

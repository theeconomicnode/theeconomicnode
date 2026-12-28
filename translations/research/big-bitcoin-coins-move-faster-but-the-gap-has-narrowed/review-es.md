# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `16a3463996bb277a33dbf0d141853d0a03365a95c7d001c83b9a971b2cf61066`; 15666 tokens in, 5974 out; about $0.09.

Segments reviewed this round: [1, 2, 4, 25, 59, 103, 108, 129, 142, 231, 234, 273, 291, 380, 422, 425, 426, 437] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title does not clearly state the main finding or say that the gap narrowed in the later years. The description, methods heading, chart caption and materials link also need targeted fixes to prevent misreadings.

## Findings

- **F1** (critical, segment 1): “Monedas grandes más gastadas” can mean more worn coins or a larger amount spent, rather than coins spent more frequently. “Brecha menor” does not say that the difference narrowed in the later years.  
  Proposed fix: En 2014–25, las monedas grandes de bitcoin se gastaron más a menudo que las pequeñas, pero la diferencia se redujo en los últimos años
- **F2** (major, segment 2): “Las grandes, mucho más” leaves the reader to infer that larger coins moved more often than smaller ones, rather than that more bitcoin moved. “El múltiplo” does not explicitly identify the two frequencies being compared.  
  Proposed fix: ¿Permite el tamaño de una moneda de bitcoin predecir con qué frecuencia se mueve? En 2014–2025, las monedas grandes se movieron con mucha más frecuencia que las pequeñas, pero la diferencia se redujo: la frecuencia de las grandes pasó de ser unas 54 veces la de las pequeñas a ser 6.5 veces esa frecuencia en 2023–25.
- **F3** (major, segment 142): “Con qué frecuencia se gasta cada grupo” makes the group as a whole the thing spent. The study measures how often coins in each size group are spent.  
  Proposed fix: Cómo medimos: las monedas de bitcoin, sus tamaños y con qué frecuencia se gastan las de cada tamaño
- **F4** (major, segment 422): Read on its own, “La brecha por tamaño” does not identify the comparison, and “un tamaño de moneda” can suggest the physical size of a coin. The caption never names bitcoin.  
  Proposed fix: <b>La diferencia en la frecuencia de gasto entre las monedas grandes y pequeñas de bitcoin se redujo después de 2022.</b> Cada fila representa un grupo de monedas de bitcoin según su tamaño; cada punto muestra con qué frecuencia se gastaron las monedas de ese grupo en un periodo.
- **F5** (major, segment 437): “Protocolo y pruebas” can read as a link to the protocol and the study’s statistical tests, which the translation also calls “pruebas.” The English distinguishes the proofs from the tests.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#protocol">Protocolo y constancias</a> · <a href="/methods/timestamps/">Registro de sellos de tiempo</a>
- **F25@r1@r2** (major, segment 276): «Simple de varias entradas» makes «simple, multi-input» unambiguously one transaction type. The English list can instead enumerate “simple” and “multi-input” separately. The distinction matters because these are the categories used to standardize the measure.  
  Proposed fix: Si el protocolo enumera dos categorías, use «simple de una entrada, es decir, una entrada y una o dos salidas; simple, de varias entradas, pagos por lotes, consolidación, inscripción y otras». Si el protocolo enumera una sola categoría combinada, mantenga «simple de varias entradas» y aclárelo en el original aprobado.

## Could not verify

- Whether the page body supplies the required first-use glosses for “moneda,” “gastada,” “sats” and “cadena,” because the intervening segments were not supplied.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 98 is faithful enough to publish as a labelled translation.

None.

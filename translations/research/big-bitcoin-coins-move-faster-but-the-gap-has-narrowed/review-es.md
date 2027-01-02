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

## Minimal-diff review, 2026-12-28

Segments [1, 2, 3, 4, 14, 15, 16, 43, 73, 142, 272, 319, 322, 332, 353, 383, 422] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation changes the title’s historical claim, drops the comparison from the description, and leaves several key ratios open to being read as counts of how often individual coins were spent.

- **F7** (critical, segment 1): «Se gastan más» turns a finding about 2014–25 into a present-tense claim and can mean that a larger amount was spent, rather than that the coins were spent more often. «Brecha menor» does not say that the gap narrowed toward the end of the period.  
  Proposed fix: En 2014–25, las monedas grandes de bitcoin se gastaron más a menudo que las pequeñas, pero la diferencia se redujo en los últimos años del periodo
- **F8** (critical, segment 2): «¿Se gastan más a menudo las monedas grandes de bitcoin?» omits «than small ones». On its own, the description does not say what the large coins are being compared with.  
  Proposed fix: ¿Se gastan las monedas grandes de bitcoin más a menudo que las pequeñas? Sí, de 2014 a 2025. Pero nuestra estimación de la diferencia bajó de 54 veces en 2014–19 a 6.5 veces en 2023–25.
- **F9** (critical, segment 14): «Con la misma cantidad de bitcoin» can be read as a condition of the comparison—that the groups contained equal amounts. «Bitcoin for bitcoin» means that the rate for each group is measured relative to the amount of bitcoin it contained.  
  Proposed fix: En relación con la cantidad de bitcoin contenida en las monedas de cada grupo, la frecuencia con que se gastaron las más grandes fue 39 veces la de las más pequeñas que estudiamos.
- **F10** (critical, segment 16): «Se gastaron unas 18 veces al año, bitcoin por bitcoin» can be read as saying that each coin was spent about 18 times a year. The figure compares the amount spent with the amount contained in the large coins. «Estuvieron más quietas» also leaves the measure implicit.  
  Proposed fix: Las monedas grandes de bitcoin también se gastaron con menos frecuencia en 2026. Hasta el 8 de diciembre, la cantidad gastada equivalió, a ritmo anual, a unas 18 veces la cantidad de bitcoin contenida en esas monedas, un ritmo cercano al de 2023–25.
- **F11** (major, segment 73): «La cantidad guardada» can suggest that people deliberately set bitcoin aside. The question is about the measured quantity of bitcoin contained in coins of those sizes, not why people chose to save it.  
  Proposed fix: ¿Por qué creció tanto entre 2016 y 2025 la cantidad de bitcoin contenida en monedas de 0.001 a 1 BTC?
- **F12** (critical, segment 272): «Por la cantidad que tenían» can sound like a reason rather than the denominator of the comparison. «54 veces más a menudo» also leaves room for an additive reading, whereas «54 times as often» gives the ratio directly.  
  Proposed fix: A partir de una sola línea trazada con los datos de los ocho tamaños, estimamos que, en relación con la cantidad de bitcoin contenida en las monedas de cada franja, la frecuencia con que se gastaron las más grandes fue unas 54 veces la de las más pequeñas en 2014–19, 38 veces en 2020–22 y 6.5 veces en 2023–25.
- **F13** (major, segment 319): «La dirección se mantuvo» and «las más quietas» leave the annual ranking implicit. The result is that the smallest coins tested ranked lowest in spending frequency in each year.  
  Proposed fix: El patrón se mantuvo todos los años: de 2014 a 2025, las monedas más pequeñas que estudiamos fueron las que se gastaron con menor frecuencia en cada año.
- **F14** (major, segment 319): «Devuelve un cambio grande» does not clearly identify a large amount returned as change, rather than a large change to the transaction.  
  Proposed fix: Cuando una transacción envía un importe grande y devuelve otro importe grande como cambio
- **F15** (critical, segment 319): In «pueden crearse monedas grandes que luego se gastan rápidamente», the indicative «se gastan» can make rapid spending sound like a regular consequence. The English presents both creation and rapid subsequent spending as possible.  
  Proposed fix: es posible que se creen monedas grandes y que se gasten poco después
- **F16** (critical, segment 319): «Los envíos simples de una sola moneda» drops the superlative in «the simplest one-coin sends», broadening the subset to which the 0.78 estimate applies.  
  Proposed fix: En 2023–25, entre los envíos más simples de una sola moneda, las monedas pequeñas ya no eran las de mayor edad al gastarse (una única estimación, 0.78).
- **F17** (major, segment 322): In the standalone alt text, «se gastó más a menudo por bitcoin contenido» leaves unclear what is being measured and what it is divided by. «Las monedas [...] fueron las más oscuras» attributes the shading to the coins rather than to the chart cells.  
  Proposed fix: Mapa de calor de la frecuencia con que se gastaron las monedas de bitcoin. Hay una fila por año de 2014 a 2025, más una para 2026 hasta el 8 de diciembre, y una columna por tamaño de moneda. Cuanto más oscura es una casilla, más alta fue la frecuencia de gasto en relación con la cantidad de bitcoin contenida en las monedas de ese tamaño. La franja de las monedas más grandes (100 bitcoin o más) tuvo las casillas más oscuras en la mayoría de los años. Alcanzó su máximo en 2022: se gastó el equivalente a 106.8 veces la cantidad de bitcoin contenida en esas monedas.
- **F18** (major, segment 332): In the standalone alt text, «se gastó más a menudo por bitcoin contenido» leaves unclear what is being measured and what it is divided by. «Las monedas [...] fueron las más oscuras» attributes the shading to the coins rather than to the chart cells.  
  Proposed fix: Mapa de calor de la frecuencia con que se gastaron las monedas de bitcoin. Hay una fila por año de 2014 a 2025, más una para 2026 hasta el 8 de diciembre, y una columna por tamaño de moneda. Cuanto más oscura es una casilla, más alta fue la frecuencia de gasto en relación con la cantidad de bitcoin contenida en las monedas de ese tamaño. La franja de las monedas más grandes (100 bitcoin o más) tuvo las casillas más oscuras en la mayoría de los años. Alcanzó su máximo en 2022: se gastó el equivalente a 106.8 veces la cantidad de bitcoin contenida en esas monedas.
- **F19** (major, segment 422): «Los pasos de la escala son multiplicativos, no aditivos» adds technical terminology to a standalone caption where the English explains the scale with an ordinary verb.  
  Proposed fix: En la escala, cada paso multiplica el valor anterior: 1, 3, 10, 30, 100.

## Minimal-diff review, 2027-01-01

Segments [435, 436] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Both segments should refer to the first run of the test in question, not to the first run of the tests as a group.

- **F20** (major, segment 435): “La primera ejecución de las pruebas” makes the label sound as though it compares the timestamp with the first run of the whole set of tests, rather than with the first run of the test in question.  
  Proposed fix: Sello de tiempo respecto de la primera ejecución de la prueba
- **F21** (major, segment 436): “Antes de la primera ejecución de las pruebas” can be read as saying that the timestamp preceded all the tests. The English refers to the first run of the test in question.  
  Proposed fix: Antes de la primera ejecución de la prueba

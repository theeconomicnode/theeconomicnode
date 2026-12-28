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

Segments [2, 3, 14, 15, 16, 43, 73, 272, 319, 322, 332, 353, 383] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Solo después de las correcciones indicadas. La descripción omite el grupo de comparación, varias frases no dejan claro que la frecuencia de gasto se calcula en relación con la cantidad de bitcoin contenida en cada grupo y una comprobación pierde la restricción a los envíos más simples.

- **F7** (critical, segment 2): «¿Se gastan más a menudo las monedas grandes de bitcoin?» omite «que las pequeñas». Al leerse por separado, la descripción tampoco deja claro qué compara la brecha de 54 y 6.5 veces.  
  Proposed fix: ¿Se gastan más a menudo las monedas grandes de bitcoin que las pequeñas? Sí, de 2014 a 2025. Pero, según nuestra estimación, la frecuencia de gasto de las grandes pasó de ser 54 veces la de las pequeñas en 2014–19 a 6.5 veces en 2023–25.
- **F8** (critical, segment 14): «Con la misma cantidad de bitcoin» puede dar a entender que los grupos comparados contenían en total la misma cantidad. El cociente de 39 compara tasas calculadas en relación con la cantidad de bitcoin de cada grupo.  
  Proposed fix: En relación con la cantidad de bitcoin contenida en cada grupo, la frecuencia de gasto de las monedas más grandes fue 39 veces la de las más pequeñas incluidas en la prueba.
- **F9** (critical, segment 16): «Se gastaron unas 18 veces al año, bitcoin por bitcoin» no deja claro el denominador y puede leerse como si cada moneda se hubiera gastado 18 veces. «Estuvieron más quietas» tampoco identifica la menor frecuencia de gasto.  
  Proposed fix: Las monedas grandes también se gastaron con menos frecuencia en 2026. Hasta el 8 de diciembre, se gastó bitcoin a un ritmo anual equivalente a unas 18 veces la cantidad contenida en esas monedas, cerca del ritmo de 2023–25.
- **F10** (major, segment 73): «La cantidad guardada en monedas» puede sugerir que se midió cuánto bitcoin se reservó como ahorro. La pregunta se refiere a la cantidad de bitcoin contenida en las monedas de esos tamaños.  
  Proposed fix: ¿Por qué creció tanto entre 2016 y 2025 la cantidad de bitcoin contenida en las monedas de 0.001 a 1 BTC?
- **F11** (critical, segment 272): «Por la cantidad que tenían» puede leerse como una causa en vez del denominador de la tasa. «54 veces más a menudo» también deja ambiguo si 54 es el cociente entre las tasas o un aumento sobre la tasa de referencia.  
  Proposed fix: Al ajustar una sola línea a los datos de los ocho tamaños, estimamos que, en relación con la cantidad de bitcoin contenida en cada franja, la frecuencia de gasto de las monedas más grandes fue unas 54 veces la de las más pequeñas en 2014–19, 38 veces en 2020–22 y 6.5 veces en 2023–25.
- **F12** (major, segment 319): «La dirección se mantuvo» y «fueron las más quietas» no identifican con claridad el resultado anual: las monedas más pequeñas evaluadas tuvieron la menor frecuencia de gasto en cada año, no necesariamente el menor volumen gastado.  
  Proposed fix: El patrón se mantuvo todos los años: de 2014 a 2025, las monedas más pequeñas que evaluamos fueron cada año las que se gastaron con menor frecuencia.
- **F13** (critical, segment 319): «Los envíos simples de una sola moneda» pierde el superlativo de «the simplest one-coin sends» y amplía el grupo al que se aplica la estimación de 0.78.  
  Proposed fix: En 2023–25, entre los envíos más simples de una sola moneda, las monedas pequeñas ya no eran las de mayor edad al gastarse (una sola estimación: 0.78).
- **F14** (major, segment 322): En el texto alternativo, «se gastó más a menudo por bitcoin contenido» deja implícito qué se mide, y «con un máximo de 106.8 veces» puede leerse como un recuento de gastos por moneda en vez de un cociente entre cantidades de bitcoin.  
  Proposed fix: Mapa de calor de las monedas de bitcoin, con una fila por año de 2014 a 2025, otra para 2026 hasta el 8 de diciembre y una columna por tamaño de moneda. Cuanto más oscura es una celda, mayor fue la frecuencia de gasto en relación con el bitcoin contenido en las monedas. Las celdas de las monedas de 100 bitcoin o más fueron las más oscuras en la mayoría de los años. Su tasa alcanzó un máximo en 2022: se gastó una cantidad de bitcoin equivalente a 106.8 veces la que contenían esas monedas.
- **F15** (major, segment 332): En el texto alternativo, «se gastó más a menudo por bitcoin contenido» deja implícito qué se mide, y «con un máximo de 106.8 veces» puede leerse como un recuento de gastos por moneda en vez de un cociente entre cantidades de bitcoin.  
  Proposed fix: Mapa de calor de las monedas de bitcoin, con una fila por año de 2014 a 2025, otra para 2026 hasta el 8 de diciembre y una columna por tamaño de moneda. Cuanto más oscura es una celda, mayor fue la frecuencia de gasto en relación con el bitcoin contenido en las monedas. Las celdas de las monedas de 100 bitcoin o más fueron las más oscuras en la mayoría de los años. Su tasa alcanzó un máximo en 2022: se gastó una cantidad de bitcoin equivalente a 106.8 veces la que contenían esas monedas.

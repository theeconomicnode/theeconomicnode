# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9442d017857734324bac734b1e345fa824c8813838726bdc81a128684fbe8bff`; 17632 tokens in, 8343 out; about $0.12.

Segments reviewed this round: [1, 2, 4, 11, 14, 25, 40, 59, 73, 74, 76, 103, 105, 108, 129, 133, 142, 205, 231, 234, 239, 273, 291, 342, 380, 394, 405, 422, 425, 426, 437, 459] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title and description must state that the comparison is about how often coins were spent, not how much was spent. Several other passages need to distinguish coin sizes, spending rates, and on-chain movement from payments.

## Findings

- **F1** (critical, segment 1): «Más gasto» can mean a larger amount spent rather than more frequent spending. «Brecha menor» also drops the fact that the gap narrowed in the later years.  
  Proposed fix: En 2014–25, las monedas grandes de bitcoin se gastaron más a menudo que las pequeñas, pero la diferencia se redujo en los últimos años
- **F2** (major, segment 2): «Las grandes, mucho más» does not say what was greater, and «la razón» does not tell a standalone reader what the two numbers compare.  
  Proposed fix: ¿Permite el tamaño de una moneda de bitcoin predecir con qué frecuencia se mueve? En 2014–2025, las monedas grandes se movieron con mucha más frecuencia que las pequeñas. La frecuencia de las más grandes pasó de ser aproximadamente 54 veces la de las más pequeñas a ser 6.5 veces la de estas en 2023–25.
- **F3** (major, segment 4): «Al final» can place the narrowing at the endpoint of the study, whereas «lately» refers to the later years.  
  Proposed fix: En 2014–25, las monedas grandes de bitcoin se gastaron más a menudo que las pequeñas, pero la diferencia se redujo en los últimos años
- **F4** (major, segment 25): «Cuántas veces mayor» can be read as asking for the excess over the smaller coins’ rate. The English asks for the ratio of the two rates.  
  Proposed fix: Frecuencia de gasto de las monedas de bitcoin más grandes, expresada como múltiplo de la frecuencia de las más pequeñas (estimación con ocho tamaños)
- **F5** (major, segment 59): «Monedas de tamaño medio sin gastarse» can imply that those coins were not spent at all. The hypothetical concerns bitcoin accumulating in medium-sized coins that holders keep, without a change in spending frequency.  
  Proposed fix: O puede que una mayor cantidad de bitcoin haya quedado en monedas de tamaño medio que sus tenedores conservan, sin que nadie haya cambiado la frecuencia con que gasta.
- **F6** (major, segment 103): In «las transferencias internas y el cambio», bare «cambio» can be read as exchange or alteration. The English refers to transaction outputs that return change.  
  Proposed fix: La rotación mide el movimiento de monedas, incluidas las transferencias internas y las salidas de cambio (vuelto).
- **F7** (critical, segment 108): «Franjas de 1000 sats o más» can make 1000 sats sound like a minimum band width. It is the minimum size of the coins in the tested bands.  
  Proposed fix: pruebas en 2014–2025 sobre franjas de tamaño que abarcan monedas de 1000 sats o más, con los datos de 2026 hasta el 8 de diciembre reservados
- **F8** (critical, segment 129): «Eleva la tasa de gasto cuando el bitcoin vuelve a moverse rápidamente» turns an effect on the rate for a specific group of coins into a statement about what happens whenever bitcoin moves again quickly.  
  Proposed fix: Eso eleva la tasa de gasto de las monedas que se vuelven a gastar rápidamente.
- **F9** (major, segment 142): «Cómo medimos la frecuencia de gasto […] según su tamaño» makes the heading only about measuring frequency. The English also introduces what counts as a coin and how coins are grouped by size.  
  Proposed fix: Cómo medimos: qué contamos como moneda de bitcoin, cómo agrupamos las monedas por tamaño y con qué frecuencia se gastan las de cada grupo
- **F10** (critical, segment 231): «Cuando el bitcoin vuelve a moverse en el plazo de un día» replaces the specific subset of coins re-spent within a day with a general condition about bitcoin moving.  
  Proposed fix: Para las monedas que se vuelven a gastar en el plazo de un día, la cota superior del stock supera todo el stock de las monedas de 100 BTC o más
- **F11** (critical, segment 234): «La rotación de 100+ BTC» can be read as the turnover of a total amount of bitcoin. The figure is the turnover rate for the band of coins individually sized at 100 BTC or more.  
  Proposed fix: una sesión de exploración calculó primero, para 2014–2025, la rotación de las monedas de 100 BTC o más a partir de los registros de cohortes de toda la cadena y obtuvo 31.9 al año.
- **F12** (critical, segment 273): «Las más grandes […] pasaron de 44 al año […] a 17» can be read as an annual count of coins. The figures are annual spending rates.  
  Proposed fix: Y la tasa de gasto de las monedas más grandes, de 100 BTC o más, bajó de 44 veces al año en 2014–19 y 74 en 2020–22 a 17 veces al año en 2023–25.
- **F13** (major, segment 291): «Monedas de tamaño medio sin gastarse» can imply that those coins were not spent at all. The hypothetical concerns bitcoin accumulating in medium-sized coins that holders keep, without a change in spending frequency.  
  Proposed fix: O puede que una mayor cantidad de bitcoin haya quedado en monedas de tamaño medio que sus tenedores conservan, sin que nadie haya cambiado la frecuencia con que gasta.
- **F14** (major, segment 380): «Parte de ese bitcoin volvía a moverse» obscures that the measurement problem is estimating the stock of the specific coins that were re-spent within hours. «En cada momento» also adds a time-resolution requirement not stated in the English.  
  Proposed fix: Cuando las monedas se vuelven a gastar en cuestión de horas, los registros fechados por semana y por mes dificultan determinar cuánto bitcoin de esas monedas formaba parte de las existencias.
- **F15** (major, segment 422): «Con qué frecuencia se gastó» leaves it unclear what was spent, and «los tamaños quedan mucho más cerca» can suggest the coin amounts converged. The chart shows that spending rates for the size groups converged.  
  Proposed fix: <b>La brecha por tamaño se redujo después de 2022.</b> Cada fila representa un tamaño de moneda de bitcoin y cada punto muestra con qué frecuencia se gastaron las monedas de ese tamaño en un periodo. Si los puntos de una fila están muy separados, la frecuencia cambió mucho entre periodos. Cada paso en la escala multiplica el valor: 1, 3, 10, 30, 100. En 2023–25 (puntos oscuros), las frecuencias de gasto de los distintos tamaños estuvieron mucho más cerca entre sí que antes.
- **F16** (major, segment 425): «Nuestro estudio analiza el tamaño de las monedas en distintos periodos» sounds like a study of coin sizes themselves in selected periods. The English contrasts the holder-level view with this study’s view of spending by coin size across Bitcoin’s history.  
  Proposed fix: Eso se refiere a los tenedores, no al tamaño de las monedas; nuestro estudio analiza con qué frecuencia se gastaron las monedas según su tamaño a lo largo de la historia de Bitcoin.
- **F17** (critical, segment 426): «Las que se usan para pagar» replaces spending with payment. On-chain spending can be a transfer between the same owner’s wallets, as the next sentence explains.  
  Proposed fix: En Bitcoin, el registro no permite saber si una moneda se guarda como ahorro o se gasta, y el vínculo entre el tamaño y el gasto ha cambiado con el tiempo.
- **F18** (major, segment 437): «Pruebas de sellado temporal» narrows «proofs» to timestamping proofs, a restriction absent from the first link label.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#protocol">Protocolo y pruebas</a> · <a href="/methods/timestamps/">Registro de sellos de tiempo</a>
- **F25@r1** (major, segment 276): «Simple de varias entradas» makes «simple, multi-input» unambiguously one transaction type. The English list can instead enumerate “simple” and “multi-input” separately. The distinction matters because these are the categories used to standardize the measure.  
  Proposed fix: Si el protocolo enumera dos categorías, use «simple de una entrada, es decir, una entrada y una o dos salidas; simple, de varias entradas, pagos por lotes, consolidación, inscripción y otras». Si el protocolo enumera una sola categoría combinada, mantenga «simple de varias entradas» y aclárelo en el original aprobado.

## Could not verify

- The excerpts do not establish whether each required glossary explanation appears at its first use on the full page.
- The exact title of the linked timestamp page was not supplied, so I could not verify whether «Timestamp record» is a page title or only a link label.

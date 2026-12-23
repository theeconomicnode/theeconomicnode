# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1c172dacbc77c45cce969e059073873d7aa6ada9b48f77d09b1d7ebfc741257d`; 45674 tokens in, 11942 out; about $0.21.

## Verdict

Only after the fixes below. The translation is not ready to publish as a labelled translation: some passages blur the distinction between how often coins moved and how much bitcoin moved, misidentify a comparison, or change the scope of a methodological limitation.

## Findings

- **F1** (critical, segment 2): “Se gastaron más” can mean that a greater amount of bitcoin was spent. The comparison is about how often small coins were spent, in contrast to the next sentence about the total amount of bitcoin spent.  
  Proposed fix: Últimamente, las monedas pequeñas de bitcoin se gastaron con más frecuencia que las monedas de la misma edad en 2013–16.
- **F2** (major, segment 25): “El número anual de veces que se gastó cada moneda y el de las monedas de la misma edad” can be read as comparing a per-coin rate with a combined count for the reference group. Both sides of the comparison are per coin.  
  Proposed fix: Gráfico de líneas, de 2014 a 2026, que muestra, por tamaño de moneda de bitcoin, la diferencia en la frecuencia de gasto frente a las monedas de la misma edad en 2013–16, expresada en veces al año por moneda.
- **F3** (major, segment 30): “El número anual de veces que se gastó cada moneda y el de las monedas de la misma edad” can be read as comparing a per-coin rate with a combined count for the reference group. Both sides of the comparison are per coin.  
  Proposed fix: Gráfico de líneas, de 2014 a 2026, que muestra, por tamaño de moneda de bitcoin, la diferencia en la frecuencia de gasto frente a las monedas de la misma edad en 2013–16, expresada en veces al año por moneda.
- **F4** (major, segment 72): “Por cantidad de bitcoin” can be read as grouping coins by size. The English says the same calculation is also done in terms of the amount of bitcoin, rather than the number of coins.  
  Proposed fix: Hacemos el mismo cálculo en términos de la cantidad de bitcoin, en lugar del número de monedas.
- **F5** (critical, segment 77): “La reunión de varias monedas en una sola” limits the example to consolidation into exactly one coin. The source does not specify how many coins result.  
  Proposed fix: Cuentan los movimientos entre billeteras de un mismo dueño, el cambio (vuelto) y la consolidación de monedas.
- **F6** (major, segment 83): In “cambian las condiciones de las comisiones cuando se mueven”, the subject of “se mueven” is unclear. The question concerns fee conditions when the small coins move.  
  Proposed fix: ¿Qué tipos de transacciones gastan monedas pequeñas más a menudo que antes? ¿Cambian las condiciones de las comisiones cuando se mueven esas monedas?
- **F7** (major, segment 85): “Si se repite la prueba” specifies a repeat of the existing test. The English asks about testing the question on an unseen period without specifying that the same test must be repeated.  
  Proposed fix: Si se hace la prueba con los datos del primer semestre de 2027, que nadie ha visto todavía, ¿explica la mayor edad de las monedas al menos la mitad de la desaceleración?
- **F8** (critical, segment 101): The bracketed title omits “In 2014–25”. Also, “cada vez menos” suggests a continuing decline in how often large coins were spent, rather than a narrowing lead over smaller coins.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más que las pequeñas, pero la diferencia se redujo últimamente]
- **F9** (critical, segment 105): The bracketed title omits “In 2014–25”. Also, “cada vez menos” suggests a continuing decline in how often large coins were spent, rather than a narrowing lead over smaller coins.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más que las pequeñas, pero la diferencia se redujo últimamente]
- **F10** (critical, segment 118): “La mayor de las otras clases de tamaño” makes +0.22 the gap to the class with the largest coins. The comparison is with the larger residual of the other two classes, as specified in segment 167.  
  Proposed fix: salidas de menos de 0.01 BTC +0.18, diferencia respecto al mayor de los residuos de las otras dos clases de tamaño +0.22 (+0.14 a +0.33)
- **F11** (critical, segment 120): “Que H3 se cumpla” can be read as saying the hypothesis itself is true. The English says it passed the test and expressly limits what that pass shows.  
  Proposed fix: Por eso, que H3 haya superado la prueba muestra que la estimación se mantuvo por encima de un umbral elegido con esas estimaciones a la vista; el umbral no era independiente de ellas.
- **F12** (major, segment 125): “Indicador coinbase (la transacción que crea el bitcoin nuevo de cada bloque)” reads as if the indicator were the transaction or flagged only newly issued bitcoin. The comparison groups outputs by whether they came from a coinbase transaction.  
  Proposed fix: por intervalo de creación, tamaño y un indicador de si la salida procedía de una transacción coinbase (la transacción que recoge la recompensa del bloque)
- **F13** (critical, segment 137): “La reunión de varias monedas en una sola” limits the example to consolidation into exactly one coin. The source does not specify how many coins result.  
  Proposed fix: cuentan los movimientos entre billeteras de un mismo dueño, las salidas de cambio de las transacciones y la consolidación de monedas.
- **F14** (critical, segment 138): “Cuánto tiempo la tuvo alguien” refers only to possession of that particular coin. The limitation is that the chain does not tell us how long anyone held bitcoin, even if that person moved it between their own wallets.  
  Proposed fix: y la cadena no muestra cuánto tiempo conservó alguien su bitcoin.
- **F15** (major, segment 192): “La velocidad de las salidas elegibles al inicio de cada trimestre” can make the quarter start sound like the time when velocity was measured or eligibility was assessed. It defines which outputs were already present in the measured stock.  
  Proposed fix: a la caída a largo plazo de la velocidad de gasto de las salidas que cumplían los criterios del estudio y ya existían al inicio de cada trimestre
- **F16** (critical, segment 197): “Cada moneda se sigue gastando una sola vez” reads as if every coin does get spent once. The point is that a coin can be spent at most once, not that every coin is eventually spent.  
  Proposed fix: La tasa mide cuánto bitcoin se gasta; cada moneda solo puede gastarse una vez.
- **F17** (major, segment 246): “Tres periodos de inicio” can be mistaken for three versions of the earlier comparison window. The dots vary the reference period, as described in segment 190.  
  Proposed fix: Puntos: tres periodos de referencia. Sombreado: intervalo del 95 %, agrupación principal.
- **F18** (major, segment 252): “Tres periodos de inicio” can be mistaken for three versions of the earlier comparison window. The dots vary the reference period, as described in segment 190.  
  Proposed fix: Puntos: tres periodos de referencia. Sombreado: intervalo del 95 %, agrupación principal.
- **F19** (major, segment 253): “Tres periodos de partida” can be mistaken for three versions of the earlier comparison window. The combinations vary the reference period and the minimum coin size.  
  Proposed fix: cada punto es una ejecución con una combinación de uno de los tres periodos de referencia y uno de los tres tamaños mínimos de moneda (variar el tamaño mínimo apenas cambia el resultado).
- **F20** (major, segment 286): “El gasto raro y el común” can be read as unusual versus normal kinds of spending. The grid scale lets the reader see low and high spending rates on the same chart.  
  Proposed fix: De una línea de la cuadrícula a la siguiente, el valor se multiplica por diez, de modo que en un mismo gráfico se vean tasas de gasto muy bajas y tasas más altas.

## Could not verify

- Segment 135: the English construction “at the start of their 1,000-block bin instead of exactly at quarter starts” appears to reverse the direction of the change from 0.74 to 0.54 described elsewhere. The translation follows that construction; the intended wording needs author confirmation.
- Segment 234: the English chart name “Older coins explain part of the slowdown” does not match the corresponding chart title supplied in segments 47 and 300. The intended cross-reference title cannot be verified from the segments.

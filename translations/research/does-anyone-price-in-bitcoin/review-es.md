# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `257edc9f2b9bdcbbe6e964ba701756a8acc1c4b41574371c7e887b8ba89e251f`; 20052 tokens in, 7032 out; about $0.11.

Segments reviewed this round: [2, 13, 21, 30, 38, 40, 53, 55, 61, 79, 98, 107, 108, 134, 137, 174, 181, 182, 191, 243, 244, 266, 269, 277, 291, 297, 302, 303] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description omits when the predictions were frozen, and several passages obscure what the study measured or how the comparison was made.

## Findings

- **F1** (critical, segment 2): «Todos los bloques desde 2010, puestos a prueba con predicciones congeladas» omits that the predictions were frozen before the data was opened. It also makes the blocks, rather than the predictions, sound like what was tested.  
  Proposed fix: Se usaron todos los bloques desde 2010 para poner a prueba predicciones que se habían congelado antes de abrir los datos.
- **F2** (major, segment 21): «En qué está fijado el precio de nada» leaves the limitation unclear: the study cannot identify the currency in which a price is set, not merely the price itself.  
  Proposed fix: Este estudio no permite determinar en qué moneda se fija el precio de bien o servicio alguno.
- **F3** (major, segment 30): «Los importes redondos en bitcoin se van desvaneciendo» makes it sound as though the amounts themselves disappear. The arithmetic concerns a decline in their share.  
  Proposed fix: Una segunda sorpresa: a largo plazo, la mayor parte de la variación de la brecha se explica, por aritmética, por la caída de la proporción de importes redondos en bitcoin.
- **F4** (critical, segment 79): «A no más de ±1 %» combines a maximum distance with a signed range, leaving the two-sided classification rule unclear.  
  Proposed fix: Redonda en dólares significa que el importe, valorado al precio de cierre de ese día, se sitúa dentro de un margen de ±1 % respecto de una cifra redonda de referencia (1, 2, 2.5 o 5 × 10ⁿ USD); se descuenta la proporción esperada por azar, estimada a partir de bandas situadas a un 3–5 % de esas cifras de referencia.
- **F5** (major, segment 134): «Por encima de la cuadrícula» and «no ser elegibles para la cuadrícula» obscure the distinction between the minimum eligible amount and the exact-multiple test. An output below 10 000 sats cannot pass; above that minimum, size alone does not determine whether it passes.  
  Proposed fix: Use «Por encima de ese mínimo, que un importe sea un múltiplo exacto depende de cómo se distribuyen los importes, no solo del tamaño». For the two references to unreported counts or shares, use «cuántas salidas pequeñas pasaron a quedar por debajo de 10 000 sats» and «la proporción de salidas pequeñas con un importe inferior a 10 000 sats».
- **F6** (major, segment 244): «Quedó incorporada al código y registrada» says the choice was implemented and logged but does not convey that it was committed to the code's version history before the run.  
  Proposed fix: Esa elección quedó reflejada en un commit del código y se registró antes de la ejecución, pero no figura en el texto congelado.
- **F7** (major, segment 266): «Neto del azar en el lado del dólar» can be read as saying the dollar result was shown not to be due to chance. The English describes subtracting the share expected by chance.  
  Proposed fix: Nosotros lo hacemos: descontamos de la proporción de importes redondos en dólares la proporción esperada por azar, separamos las salidas por forma de transacción y tamaño, y abarcamos todos los bloques desde 2010, con predicciones fijadas y selladas en el tiempo antes de la ejecución confirmatoria y una comprobación en días tranquilos frente a las oscilaciones del precio.
- **F8** (major, segment 266): «El desvanecimiento de los importes redondos en bitcoin» suggests that the amounts disappeared rather than that they became less frequent.  
  Proposed fix: La mayor parte de la variación aritmética a largo plazo se debe a la caída de la proporción de importes redondos en bitcoin, algo que <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> ya había observado al analizar el redondeo en bitcoin.
- **F9** (major, segment 291): After identifying blue as a share, «el naranja es un múltiplo exacto de 10 000 sats» makes the orange bar itself sound like an amount in sats rather than the share that meets that criterion.  
  Proposed fix: El naranja representa la proporción de importes que son múltiplos exactos de 10 000 sats.
- **F10** (major, segment 297): In the chart note, «monedas pequeñas» does not tell a standalone reader that these are separate pieces of bitcoin, not small-denomination currency coins. «El lado del bitcoin» also leaves unclear what may have been affected.  
  Proposed fix: La medición del redondeo en bitcoin en 2023 puede haberse visto afectada por salidas de <dfn>inscripciones</dfn> (pequeñas porciones separadas de bitcoin, llamadas monedas, que llevan datos escritos en Bitcoin, como imágenes), una hipótesis que estos datos no pueden comprobar.
- **F11** (major, segment 303): «Los importes redondos en bitcoin se van desvaneciendo» describes the amounts as disappearing rather than their share declining. That obscures why the change in the gap is arithmetic.  
  Proposed fix: Una segunda sorpresa: a largo plazo, la mayor parte de la variación de la brecha se explica, por aritmética, por la caída de la proporción de importes redondos en bitcoin.
- **F2@r3** (major, segment 11): «Escalones gruesos» and «escalones finos» do not tell a general reader that the comparison uses multiples of a larger or smaller increment in bitcoin.  
  Proposed fix: Los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin, pero igual de frecuentes que los múltiplos del incremento menor.
- **F3@r3** (major, segment 12): «Un valor redondo en un escalón grueso» and «en un escalón fino» obscure what qualifies in each comparison: being a multiple of the larger or smaller bitcoin increment.  
  Proposed fix: Entre las monedas pequeñas del año pasado, los importes redondos en dólares fueron aproximadamente el doble de frecuentes que los múltiplos del incremento mayor en bitcoin. Los múltiplos del incremento menor fueron al menos igual de frecuentes que los importes redondos en dólares.
- **F5@r3** (major, segment 14): «Escalones gruesos de bitcoin, pero no que en escalones finos» obscures the two criteria and leaves the second comparison hard to parse.  
  Proposed fix: En 2025, entre las monedas pequeñas (menos de 100 dólares), los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin, pero no más frecuentes que los múltiplos del incremento menor.
- **F6@r3** (major, segment 15): «Valores redondos en escalones gruesos» and «en escalones finos» do not make clear that each bitcoin measure counts multiples of a different increment.  
  Proposed fix: Un indicio, no una prueba. En 2025, entre las monedas pequeñas (menos de 100 dólares), los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin. Los múltiplos del incremento menor fueron igual de frecuentes que los importes redondos en dólares.
- **F8@r3** (major, segment 23): The standalone chart text leaves readers to decode «un escalón fino de bitcoin». The translation should say that coin amounts are multiples of a small increment in bitcoin.  
  Proposed fix: Proporción anual de monedas pequeñas de bitcoin cuyos importes son múltiplos de un incremento pequeño en bitcoin, con promedios de los primeros años y de los años recientes
- **F27@r3** (major, segment 188): «Cuántas monedas […] más […] que importes múltiplos de un escalón grueso» can sound like a comparison of a coin count with amounts. Both sides count coins, classified by their amounts. «Escalón grueso» also leaves the standalone title unclear.  
  Proposed fix: Año por año, de cada 100 monedas pequeñas de bitcoin, ¿cuántas más tenían un importe redondo en dólares que un importe que fuera múltiplo del incremento mayor en bitcoin?
- **F39@r3** (major, segment 319): «Archivos de prueba» adds a file-format claim and can be read as referring to test files. The English link says «proofs», not «proof files» or «test files».  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/materials/#protocol">Protocolo y comprobantes</a> · <a href="/methods/timestamps/">Registro de sellos de tiempo</a>

## Could not verify

- Whether the chart title quoted in segment 191 and the linked section heading in segments 108 and 269 exactly match their published Spanish labels.
- Whether the required glosses appear at the first use of their terms across the full page, since only selected segments were supplied.

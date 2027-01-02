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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 8, 11, 12, 13, 14, 15, 21, 23, 25, 31, 32, 33, 43, 74, 76, 77, 83, 100, 103, 137, 141, 152, 180, 181, 187, 188, 253, 255, 257, 262, 266, 269, 297, 298, 307] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The description changes the cutoff for fixing the predictions, and several findings and chart labels obscure the comparison between amounts that were round in dollars and amounts that were multiples of the two bitcoin increments.

- **F19** (critical, segment 2): “Predicciones fijadas antes del segundo escaneo” changes the cutoff from before the second scan’s results were opened to before the scan itself. The description also omits that the predictions were tested.  
  Proposed fix: ¿Los importes pequeños de bitcoin son redondos en dólares o en bitcoin? Se analizaron los bloques hasta el 9 de diciembre de 2026 y se pusieron a prueba predicciones fijadas antes de abrir los resultados del segundo escaneo.
- **F20** (major, segment 8): “Con un tamaño de escalón, y menos frecuente con uno más fino” obscures what changes between the two comparisons: the increment used to count round amounts in bitcoin, not the dollar criterion.  
  Proposed fix: <b>En 2025, los importes redondos en dólares fueron más frecuentes que los múltiplos de uno de los incrementos en bitcoin, pero menos frecuentes que los múltiplos de un incremento menor en bitcoin.</b>
- **F21** (major, segment 11): “Eso superó a los escalones gruesos” and “los escalones finos de bitcoin superaron a los dólares” make the increments and currencies themselves sound like the things being compared. The comparison is between frequencies of amounts.  
  Proposed fix: En 2025, los importes pequeños (de menos de 100 dólares) fueron a menudo redondos en dólares. Los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin, pero menos frecuentes que los múltiplos del incremento menor.
- **F22** (major, segment 12): “Un valor redondo en un escalón grueso” and “un valor redondo en un escalón fino” do not plainly identify the two groups being counted: multiples of the larger and smaller bitcoin increments.  
  Proposed fix: Entre los importes pequeños del año pasado, los importes redondos en dólares aparecieron aproximadamente el doble de veces que los múltiplos del incremento mayor en bitcoin. Los múltiplos del incremento menor fueron más frecuentes que los importes de cualquiera de las otras dos categorías.
- **F23** (major, segment 13): “Los dólares superaron a bitcoin con el escalón grueso” does not identify the comparison as one of frequencies, and “con el escalón fino” does not plainly say which amounts make up the 5.6 %.  
  Proposed fix: En 2025, los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin. Los múltiplos del incremento menor en bitcoin representaron el 5.6 % de los importes pequeños, y la proporción de importes redondos en dólares no superó esa cifra.
- **F24** (major, segment 14): “Redondos en dólares … que en escalones gruesos de bitcoin … que en los finos” leaves the two bitcoin criteria opaque. They count multiples of different increments.  
  Proposed fix: Entre los importes grandes ocurrió lo contrario: los importes redondos en bitcoin fueron mucho más frecuentes que los redondos en dólares. En 2025, entre los importes pequeños (de menos de 100 dólares), los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin, pero no más frecuentes que los múltiplos del incremento menor.
- **F25** (major, segment 15): “En las principales unidades redondas de bitcoin” makes the units themselves sound round rather than identifying the increments used to count round amounts.  
  Proposed fix: Un indicio, no una prueba. En 2025, los importes pequeños fueron redondos en dólares con más frecuencia de la que fueron múltiplos de los principales incrementos de redondeo en bitcoin.
- **F26** (major, segment 21): “En qué está fijado el precio de nada” is hard to parse and can be read as a limitation on knowing the price itself rather than on knowing the currency in which it was set.  
  Proposed fix: Este estudio no permite determinar en qué moneda se ha fijado precio alguno.
- **F27** (critical, segment 25): “Importes redondos a 0.0001 bitcoin … y a 0.00001 bitcoin” can be read as amounts rounded to those two values. The numbers are increments: the lines track amounts that are multiples of each increment.  
  Proposed fix: <b>Cómo leer esto:</b> las dos líneas naranjas terminan muy por debajo de donde empezaron. La continua muestra los múltiplos de 0.0001 bitcoin y la discontinua, los de 0.00001 bitcoin. Esos incrementos equivalen a unos 10 dólares y 1 dólar, respectivamente, cuando un bitcoin cuesta 100 000 dólares.
- **F28** (major, segment 31): “Redondos en escalones gruesos de bitcoin” does not tell a standalone chart reader what qualifies an amount for the 10.9 %.  
  Proposed fix: Entre los importes grandes, el 10.9 % eran múltiplos del incremento mayor en bitcoin y el 0.4 % eran redondos en dólares
- **F29** (major, segment 33): “El naranja sólido” does not clearly identify the bar contrasted with the lighter one. “Su escalón” can also be read as the amount’s own step rather than the increment used by the bitcoin test.  
  Proposed fix: La proporción de importes redondos en dólares solo es mayor en el grupo de menos de 100 dólares, y solo frente a la proporción de la barra naranja más oscura. Parte del patrón puede deberse a la prueba de redondeo en bitcoin: un importe inferior al incremento usado en la prueba no puede cumplir el criterio, y la prueba no es igual de estricta para todos los tamaños.
- **F30** (major, segment 83): “Control de auditoría” omits the gate function of T1, and “A2 se clasifica en clases” makes it sound as though the check itself, rather than its result, is classified.  
  Proposed fix: T1 es un requisito de auditoría para continuar y T4 se presenta sin indicar si se supera o no; cada una de las demás pruebas o comprobaciones (T2, T3, T5, T6 y A1) se supera o no según su propia regla. Al resultado de A2 se le asigna una clase.
- **F31** (major, segment 100): “Las salidas … fueron redondas” puts the measured property on outputs rather than their amounts. “Escalones gruesos” and “escalones finos” also obscure how the two numerical increments enter the comparison.  
  Proposed fix: En 2025, entre las salidas pequeñas en la cadena, fueron más frecuentes los importes redondos en dólares que los múltiplos del incremento mayor en bitcoin (0.0001 bitcoin); con los múltiplos del incremento menor (0.00001 bitcoin) ocurrió lo contrario.
- **F32** (major, segment 137): “Ajuste de azar uniforme” obscures that uniform chance is the assumption behind the adjustment. “Si ambos fueran brutos” also leaves it unclear that the alternatives are to leave both proportions unadjusted or adjust both.  
  Proposed fix: Use “El ajuste del protocolo para los sats, basado en el supuesto de una distribución uniforme por azar” and “Descontar lo esperado por azar en dólares, pero no en bitcoin, hace más difícil mostrar una ventaja de los importes redondos en dólares que si se dejaran ambas proporciones sin ajustar o se ajustaran las dos.”
- **F33** (major, segment 152): In “el mismo archivo, SHA-256 …, registrado,” the natural grammatical referent of “registrado” is the price file. The sentence should identify the SHA-256 hash as what was logged, not imply that the unpublished file was stored in the logs.  
  Proposed fix: Antes de T1, se comprobó que el archivo de precios era idéntico byte a byte al del primer escaneo: ambos escaneos usaron el mismo archivo. Su hash SHA-256, <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code>, quedó anotado en nuestro registro de decisiones el 9 de diciembre y en el registro de ejecución.
- **F34** (major, segment 181): “2025 en todos los días, en los días tranquilos y en los días muy tranquilos” can sound like a day-by-day result. The crossover year is 2025 for each of three sets of days.  
  Proposed fix: No se ejecutó tal como figura en la enmienda. Nuestra variante da la clase C1: el año de cruce es 2025 al incluir todos los días, al incluir solo los días tranquilos y al incluir solo los muy tranquilos.
- **F35** (major, segment 187): “Redondos … en el escalón mayor de bitcoin” does not tell a standalone reader that the comparison group consists of amounts that are multiples of the larger increment.  
  Proposed fix: En 2025, entre los importes pequeños, hubo más importes redondos en dólares que múltiplos del incremento mayor en bitcoin
- **F36** (major, segment 188): “Cuántos importes pequeños más … que valores redondos en escalones gruesos” obscures the chart’s unit: a difference between two counts of amounts per 100 small amounts.  
  Proposed fix: Por cada 100 importes pequeños, cuántos más fueron redondos en dólares que múltiplos del incremento mayor en bitcoin, año por año
- **F37** (major, segment 253): “Una ventana de calendario, no spam identificado” does not plainly distinguish excluding records by date from excluding them because they were identified as spam.  
  Proposed fix: Se excluyó del período inicial el intervalo de julio a septiembre de 2015 (la exclusión se hizo por fechas, no por identificación de spam)
- **F38** (major, segment 262): “La historia de Bitcoin con precio” does not clearly identify the scope as the period for which bitcoin price data are available.  
  Proposed fix: durante todo el período con datos de precios de bitcoin (de agosto de 2010 a diciembre de 2026)
- **F39** (major, segment 266): “Neto del azar en el lado del dólar” obscures what is adjusted, and “por forma de transacción y tamaño” can make size sound like a property of the transaction rather than of the amount.  
  Proposed fix: Nosotros lo hacemos: descontamos del recuento de importes redondos en dólares los que se esperarían por azar, desglosamos los resultados por forma de la transacción y tamaño del importe, y abarcamos todos los bloques hasta diciembre de 2026 (con datos de precios desde agosto de 2010).
- **F40** (critical, segment 266): “La proporción neta redonda en dólares … la de 10 000 sats … la de 1000 sats” puts roundness on the proportion itself and makes the bitcoin shares sound like shares of outputs with those exact amounts rather than shares of multiples of those increments.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción neta de importes redondos en dólares superó a la de múltiplos de 10 000 sats en 2025 y en lo que va de 2026, tanto al incluir todos los días como al analizar solo los días tranquilos (en días tranquilos solo se comprobó la comparación con el incremento mayor). Al incluir todos los días, la proporción neta de importes redondos en dólares no superó a la de múltiplos de 1000 sats; esa comparación no se hizo para los días tranquilos.
- **F41** (major, segment 269): “La proporción redonda en dólares se movió entre … al año” can read as an annual rate of change. The figures are the range of yearly shares of amounts that were round in dollars.  
  Proposed fix: En 2022–26, la proporción anual de importes redondos en dólares osciló entre el 1.7 % y el 5.1 % y fue, en promedio, algo más alta que en 2015–19.
- **F42** (major, segment 297): “El lado del bitcoin” does not identify which chart measure may have been affected. “Monedas pequeñas” can also be read as small-denomination currency rather than separate pieces of bitcoin containing small amounts.  
  Proposed fix: En 2023, el recuento de importes redondos en bitcoin puede haberse visto afectado por salidas de <dfn>inscripciones</dfn> (monedas de bitcoin de importe pequeño que contienen datos, como imágenes, escritos en Bitcoin), una hipótesis que estos datos no pueden comprobar.
- **F43** (major, segment 298): “Redondos en escalones gruesos de bitcoin” does not tell a standalone chart reader what qualifies an amount for the 10.9 %.  
  Proposed fix: <b>Entre los importes grandes, el 10.9 % eran múltiplos del incremento mayor en bitcoin y el 0.4 % eran redondos en dólares</b>
- **F44** (major, segment 307): “La historia de Bitcoin con precio” does not clearly identify the scope as the period for which bitcoin price data are available.  
  Proposed fix: durante todo el período con datos de precios de bitcoin (de agosto de 2010 a diciembre de 2026)

## Minimal-diff review, 2026-12-29

Segments [67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 67 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [50, 66] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 66 should make clear that the untested hypothesis is about small payments moving off the Bitcoin blockchain, not about people abandoning bitcoin for small payments.

- **F45** (major, segment 66): «Que los pagos pequeños dejaran Bitcoin» can be read as saying that people stopped using bitcoin for small payments. In context, the hypothesis is that those payments moved off the Bitcoin blockchain. The closing «y que ninguno de los dos estudios pone a prueba» also makes it less clear what neither study tests.  
  Proposed fix: Esto guarda relación con otra posible explicación del resultado de este estudio: que los pagos pequeños pasaran a hacerse fuera de la cadena de Bitcoin a medida que subían las comisiones. Ninguno de los dos estudios pone a prueba esa hipótesis.

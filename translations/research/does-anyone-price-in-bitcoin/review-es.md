# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0ccb23cdc55c148ac189c866360e6689a82c40be1ce047a3d72325c216ea2f67`; 25078 tokens in, 10429 out; about $0.15.

Segments reviewed this round: [2, 8, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 30, 31, 32, 33, 38, 40, 53, 55, 61, 79, 82, 87, 90, 95, 96, 98, 100, 107, 108, 134, 137, 174, 181, 182, 185, 188, 191, 195, 243, 244, 266, 269, 277, 281, 284, 287, 290, 291, 296, 297, 298, 299, 302, 303, 304, 315, 316, 319] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The main comparisons are generally preserved, but the description drops the testing claim, several method passages obscure what the numerical thresholds apply to, and some summaries blur the distinction between a result observed in 2025 and a lead that began in 2025.

## Findings

- **F1** (critical, segment 2): «¿Son redondos…?» drops «now». «Con predicciones congeladas» says the predictions were frozen but not that they were tested using the blocks.  
  Proposed fix: ¿Los importes pequeños de bitcoin son ahora redondos en dólares o en bitcoin? Se usaron todos los bloques desde 2010 para poner a prueba predicciones congeladas antes de abrir los datos.
- **F2** (major, segment 11): «Escalones gruesos» and «escalones finos» do not tell a general reader that the comparison uses multiples of a larger or smaller increment in bitcoin.  
  Proposed fix: Los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin, pero igual de frecuentes que los múltiplos del incremento menor.
- **F3** (major, segment 12): «Un valor redondo en un escalón grueso» and «en un escalón fino» obscure what qualifies in each comparison: being a multiple of the larger or smaller bitcoin increment.  
  Proposed fix: Entre las monedas pequeñas del año pasado, los importes redondos en dólares fueron aproximadamente el doble de frecuentes que los múltiplos del incremento mayor en bitcoin. Los múltiplos del incremento menor fueron al menos igual de frecuentes que los importes redondos en dólares.
- **F4** (major, segment 13): «Los dólares superaron al bitcoin en escalones equivalentes a diez dólares» can be read as applying the ten-dollar increments to both measures. They are the bitcoin increments.  
  Proposed fix: En 2025, los importes redondos en dólares fueron más frecuentes que los múltiplos de un incremento en bitcoin equivalente a diez dólares. Los múltiplos de un incremento en bitcoin equivalente a un dólar representaron el 5.6 % de los importes pequeños; la proporción de importes redondos en dólares no fue mayor.
- **F5** (major, segment 14): «Escalones gruesos de bitcoin, pero no que en escalones finos» obscures the two criteria and leaves the second comparison hard to parse.  
  Proposed fix: En 2025, entre las monedas pequeñas (menos de 100 dólares), los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin, pero no más frecuentes que los múltiplos del incremento menor.
- **F6** (major, segment 15): «Valores redondos en escalones gruesos» and «en escalones finos» do not make clear that each bitcoin measure counts multiples of a different increment.  
  Proposed fix: Un indicio, no una prueba. En 2025, entre las monedas pequeñas (menos de 100 dólares), los importes redondos en dólares fueron más frecuentes que los múltiplos del incremento mayor en bitcoin. Los múltiplos del incremento menor fueron igual de frecuentes que los importes redondos en dólares.
- **F7** (major, segment 21): «Una compra de 50 dólares de bitcoin, cambio» leaves the object of the purchase awkwardly placed and does not distinguish transaction change from currency exchange or an alteration.  
  Proposed fix: Un importe redondo de 50 dólares podría ser un precio, una compra de bitcoin por 50 dólares, cambio (vuelto) o un valor predeterminado de una billetera.
- **F8** (major, segment 23): The standalone chart text leaves readers to decode «un escalón fino de bitcoin». The translation should say that coin amounts are multiples of a small increment in bitcoin.  
  Proposed fix: Proporción anual de monedas pequeñas de bitcoin cuyos importes son múltiplos de un incremento pequeño en bitcoin, con promedios de los primeros años y de los años recientes
- **F9** (major, segment 30): «La proporción de la prueba más gruesa» does not identify what the share measures and can sound like a property of the test rather than a share of amounts.  
  Proposed fix: Entre 2015–19 y 2022–26 (promedios de proporciones anuales), la proporción de importes que eran múltiplos del incremento mayor en bitcoin bajó unos 13 puntos porcentuales, mientras que la proporción de importes redondos en dólares subió menos de 1.
- **F10** (critical, segment 38): «Sigue sin comprobarse» can mean the effect has been tested but remains unverified. The English says the effect has not been tested.  
  Proposed fix: El efecto del escalón fijo aún no se ha puesto a prueba.
- **F11** (critical, segment 40): «Dentro del 1 % de 50 dólares» can be read as referring to 1% of $50, rather than a tolerance on either side of $50.  
  Proposed fix: Un importe que, al precio de cierre de ese día, no se aparte de 50 dólares en más del 1 % cuenta como redondo en dólares.
- **F12** (major, segment 53): «Esta única medida» can suggest that the study uses only one measure. The English limits what this particular measure can tell us on its own.  
  Proposed fix: Esta medida, por sí sola, no permite determinarlo.
- **F13** (critical, segment 55): «Dentro del 1 % de una cifra redonda» does not clearly specify that the output's value may be up to 1% above or below the target.  
  Proposed fix: Una salida cuenta como redonda en dólares si, al precio de cierre de ese día, su importe no se aparta en más del 1 % de una cifra redonda en dólares (1, 2, 2.5 o 5 × 10ⁿ dólares). Del recuento se resta el número de salidas que cabría esperar en ese intervalo por azar.
- **F14** (major, segment 61): «En la cuadrícula más fina» and «por debajo de la cuadrícula» leave the numerical conditions unclear. The first is an exact-multiple criterion; the second is a minimum amount.  
  Proposed fix: La mayoría no es redonda en ninguna de las dos monedas: como máximo alrededor del 16 % de las salidas grandes están cerca de una cifra redonda en dólares o son múltiplos exactos de 0.00001 bitcoin (recuentos brutos, antes de cualquier ajuste). El importe de una salida pequeña puede ser inferior a 0.0001 bitcoin; el de una grande nunca lo es.
- **F15** (critical, segment 79): «Una línea de base de azar de las bandas situadas a un 3–5 %» leaves unclear what the percentage distance is measured from and what is subtracted.  
  Proposed fix: Para el redondeo en dólares se cuentan las salidas cuyo importe, al cierre diario, está a no más de ±1 % de 1, 2, 2.5 o 5 × 10ⁿ USD. Se descuenta la proporción esperada por azar, estimada a partir de bandas situadas a un 3–5 % de esas cifras de referencia.
- **F16** (major, segment 79): «Salidas de […] grifos» gives a literal term that many readers will not recognize as referring to services that dispense small amounts of bitcoin. «Ambas preregistradas» also lacks a clear referent.  
  Proposed fix: El descenso se mantiene si se excluye julio–septiembre de 2015 (un período definido por fechas; las salidas de apuestas, de servicios que reparten pequeñas cantidades de bitcoin y de spam no se identificaron por tipo) o si el período empieza en 2016 (dos comprobaciones prerregistradas).
- **F17** (major, segment 98): «2023–24 estaban demasiado cerca para decidir» makes the years themselves the things that were close, rather than the two measured shares.  
  Proposed fix: En días tranquilos, los dólares también iban por delante en 2020–22, y en 2023–24 las proporciones fueron demasiado parecidas para determinar cuál era mayor.
- **F18** (major, segment 107): «2023–24 estaban demasiado cerca para decidir» does not identify what was too close to call.  
  Proposed fix: En días tranquilos, los dólares también iban por delante en 2020–22, y en 2023–24 las proporciones fueron demasiado parecidas para determinar cuál era mayor.
- **F19** (major, segment 108): «Las salidas que exceden el recuento» makes individual outputs sound as though they exceed a count. The assumption concerns the excess number of outputs relative to 2022.  
  Proposed fix: Si se supone que el excedente de salidas pequeñas respecto del recuento de 2022 no incluye ninguna salida con un importe redondo en bitcoin, el descenso se mantiene: 21.5 % en 2015–19 frente a 8.7 % en 2022–26.
- **F20** (critical, segment 134): «Dentro del 1 % de una cifra redonda» obscures the relative tolerance. «Por debajo de esa cuadrícula» also obscures that outputs below the smallest positive multiple are ineligible.  
  Proposed fix: La prueba en dólares es relativa: el importe no debe apartarse en más del 1 % de una cifra redonda, con un umbral inferior de 0.50 dólares para las cifras de referencia más pequeñas. La prueba en bitcoin es absoluta: el importe debe ser múltiplo de 10 000 sats. Las salidas por debajo de 10 000 sats (unos 10 dólares con un precio de 100 000 dólares) no pueden superarla, y al subir el precio, más salidas pequeñas quedaron por debajo de ese umbral.
- **F21** (major, segment 137): «Fondo de azar» and «fondo en dólares» obscure that the adjustment subtracts the share expected by chance.  
  Proposed fix: Además, de la proporción en dólares se resta la proporción esperada por azar, mientras que la proporción en bitcoin no se ajusta. Descontar lo esperado por azar en dólares, pero no en bitcoin, hace más difícil mostrar una ventaja de los dólares que si se compararan ambas proporciones sin ajustar o ambas ajustadas.
- **F22** (critical, segment 137): «Restar 0.01 % a 10 000 sats, 0.1 % a 1000» makes the deductions sound as if they apply to amounts in sats. The deductions are from the corresponding shares.  
  Proposed fix: El ajuste del protocolo para los sats, que supone un azar uniforme (restar 0.01 puntos porcentuales a la proporción de múltiplos de 10 000 sats y 0.1 puntos porcentuales a la de múltiplos de 1000 sats), no revierte ningún resultado.
- **F23** (critical, segment 174): «T5 sigue cumpliéndose […] desde 2016» can date the result itself to 2016. The English refers to rerunning the comparison with 2016 as the start of the analysis period.  
  Proposed fix: T5 se sigue cumpliendo al excluir julio–septiembre de 2015 (un período definido por fechas, sin identificar salidas de spam) y también al iniciar la comparación en 2016.
- **F24** (major, segment 181): «Los días tranquilos o los muy tranquilos» presents the two restricted samples as alternatives. The English reports the same result in each of three analyses.  
  Proposed fix: Clase C1 (tal como se implementó): 2025 en los tres análisis, al incluir todos los días, al incluir solo los días tranquilos y al incluir solo los días muy tranquilos
- **F25** (major, segment 182): «Junto a la cifra principal» changes the location of the 1000-sat qualification. The English says it appears alongside the headline, not alongside a main number.  
  Proposed fix: El resultado de 1000 sats se indica junto al titular.
- **F26** (major, segment 182): «Los cálculos gruesos» reads as rough or imprecise calculations. «Coarse» refers to the larger bitcoin increment.  
  Proposed fix: Los cálculos con el incremento mayor en bitcoin y los demás cálculos añadidos a esta página son descriptivos o exploratorios y no determinan la clase de resultado.
- **F27** (major, segment 188): «Cuántas monedas […] más […] que importes múltiplos de un escalón grueso» can sound like a comparison of a coin count with amounts. Both sides count coins, classified by their amounts. «Escalón grueso» also leaves the standalone title unclear.  
  Proposed fix: Año por año, de cada 100 monedas pequeñas de bitcoin, ¿cuántas más tenían un importe redondo en dólares que un importe que fuera múltiplo del incremento mayor en bitcoin?
- **F28** (critical, segment 191): «Sitúa la ventaja en 2025» loses «from»: the rule dates the start of the lead within the observed period, rather than merely identifying a lead in 2025.  
  Proposed fix: En días tranquilos, los dólares iban por delante en 2020–22, y en 2023–24 las proporciones fueron demasiado parecidas para determinar cuál era mayor. Por eso, dentro del período observado, nuestra regla sitúa el inicio de la ventaja sostenida en 2025.
- **F29** (critical, segment 243): «Hasta el último año observado, el 8 de diciembre de 2026» equates a year with a date and leaves it unclear whether all of 2026 was observed. The date is the end of the observation period.  
  Proposed fix: «Duradero» significa hasta el final del período observado, el 8 de diciembre de 2026; no dice nada sobre años posteriores.
- **F30** (major, segment 244): «Esa elección se comprometió» does not communicate that the choice had been incorporated into the implementation and logged before the run; it can read as though the choice was compromised.  
  Proposed fix: Esa elección quedó incorporada al código y registrada antes de la ejecución, pero no figura en el texto congelado.
- **F31** (major, segment 244): «Usa el estado del bootstrap» can refer to the algorithm's internal state. The English refers to the classification obtained under the bootstrap rule, as opposed to point estimates.  
  Proposed fix: Para determinar el año de cruce al incluir todos los días se usan estimaciones puntuales; para determinarlo en días tranquilos se usa la clasificación obtenida con la regla del bootstrap.
- **F32** (critical, segment 266): «Solo en la cuadrícula gruesa» leaves a key limitation in opaque jargon: only the 10 000-sat comparison was run on calm days, not the 1000-sat comparison.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción neta de importes redondos en dólares supera la de múltiplos de 10 000 sats en 2025 y en lo que va de 2026, tanto al incluir todos los días como al analizar solo los días tranquilos. Al incluir todos los días, no supera la de múltiplos de 1000 sats; ese criterio no se comprobó en días tranquilos.
- **F33** (critical, segment 269): «La proporción redonda a 1000 sats» can be read as the proportion rounded to an amount of 1000 sats. The figures are shares of amounts that are exact multiples of 1000 sats.  
  Proposed fix: Entre los importes pequeños registrados en la red de Bitcoin, la proporción de múltiplos exactos de 1000 sats (un sat es una cienmillonésima parte de un bitcoin) promedió el 21.5 % en 2015–19 y el 6.7 % en 2022–26.
- **F34** (major, segment 277): In a standalone chart title, «días tranquilos» and especially «días más agitados» can be read as referring to transaction activity rather than swings in the bitcoin price.  
  Proposed fix: El 5.5 % de los importes pequeños eran redondos en dólares en los días con menos variación del precio del bitcoin, frente al 1.2 % en los días con mayor variación
- **F35** (major, segment 291): «Neto del azar» does not explain what was removed from the blue bars and can suggest the remaining amounts were identified as non-random.  
  Proposed fix: El azul muestra la proporción de importes redondos en dólares, una vez descontada la proporción esperada por azar; el naranja muestra la proporción de múltiplos exactos de 10 000 sats.
- **F36** (critical, segment 297): «Salidas dentro del 1 % de una cifra redonda» obscures that the blue series uses a tolerance on either side of the dollar target.  
  Proposed fix: La línea azul cuenta las salidas cuyo importe, al precio de ese día, no se aparta en más del 1 % de una cifra redonda en dólares, y resta las que cabría esperar por azar en ese intervalo.
- **F37** (major, segment 302): «Es coherente con» does not use the fixed evidentiary wording «compatible con». This passage states compatibility with an interpretation, not corroboration of it.  
  Proposed fix: Eso es compatible con que los importes se elijan en esa moneda, pero no lo demuestra.
- **F38** (major, segment 303): «Una cifra principal» loses the reference to a single number highlighted in a headline. The point is about what a headline can conceal, not about whether the study has a primary metric.  
  Proposed fix: La lección va más allá de este estudio: una sola cifra en un titular puede ocultar cuánto depende la respuesta de las definiciones.
- **F39** (major, segment 319): «Archivos de prueba» adds a file-format claim and can be read as referring to test files. The English link says «proofs», not «proof files» or «test files».  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/materials/#protocol">Protocolo y comprobantes</a> · <a href="/methods/timestamps/">Registro de sellos de tiempo</a>

## Could not verify

- The supplied excerpts do not establish whether the first-use glosses for loanwords appear at the first occurrence on the page.
- The exact Spanish headings at the #calm-day, #evidence, #decline-checks and #comparability destinations were not supplied, so I could not verify that the references reproduce those headings.
- In segments 55 and 79, the English notation does not explicitly group 1, 2, 2.5 and 5 before × 10ⁿ. The proposed wording retains the source notation rather than guessing its scope.

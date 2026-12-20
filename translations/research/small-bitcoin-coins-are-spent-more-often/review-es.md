# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `799bae0bf66ab5a601281231c72519f4bb71d07dbd574897d9606f21651be7bf`; 37149 tokens in, 8950 out; about $0.08.

## Verdict

Only after the fixes below. The Spanish description blurs what remains unresolved, the correction notice can attach the issuance comparison to the wrong quantity, and the technical summary can be read as giving a per-quarter rather than an annualized rate. Several chart texts also need clearer wording to work on their own.

## Findings

- **F1** (major, segment 1): “El bitcoin, menos” drops “overall,” which makes explicit that the second half of the title refers to bitcoin as a whole, not to a different kind of coin.  
  Proposed fix: Las monedas pequeñas de bitcoin se mueven más; el bitcoin en conjunto se mueve menos
- **F2** (critical, segment 2): “Cuánto es por edad, sin resolver” does not specify what remains unresolved: how much of the overall decline can be explained by the coins having grown older, on its own. It can instead be read as saying the results by age are unresolved.  
  Proposed fix: Las monedas pequeñas de bitcoin (de menos de 0.01 BTC) se gastan más a menudo de lo que se gastaban en 2013-16 las monedas de la misma edad. El bitcoin en conjunto se gasta menos; aún no se ha determinado qué parte de esa disminución se debe solo a que las monedas han envejecido.
- **F3** (major, segment 25): On its own, “Gastos adicionales por moneda al año” can mean extra expenses or charges. The chart shows a difference in how often coins were spent, not extra costs.  
  Proposed fix: Monedas de bitcoin gastadas al año por cada moneda existente: diferencia frente a las monedas de la misma edad en 2013–16, por tamaño de moneda, de 2014 a 2026
- **F4** (major, segment 26): “Residuo de la tasa anual de gasto calculada por recuento de monedas” leaves a standalone alt-text reader without the reference point for zero or a usable unit for +0.18.  
  Proposed fix: Gráfico de líneas del gasto de monedas de bitcoin por tamaño, de 2014 a 2026: muestra cuánto más o menos a menudo se gastaron al año que las monedas de la misma edad en 2013–16. Las de menos de 0.01 BTC quedaron por encima de esa referencia desde 2018, con una diferencia de unas +0.18 veces al año por moneda en 2023–25. Las más grandes quedaron cerca de la referencia o por debajo.
- **F5** (major, segment 31): “Residuo de la tasa anual de gasto calculada por recuento de monedas” leaves a standalone alt-text reader without the reference point for zero or a usable unit for +0.18.  
  Proposed fix: Gráfico de líneas del gasto de monedas de bitcoin por tamaño, de 2014 a 2026: muestra cuánto más o menos a menudo se gastaron al año que las monedas de la misma edad en 2013–16. Las de menos de 0.01 BTC quedaron por encima de esa referencia desde 2018, con una diferencia de unas +0.18 veces al año por moneda en 2023–25. Las más grandes quedaron cerca de la referencia o por debajo.
- **F6** (major, segment 64): “Velocidad real en valor” does not tell a standalone reader what the numbers measure and can suggest a price or inflation adjustment. “Predicción de solo envejecimiento” and “mezcla de edades fija” also leave the two comparisons unexplained.  
  Proposed fix: Gráfico de tres líneas, de 2012 a 2026, del bitcoin gastado al año a partir de las monedas existentes, como proporción del bitcoin que contenían. La proporción observada bajó de alrededor de 0.99 en 2016–17 a 0.63 en 2023–25. Si solo hubiera cambiado la distribución de las monedas por edad, habría bajado de 0.79 a 0.60; si esa distribución se hubiera mantenido fija, habría bajado menos.
- **F7** (major, segment 69): “Velocidad real en valor” does not tell a standalone reader what the numbers measure and can suggest a price or inflation adjustment. “Predicción de solo envejecimiento” and “mezcla de edades fija” also leave the two comparisons unexplained.  
  Proposed fix: Gráfico de tres líneas, de 2012 a 2026, del bitcoin gastado al año a partir de las monedas existentes, como proporción del bitcoin que contenían. La proporción observada bajó de alrededor de 0.99 en 2016–17 a 0.63 en 2023–25. Si solo hubiera cambiado la distribución de las monedas por edad, habría bajado de 0.79 a 0.60; si esa distribución se hubiera mantenido fija, habría bajado menos.
- **F8** (critical, segment 100): “352 633 bitcoin que ya no existían, más que todo el bitcoin jamás creado” reads as though the 352 633 bitcoin alone exceeded all issuance. The English sentence is ambiguous, but segments 177 and 227 make clear that it was the inflated totals that exceeded issuance.  
  Proposed fix: Así que todos los totales desde 2010 incluían 352 633 bitcoin que ya no existían. Cada uno de esos totales superaba la cantidad total de bitcoin creada hasta entonces.
- **F9** (critical, segment 177): “La velocidad trimestral de gasto” can be read as a rate per quarter. The formula expresses an annualized rate calculated separately for each quarter, as segments 20 and 214 clarify.  
  Proposed fix: se calcula, para cada trimestre y banda de edad, la velocidad anualizada de gasto del stock existente
- **F10** (major, segment 239): “Comprobaciones de investigaciones previas” can make the audit trail sound as if the team verified earlier studies’ results. The entry records checks of the prior literature and of this study’s contribution.  
  Proposed fix: Revisión de la literatura previa: fase A al inicio del estudio, fase B a la luz del resultado y comprobación final de la contribución

## Could not verify

- The intended direction of the comparison in segment 192: its English and Spanish both attribute the move from 0.74 to 0.54 to using the bin-start proxy rather than exact quarter starts, but segments 153 and 195–199 associate 0.74 with the proxy and 0.54 with exact quarter starts.

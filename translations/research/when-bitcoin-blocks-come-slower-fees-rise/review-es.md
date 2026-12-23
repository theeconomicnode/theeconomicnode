# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0d2024015631ad8080446a81863523a68b8b9124a3269c99f7bc789847eddd6f`; 40426 tokens in, 10350 out; about $0.18.

## Verdict

Only after the fixes below. The translation needs to restore the fee unit and uncertainty in the search description, make clear that the measured slowdown was fewer blocks per day, and correct wording that changes the statistical limitations or the rules for excluding data.

## Findings

- **F1** (critical, segment 2): “Comisión por espacio” omits “per unit,” and “bloques lentos” drops both the explanation that blocks are batches of transactions and the fact that they arrived less often. “Sobre todo en el barato” leaves the comparison unclear. “Bloques llenos y mineros grandes: sin resolver” does not say what remained unsettled: whether either factor mattered.  
  Proposed fix: De 2016 a 2024, las comisiones de Bitcoin por unidad de espacio subieron cuando los lotes de transacciones (bloques) llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. El mayor cambio se dio en el espacio más barato. No se determinó si influían los bloques llenos o los grandes mineros.
- **F2** (major, segment 10): In the standalone finding, “los bloques más lentos” can be read as blocks that took longer to process, rather than blocks arriving less frequently.  
  Proposed fix: <b>De 2016 a 2024, cuando los bloques llegaron con menor frecuencia, las comisiones fueron más altas, y las comisiones más bajas fueron las que más subieron.</b>
- **F3** (critical, segment 23): “Bitcoin fue un 10 % más lento” makes the 10% sound like a measure of general network or transaction speed. It refers to the number of blocks produced per day.  
  Proposed fix: Cuando Bitcoin produjo un 10 % menos de bloques al día, su comisión típica fue alrededor de un 36 % más alta
- **F4** (major, segment 25): The standalone alt text adds the study shorthand “extremo barato” and “extremo caro” even though it already identifies the groups. Also, “cada una” has no clear plural antecedent, obscuring that each of the three estimates has its own interval.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de barras que muestra cuánto más altas fueron las tasas de comisión en periodos de dos semanas con un 10 % menos de bloques al día, de 2016 a 2024. Cada estimación tiene su intervalo del 95 %: espacio más barato, +79 % (46 % a 104 %); tasa de comisión típica, en el centro del mercado, +36 % (21 % a 46 %); espacio más caro, +16 % (8 % a 24 %).
- **F5** (major, segment 29): “El rango que los datos dejan abierto” can suggest an open-ended interval rather than the range of values the data leave possible.  
  Proposed fix: Las barras parten de cero. Líneas finas: el intervalo de valores que los datos no descartan (95 %).
- **F6** (major, segment 30): The standalone alt text adds the study shorthand “extremo barato” and “extremo caro.” Also, “cada una” does not clearly indicate that each of the three estimates has its own interval.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de barras que muestra cuánto más altas fueron las tasas de comisión en periodos de dos semanas con un 10 % menos de bloques al día, de 2016 a 2024. Cada estimación tiene su intervalo del 95 %: espacio más barato, +79 % (46 % a 104 %); tasa de comisión típica, en el centro del mercado, +36 % (21 % a 46 %); espacio más caro, +16 % (8 % a 24 %).
- **F7** (major, segment 34): “El rango que queda abierto” can be read as an open-ended interval. The lines show the range of values the data leave possible.  
  Proposed fix: Líneas finas: el intervalo de valores que los datos no descartan (95 %).
- **F8** (major, segment 35): “Estimaciones ajustadas, tras tener en cuenta los movimientos del precio” can be read as observed figures adjusted for price. The English says the estimates come from fitting a model that accounts for price movements.  
  Proposed fix: Las cifras son estimaciones obtenidas al ajustar un modelo que tiene en cuenta las variaciones del precio.
- **F9** (critical, segment 38): “Los bloques llegaron un 10 % más despacio” can mean that arrivals took 10% longer. The comparison is with 10% fewer blocks per day.  
  Proposed fix: Cuánto más alta fue la tasa de comisión cuando se produjeron un 10 % menos de bloques al día
- **F10** (critical, segment 48): “Un 79 % más alto cuando los bloques llegaron un 10 % más despacio” does not clearly identify the fee rate as what was higher, and can make the 10% refer to longer arrival times rather than fewer blocks per day.  
  Proposed fix: La tasa de comisión del extremo barato cambió mucho más: cuando se produjeron un 10 % menos de bloques al día, fue alrededor de un 79 % más alta, frente a un aumento de alrededor del 16 % en el extremo caro.
- **F11** (major, segment 51): In the standalone chart title, “en que fue más lento” is unclear about what slowed. The 78-of-124 count refers to periods when Bitcoin produced fewer blocks per day.  
  Proposed fix: La comisión típica de Bitcoin subió en 78 de los 124 periodos de dos semanas en que produjo menos bloques al día
- **F12** (major, segment 53): “Los puntos más a la derecha son periodos más lentos” does not clearly tell a reader what moving right means. The axis compares the number of blocks per day with the previous period.  
  Proposed fix: Cuanto más a la derecha está un punto, menor es el ritmo de producción de bloques respecto al periodo anterior.
- **F13** (major, segment 68): “Los puntos más a la derecha son periodos más lentos” leaves the horizontal comparison unclear in standalone alt text.  
  Proposed fix: Cuanto más a la derecha está un punto, menor es el ritmo de producción de bloques respecto al periodo anterior.
- **F14** (major, segment 82): “Los puntos se inclinan” suggests that the markers themselves are tilted. The English describes how the points are distributed across the chart.  
  Proposed fix: En conjunto, los puntos tienden a quedar más arriba cuanto más a la derecha están.
- **F15** (critical, segment 88): “Mayor que la mediana de los años estudiados” can make the cutoff sound like the median calendar year. It is the median share of full blocks across the periods studied.  
  Proposed fix: ¿Fue el efecto más fuerte cuando los bloques estaban más llenos (cuando la proporción de bloques llenos superaba la mediana de esa proporción en los periodos estudiados)?
- **F16** (critical, segment 91): “Esto comprueba la estimación combinada” can read as saying the check verifies the estimate. The English identifies what the check evaluates, without claiming that it establishes the estimate.  
  Proposed fix: Esto sirve para evaluar la estimación conjunta y no proporciona una estimación por año.
- **F17** (critical, segment 136): “No una prueba concluyente garantizada” leaves it unclear whether the lack of a guarantee concerns running the test or getting a conclusive result. The qualification concerns the result.  
  Proposed fix: La única prueba fuera de muestra es la comprobación prevista con datos de 2027, y no se garantiza que sea concluyente; un año da unos 26 pares de periodos de dos semanas, muchos menos que estos 241.
- **F18** (major, segment 141): “Los valores predeterminados de comisión de las billeteras y su reajuste” makes “repricing” the adjustment of the default settings themselves. The English lists defaults and fee repricing as separate possible influences.  
  Proposed fix: Las comisiones predeterminadas de las billeteras y los reajustes de las comisiones
- **F19** (critical, segment 141): “El rendimiento del precio de bitcoin del segundo periodo no controla la demanda” can be read as a causal statement about what determines demand. The limitation is that using the price return as a statistical control does not account for the listed factors.  
  Proposed fix: Usar como variable de control el rendimiento del precio de bitcoin del segundo periodo no equivale a tener en cuenta la demanda de transacciones, la volatilidad, los cambios de régimen, las perturbaciones de demanda compartidas ni las diferencias entre épocas.
- **F20** (critical, segment 158): “Pares sin rendimiento del precio” can include pairs with a zero price return. The exclusion applies when the price-return datum is missing, not when its value is zero.  
  Proposed fix: Se descartan los pares en los que falta el dato del rendimiento del precio o en los que un percentil de la tasa de comisión es igual a cero.
- **F21** (critical, segment 165): “Pares sin rendimiento del precio” does not distinguish a missing price-return datum from a zero return.  
  Proposed fix: Pares en los que falta el dato del rendimiento del precio o en los que un percentil de la tasa de comisión es igual a cero.
- **F22** (major, segment 221): “Periodos reales de dos semanas en los que el ritmo estuvo muy por encima y muy por debajo” can imply both happened within each period. The line compares two-week period averages: some were well above the target and others well below.  
  Proposed fix: Las reglas de Bitcoin tienen como objetivo un ritmo constante de 144 bloques (lotes de transacciones) al día. La línea muestra periodos observados de dos semanas con un ritmo muy por encima de ese objetivo y otros con un ritmo muy por debajo.
- **F23** (major, segment 223): “Periodos reales de dos semanas en los que el ritmo estuvo muy por encima y muy por debajo” can make the variation sound like it occurred within each period, rather than between period averages.  
  Proposed fix: Las reglas de Bitcoin tienen como objetivo un ritmo constante de 144 bloques (lotes de transacciones) al día. La línea muestra periodos observados de dos semanas con un ritmo muy por encima de ese objetivo y otros con un ritmo muy por debajo.
- **F24** (critical, segment 230): “Un 10 % más despacio” can make the percentage refer to longer waits rather than fewer blocks per day. Later, “esto comprueba la estimación combinada” can read as verification of the estimate rather than a check on it.  
  Proposed fix: Cambiar «cuando los bloques llegaron un 10 % más despacio» por «cuando se produjeron un 10 % menos de bloques al día» y «esto comprueba la estimación combinada y no es una estimación para cada año» por «esto sirve para evaluar la estimación conjunta y no proporciona una estimación por año».
- **F25** (critical, segment 234): “Bloques que llegaron un 10 % más despacio” can make the 10% sound like a change in waiting time. It refers to a decrease in blocks per day.  
  Proposed fix: En los periodos con un 10 % menos de bloques al día, las comisiones en el extremo barato fueron alrededor de un 79 % más altas (intervalo de 46 % a 104 %); en el centro del mercado, alrededor de un 36 % más altas; en el extremo caro, alrededor de un 16 % más altas (intervalo de 8 % a 24 %).
- **F26** (major, segment 271): “Los puntos se inclinan” describes tilted markers rather than the trend across points. “Bloques más lentos” then leaves unclear that the comparison is about arrival frequency.  
  Proposed fix: En conjunto, los puntos tienden a quedar más arriba cuanto más a la derecha están: cuando los bloques llegaron con menor frecuencia, las comisiones fueron más altas.

## Could not verify

- The official titles and translated headings on linked pages not included in the supplied segments.
- The rendered charts and the exact grouping of titles, subtitles, labels and captions in shared versus page-only views.

# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3fa913f5f3ab09a06d9504ed165b82147341964bff9bc8f00664900426d2df82`; 45320 tokens in, 10712 out; about $0.10.

## Verdict

Only after the fixes below. The search description blurs spending frequency and amount, several chart descriptions obscure or change what was measured, and some of the limitations need more precise wording.

## Findings

- **F1** (critical, segment 2): «Se gastan más» can mean a greater amount rather than more frequent spending. «Las monedas pequeñas» does not name bitcoin, and «cuánto es envejecimiento» does not say what remains unresolved.  
  Proposed fix: En Bitcoin, las monedas de menor importe (menos de 0.01 BTC) se gastan con más frecuencia que las de la misma edad en 2013–16. El bitcoin en total se gasta menos; no está zanjado qué parte de esa caída se debe solo a que las monedas son más antiguas. Aquí, gastar significa mover, no necesariamente pagar.
- **F2** (major, segment 5): The first use of «moneda» in the article body leaves readers to infer whether it means a currency, a whole bitcoin, or a separate piece of bitcoin.  
  Proposed fix: Con Bitcoin se puede comprobar: cada movimiento de cada moneda de bitcoin, es decir, de cada pieza separada de bitcoin, consta en un registro público.
- **F3** (major, segment 6): «Lo que se gastó […] se desaceleró» makes the amount spent, rather than the rate of spending, what slowed. The first statement of the finding also leaves «gasto» open to being read as purchases.  
  Proposed fix: Así que lo comprobamos. El gasto del bitcoin que ya existía sí se desaceleró, pero no se detuvo. Aquí, gastar significa mover, no necesariamente pagar a alguien. Y las monedas pequeñas se gastaron más a menudo.
- **F4** (major, segment 11): In the standalone finding, «el bitcoin existente» can be read as all bitcoin in existence, and «cuánto se debe solo a monedas más viejas» leaves the reader to infer that the unresolved quantity is a share of the decline.  
  Proposed fix: <b>En Bitcoin, las monedas de menor importe se gastaron más a menudo en 2023–25 que las de la misma edad en 2013–16, mientras que se gastó menos del bitcoin que ya existía al inicio de cada periodo; no está zanjado qué parte de esa caída se debe solo a que las monedas eran más antiguas.</b>
- **F5** (major, segment 14): «Unas 18 más de ellas se gastaron en un año que entre» does not clearly express the annual difference of about 18 coins per 100 in the same-age comparison.  
  Proposed fix: En 2023–25, por cada 100 monedas pequeñas se gastaron al año unas 18 más que entre las monedas pequeñas de la misma edad en 2013–16.
- **F6** (major, segment 22): «No siempre es dinero que cambia de manos» equates the event of spending a coin with money itself, obscuring the distinction between movement and transfer to another owner.  
  Proposed fix: Que se gaste una moneda no siempre significa que el dinero cambie de manos.
- **F7** (major, segment 23): In «una moneda movida entre sus propias billeteras», «sus propias billeteras» can attach to the coin rather than to the reader who owns both wallets.  
  Proposed fix: (Esto trata de monedas, no de personas: si usted mueve una moneda entre sus propias billeteras, la edad de esa moneda vuelve a cero.)
- **F8** (major, segment 25): «Se gastó una moneda cada año» can read as tracking the same coin through repeated spends, rather than comparing annual spending frequencies across comparable coins. The chart subtitle also leaves «moneda» unqualified when reused on its own.  
  Proposed fix: Diferencia en la frecuencia anual de gasto de las monedas de bitcoin frente a las de la misma edad en 2013–16, por tamaño de moneda, de 2014 a 2026
- **F9** (major, segment 26): «Monedas gastadas» makes the chart sound like a tally restricted to spent coins. «Residuo del recuento» leaves the standalone reader without a clear reference for zero or +0.18.  
  Proposed fix: Gráfico de líneas de la frecuencia anual de gasto de las monedas de bitcoin, por tamaño, de 2014 a 2026, comparada con la de monedas de la misma edad en 2013–16. Para las monedas de menos de 0.01 BTC, la diferencia es positiva desde 2018 y ronda +0.18 por moneda al año en 2023–25; para las monedas más grandes, es cercana a cero o negativa.
- **F10** (major, segment 31): The repeated alt text uses «monedas gastadas» and «residuo del recuento» without making clear that the chart shows a difference in annual spending frequency against a same-age reference.  
  Proposed fix: Gráfico de líneas de la frecuencia anual de gasto de las monedas de bitcoin, por tamaño, de 2014 a 2026, comparada con la de monedas de la misma edad en 2013–16. Para las monedas de menos de 0.01 BTC, la diferencia es positiva desde 2018 y ronda +0.18 por moneda al año en 2023–25; para las monedas más grandes, es cercana a cero o negativa.
- **F11** (major, segment 43): «Monedas gastadas […] por cada moneda, real menos lo que hicieron las monedas» obscures both the unit and the subtraction: the observed annual spending frequency minus the same-age reference frequency.  
  Proposed fix: Diferencia, en movimientos por moneda y año, entre la frecuencia de gasto observada y la de las monedas de la misma edad en 2013–16.
- **F12** (critical, segment 50): «Velocidad en valor real» can mean inflation-adjusted value. “Actual” distinguishes the observed rate from the two comparison lines, and the rate is measured by amount of bitcoin.  
  Proposed fix: Gráfico de tres líneas sobre el gasto anual de las monedas de bitcoin ya existentes, de 2012 a 2026, medido como proporción de la cantidad de bitcoin que contenían. La tasa observada bajó de cerca de 0.99 (2016–17) a 0.63 (2023–25); la estimada si solo cambiaba la composición por edades bajó de 0.79 a 0.60; la línea que mantiene fija esa composición bajó menos.
- **F13** (critical, segment 55): The repeated «velocidad en valor real» again suggests an inflation-adjusted series rather than the observed rate by amount of bitcoin.  
  Proposed fix: Gráfico de tres líneas sobre el gasto anual de las monedas de bitcoin ya existentes, de 2012 a 2026, medido como proporción de la cantidad de bitcoin que contenían. La tasa observada bajó de cerca de 0.99 (2016–17) a 0.63 (2023–25); la estimada si solo cambiaba la composición por edades bajó de 0.79 a 0.60; la línea que mantiene fija esa composición bajó menos.
- **F14** (major, segment 60): «Lo que habrían producido solo las monedas más viejas» can suggest that younger coins were excluded. «Solo las monedas más viejas explicarían» can likewise sound as if the analysis ruled out other explanations. The comparison changes the age mix while keeping the rate at each age fixed.  
  Proposed fix: La línea gris discontinua muestra lo que habría ocurrido si solo hubiera cambiado la composición por edades y las monedas de cada edad se hubieran gastado tan a menudo como en 2013–16. Ese cambio en la composición por edades explicaría por sí solo alrededor de la mitad de la caída (rango del 39 % al 96 %).
- **F15** (major, segment 78): «La reunión de varias monedas en una sola» adds a requirement that consolidation result in a single coin. The English does not specify how many coins result.  
  Proposed fix: Cuentan los movimientos entre billeteras de un mismo dueño, el cambio (vuelto) y la consolidación de monedas.
- **F16** (major, segment 79): «Cuánto tiempo la tuvo alguien» narrows the limitation to possession of that particular coin. The point is that the record does not reveal how long a person held bitcoin, even if a transfer resets the recorded coin age. This is also the first unglossed use of «la cadena».  
  Proposed fix: Una moneda movida entre billeteras de un mismo dueño vuelve a tener edad cero, y la cadena de bloques, el registro público de Bitcoin, no muestra cuánto tiempo una persona ha tenido bitcoin en su poder.
- **F17** (critical, segment 119): «Salidas posteriores al inicio del trimestre» leaves out the event that determines eligibility: the outputs were created after the start, not merely spent or recorded after it.  
  Proposed fix: una revisión externa (hallazgo 11) mostró que la aproximación incluía en el stock inicial salidas creadas después del inicio del trimestre, y los archivos exactos sustituyeron esa aproximación.
- **F18** (critical, segment 132): «+0.18 veces al año más a menudo» can be read as a relative multiplier. The finding is an additive difference of +0.18 in the annual spending rate per output.  
  Proposed fix: En 2023–25, la frecuencia anual de gasto de las salidas de menos de 0.01 BTC fue superior en +0.18 por salida a la de las salidas de la misma edad en 2013–16 (+0.10 a +0.28); la diferencia respecto al mayor de los residuos de las otras dos clases de tamaño fue +0.22 (+0.14 a +0.33).
- **F19** (major, segment 186): «Cada moneda se sigue gastando una sola vez» can imply that every coin is eventually spent. The point is that a coin cannot be spent more than once, not that every coin in the starting stock is spent.  
  Proposed fix: La tasa mide cuánto bitcoin se gasta; cada moneda solo puede gastarse una vez.
- **F20** (major, segment 187): «Las monedas pequeñas» in the heading leaves the subject as generic small coins or currencies rather than pieces of bitcoin.  
  Proposed fix: Las monedas de bitcoin de menor importe se gastan más a menudo que antes
- **F21** (critical, segment 190): «Al menos 0.05 veces al año más a menudo» can be read as a relative increase. The threshold is an additive gap of at least 0.05 per coin per year above the rate predicted by age alone.  
  Proposed fix: La prueba también exigía que, al contar una a una las monedas de todos los tamaños en conjunto, la frecuencia anual de gasto superara en al menos 0.05 por moneda la que predecirían sus edades por sí solas.
- **F22** (critical, segment 195): «Monedas gastadas en Bitcoin» identifies the chart as showing spent coins, but the chart shows how the bitcoin in existing coins is distributed by age.  
  Proposed fix: Gráfico de áreas apiladas de la proporción de bitcoin en monedas existentes, por edad, de 2012 a 2026. En cada inicio de trimestre se incluyen las monedas de 1000 sats o más. A las monedas de cuatro o más años les correspondía el 21 % del bitcoin de esas monedas en 2016 y el 39 % en 2025.
- **F23** (critical, segment 203): The repeated alt text again labels the chart «Monedas gastadas», changing the population from all eligible existing coins to coins that were spent.  
  Proposed fix: Gráfico de áreas apiladas de la proporción de bitcoin en monedas existentes, por edad, de 2012 a 2026. En cada inicio de trimestre se incluyen las monedas de 1000 sats o más. A las monedas de cuatro o más años les correspondía el 21 % del bitcoin de esas monedas en 2016 y el 39 % en 2025.
- **F24** (major, segment 230): The standalone alt text drops the explicit bitcoin unit in «proporción del valor total» and leaves «los tres primeros meses» and «los seis primeros meses» open to being read as calendar windows rather than coin-age groups.  
  Proposed fix: Gráfico de puntos: proporción de la caída de 2016–17 a 2023–25 que explica por sí solo el aumento de la edad de las monedas de bitcoin, según 27 formas de ejecutar la prueba. La caída se mide en la proporción del bitcoin de las monedas existentes que se gasta cada año. Hay tres filas: 53–60 % al separar las monedas de menos de tres meses, 47–51 % al separar las de menos de seis meses y 37–43 % al agrupar todas las de menos de un año. Una línea discontinua marca el umbral de la mitad.
- **F25** (major, segment 236): The repeated alt text does not specify that the slowdown is measured by amount of bitcoin and can make the age cutoffs sound like calendar windows.  
  Proposed fix: Gráfico de puntos: proporción de la caída de 2016–17 a 2023–25 que explica por sí solo el aumento de la edad de las monedas de bitcoin, según 27 formas de ejecutar la prueba. La caída se mide en la proporción del bitcoin de las monedas existentes que se gasta cada año. Hay tres filas: 53–60 % al separar las monedas de menos de tres meses, 47–51 % al separar las de menos de seis meses y 37–43 % al agrupar todas las de menos de un año. Una línea discontinua marca el umbral de la mitad.
- **F26** (major, segment 258): «Las monedas viejas se gastan más» can read as an increase in the number or frequency of coins spent. The section compares the share of the bitcoin contained in those coins that was spent each year, and the standalone heading does not name bitcoin.  
  Proposed fix: Se gasta una mayor proporción del bitcoin contenido en las monedas antiguas que antes
- **F27** (major, segment 260): «Se gastan más […] pero mucho menos» leaves the chart title open to a count-based reading. Both comparisons are shares of the bitcoin contained in coins of the relevant age.  
  Proposed fix: De las monedas antiguas se gasta una mayor proporción de bitcoin que antes, pero mucho menor que de las jóvenes
- **F28** (critical, segment 262): «Valor gastado al año dividido entre el valor» drops the denominator's defining reference: the amount of bitcoin contained in the coins of that age, not an unspecified value.  
  Proposed fix: Gráfico de líneas en escala logarítmica: proporción del bitcoin contenido en las monedas de cada edad que se gastó al año, en 2013–16, 2017–21 y 2022–25. En las monedas de cuatro a ocho años, la proporción fue de cerca del 2 % al año en 2013–16 y del 22 % en 2022–25.
- **F29** (critical, segment 270): The repeated «dividido entre el valor» again fails to identify the denominator of the annual rate.  
  Proposed fix: Gráfico de líneas en escala logarítmica: proporción del bitcoin contenido en las monedas de cada edad que se gastó al año, en 2013–16, 2017–21 y 2022–25. En las monedas de cuatro a ocho años, la proporción fue de cerca del 2 % al año en 2013–16 y del 22 % en 2022–25.
- **F30** (major, segment 302): «La reunión de varias monedas en una sola» again restricts consolidation to a single resulting coin, which the English does not do.  
  Proposed fix: Mover monedas no es lo mismo que pagar a alguien: cuentan los movimientos entre billeteras de un mismo dueño, el cambio (vuelto) y la consolidación de monedas.
- **F31** (major, segment 303): «Cuánto tiempo la tuvo alguien» again limits the disclosure to possession of the particular coin, rather than how long anyone held bitcoin.  
  Proposed fix: Una moneda movida entre billeteras de un mismo dueño vuelve a tener edad cero, y la cadena no muestra cuánto tiempo una persona ha tenido bitcoin en su poder.
- **F32** (major, segment 337): «Los gastos de 2009» reads as expenses incurred in 2009. The error was that already-spent bitcoin had not been deducted from the starting totals.  
  Proposed fix: ambas detectaron que el cargador no había restado el bitcoin gastado en 2009

## Could not verify

- The supplied segments do not show the rendered charts, which chart text is reused on its own, or the published Spanish titles and headings on linked pages.

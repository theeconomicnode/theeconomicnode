# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `05766343be919cc24db941cc89a516edbe716f9be17996da03513c7acdeba6b7`; 14807 tokens in, 4914 out; about $0.08.

Segments reviewed this round: [2, 25, 30, 101, 105, 118, 120, 137, 197, 253] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description needs to identify the coins as bitcoin and preserve the uncertainty about how much age explains. Two translated citations omit the period in the English title, and a heading does not identify the kind of coin it refers to.

## Findings

- **F1** (major, segment 2): «Las monedas pequeñas» does not identify them as pieces of bitcoin. In a standalone description, readers can take the phrase to mean small-denomination currency coins.  
  Proposed fix: Últimamente, las monedas pequeñas de bitcoin se gastaron (se movieron) más a menudo que las de la misma edad en 2013–16.
- **F2** (critical, segment 2): «El papel de la edad, abierto» leaves the role of age generally open. The English says specifically that how much age explains is not settled.  
  Proposed fix: Se gastó menos bitcoin; no está zanjado cuánto explica la edad.
- **F3** (critical, segment 101): «Las monedas grandes de bitcoin se gastaron más» omits the 2014–25 period from the bracketed translation. The period appears only in the English title.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero últimamente la diferencia se redujo].
- **F4** (critical, segment 105): «Las monedas grandes de bitcoin se gastaron más» omits the 2014–25 period from the bracketed translation. The preceding «después de 2022» refers to a different comparison.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero últimamente la diferencia se redujo].
- **F5** (major, segment 137): The bold heading «Monedas, no personas» does not say that «monedas» means pieces of bitcoin, not currency coins.  
  Proposed fix: <b>Monedas de bitcoin, no personas.</b>

## Could not verify

- The excerpts do not establish where the required first-use glosses occur on the full page, or whether «Límites de la validación» in segment 118 matches the destination heading exactly.
- In segment 118, the English «the larger of the other sizes» does not establish whether the comparison is with the largest coin-size group or with the group that has the larger residual. «El mayor de los otros tamaños» reads as the former.
- In segment 253, the English «which barely differ» does not establish whether it refers to the minimum sizes, the settings more generally, or the results of the runs. The Spanish «que apenas difieren» leaves that reference open too.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several reusable texts blur the distinction between the amount of bitcoin spent and how often individual coins were spent. The chart title also misplaces the historical comparison, and the alt text can make an additive difference sound like a multiplier.

- **F6** (major, segment 2): In the standalone description, «las monedas más viejas» and «las pequeñas» do not explicitly identify the coins as pieces of bitcoin.  
  Proposed fix: ¿Explican las monedas de bitcoin más antiguas que se gaste menos del bitcoin que ya existía?
- **F7** (critical, segment 2): «Se gastaron más» can mean that more bitcoin was spent. The finding is that the coins were spent more often.  
  Proposed fix: La cuestión no está zanjada: las monedas pequeñas se gastaron con más frecuencia en 2023–25 que las monedas de la misma antigüedad en 2013–16.
- **F8** (major, segment 6): In «se gastaron más a menudo que antes las monedas de la misma edad», «que antes» initially reads as a comparison with the small coins’ own earlier frequency. The comparison is with how often coins of the same age used to be spent.  
  Proposed fix: Y las monedas pequeñas se gastaron con más frecuencia de lo que solían gastarse las monedas de la misma antigüedad.
- **F9** (critical, segment 23): «Las que antes tenían la misma edad» puts the historical qualifier on when the other coins had that age. The English puts it on when those same-age coins were spent.  
  Proposed fix: Las monedas pequeñas de bitcoin se gastaron con más frecuencia de lo que solían gastarse las monedas de la misma antigüedad
- **F10** (major, segment 24): «Un tamaño de moneda» can read as the physical size of a coin when the chart text is reused. Each line represents a group defined by how much bitcoin the coins contain.  
  Proposed fix: Cada línea muestra un grupo de monedas de bitcoin según su importe
- **F11** (critical, segment 25): «Cuántas veces más al año» can mean a multiple of the earlier rate. The chart shows an additive difference in times spent per coin per year; «+0.18 al año» also leaves that unit implicit.  
  Proposed fix: Gráfico de líneas de 2014 a 2026. Para cada tamaño de moneda de bitcoin, muestra la diferencia entre el número de veces que se gastó cada moneda al año y el de las monedas de la misma antigüedad en 2013–16. Para las monedas de menos de 0.01 bitcoin, la diferencia es positiva desde 2018 y fue de alrededor de +0.18 veces por moneda al año en 2023–25. Para las monedas más grandes, la diferencia alcanza su máximo en 2017 y está cerca de cero o por debajo desde 2022.
- **F12** (critical, segment 30): «Cuántas veces más al año» can mean a multiple of the earlier rate. The chart shows an additive difference in times spent per coin per year; «+0.18 al año» also leaves that unit implicit.  
  Proposed fix: Gráfico de líneas de 2014 a 2026. Para cada tamaño de moneda de bitcoin, muestra la diferencia entre el número de veces que se gastó cada moneda al año y el de las monedas de la misma antigüedad en 2013–16. Para las monedas de menos de 0.01 bitcoin, la diferencia es positiva desde 2018 y fue de alrededor de +0.18 veces por moneda al año en 2023–25. Para las monedas más grandes, la diferencia alcanza su máximo en 2017 y está cerca de cero o por debajo desde 2022.
- **F13** (major, segment 124): «La dependencia de trimestres concretos» can be read as dependence among quarters. The limitation is that the results depend on which quarters are drawn.  
  Proposed fix: Estos intervalos muestran que los resultados dependen de los trimestres concretos que se incluyan; los datos abarcan todas las salidas.
- **F14** (major, segment 132): «Ponderada por valor del stock existente» can be read as weighting by the value of the whole stock. The velocity is measured for the existing stock and is value-weighted.  
  Proposed fix: La velocidad de gasto del stock existente, ponderada por valor, fue en promedio de alrededor de 0.99 al año en 2016–17 y de 0.63 en 2023–25;
- **F15** (critical, segment 145): «Lo gastado» denotes the amount spent, while «spends» denotes instances of spending. This matters because the method also counts coins one by one. The phrase «las tasas de riesgo y la mezcla de base» also leaves unclear that both parameters are calculated from the base quarters.  
  Proposed fix: <b>Parámetros de referencia:</b> para calcular las tasas de riesgo y la distribución por edades de referencia, se combinan el stock y los registros de las veces que se gastaron las monedas a lo largo de los trimestres de base.
- **F16** (major, segment 201): «El residuo» and «los residuos» introduce an unexplained statistical label. The +0.22 is a difference between the groups’ departures from the annual frequencies expected for their ages, not a difference in the size or value of the coins.  
  Proposed fix: (al comparar cada grupo con la frecuencia esperada por edad, la diferencia para las monedas pequeñas superó en +0.22 veces por moneda al año a la mayor de las diferencias de los otros dos grupos, con un intervalo de +0.14 a +0.33)
- **F17** (major, segment 203): «Medido por cantidad de bitcoin, el bitcoin gastado […] equivalía […] al valor» switches from an amount of bitcoin to wording that can be read as a market valuation. Both sides of the comparison are measured in bitcoin.  
  Proposed fix: En 2016–17, la cantidad de bitcoin gastada cada año a partir de las monedas que ya existían equivalía aproximadamente a la cantidad de bitcoin que contenían todas esas monedas juntas (0.99 veces).
- **F18** (major, segment 203): «Las monedas envejecieron» makes individual coins the subject of aging and can suggest deterioration. The observation concerns the age profile of the existing coins as a group.  
  Proposed fix: En esos mismos años aumentó la antigüedad de las monedas en conjunto:
- **F19** (major, segment 206): «La parte de todo el bitcoin existente en monedas sin gastar» can attach the four-year condition to the denominator. The denominator is all existing bitcoin; the condition defines the portion plotted.  
  Proposed fix: La proporción de todo el bitcoin existente que estaba en monedas que llevaban cuatro años o más sin gastarse subió del 21 % en 2016 al 39 % en 2025 (19 % y 37 % si se quitan las monedas gastadas en 2009).
- **F20** (major, segment 214): «La parte de todo el bitcoin existente en monedas sin gastar» can attach the four-year condition to the denominator. The denominator is all existing bitcoin; the condition defines the portion plotted.  
  Proposed fix: La proporción de todo el bitcoin existente que estaba en monedas que llevaban cuatro años o más sin gastarse subió del 21 % en 2016 al 39 % en 2025 (19 % y 37 % si se quitan las monedas gastadas en 2009).
- **F21** (major, segment 239): «La caída del bitcoin gastado» can be read as a fall in bitcoin’s value. The chart concerns the decline in how much of the existing bitcoin was spent.  
  Proposed fix: La mayor antigüedad de las monedas de bitcoin puede explicar entre el 37 % y el 60 % de la caída en lo que se gastó del bitcoin existente
- **F22** (major, segment 240): «La caída del bitcoin gastado» does not clearly distinguish a decline in spending from a decline in bitcoin’s value.  
  Proposed fix: Proporción de la caída en lo que se gastó del bitcoin existente que podrían explicar las monedas más antiguas, con tres formas de agruparlas por edad
- **F23** (major, segment 241): «La caída del bitcoin gastado» can be read as a fall in bitcoin’s value, and «nueve cálculos» does not distinguish nine runs from nine different calculations.  
  Proposed fix: Gráfico de puntos: tres formas de agrupar las monedas de bitcoin por edad, con nueve ejecuciones para cada una. Todos los puntos quedan entre el 37 % y el 60 %, la proporción de la caída en lo que se gastó del bitcoin existente que podría explicarse porque las monedas pasaron más tiempo sin moverse.
- **F24** (major, segment 247): «La caída del bitcoin gastado» can be read as a fall in bitcoin’s value, and «nueve cálculos» does not distinguish nine runs from nine different calculations.  
  Proposed fix: Gráfico de puntos: tres formas de agrupar las monedas de bitcoin por edad, con nueve ejecuciones para cada una. Todos los puntos quedan entre el 37 % y el 60 %, la proporción de la caída en lo que se gastó del bitcoin existente que podría explicarse porque las monedas pasaron más tiempo sin moverse.
- **F25** (critical, segment 299): «Las que antes tenían la misma edad» changes what is historical: the earlier spending frequency, not the earlier age of the comparison coins. «Cada línea es un tamaño de moneda» also obscures that each line represents a group defined by its coins’ bitcoin amount.  
  Proposed fix: <b>Las monedas pequeñas de bitcoin se gastaron con más frecuencia de lo que solían gastarse las monedas de la misma antigüedad.</b> Cada línea muestra un grupo de monedas de bitcoin según su importe.
- **F26** (major, segment 300): «Solo las monedas más viejas explicarían» can read as excluding other explanations. The English gives a counterfactual estimate in which the age distribution is the only thing allowed to change.  
  Proposed fix: Si solo hubiera cambiado la distribución de las monedas por antigüedad, ese cambio explicaría alrededor de la mitad de la caída (intervalo del 39 % al 96 %).

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Spanish rendering of the cited title omits the study period and changes the measure to spending frequency. The two timestamp labels also introduce multiple tests where the English identifies only the first test run.

- **F27** (critical, segment 101): The Spanish title omits «2014–25». «Se gastaron con más frecuencia que las pequeñas» turns the broader «were spent more» into a claim specifically about frequency and adds an explicit comparison with small coins. The next sentence distinguishes how much coins move from how often they are spent.  
  Proposed fix: Replace the bracketed title with [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en los últimos años].
- **F28** (critical, segment 105): The Spanish title omits «2014–25» and uses «con más frecuencia que las pequeñas» for «were spent more». This makes the cited study appear to measure the same frequency outcome that the question asks whether it should be distinguished from.  
  Proposed fix: Replace the bracketed title with [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en los últimos años].
- **F29** (major, segment 316): «La primera ejecución de las pruebas» implies that a set of tests was run. «The first test run» identifies the reference event without specifying how many tests it involved.  
  Proposed fix: Sello de tiempo en relación con la primera ejecución de prueba
- **F30** (major, segment 317): «La primera ejecución de las pruebas» again implies a set of tests rather than referring neutrally to the first test run.  
  Proposed fix: Después de la primera ejecución de prueba

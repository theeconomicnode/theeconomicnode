# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b3b5d1978cf4d21d3ffed1b57fd0eba2ddf1a9c8ee8ead7926825850e4a7196a`; 51457 tokens in, 11360 out; about $0.22.

## Verdict

Only after the fixes below. The translation is not ready to publish as a labelled translation: the headline blurs frequency with amount, and several passages obscure what was measured, how the rates were calculated, or which findings the tests support.

## Findings

- **F1** (critical, segment 1): «Más gasto» can mean a greater amount spent rather than more frequent movement. «Hoy menos» can suggest that large coins now move less than small ones, rather than that the difference narrowed.  
  Proposed fix: En 2014–25, las monedas grandes de bitcoin se gastaron más a menudo que las pequeñas, pero la diferencia se redujo al final
- **F2** (major, segment 2): «Las grandes, mucho más» leaves the reader to supply both what happened more often and what the large coins were compared with. The English directly states the result.  
  Proposed fix: En Bitcoin, ¿el tamaño de una moneda predice cada cuánto se mueve? Las monedas grandes se movieron con mucha más frecuencia que las pequeñas en 2014–2025, pero la proporción entre ambas frecuencias bajó de unas 54 veces a 6.5 veces en 2023–25.
- **F3** (critical, segment 4): «Se gastaron más, pero menos últimamente» can mean a larger amount spent followed by a decline in that amount, rather than a narrowing difference in frequency. The heading also leaves «monedas» unqualified.  
  Proposed fix: En 2014–25, las monedas grandes de bitcoin se gastaron más a menudo que las pequeñas, pero la diferencia se redujo al final
- **F4** (critical, segment 11): «Durante doce años» can make the bold finding sound like a year-by-year result. The English states a comparison over the twelve years as a whole.  
  Proposed fix: <b>Últimamente la diferencia se ha reducido, pero, en el conjunto de los doce años analizados y a igualdad de cantidad de bitcoin, las monedas grandes de Bitcoin se gastaron más a menudo que las pequeñas.</b>
- **F5** (major, segment 14): The bold finding «Las monedas grandes se gastaron mucho más a menudo» can be read on its own as a claim about physical coins. It does not name Bitcoin or say what the large coins were compared with.  
  Proposed fix: <b>Las monedas grandes de bitcoin se gastaron mucho más a menudo que las pequeñas.</b>
- **F6** (major, segment 25): The standalone subtitle introduces «Cociente», technical vocabulary absent from the English, where the comparison is expressed in ordinary words.  
  Proposed fix: Cuántas veces mayor fue la frecuencia de gasto de las monedas de bitcoin más grandes que la de las más pequeñas, según una estimación con ocho tamaños
- **F7** (critical, segment 40): «A gastarse unas dos veces» can be read as two spends in total. The second figure is also an annual rate, not a count of spends of an individual coin.  
  Proposed fix: La tasa de gasto de las monedas más pequeñas pasó de menos de una vez al año a unas dos veces al año.
- **F8** (major, segment 59): «Monedas de tamaño medio que se mantienen» leaves unclear what it means for the coins to be held. This hypothesis concerns more bitcoin remaining unspent in those coins, without necessarily changing anyone's spending frequency.  
  Proposed fix: O puede que una mayor cantidad de bitcoin haya quedado en monedas de tamaño medio sin gastarse, sin que nadie haya cambiado la frecuencia con que gasta.
- **F9** (major, segment 73): «Se asentó tanto más bitcoin» can suggest settlement rather than a much larger amount of bitcoin ending up in the specified size bands.  
  Proposed fix: ¿Por qué quedó una cantidad mucho mayor de bitcoin en monedas de 0.001 a 1 BTC después de 2020?
- **F10** (major, segment 74): «Facilitaron que se movieran» asks whether fees made movement easier. The English asks whether fee conditions made movement possible.  
  Proposed fix: ¿Se gastaron con más frecuencia las monedas más pequeñas después de 2022 porque las condiciones de las comisiones permitieron moverlas, o por la forma en que se crearon?
- **F11** (major, segment 76): The heading «¿Qué es aquí una moneda?» leaves the technical sense of «moneda» dependent on the surrounding page and does not name bitcoin as required by the glossary.  
  Proposed fix: ¿Qué es aquí una moneda de bitcoin?
- **F12** (critical, segment 103): «La suma del stock de fin de día del periodo» does not identify what is summed and can be read as the stock at the end of the period. The denominator is the sum of the end-of-day stocks for all days in the period.  
  Proposed fix: Rotación en valor = 365.25 × sats gastados en un periodo ÷ la suma de las existencias al cierre de cada día del periodo.
- **F13** (critical, segment 103): «El movimiento dentro del mismo día eleva la rotación» drops the distinction between ordinary movement and same-day churn. The latter increases the amount spent without adding to end-of-day stock.  
  Proposed fix: Las existencias se miden al cierre de cada día, por lo que las monedas creadas y gastadas en el mismo día elevan la rotación, y las que llevan mucho tiempo sin moverse la reducen.
- **F14** (major, segment 103): «La predicción de los billetes» can sound like a prediction about banknotes. The prediction was about Bitcoin and was based on the pattern observed in banknotes.  
  Proposed fix: lo contrario de lo que predecía para Bitcoin el patrón observado en los billetes
- **F15** (major, segment 105): «Predicción de los billetes, no respaldada» can imply that P09 tested and failed to support a claim about banknotes, rather than a prediction about Bitcoin based on banknotes.  
  Proposed fix: P09 (predicción sobre Bitcoin basada en el patrón de los billetes, no respaldada, signos opuestos)
- **F16** (critical, segment 108): «Stock reconstruido contando cada salida» describes counting outputs, which can be read as reconstructing only the number of coins. The English says the stock was reconstructed from all created and spent outputs, without reducing that operation to a count.  
  Proposed fix: Stock reconstruido a partir de todas las salidas creadas y gastadas del bloque 0 al 979 414 (9 de diciembre de 2026)
- **F17** (major, segment 129): «Las monedas que se vuelven a gastar rápido» suggests that the same transaction output can be spent again. The limitation concerns bitcoin moving again through a new output, not an output being spent twice.  
  Proposed fix: Las monedas creadas y gastadas el mismo día suman al gasto, pero nunca a las existencias de fin de día. Eso eleva la tasa de gasto cuando el bitcoin vuelve a moverse rápidamente.
- **F18** (major, segment 133): «La blockchain pública» introduces the English loanword at the first occurrence of “blockchain” instead of using the glossary’s first-use term «cadena de bloques».  
  Proposed fix: <b>Fuente:</b> la cadena de bloques pública de Bitcoin, leída desde un nodo completo con Bitcoin Core (versión 31.1), todos los bloques del 0 al 979 414 (9 de diciembre de 2026). No se usa ningún proveedor de datos para los datos de la cadena, y las pruebas no necesitan precio: las franjas están en sats (un sat es la cienmillonésima parte de un bitcoin).
- **F19** (major, segment 142): «Con qué frecuencia se gasta cada uno» makes a size sound like the thing spent. The heading also uses «monedas» without naming bitcoin.  
  Proposed fix: Cómo medimos la frecuencia de gasto de las monedas de bitcoin según su tamaño
- **F20** (critical, segment 205): «Se lee de abajo arriba» sounds like a direction for reading a chart and leaves out how the fitted ratio is obtained: it compares the fitted values at the two ends of the size range.  
  Proposed fix: El estadístico de la prueba es el cociente ajustado: se ajusta una recta al logaritmo natural de la rotación en función del número de franja (de 1 a 8) y se divide la rotación estimada para la franja más grande entre la estimada para la más pequeña.
- **F21** (major, segment 231): «Las monedas que se vuelven a gastar en el plazo de un día» suggests that the same output can be spent twice. The timing issue is that the bitcoin moves again within a day.  
  Proposed fix: cuando el bitcoin vuelve a moverse en el plazo de un día, la cota superior del stock supera todo el stock de las monedas de 100 BTC o más
- **F22** (major, segment 234): «Las monedas creadas y vueltas a gastar» suggests a repeat spend of the same outputs. The accounting artifact applies to outputs created and spent within the same block interval.  
  Proposed fix: las monedas creadas y gastadas dentro del mismo intervalo parecen permanecer en el stock hasta alrededor de una semana
- **F23** (major, segment 239): «La predicción de los billetes» can be read as a prediction about banknotes, obscuring that the observed Bitcoin results ran opposite to a prediction drawn from the banknote pattern.  
  Proposed fix: lo contrario de lo que predecía para Bitcoin el patrón observado en los billetes
- **F24** (critical, segment 273): «A gastarse unas dos veces» can refer to two spends in total rather than a rate of about two per year.  
  Proposed fix: La tasa de gasto de las monedas más pequeñas, de 1000 a 10 000 sats, pasó de menos de una vez al año a unas dos veces al año.
- **F25** (major, segment 276): «Simple de varias entradas» makes «simple, multi-input» unambiguously one transaction type. The English list can instead enumerate “simple” and “multi-input” separately. The distinction matters because these are the categories used to standardize the measure.  
  Proposed fix: Si el protocolo enumera dos categorías, use «simple de una entrada, es decir, una entrada y una o dos salidas; simple, de varias entradas, pagos por lotes, consolidación, inscripción y otras». Si el protocolo enumera una sola categoría combinada, mantenga «simple de varias entradas» y aclárelo en el original aprobado.
- **F26** (major, segment 291): «Monedas de tamaño medio que se mantienen» does not clearly say that the bitcoin remains unspent in those coins, which is the proposed alternative explanation.  
  Proposed fix: O puede que una mayor cantidad de bitcoin haya quedado en monedas de tamaño medio sin gastarse, sin que nadie haya cambiado la frecuencia con que gasta.
- **F27** (major, segment 342): «La frecuencia de gasto es aproximadamente el mismo múltiplo mayor» makes the reading rule hard to follow. The English says successive shades represent an approximately constant multiplication factor.  
  Proposed fix: Con cada paso a un tono más oscuro, la frecuencia de gasto se multiplica por un factor aproximadamente constante.
- **F28** (critical, segment 380): «Es difícil precisar cuánto bitcoin contenían» can suggest that the amounts in the outputs are unknown. The limitation is on reconstructing how much bitcoin those coins contributed to the stock over time when the bitcoin moved again within hours.  
  Proposed fix: Los registros fechados por semana y por mes dificultan determinar cuánto bitcoin aportaban esas monedas a las existencias en cada momento, porque parte de ese bitcoin volvía a moverse en cuestión de horas.
- **F29** (major, segment 394): «Entre la mayor y la menor» leaves the objects of comparison unnamed in the chart text. It could refer to the highest and lowest rates or periods, rather than to the largest and smallest coin sizes.  
  Proposed fix: Brecha entre las monedas de bitcoin más grandes y las más pequeñas, estimada con los ocho tamaños: 54, 38 y luego 6.5 veces.
- **F30** (major, segment 405): «Cada paso de la escala multiplica» is an incomplete calque that does not tell the reader how to read the scale.  
  Proposed fix: Cada paso de la escala representa una multiplicación, no una suma fija.
- **F31** (major, segment 422): «Cada paso de la escala multiplica» does not explain what the listed scale values illustrate.  
  Proposed fix: Los pasos de la escala son multiplicativos, no aditivos: 1, 3, 10, 30, 100.
- **F32** (critical, segment 425): «A lo largo de toda su historia» makes the scope explicitly exhaustive. The English says “across its history,” and the study reports results for specified periods, not for every year of Bitcoin’s existence.  
  Proposed fix: Eso se refiere a los tenedores, no al tamaño de las monedas; nuestro estudio analiza el tamaño de las monedas en distintos periodos de la historia de Bitcoin.
- **F33** (major, segment 426): «El registro no muestra de cuál de las dos se trata» leaves the two alternatives unclear, making the main limitation easy to miss.  
  Proposed fix: En Bitcoin, el registro no permite distinguir las monedas que se guardan como ahorro de las que se usan para pagar, y el vínculo entre el tamaño y el gasto ha cambiado con el tiempo.
- **F34** (major, segment 437): «Protocolo y pruebas» can be read as a link to the protocol and statistical tests. Here “proofs” refers to evidence for the timestamps.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#protocol">Protocolo y pruebas de sellado temporal</a> · <a href="/methods/timestamps/">Registro de sellos de tiempo</a>
- **F35** (major, segment 459): «H1 y H2 no respaldadas, en sentido opuesto» does not say what was opposite to what. The observed results went in the direction opposite to the predictions.  
  Proposed fix: Hecho (10 de diciembre de 2026): comprobación del stock superada; H1 y H2 no respaldadas, con resultados en el sentido opuesto al previsto.

## Could not verify

- Whether “simple, multi-input” in segment 276 names one transaction type or two; the protocol’s category list was not supplied.
- The exact Spanish headings and labels on linked pages not included in the segments, or the placement of titles, subtitles and captions in the rendered charts.

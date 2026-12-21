# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c556bc64d6ff9318bf3bc6c298e0f9ea71739bab8f7b5921373c5ddc32429c65`; 49199 tokens in, 13776 out; about $0.12.

## Verdict

Only after the fixes below. The translation sometimes makes a difference in movement frequency sound like a difference in speed, volume, or expenditure. It also obscures some distinctions that matter to the findings: coin-size bands versus individual coins, fitted versus directly observed ratios, and the amount moved versus the amount remaining in the balance.

## Findings

- **F1** (critical, segment 1): «Se mueven más» can mean that more bitcoin moves, rather than that the coins move more often. The title also omits the fixed standalone wording «monedas de bitcoin».  
  Proposed fix: Las monedas grandes de bitcoin se mueven más a menudo, pero la brecha se ha reducido
- **F2** (critical, segment 2): «Cuánto se mueve» asks how much moves, not how often. «Las grandes rotaron mucho más» leaves the same ambiguity in the answer.  
  Proposed fix: ¿Predice el tamaño de una moneda de bitcoin con qué frecuencia se mueve? Entre 2014 y 2025, las monedas grandes se movieron con mucha más frecuencia que las pequeñas, pero la brecha pasó de unas 54 veces a 6.5 veces en 2023–25.
- **F3** (major, segment 4): «En Bitcoin, las monedas grandes se mueven más rápido» can read as a claim about how long transfers take. The heading also does not use the fixed title term «monedas de bitcoin».  
  Proposed fix: Las monedas grandes de bitcoin se mueven más a menudo, pero la brecha se ha reducido
- **F4** (major, segment 5): «El tamaño de un billete» and «billetes grandes de euro» suggest physical dimensions. The savings comparison is about face value.  
  Proposed fix: Con el efectivo, el valor nominal de un billete es una pista. El <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Banco Central Europeo</a> ha estimado que en 2019 era común guardar como ahorro los billetes en euros de mayor denominación. ¿Ocurre lo mismo con bitcoin?
- **F5** (major, segment 6): «No está en un solo bloque» introduces the Bitcoin concept of a block where the English contrasts a single lump with separate pieces.  
  Proposed fix: El bitcoin no está reunido en una sola pieza. Está repartido en piezas separadas, cada una creada por una transacción y consumida entera por otra posterior.
- **F6** (major, segment 7): «Los billetes grandes» carries forward the misleading comparison with physically larger banknotes rather than higher denominations.  
  Proposed fix: ¿Las monedas grandes se quedan quietas, como los billetes de mayor denominación que a menudo se guardan como ahorro?
- **F7** (critical, segment 14): Immediately after «las monedas más pequeñas que contamos», «las más pequeñas se dejaron fuera» can say that the same group was excluded. The exclusion applies to coins smaller than those counted.  
  Proposed fix: las monedas más pequeñas que contamos, de menos de 0.0001 bitcoin cada una (se dejaron fuera las de importe aún menor)
- **F8** (critical, segment 15): «54 veces más a menudo» can be read as an increase of 54 times rather than a ratio of 54 to 1. «La más grande con la más pequeña» points to two individual coins rather than two size groups.  
  Proposed fix: <b>La diferencia se redujo.</b> Clasificamos las monedas en ocho grupos por tamaño. Al tener en cuenta los ocho grupos, la frecuencia con que se gastó el bitcoin en las monedas más grandes fue unas 54 veces la de las más pequeñas en 2014–19 y unas 6.5 veces en 2023–25. Lo que muestran los años intermedios, 2020–22, depende de cómo se mida la brecha. Con los ocho grupos, la brecha ya era menor. Al comparar solo el grupo de mayor tamaño con el de menor tamaño, la brecha alcanzó su máximo.
- **F9** (major, segment 23): «El tamaño de un billete se fija cuando se imprime» points to physical dimensions, and «el cambio que vuelve» omits the required first-use gloss distinguishing change from a variation.  
  Proposed fix: El valor nominal de un billete se fija cuando se imprime. El tamaño de una moneda es el importe que crea una transacción: un pago o el cambio (vuelto) que recibe el remitente.
- **F10** (critical, segment 24): «Se mueven mucho más» does not identify frequency, and «pero menos desde 2022» can read as saying that large coins moved less, without saying that the gap narrowed.  
  Proposed fix: Las monedas grandes de bitcoin se mueven mucho más a menudo que las pequeñas, pero la brecha se redujo después de 2022
- **F11** (major, segment 26): In standalone alt text, «gasto de monedas» suggests expenditure and «rotación anual» does not tell a general reader what the dots measure.  
  Proposed fix: Movimiento de monedas de bitcoin por tamaño: gráfico de puntos que muestra cuántas veces al año se movió el bitcoin de cada grupo de tamaño, en tres periodos. Los puntos de todos los tamaños quedan mucho más juntos en 2023–25.
- **F12** (major, segment 36): In standalone alt text, «gasto de monedas» suggests expenditure and «rotación anual» does not tell a general reader what the dots measure.  
  Proposed fix: Movimiento de monedas de bitcoin por tamaño: gráfico de puntos que muestra cuántas veces al año se movió el bitcoin de cada grupo de tamaño, en tres periodos. Los puntos de todos los tamaños quedan mucho más juntos en 2023–25.
- **F13** (major, segment 46): «Los ocho tamaños quedan mucho más juntos» can suggest that coin sizes themselves converged. «Ajustada entre los ocho tamaños» does not clearly say that the ratio was estimated using all eight groups.  
  Proposed fix: <b>Cómo leer esto:</b> en 2023–25 (los puntos más marcados), las tasas de los ocho grupos de tamaño quedan mucho más juntas que antes. Cada fila representa un tamaño y cada punto, un periodo. Cuanto más a la derecha, más a menudo se gastó el bitcoin en comparación con la cantidad contenida en ese grupo. Con un ajuste que incluyó los ocho grupos, la brecha pasó de unas 54 veces en 2014–19 a 6.5 veces en 2023–25.
- **F14** (major, segment 49): «1k–10k sats» is the first use of «sats» on the page, but the unit is not explained until segment 206. Readers need the gloss to place the first two size bands.  
  Proposed fix: 1k–10k sats (un sat es la cienmillonésima parte de un bitcoin)
- **F15** (major, segment 57): «Valor guardado» can suggest savings. The label refers to the bitcoin contained in the coins, regardless of anyone's purpose.  
  Proposed fix: Veces al año que se gastó el bitcoin contenido en las monedas de cada tamaño.
- **F16** (critical, segment 60): «Los tamaños de moneda se acercaron entre sí» says the sizes converged. The finding concerns how often the bitcoin in each size group moved.  
  Proposed fix: Después de 2022 se acercaron las tasas de movimiento de los distintos grupos de tamaño, y no solo las de los grupos de mayor tamaño. Pasaron tres cosas a la vez.
- **F17** (major, segment 61): «Se hicieron más lentas» suggests speed rather than frequency, and «entre una quinta y una tercera parte de las veces ... que» obscures which period supplies the baseline.  
  Proposed fix: Las monedas de 0.01 a 1 bitcoin se gastaron menos a menudo. En 2023–25 se gastaron con una frecuencia de entre una quinta y una tercera parte de la observada en 2014–19.
- **F18** (major, segment 62): «Se aceleraron» suggests speed, and «a unas dos» leaves the unit implicit at the end of a statement of the finding.  
  Proposed fix: Las monedas más pequeñas se gastaron más a menudo: pasaron de menos de una vez al año a unas dos veces al año.
- **F19** (major, segment 63): «Se hicieron más lentas» suggests that movement took longer. The values are annual frequencies, not speeds.  
  Proposed fix: Las más grandes también se gastaron menos a menudo. La frecuencia para las monedas de 100 bitcoin o más pasó de 44 veces al año en 2014–19 y 74 en 2020–22 a 17 veces al año.
- **F20** (critical, segment 64): «Por cantidades muy distintas» can refer to amounts of bitcoin. The difference that varied was between the two groups' rates.  
  Proposed fix: En todos los periodos, las monedas más grandes se gastaron más a menudo que las más pequeñas, pero la diferencia de frecuencia varió mucho de un periodo a otro.
- **F21** (major, segment 67): «Gasto de monedas» suggests expenditure, «gráfico de piruletas» is opaque on its own, and «que se reservó» does not clearly identify the 2026 data as what was held out.  
  Proposed fix: Movimiento de monedas de bitcoin de 100 BTC o más: gráfico de líneas con un punto en el extremo que indica la frecuencia anual de movimiento del bitcoin de ese grupo. Fue de 43.7 veces en 2014-19, 74.4 en 2020-22, 16.8 en 2023-25 y 18.0 en 2026 hasta el 8 de diciembre. Los datos de 2026 se reservaron hasta la prueba.
- **F22** (major, segment 70): «Gasto de monedas» suggests expenditure, «gráfico de piruletas» is opaque on its own, and «que se reservó» does not clearly identify the 2026 data as what was held out.  
  Proposed fix: Movimiento de monedas de bitcoin de 100 BTC o más: gráfico de líneas con un punto en el extremo que indica la frecuencia anual de movimiento del bitcoin de ese grupo. Fue de 43.7 veces en 2014-19, 74.4 en 2020-22, 16.8 en 2023-25 y 18.0 en 2026 hasta el 8 de diciembre. Los datos de 2026 se reservaron hasta la prueba.
- **F23** (major, segment 76): «Veces al año que se gastaron las monedas» can be read as a count of individual spends, and «cantidad guardada» can read as savings. The table reports aggregate bitcoin moved relative to the bitcoin in that size group.  
  Proposed fix: Veces al año que se gastó el bitcoin contenido en las monedas de 100 BTC o más, en relación con la cantidad de bitcoin contenida en ese grupo
- **F24** (major, segment 79): «2026 hasta el 8 de diciembre es coherente con 2023–25» compares calendar periods without naming the rates and departs from the fixed evidentiary wording «compatible con».  
  Proposed fix: Para las monedas de 100 bitcoin o más, la tasa de 2026 hasta el 8 de diciembre es compatible con la de 2023–25. Un año sin terminar no puede mostrar que el patrón se haya mantenido.
- **F25** (major, segment 81): «Monedas de tamaño medio que se mantienen» sounds like coins being maintained. The proposed explanation is an increase in the bitcoin remaining in the balance of those size groups.  
  Proposed fix: O puede que más bitcoin haya quedado en el saldo de los grupos de tamaño intermedio, sin que nadie haya cambiado la frecuencia con que gasta.
- **F26** (major, segment 82): «Dividimos el cambio de cada tamaño entre dos años concretos» can say that the change was apportioned between two years. The two years define the comparison; the split is between two components.  
  Proposed fix: Para cada grupo de tamaño, desglosamos el cambio entre dos años concretos, 2016 y 2025, en dos componentes: el bitcoin gastado y el bitcoin contenido en el grupo.
- **F27** (major, segment 85): «Bandas de tamaño» assigns a different technical label to the groups that the definitions, tables and results call «franjas», making it unclear whether they are the same groups.  
  Proposed fix: Hicimos lo mismo con los ocho grupos, que llamamos franjas de tamaño.
- **F28** (critical, segment 87): «Lo que no podemos saber» reads as an inability to know in principle. The English heading introduces what the study cannot determine.  
  Proposed fix: Lo que no podemos determinar
- **F29** (major, segment 89): «Quién tiene una banda de tamaño ni por qué se mueve» makes the size band itself something that a person holds and that moves.  
  Proposed fix: No podemos determinar quién tiene las monedas de cada franja de tamaño ni por qué se mueven, y no intentamos identificar a nadie.
- **F30** (major, segment 91): The first use of «cadena» appears inside the Lightning gloss but is itself unexplained. «Segundas capas» also leaves the relationship between that network and Bitcoin unclear.  
  Proposed fix: Los pagos en redes de segunda capa como la Lightning Network (una red de pagos que opera fuera de la cadena de bloques de Bitcoin) no aparecen en absoluto.
- **F31** (major, segment 96): «Se aceleraron» can make the question sound like one about transaction speed, not the measured increase in frequency.  
  Proposed fix: ¿Se movieron más a menudo las monedas más pequeñas después de 2022 porque las condiciones de las comisiones facilitaron que se movieran, o por la forma en que se crearon?
- **F32** (major, segment 99): In «salida de transacción no gastada», «no gastada» appears to modify «transacción». It is the output that is unspent.  
  Proposed fix: (Técnicamente, una «salida no gastada de una transacción».)
- **F33** (major, segment 105): «La frecuencia con que se gastó ese grupo» makes the group itself the thing spent. The counterfactual concerns the annual movement rate for the bitcoin in that group.  
  Proposed fix: Pero excluirlas reduciría como máximo en un 47 % la tasa con que se gastó el bitcoin de ese grupo, por debajo del umbral de la mitad que fijamos.
- **F34** (critical, segment 125): «Recuentos y valores diarios de las salidas creadas y gastadas» can read as tabulating only outputs that meet both conditions. The method tabulates creations and spends separately and obtains stock by subtracting the latter from the former.  
  Proposed fix: A partir del segundo escaneo completo de la cadena (bloques 0 a 979 414), se tabulan por separado los recuentos y valores diarios de las salidas creadas y los de las salidas gastadas, por franja de tamaño (b1 1000–9999 sats … b8 100 BTC o más). El stock de cada franja es lo acumulado desde el bloque génesis: lo creado menos lo gastado.
- **F35** (major, segment 127): «2026 coherente con 2023–25» does not use the fixed evidentiary wording «compatible con» and leaves the reader to infer what was compared.  
  Proposed fix: tasa de 2026 compatible con la de 2023–25
- **F36** (major, segment 128): «Una “barra”» reads as a literal bar and does not match the decision threshold called «listón» elsewhere. This sentence defines the criterion used to judge effects.  
  Proposed fix: Un «umbral» es la magnitud que debía alcanzar un efecto para contar.
- **F37** (major, segment 129): «Su propia barra» obscures that each hypothesis was judged against a separate, pre-set threshold.  
  Proposed fix: Cada hipótesis se evaluó con su propio umbral, fijado de antemano.
- **F38** (critical, segment 130): «Cada salida creada y gastada» can imply the stock was rebuilt only from outputs that had already been spent, omitting outputs that were created but remained unspent.  
  Proposed fix: Stock reconstruido contabilizando todas las creaciones y todos los gastos de salidas del bloque 0 al 979 414 (9 de diciembre de 2026)
- **F39** (major, segment 171): «Una recta que pasa por el ln de la rotación de las ocho franjas» suggests that the line passes through all eight observations, rather than being fitted to them. «Probado» can also read as proven rather than used in the test.  
  Proposed fix: El estadístico de la prueba es el cociente estimado mediante una recta ajustada al logaritmo natural de la rotación de las ocho franjas, numeradas de 1 a 8, para comparar los dos extremos del ajuste.
- **F40** (major, segment 177): «Razón ajustada (... probada)» can read as saying the ratio was proven. The label identifies which statistic the test used.  
  Proposed fix: Cociente estimado con las ocho franjas (estadístico de la prueba)
- **F41** (major, segment 178): «Una recta que pasa por las ocho» again suggests exact interpolation. The explanation depends on a fit across all eight bands that can flatten even as the largest band's observed rate rises.  
  Proposed fix: por eso la recta ajustada a las ocho franjas tiene una pendiente menor aunque su extremo superior quede más alto
- **F42** (major, segment 198): «Reconstruida ... la cota más favorable» says only the favorable bound was rebuilt. The English reports both bounds on the same end-of-day basis.  
  Proposed fix: Al reconstruir ambas cotas con la misma base de saldos al cierre de cada día, la más favorable da una reducción de como máximo el 47.2 % (veredicto sin cambios); la otra sigue sin dar un límite finito.
- **F43** (major, segment 204): «Incluida la coinbase» is the first occurrence of this loanword and gives readers no way to identify the transaction being included.  
  Proposed fix: de cualquier transacción, incluida la transacción coinbase (la que asigna la recompensa del bloque, incluidas las comisiones)
- **F44** (critical, segment 208): «Las que crean el bitcoin nuevo de cada bloque» adds a misleading restriction to «salidas coinbase»: these outputs can also include fees, not just newly issued bitcoin.  
  Proposed fix: Se incluyen las salidas de las transacciones coinbase.
- **F45** (major, segment 210): «Comprobación de construcción» does not say what is being constructed, so the name of the method is unclear.  
  Proposed fix: la comprobación del efecto de la estructura de las transacciones
- **F46** (major, segment 211): «Comprobación de construcción» obscures which test's frozen results are published.  
  Proposed fix: los resultados congelados de la comprobación del efecto de la estructura de las transacciones y de la prueba por periodos
- **F47** (major, segment 213): «Comprobación de construcción» obscures which result cannot be rebuilt from the published files.  
  Proposed fix: los agregados mensuales en que se basa la comprobación del efecto de la estructura de las transacciones y los registros de toda la cadena que se usaron para calcular las cotas
- **F48** (critical, segment 217): «La emisión en el bloque 979 414» can mean the issuance in that single block. The check uses all bitcoin issued by that height.  
  Proposed fix: T0: stock reconstruido entre el 99.9 % y el 100 % de todo el bitcoin emitido hasta el bloque 979 414
- **F49** (major, segment 249): «Comprobación de construcción» leaves the subject of the named check unspecified.  
  Proposed fix: Comprobación del efecto de la estructura de las transacciones
- **F50** (major, segment 264): «El gradiente sobrevive a la construcción» obscures the pre-set outcome class. The gradient remains after adjusting for how transactions are built.  
  Proposed fix: Clase de resultado fijada de antemano: <b>el gradiente persiste tras ajustar por la estructura de las transacciones</b>.
- **F51** (major, segment 265): «Se gasta cada uno» can imply repeated spends of individual coins or that sizes themselves are spent. This heading introduces an aggregate rate by size.  
  Proposed fix: Cómo medimos con qué frecuencia se gastan las monedas de bitcoin de cada tamaño
- **F52** (major, segment 266): «El cambio vuelve al remitente» makes the return of change unconditional, whereas «any change» means only if there is change.  
  Proposed fix: Cada moneda la crea una transacción y la consume entera otra posterior; si hay cambio, vuelve al remitente como una moneda nueva.
- **F53** (critical, segment 267): «La franja gastó diez veces su saldo» makes the size band a spender. The definition compares aggregate bitcoin moved with the average balance for that band.  
  Proposed fix: Medimos con qué frecuencia se gasta el bitcoin de cada franja de tamaño en relación con la cantidad contenida en ella. Dividimos el bitcoin gastado de esa franja en un año entre el bitcoin que contenía en un día promedio. Los investigadores lo llaman <b><dfn>rotación</dfn></b>. Una rotación de 10 significa que en un año se gastó un importe equivalente a diez veces el saldo medio de la franja.
- **F54** (major, segment 273): «Las celdas más oscuras son más rápidas» does not explain the encoding: darker cells represent more frequent movement. «Gasto de monedas» also suggests expenditure when this alt text is read alone.  
  Proposed fix: Mapa de calor de la frecuencia anual con que se movió el bitcoin en ocho grupos de tamaño de moneda, de 2014 a 2025 y en 2026 hasta el 8 de diciembre (tasa anualizada). Cuanto más oscura la celda, mayor la frecuencia. El grupo de 100 BTC o más tuvo la frecuencia más alta en 8 de los 12 años completos y nunca quedó por debajo del tercer puesto. Desde 2020 se aclaran las celdas de los tamaños intermedios (0.01 a 1 BTC) y se oscurecen un poco las de los tamaños más pequeños. El grupo de 100 BTC o más alcanzó un máximo de 106.8 veces al año en 2022 y registró entre 12.7 y 19.1 desde 2023.
- **F55** (major, segment 283): «Las celdas más oscuras son más rápidas» does not explain the encoding: darker cells represent more frequent movement. «Gasto de monedas» also suggests expenditure when this alt text is read alone.  
  Proposed fix: Mapa de calor de la frecuencia anual con que se movió el bitcoin en ocho grupos de tamaño de moneda, de 2014 a 2025 y en 2026 hasta el 8 de diciembre (tasa anualizada). Cuanto más oscura la celda, mayor la frecuencia. El grupo de 100 BTC o más tuvo la frecuencia más alta en 8 de los 12 años completos y nunca quedó por debajo del tercer puesto. Desde 2020 se aclaran las celdas de los tamaños intermedios (0.01 a 1 BTC) y se oscurecen un poco las de los tamaños más pequeños. El grupo de 100 BTC o más alcanzó un máximo de 106.8 veces al año en 2022 y registró entre 12.7 y 19.1 desde 2023.
- **F56** (major, segment 293): «El mismo múltiplo de rapidez» does not explain the chart scale in intelligible Spanish and suggests speed rather than frequency.  
  Proposed fix: Al pasar a un tono más oscuro, la frecuencia se multiplica aproximadamente por el mismo factor.
- **F57** (major, segment 305): «Valor guardado» can suggest savings. This label refers to the bitcoin contained in each coin-size group.  
  Proposed fix: Veces al año que se gastó el bitcoin contenido en las monedas de cada tamaño.
- **F58** (critical, segment 313): «Las monedas ... hicieron más de la mitad del gasto» makes the coins do the spending and leaves unclear whether the share is of bitcoin value or of spending events.  
  Proposed fix: En 2020–22, más de la mitad del bitcoin gastado de monedas de 100 BTC o más procedió de monedas de 10 000 BTC o más
- **F59** (critical, segment 314): «Parte del gasto de monedas» leaves the percentage's denominator unclear. It is a share of the bitcoin moved, not of coins or spends counted.  
  Proposed fix: Las monedas son piezas de bitcoin, no personas. Proporción del bitcoin gastado de monedas de 100 BTC o más que procedió de monedas de 10 000 BTC o más
- **F60** (critical, segment 315): «Parte de todo el gasto de las monedas» lets a standalone reader understand the percentages as shares of spending events or expenditure rather than shares of the bitcoin moved.  
  Proposed fix: Gráfico de columnas: proporción del bitcoin gastado de monedas de 100 BTC o más que procedió de monedas de 10 000 BTC o más: 5 % en 2014-19, 54 % en 2020-22 y 14 % en 2023-25. Edad media de las monedas de 10 000 BTC o más al gastarse: 31 días, 0.7 días y 19 días, respectivamente.
- **F61** (critical, segment 320): «Parte de todo el gasto de las monedas» lets a standalone reader understand the percentages as shares of spending events or expenditure rather than shares of the bitcoin moved.  
  Proposed fix: Gráfico de columnas: proporción del bitcoin gastado de monedas de 100 BTC o más que procedió de monedas de 10 000 BTC o más: 5 % en 2014-19, 54 % en 2020-22 y 14 % en 2023-25. Edad media de las monedas de 10 000 BTC o más al gastarse: 31 días, 0.7 días y 19 días, respectivamente.
- **F62** (critical, segment 328): «Proporción del gasto» does not tell table readers that the share is calculated from the amount of bitcoin, not a count of spends.  
  Proposed fix: Proporción del bitcoin gastado de monedas de 100 BTC o más que procedió de monedas de 10 000 BTC o más
- **F63** (critical, segment 334): «Su gasto», «su propio saldo» and «aportaron más de la mitad del gasto» make coins sound like spenders with their own balances. They also obscure the contrast between a share of the bitcoin moved and a change in the rate after removing the large coins from both numerator and denominator.  
  Proposed fix: Si se excluyen tanto el bitcoin gastado de esas monedas como el que contenían mientras no se habían gastado, la tasa de gasto de las monedas de 100 BTC o más en 2020–22 cae como máximo un 47 %, de 74 a no menos de 39. Habíamos fijado una reducción de la mitad o más como umbral para decir que el periodo activo dependió de ellas. No se alcanza ese umbral. Nuestros registros tampoco permiten establecer un límite inferior para la reducción. Cuando hay monedas que se vuelven a gastar en cuestión de horas, es difícil precisar cuánto bitcoin contenía ese grupo a partir de registros fechados por semana y por mes. Así que de esas monedas procedió más de la mitad del bitcoin gastado, pero los datos no permiten establecer que expliquen al menos la mitad de la tasa de gasto de ese periodo.
- **F64** (critical, segment 337): «A velocidades más cercanas» makes the standalone title sound like a result about how long transfers took. The chart compares movement frequencies.  
  Proposed fix: Las monedas grandes y pequeñas de bitcoin se movieron con frecuencias más parecidas en 2023–25
- **F65** (critical, segment 339): «La más alta y la más baja» can refer to the highest and lowest observed rates. The reported gap is the fitted comparison between the largest and smallest coin sizes, based on all eight sizes. «Van 43.7...» also leaves the numbers without a clear unit.  
  Proposed fix: Gráfico de pendientes de la frecuencia de movimiento de las monedas de bitcoin por tamaño, en tres periodos y en escala logarítmica. Para las monedas de 100 BTC o más, las tasas fueron 43.7, 74.4 y 16.8 veces al año; para las más pequeñas, 0.66, 0.65 y 1.95. Las líneas se acercan en 2023-25: al estimar la brecha entre las monedas más grandes y las más pequeñas con los ocho tamaños, el resultado fue de 54 veces, 38 veces y, por último, 6.5 veces.
- **F66** (major, segment 348): «Ajustada entre los ocho tamaños» does not clearly distinguish estimating the ratio from all eight groups from comparing just the two endpoint groups.  
  Proposed fix: Brecha entre las monedas más grandes y las más pequeñas, estimada a partir de los ocho tamaños: 54, 38 y luego 6.5 veces.
- **F67** (critical, segment 349): «La más alta y la más baja» can refer to the highest and lowest observed rates. The reported gap is the fitted comparison between the largest and smallest coin sizes, based on all eight sizes. «Van 43.7...» also leaves the numbers without a clear unit.  
  Proposed fix: Gráfico de pendientes de la frecuencia de movimiento de las monedas de bitcoin por tamaño, en tres periodos y en escala logarítmica. Para las monedas de 100 BTC o más, las tasas fueron 43.7, 74.4 y 16.8 veces al año; para las más pequeñas, 0.66, 0.65 y 1.95. Las líneas se acercan en 2023-25: al estimar la brecha entre las monedas más grandes y las más pequeñas con los ocho tamaños, el resultado fue de 54 veces, 38 veces y, por último, 6.5 veces.
- **F68** (major, segment 359): «Los tamaños se comportan de forma más parecida» does not explain what converges, and «cada paso de la escala multiplica» does not tell the reader what is multiplied.  
  Proposed fix: Cuando las líneas se acercan, las frecuencias de movimiento de esos grupos se parecen más. Cada paso en la escala multiplica la frecuencia por un factor.
- **F69** (major, segment 370): «Valor guardado» can suggest savings. This label refers to the bitcoin contained in each coin-size group.  
  Proposed fix: Veces al año que se gastó el bitcoin contenido en las monedas de cada tamaño.
- **F70** (major, segment 372): «Saldo guardado» and especially «la cantidad que guardaban» confuse observed bitcoin balances with saving, making the smallest coins the agents that do the saving.  
  Proposed fix: Use «saldo de bitcoin» instead of «saldo guardado», and replace the sentence about the smallest coins with: «Las monedas más pequeñas se movieron más a menudo porque la cantidad de bitcoin gastada de esa franja creció más rápido que la cantidad de bitcoin contenida en ella».
- **F71** (major, segment 376): «Ese tamaño cambió mucho» describes a change in coin size; the distance between dots shows a change in the movement rate for the same size.  
  Proposed fix: Cada fila representa un tamaño de moneda y cada punto indica con qué frecuencia se gastó el bitcoin de ese tamaño en un periodo. Si los puntos de una fila están muy separados, la frecuencia cambió mucho entre periodos.
- **F72** (major, segment 379): «Monedas de tamaño medio que se mantienen» sounds like coins being maintained. The proposed explanation concerns bitcoin remaining in the balance of those size groups.  
  Proposed fix: O puede que más bitcoin haya quedado en el saldo de los grupos de tamaño intermedio, sin que nadie haya cambiado la frecuencia con que gasta.
- **F73** (major, segment 380): «Agrupación de varios envíos» does not use the fixed term «pagos por lotes», which distinguishes this mechanism from consolidation. «Cantidad guardada» can also suggest savings instead of the balance measured.  
  Proposed fix: También podrían influir la configuración predeterminada de las billeteras para seleccionar monedas y generar cambio, los pagos por lotes, la consolidación (fusionar muchas monedas pequeñas en una) y las variaciones de precio que desplazan importes entre franjas fijas en bitcoin. Algunos de estos factores cambian la cantidad gastada, otros el saldo de bitcoin y otros ambos; ninguno se pone a prueba aquí.
- **F74** (major, segment 386): «Comprobación de construcción» leaves unclear what was tested; this row is specifically about adjusting for transaction structure when comparing age at spending.  
  Proposed fix: Se puso a prueba para la edad al gastarse (comprobación del efecto de la estructura de las transacciones): la brecha se reduce de 13.9 a 4.78 veces, pero no desaparece
- **F75** (major, segment 390): «El gasto de las monedas más grandes» can suggest expenditure by the coins. The table identifies the flow of bitcoin out of that size group as the quantity that would change.  
  Proposed fix: La cantidad de bitcoin gastada de la franja de las monedas más grandes
- **F76** (major, segment 393): «El gasto de las monedas más pequeñas» can suggest expenditure by the coins. The table identifies the flow of bitcoin out of that size group as the quantity that would change.  
  Proposed fix: La cantidad de bitcoin gastada de la franja de las monedas más pequeñas
- **F77** (major, segment 405): «Billetes grandes» suggests physical dimensions, while «el registro no muestra cuál es el caso de una moneda» leaves the main limitation implicit. The comparison concerns denomination, and the record does not distinguish saving from use for payments.  
  Proposed fix: En el caso de los billetes en euros, el <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Banco Central Europeo</a> ha estimado que era común guardar como ahorro los billetes de mayor denominación. En Bitcoin, el registro no permite distinguir si una moneda se usa para ahorrar o para pagar, y la relación entre el tamaño y la frecuencia con que se gasta ha cambiado con el tiempo.
- **F78** (major, segment 413): «Cada tamaño de moneda, en relación con lo que guarda» makes the size group an agent that saves. The measurement uses the bitcoin contained in the group as its denominator.  
  Proposed fix: no encontramos ninguna medición de la frecuencia con que se gasta el bitcoin de cada franja de tamaño, en relación con la cantidad de bitcoin contenida en esa franja, a lo largo de la historia de Bitcoin
- **F79** (critical, segment 416): «Agentes identificados mediante agrupamiento» suggests that clustering identified actual agents. The cited finding is about agents inferred through clustering, not verified identities.  
  Proposed fix: <a href="https://arxiv.org/abs/2201.13416">Campajola, D'Errico and Tessone</a> encontraron en otras cuatro cadenas de bloques que los agentes inferidos mediante agrupamiento que tenían mayores tenencias presentaban una mayor velocidad de circulación.
- **F80** (major, segment 425): «Comprobación de construcción» obscures the identity of one of the three protocols in the publication record.  
  Proposed fix: la comprobación del efecto de la estructura de las transacciones (P009b)
- **F81** (major, segment 426): «Comprobación de construcción» obscures which protocol the separate claims about the internal commit and the timestamp apply to.  
  Proposed fix: La comprobación del efecto de la estructura de las transacciones se congeló mediante un commit interno antes de recopilar sus datos y se selló en el tiempo antes de abrir su resultado.
- **F82** (major, segment 432): «Comprobación de construcción» obscures which test was frozen and timestamped.  
  Proposed fix: Comprobación del efecto de la estructura de las transacciones congelada mediante un commit (un registro interno) antes de recopilar sus datos de confirmación, y sellada en el tiempo en Bitcoin mientras la ejecución aún recopilaba datos, antes de abrir su resultado; ejecutada una vez
- **F83** (major, segment 433): «El gradiente sobrevive a la construcción» does not convey the recorded result: the gradient persisted after the transaction-structure adjustment.  
  Proposed fix: Hecho (12 de diciembre de 2026): el gradiente persiste tras ajustar por la estructura de las transacciones

## Could not verify

- The exact approved Spanish wording of titles or labels on linked pages outside the supplied segments, including the related study and the measures page.
- Whether the rendered charts include labels or text not present in these segments, and which chart elements are reused separately.

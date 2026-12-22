# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `79c43f212837d67927d63b8d04ea8ac6922fb31c39abd65479abdc98c46cd0a3`; 51032 tokens in, 17177 out; about $0.14.

## Verdict

Only after the fixes below. Several prominent passages blur the distinction between how often bitcoin moved and how much was spent. The translation also needs to restore qualifications, identify what certain figures measure, and distinguish tests that were not run from claims that were not established.

## Findings

- **F1** (critical, segment 1): «Más gasto» says there was more spending, which can mean a larger amount or more purchases. The finding is about frequency.  
  Proposed fix: Las monedas grandes de bitcoin se gastan con más frecuencia, pero la brecha se ha reducido
- **F2** (critical, segment 2): «Cuánto se mueve» asks how much moves, not how often. «Las grandes rotaron mucho más» leaves the frequency comparison unclear in a standalone description.  
  Proposed fix: En Bitcoin, ¿el tamaño de una moneda de bitcoin predice con qué frecuencia se mueve? Entre 2014 y 2025, las monedas grandes se movieron con mucha más frecuencia que las pequeñas, pero el cociente entre ambas frecuencias bajó de unas 54 veces a 6.5 veces en 2023–25.
- **F3** (critical, segment 4): «Se gastan más» can refer to a larger amount spent rather than more frequent spending.  
  Proposed fix: Las monedas grandes de bitcoin se gastan con más frecuencia, pero la brecha se ha reducido
- **F4** (major, segment 5): «El tamaño de un billete» and «billetes grandes de euro» can be read as physical dimensions; the comparison is with face value.  
  Proposed fix: Con el efectivo, la denominación de un billete es una pista. El <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Banco Central Europeo</a> ha estimado que en 2019 era habitual guardar como ahorro los billetes de euro de mayor denominación. ¿Ocurre lo mismo con bitcoin?
- **F5** (major, segment 6): «Una moneda es bitcoin que aún no se ha gastado» does not give the required first-use gloss that a coin is a separate piece of bitcoin.  
  Proposed fix: Una moneda es una porción separada de bitcoin que aún no se ha gastado (es decir, no se ha movido; gastarla no implica necesariamente un pago): una transacción la crea y otra posterior la consume entera.
- **F6** (major, segment 7): «Billetes grandes» can mean physically large notes, obscuring the comparison of denominations with bitcoin coin sizes.  
  Proposed fix: Así que examinamos el registro público de Bitcoin y preguntamos: ¿las monedas grandes se quedan quietas, como los billetes de alta denominación que a menudo se guardan como ahorro?
- **F7** (critical, segment 14): «Bitcoin por bitcoin» does not explain that the 39-fold comparison is for equal amounts of bitcoin. «39 veces más a menudo» also leaves the multiplier open to an additive reading.  
  Proposed fix: <b>Las monedas grandes de bitcoin se gastaron con mucha más frecuencia.</b> Una moneda es una porción separada de bitcoin aún no gastada. Al comparar cantidades iguales de bitcoin, la frecuencia de gasto de las monedas más grandes fue 39 veces la de las más pequeñas.
- **F8** (critical, segment 15): «54 veces más a menudo» can be read as an increment rather than a ratio, and «Últimamente son 6.5 veces» does not name what the 6.5 measures.  
  Proposed fix: Al principio, la frecuencia de gasto de las monedas grandes de bitcoin era 54 veces la de las pequeñas. En el periodo reciente, era 6.5 veces la de las pequeñas. Dejamos de lado los años intermedios, en los que dos recuentos no coinciden.
- **F9** (critical, segment 16): «Se gastaron unas 18 veces al año, bitcoin por bitcoin» can be read as 18 movements per individual coin. This is a rate relative to the amount of bitcoin those coins contained.  
  Proposed fix: Ahora las monedas grandes de bitcoin se mueven con menos frecuencia. Hasta principios de diciembre de 2026, se gastó a un ritmo anual de unas 18 veces la cantidad de bitcoin contenida en esas monedas, como en los últimos años.
- **F10** (major, segment 23): «Tamaño de un billete» and «billetes grandes» can refer to physical size. The first «cambio» also lacks the required «vuelto» gloss, leaving the type of transaction output unclear.  
  Proposed fix: Piense en los billetes de su propia cartera. La denominación de un billete se fija cuando se imprime. El tamaño de una moneda es el importe que crea una transacción, incluido el cambio (vuelto) enviado a la propia billetera del remitente. Por eso la comparación con el efectivo solo llega hasta cierto punto. En el caso de los billetes de euro, el <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Banco Central Europeo</a> ha estimado que era habitual guardar como ahorro los de mayor denominación. En Bitcoin, de 2014 a 2025, el tamaño de una moneda estuvo ligado a la frecuencia con que se gastaba. Pero ese vínculo cambió con el tiempo, y el registro no permite determinar si alguien ahorraba.
- **F11** (critical, segment 24): «Se gastaron más» can refer to a larger amount rather than greater frequency, and the standalone chart title does not identify the coins as bitcoin coins.  
  Proposed fix: Las monedas grandes de bitcoin se gastaron con más frecuencia que las pequeñas, pero la brecha se redujo
- **F12** (major, segment 25): «Estimado entre ocho tamaños» does not clearly say that the estimate uses all eight sizes. «Cuántas veces más a menudo» also leaves the ratio less explicit than the English label.  
  Proposed fix: Cociente entre la frecuencia de gasto de las monedas de bitcoin más grandes y la de las más pequeñas, estimado a partir de los ocho tamaños
- **F13** (major, segment 26): «Gasto de monedas» can suggest purchases, «brecha ajustada» leaves the estimate unexplained, and «Los años 2020–22 dependen» attaches the dependence to the years rather than to the result.  
  Proposed fix: Dos barras comparan con qué frecuencia se movieron las monedas de bitcoin más grandes y las más pequeñas. La frecuencia de las grandes se estimó en unas 54 veces la de las pequeñas en 2014–19 y 6.5 veces en 2023–25, usando los datos de ocho tamaños. El resultado para 2020–22 depende de cómo se mida la brecha.
- **F14** (major, segment 29): «Gasto de monedas» can suggest purchases, «brecha ajustada» leaves the estimate unexplained, and «Los años 2020–22 dependen» attaches the dependence to the years rather than to the result.  
  Proposed fix: Dos barras comparan con qué frecuencia se movieron las monedas de bitcoin más grandes y las más pequeñas. La frecuencia de las grandes se estimó en unas 54 veces la de las pequeñas en 2014–19 y 6.5 veces en 2023–25, usando los datos de ocho tamaños. El resultado para 2020–22 depende de cómo se mida la brecha.
- **F15** (critical, segment 32): «54 veces más a menudo» is ambiguous as a multiplier. «Una recta que pasa por los ocho tamaños» suggests that the line passes through all eight observations exactly, rather than being fitted to them.  
  Proposed fix: <b>Cómo leer esto:</b> cada barra representa un periodo; cuanto más larga es, mayor es la brecha. En 2014–19, la frecuencia de gasto del bitcoin contenido en las monedas más grandes fue unas 54 veces la del bitcoin contenido en las más pequeñas; en 2023–25, fue unas 6.5 veces. Las estimaciones se obtienen ajustando una recta a los datos de los ocho tamaños, no solo a los de los dos extremos. Para 2020–22, las dos formas de medir la brecha no coinciden, aunque ambas muestran una brecha menor en 2023–25: véase <a href="#gap-two-ways">La brecha medida de dos maneras</a>.
- **F16** (major, segment 35): «Veces más a menudo, en relación con la cantidad contenida» does not clearly label the fitted figure as a ratio of frequencies normalized by the amount of bitcoin.  
  Proposed fix: Cociente estimado entre las frecuencias de gasto de las monedas más grandes y las más pequeñas, al comparar cantidades iguales de bitcoin
- **F17** (critical, segment 38): «Los tamaños de moneda se acercaron entre sí» says that the sizes converged. It was their turnover rates that converged.  
  Proposed fix: Después de 2022, las tasas de rotación de las distintas franjas de tamaño se acercaron entre sí. Los cambios no se limitaron a las franjas de mayor tamaño. Entre 2014–19 y 2023–25 se observan tres cambios.
- **F18** (major, segment 39): «Se hicieron más lentas» suggests movement speed, and «una quinta y una tercera parte de las veces ... que» obscures which period supplies the comparison rate.  
  Proposed fix: Las monedas de 0.01 a 1 bitcoin se gastaron con menos frecuencia. En 2023–25, su frecuencia de gasto fue de entre un quinto y un tercio de la de 2014–19.
- **F19** (major, segment 40): «Se aceleraron» suggests faster movements rather than more frequent movements.  
  Proposed fix: Las monedas más pequeñas pasaron de gastarse menos de una vez al año a gastarse unas dos veces al año.
- **F20** (major, segment 41): «Se hicieron más lentas» again suggests movement speed. The series measures how often the coins were spent.  
  Proposed fix: Las más grandes también se gastaron con menos frecuencia. Las monedas de 100 bitcoin o más pasaron de gastarse 44 veces al año en 2014–19 y 74 en 2020–22 a 17 veces al año.
- **F21** (major, segment 42): «Por cantidades muy distintas» suggests differences in amounts of bitcoin rather than in the size of the frequency gap.  
  Proposed fix: En todos los periodos, las monedas más grandes se gastaron con más frecuencia que las más pequeñas, pero la diferencia entre esas frecuencias varió mucho.
- **F22** (major, segment 43): The standalone chart title says «las monedas grandes» without identifying them as bitcoin coins.  
  Proposed fix: En 2026, hasta el 8 de diciembre, las monedas grandes de bitcoin se gastaron con la misma frecuencia que en los últimos años
- **F23** (critical, segment 45): «2026 hasta el 8 de diciembre es 18.0, cerca del 16.8» makes the year itself the subject and does not clearly attach the values to annual rates in the standalone alt text.  
  Proposed fix: Gráfico de la frecuencia anual de gasto de las monedas de bitcoin más grandes (100 bitcoin o más), al comparar cantidades iguales de bitcoin. Hasta el 8 de diciembre de 2026, la tasa anual fue de 18.0 veces, cerca de las 16.8 de 2023–25. Reservamos los datos de 2026 hasta el final del trabajo.
- **F24** (critical, segment 48): «2026 hasta el 8 de diciembre es 18.0, cerca del 16.8» makes the year itself the subject and does not clearly attach the values to annual rates in the standalone alt text.  
  Proposed fix: Gráfico de la frecuencia anual de gasto de las monedas de bitcoin más grandes (100 bitcoin o más), al comparar cantidades iguales de bitcoin. Hasta el 8 de diciembre de 2026, la tasa anual fue de 18.0 veces, cerca de las 16.8 de 2023–25. Reservamos los datos de 2026 hasta el final del trabajo.
- **F25** (major, segment 54): «En relación con la cantidad guardada» can suggest deliberate saving and does not plainly identify the denominator as the bitcoin the coins contained.  
  Proposed fix: Veces al año que se gastaron las monedas de 100 BTC o más por cada bitcoin contenido en ellas
- **F26** (major, segment 57): «2026 ... es coherente con 2023–25» compares calendar periods rather than the measured rates and does not use the fixed hedge «compatible con».  
  Proposed fix: Para las monedas de 100 bitcoin o más, la tasa de 2026 hasta el 8 de diciembre es compatible con la de 2023–25. Un año incompleto no basta para mostrar que el patrón se haya mantenido.
- **F27** (major, segment 60): «No fecha el cambio» does not clearly convey that comparing two years cannot determine when the change happened.  
  Proposed fix: Como compara dos años, no permite determinar cuándo ocurrió el cambio ni quién gastó o conservó ese bitcoin.
- **F28** (critical, segment 62): «El bitcoin guardado» makes the denominator sound like savings. The denominator is all bitcoin contained in the size band on an average day, regardless of intent.  
  Proposed fix: Lo dividimos entre la cantidad de bitcoin contenida en las monedas de ese tamaño en un día promedio.
- **F29** (critical, segment 67): «Quién tiene una banda de tamaño ni por qué se mueve» makes the size band something a person owns and something that moves. The limitation concerns the coins in the band.  
  Proposed fix: <b>Monedas, no personas.</b> No podemos determinar quién tiene las monedas de cada franja de tamaño ni por qué se mueven, y no intentamos identificar a nadie.
- **F30** (major, segment 68): «Las bandas están en bitcoin» does not make clear that the size ranges are defined by amounts of bitcoin, and «bandas» breaks with the established «franjas de tamaño».  
  Proposed fix: <b>Franjas de tamaño en bitcoin, no en dólares.</b> Las franjas se definen por importes en bitcoin, por lo que su valor en dólares cambió mucho con el tiempo.
- **F31** (major, segment 74): «Se aceleraron ... porque ... les permitieron moverse» can make the question sound like one about transfer speed. It asks why the smallest coins moved more often.  
  Proposed fix: ¿Se gastaron con más frecuencia las monedas más pequeñas después de 2022 porque las condiciones de las comisiones facilitaron su movimiento o por la forma en que se crearon?
- **F32** (critical, segment 87): «La comprobación posterior a la ejecución de las cotas» can mean the bounds were run and then checked. The check of the bounds came after the test run.  
  Proposed fix: No. Las tres pruebas se ejecutaron una vez, con código fijado de antemano; en esta página se señalan como tales la corrección de las etiquetas y la comprobación de las cotas realizada después de la ejecución. Cualquier revisión se publicaría como una versión nueva y fechada, y esta se conservaría.
- **F33** (major, segment 99): «El artículo de arriba se sostiene por sí solo» can be read as a claim about the strength of the argument. The English says the article can be understood without the specialist section.  
  Proposed fix: Para especialistas; el artículo anterior se puede leer y entender sin consultar esta sección.
- **F34** (critical, segment 103): «Intervalo bootstrap mensual» can be read as an interval calculated separately each month rather than by resampling months. «Monedas creadas con 10 000 BTC o más» can mean coins funded using that amount, and «54 % del gasto de b8» does not explicitly identify the percentage as a share of the bitcoin value spent.  
  Proposed fix: Use «intervalo del 95 % obtenido mediante bootstrap por meses: 3.91–5.99» and «monedas cuyo importe al crearse era de 10 000 BTC o más (54 % del bitcoin gastado a partir de las monedas de b8 en 2020–22; edad media de 0.7 días)».
- **F35** (major, segment 105): «2026 coherente con 2023–25» omits the fixed «compatible con» wording and leaves the measure implicit. «Salida del escaneo 2» uses the fixed term for a transaction output for scan results, and «construcción, el gradiente sobrevive» does not say what was adjusted for.  
  Proposed fix: Use «la tasa de 2026 es compatible con la de 2023–25», «P09 se congeló antes de abrir los resultados del segundo escaneo» and «P009b (el gradiente se mantiene al ajustar por tipo de transacción)».
- **F36** (major, segment 106): «Barra» is readily read as a chart bar and does not match the «listón» used for the decision criterion elsewhere.  
  Proposed fix: Un «listón» es el tamaño que debía alcanzar un efecto para que se tuviera en cuenta.
- **F37** (major, segment 107): «Su propia barra» can point to a chart element rather than to the threshold fixed for each hypothesis.  
  Proposed fix: Cada hipótesis se evaluó frente a su propio listón, fijado de antemano. No se hizo ninguna corrección por pruebas múltiples, y el nivel del 95 % corresponde a cada intervalo por separado, no al conjunto.
- **F38** (major, segment 108): «A partir de cada salida creada y gastada» can be read as restricting the stock reconstruction to outputs that were both created and spent, excluding outputs that remained unspent.  
  Proposed fix: Stock reconstruido contabilizando todas las creaciones y todos los gastos de salidas del bloque 0 al 979 414 (9 de diciembre de 2026)
- **F39** (major, segment 113): The first «la cadena» is left unexplained. In this definition of observation, the reader needs to know which record is being counted.  
  Proposed fix: Una observación cuenta lo que muestra la cadena de bloques de Bitcoin, es decir, su registro público
- **F40** (critical, segment 120): «Transferencias de servicios» can mean transfers of the services themselves. «Ninguno probado para la rotación» can mean none was proven, rather than none was tested for turnover.  
  Proposed fix: Las transferencias realizadas por servicios, el cambio, la selección de monedas y las comisiones son posibles mecanismos, pero ninguno se puso a prueba para explicar la rotación.
- **F41** (critical, segment 123): «Creadas con 10 000 BTC o más» can refer to funding rather than the coins' size at creation. «54 % del valor gastado de 100+ BTC» can attach the threshold to the value spent rather than to the size band.  
  Proposed fix: Las monedas cuyo importe al crearse era de 10 000 BTC o más representaron el 54 % del bitcoin gastado a partir de monedas de 100 BTC o más en 2020–22 (edad media ponderada por moneda: 0.7 días); quitarlas reduce la rotación de esa franja en 2020–22 como máximo un 47 %
- **F42** (critical, segment 127): Both instances of «about» are dropped from the dollar ranges, making estimates sound exact. «Las bandas están en bitcoin» also obscures how the ranges are defined.  
  Proposed fix: <b>Franjas de tamaño en bitcoin, no en dólares.</b> Las franjas se definen por importes en bitcoin, por lo que su valor en dólares cambió mucho con el tiempo. Una variación del precio no traslada una moneda existente a otra franja; cambia el tamaño en bitcoin de las monedas nuevas para un mismo importe en dólares. Al precio de cierre diario medio de cada año, 1000–10 000 sats valían aproximadamente entre medio centavo y cinco centavos de dólar en 2014 y aproximadamente entre 1 y 10 dólares en 2025.
- **F43** (major, segment 131): «Incluida la coinbase» leaves the first use of the technical term unexplained in the definition of which outputs enter the study.  
  Proposed fix: <b>Moneda:</b> una salida de transacción gastable de 1000 sats o más, procedente de cualquier transacción, incluida la transacción coinbase (la que asigna el bitcoin nuevo y las comisiones del bloque al minero).
- **F44** (major, segment 135): The added gloss «las que crean el bitcoin nuevo de cada bloque» misdescribes coinbase outputs: they can also carry fees, and the source does not restrict inclusion to outputs creating new bitcoin.  
  Proposed fix: Las salidas de las transacciones coinbase están incluidas.
- **F45** (major, segment 137): «Otras dos entradas» can be mistaken for transaction inputs. «Comprobación de construcción» leaves the subject of the check unstated, and «creadas con 10 000 BTC» can refer to funding rather than output size.  
  Proposed fix: <b>Otras dos fuentes de datos:</b> la comprobación por tipo de transacción leyó todas las transacciones distintas de las coinbase de los bloques 276 000–931 000 fuera de una muestra de exploración de 1 de cada 100 (1 251 096 310 transacciones). Las cotas para las monedas cuyo importe al crearse era de 10 000 BTC o más provienen de un recorrido separado de toda la cadena (hasta el bloque 979 718), que sitúa la creación en un intervalo de 1000 bloques y el gasto en un mes.
- **F46** (major, segment 138): «Comprobación de construcción» does not identify the transaction-type check whose frozen results are published.  
  Proposed fix: los resultados congelados de la comprobación por tipo de transacción y de la prueba por periodos
- **F47** (major, segment 140): «Respaldan» can suggest that the unpublished material independently supports the findings. The sentence identifies inputs used to calculate the results and bounds. «Comprobación de construcción» obscures which check is meant.  
  Proposed fix: <b>Lo que no se publica:</b> los agregados mensuales en los que se basa la comprobación por tipo de transacción ni los registros de toda la cadena usados para calcular las cotas. Ambos resultados se pueden consultar en los archivos de resultados congelados, pero no se pueden reproducir con los archivos publicados.
- **F48** (critical, segment 141): «Los valores en dólares de los límites» can refer to dollar values used in statistical bounds. The reference is to the illustrative dollar values in the limitations section; they enter no test.  
  Proposed fix: <b>Los valores en dólares de la sección de limitaciones</b> se calculan con el precio de cierre diario de BTC/USD (Bitview) y no se usan en ninguna prueba.
- **F49** (critical, segment 143): «El cambio vuelve» loses the condition that there may be no change. «Sumando cada moneda creada y gastada» can mean adding coin counts or adding both amounts, rather than subtracting the bitcoin spent from the bitcoin created.  
  Proposed fix: Use «Cada moneda la crea una transacción y la consume entera otra posterior. Si hay cambio, vuelve al remitente como una moneda nueva.» and «Así, al sumar los importes de las monedas creadas y restar los de las gastadas desde el primer bloque, sabemos cuánto bitcoin contenía cada franja cada día.»
- **F50** (major, segment 145): «En relación con la cantidad guardada» can make this observation sound like a rate relative to intentional savings. The denominator is the bitcoin contained in the band.  
  Proposed fix: De 2014 a 2025, para las monedas de 100 BTC o más, se gastó al año el equivalente a unas 45 veces la cantidad de bitcoin contenida en esa franja; para las monedas más pequeñas, alrededor de una vez al año.
- **F51** (major, segment 169): «Se redujo en 2023–25» locates the change within that period, while «by 2023–25» describes the gap reached by then. The chart title also leaves out bitcoin.  
  Proposed fix: Para 2023–25, se había reducido la brecha en la frecuencia de gasto entre las monedas grandes y pequeñas de bitcoin
- **F52** (major, segment 171): «Se gastó cada uno de los ocho tamaños» makes sizes the things spent, and «las monedas ... quedan mucho más cerca» does not tell a standalone reader that it is their rates that converged.  
  Proposed fix: Gráfico de puntos de la frecuencia anual de gasto de las monedas de bitcoin en ocho grupos de tamaño y tres periodos. En 2023–25, las frecuencias de las monedas grandes y pequeñas fueron mucho más parecidas.
- **F53** (major, segment 181): «Se gastó cada uno de los ocho tamaños» makes sizes the things spent, and «las monedas ... quedan mucho más cerca» does not tell a standalone reader that it is their rates that converged.  
  Proposed fix: Gráfico de puntos de la frecuencia anual de gasto de las monedas de bitcoin en ocho grupos de tamaño y tres periodos. En 2023–25, las frecuencias de las monedas grandes y pequeñas fueron mucho más parecidas.
- **F54** (major, segment 202): «El valor guardado» can suggest saved funds or dollar value. The label describes the annual flow relative to the amount of bitcoin contained in each size band.  
  Proposed fix: Veces al año que se gastó el equivalente a la cantidad de bitcoin contenida en las monedas de cada tamaño.
- **F55** (major, segment 205): «Estadístico probado» blurs use in a test with proof, and «una recta que pasa por el ln de la rotación de las ocho franjas» suggests an exact fit to all eight values.  
  Proposed fix: El estadístico de la prueba es el cociente ajustado entre los extremos. Se obtiene ajustando una recta al ln de la rotación de las ocho franjas, numeradas del 1 al 8, y comparando los valores estimados para la franja mayor y la menor.
- **F56** (major, segment 211): «Razón ajustada ... probada» can be read as an established result rather than identifying the ratio used in the test.  
  Proposed fix: Cociente ajustado (las ocho franjas; estadístico de la prueba)
- **F57** (major, segment 212): «Una recta que pasa por las ocho» suggests it passes through all eight observations. «La salida congelada» reuses the transaction-output term for the test results.  
  Proposed fix: Use «por lo que la recta ajustada a los datos de las ocho franjas tiene una pendiente menor, aunque su extremo superior queda más alto» and «Los resultados congelados no incluyen un intervalo para el cociente de un solo periodo».
- **F58** (critical, segment 236): «72 % de la caída por el gasto» can be read as a 72% fall in spending. The figure is the share of the fall in turnover attributable in the breakdown to lower spending; the same applies to the following 95% and 89%.  
  Proposed fix: 1–10 BTC: −71 % en bitcoin gastado y +60 % en el stock (el menor gasto representa el 72 % de la caída de la rotación); 10–100 BTC: −66 % y +5 %, respectivamente (95 % de la caída de la rotación por el menor gasto); 100+ BTC: −81 % y +23 %, respectivamente (89 % por el menor gasto).
- **F59** (critical, segment 239): «De la emisión en el bloque 979 414» can mean the bitcoin issued in that one block. The denominator is cumulative issuance up to that block.  
  Proposed fix: T0: stock reconstruido entre el 99.9 % y el 100 % del bitcoin emitido hasta el bloque 979 414
- **F60** (critical, segment 273): «Una quinta y una tercera parte de las veces ... que» muddles the rate comparison, and «las monedas más grandes» narrows the general finding about larger coins to the largest ones.  
  Proposed fix: Use «En 2023–25, la frecuencia de gasto de las monedas de 0.01 a 1 BTC fue de entre un quinto y un tercio de la de 2014–19» and «En el conjunto de 2014–2025, cuanto mayor era el tamaño de las monedas, mayor era su frecuencia de gasto».
- **F61** (major, segment 274): «Comprobación de construcción» is a calque that does not identify transaction structure as the subject of the check.  
  Proposed fix: Comprobación por tipo de transacción
- **F62** (major, segment 289): «El gradiente sobrevive a la construcción» does not explain the outcome class: the age gradient persists after adjustment for transaction type.  
  Proposed fix: Clase de resultado fijada de antemano: <b>el gradiente se mantiene al ajustar por tipo de transacción</b>.
- **F63** (major, segment 292): «Agrupación de varios envíos» replaces the fixed term «pagos por lotes» with a broader description that does not distinguish batching from other ways of combining movements.  
  Proposed fix: También podrían influir las opciones predeterminadas de las billeteras para seleccionar monedas y generar cambio, los pagos por lotes, la consolidación (fusionar muchas monedas pequeñas en una) y las variaciones de precio que desplazan importes entre franjas fijas en bitcoin.
- **F64** (major, segment 293): «Los tamaños intermedios se frenaron» makes the sizes themselves slow down, and «no fecha el cambio» does not clearly state that the breakdown cannot determine when it occurred.  
  Proposed fix: Nuestro desglose ayuda un poco: la rotación de las franjas intermedias bajó en buena parte porque contenían más bitcoin, y la de las franjas de mayor tamaño bajó sobre todo porque se gastó menos bitcoin. Como compara dos años, no permite determinar cuándo ocurrió el cambio ni quién gastó o conservó ese bitcoin. Sigue abierta la pregunta de si el cambio refleja cómo se comportan los tenedores individuales.
- **F65** (major, segment 295): «¿Probada aquí?» can ask whether an explanation was proven. The column records whether it was tested.  
  Proposed fix: ¿Se puso a prueba aquí?
- **F66** (major, segment 298): «Probada para la edad» can say the explanation was proven for age. The English reports a check and its result, not proof of an explanation.  
  Proposed fix: Se puso a prueba para la edad al gastarse (comprobación por tipo de transacción): la brecha se reduce de 13.9 a 4.78 veces, pero persiste.
- **F67** (major, segment 301): «No probada» can mean not proven rather than not tested.  
  Proposed fix: No se puso a prueba
- **F68** (major, segment 302): «El gasto de las monedas más grandes» can make the coins sound like the spenders instead of identifying the bitcoin moved from that group.  
  Proposed fix: El bitcoin gastado a partir de las monedas más grandes
- **F69** (major, segment 304): «No probada» can mean not proven rather than not tested.  
  Proposed fix: No se puso a prueba
- **F70** (major, segment 305): «El gasto de las monedas más pequeñas» can make the coins sound like the spenders instead of identifying the bitcoin moved from that group.  
  Proposed fix: El bitcoin gastado a partir de las monedas más pequeñas
- **F71** (major, segment 307): «No probada» can mean not proven rather than not tested.  
  Proposed fix: No se puso a prueba
- **F72** (major, segment 310): «No probada» can mean not proven rather than not tested.  
  Proposed fix: No se puso a prueba
- **F73** (major, segment 313): «No probada» can mean not proven rather than not tested.  
  Proposed fix: No se puso a prueba: los periodos se fijaron de antemano, después de haber observado el pico de 2020–22.
- **F74** (major, segment 316): «Cuánto del pico ... descansa en» can suggest a bound on how much of the rise into the peak those coins caused. The study bounds the change to the 2020–22 level when those coins are excluded.  
  Proposed fix: También acota cuánto disminuiría la tasa de rotación de 2020–22 al excluir las monedas de mayor tamaño.
- **F75** (major, segment 317): «Agentes identificados mediante agrupamiento» can imply that actual actors were identified. The cited finding is about agents inferred from clusters.  
  Proposed fix: encontraron en otras cuatro cadenas de bloques que, entre los agentes inferidos mediante agrupamiento, los que tenían más riqueza presentaban una mayor velocidad de circulación.
- **F76** (critical, segment 320): «Fueron las que más se gastaron» can mean the largest amount was spent rather than the highest rate. The standalone title also omits bitcoin.  
  Proposed fix: Las monedas grandes de bitcoin se gastaron con mayor frecuencia que las de otros tamaños en 8 de 12 años
- **F77** (major, segment 342): «El mismo múltiplo de rapidez» makes the color scale sound like it shows movement speed. Each darker step signifies a similar multiplicative increase in frequency.  
  Proposed fix: Cada paso hacia un tono más oscuro representa un aumento de la frecuencia de gasto por aproximadamente el mismo factor.
- **F78** (major, segment 354): «El valor guardado» can suggest saved funds or dollar value. The label describes the annual flow relative to the amount of bitcoin contained in each size band.  
  Proposed fix: Veces al año que se gastó el equivalente a la cantidad de bitcoin contenida en las monedas de cada tamaño.
- **F79** (critical, segment 359): «Más de la mitad del gasto de las monedas grandes» can suggest purchases made with those coins. The finding is a share of the total amount of bitcoin moved from the size band.  
  Proposed fix: En 2020–22, más de la mitad del bitcoin gastado a partir de monedas grandes de Bitcoin procedió de las de mayor tamaño
- **F80** (critical, segment 360): «Todo lo que gastaron las monedas grandes» makes coins the spenders. «Las monedas más grandes como proporción» can also suggest a share of the coin count, not of the bitcoin spent.  
  Proposed fix: Proporción del bitcoin gastado a partir de monedas grandes que procedía de las de mayor tamaño. Se analizan monedas, no personas.
- **F81** (major, segment 361): «Todo el gasto de las monedas grandes» can be read as purchases. The standalone description needs to identify the share as a share of bitcoin moved.  
  Proposed fix: Tres columnas comparan periodos. En 2020–22, más de la mitad del bitcoin gastado a partir de monedas grandes procedía de las de mayor tamaño; en los otros dos periodos, la proporción fue mucho menor. El gráfico se refiere a monedas de bitcoin, no a personas.
- **F82** (major, segment 366): «Todo el gasto de las monedas grandes» can be read as purchases. The standalone description needs to identify the share as a share of bitcoin moved.  
  Proposed fix: Tres columnas comparan periodos. En 2020–22, más de la mitad del bitcoin gastado a partir de monedas grandes procedía de las de mayor tamaño; en los otros dos periodos, la proporción fue mucho menor. El gráfico se refiere a monedas de bitcoin, no a personas.
- **F83** (major, segment 380): «Su propio saldo» can suggest that the coins have a wallet balance. The hard-to-estimate quantity is the stock of bitcoin contained in that group of coins.  
  Proposed fix: Nuestros registros tampoco permiten establecer un límite inferior para esa reducción. Cuando las monedas se vuelven a gastar en cuestión de horas, es difícil precisar cuánto bitcoin contenía ese grupo a partir de registros que sitúan la creación por semana y el gasto por mes.
- **F84** (major, segment 416): «El valor guardado» can suggest saved funds or dollar value. The label describes the annual flow relative to the amount of bitcoin contained in each size band.  
  Proposed fix: Veces al año que se gastó el equivalente a la cantidad de bitcoin contenida en las monedas de cada tamaño.
- **F85** (major, segment 418): «El bitcoin guardado», «saldo guardado» and «la cantidad que guardaban» suggest deliberate saving and, in the last phrase, make the coins the savers. The breakdown uses the amounts the coins contained.  
  Proposed fix: Use «el bitcoin gastado y el bitcoin contenido en las monedas de la franja», «en las monedas de 0.001 a 1 BTC, la cantidad contenida se multiplicó por un factor de aproximadamente 2.7 a 4.6» and «la frecuencia de gasto de las monedas más pequeñas aumentó porque el bitcoin gastado a partir de ellas creció más rápido que la cantidad que contenían».
- **F86** (critical, segment 422): «Ese tamaño cambió mucho» says the coin size changed, though each row is a fixed size. The distance between dots shows a change in the frequency of spending.  
  Proposed fix: Si los puntos de una fila están muy separados, la frecuencia de gasto de las monedas de ese tamaño cambió mucho entre periodos.
- **F87** (critical, segment 423): «No probó la equivalencia ... ni si ocurrieron ráfagas» can mean the check failed to prove either proposition. The disclosure is that the check did not test either question.  
  Proposed fix: Esa comprobación no evaluó si la tasa era equivalente a la de 2023–25 ni si hubo periodos breves de mayor actividad.
- **F88** (major, segment 426): «Billetes grandes» can mean physical size, and «puede ser su dueño pasándola» obscures the example of a coin movement that does not involve a transfer to someone else.  
  Proposed fix: Use «era habitual guardar como ahorro los billetes de mayor denominación» and «que una moneda se mueva puede deberse a que su dueño la trasladó entre sus propias billeteras».
- **F89** (major, segment 429): «Cuánto del pico ... descansa en» can suggest a bound on how much of the rise into the peak those coins caused. The study bounds the change to the 2020–22 level when those coins are excluded.  
  Proposed fix: También acota cuánto disminuiría la tasa de rotación de 2020–22 al excluir las monedas de mayor tamaño.
- **F90** (major, segment 453): «Comprobación de construcción» does not identify the transaction-type check in the protocol list.  
  Proposed fix: la comprobación por tipo de transacción (P009b)
- **F91** (major, segment 454): «La comprobación de construcción» obscures which check was frozen before collection and timestamped before its result was opened.  
  Proposed fix: La comprobación por tipo de transacción se congeló mediante un commit interno antes de recopilar sus datos y se selló en el tiempo antes de abrir su resultado.
- **F92** (major, segment 460): «Comprobación de construcción» does not identify which check the chronology describes.  
  Proposed fix: Comprobación por tipo de transacción congelada mediante un commit (un registro interno) antes de recopilar sus datos de confirmación, y sellada en el tiempo en Bitcoin mientras la ejecución aún recopilaba datos, antes de abrir su resultado; ejecutada una vez
- **F93** (major, segment 461): «El gradiente sobrevive a la construcción» does not identify what the gradient persists after accounting for.  
  Proposed fix: Hecho (12 de diciembre de 2026): el gradiente se mantiene al ajustar por tipo de transacción
- **F94** (major, segment 464): «Comprobaciones de investigación previa» can be read as earlier checks on this study, and «fase A al abrir» leaves what was opened unclear. The entry describes checks of prior research.  
  Proposed fix: Revisión de trabajos anteriores: fase A al inicio del estudio, fase B antes de la prueba por periodos y comprobación final de la contribución del estudio

## Could not verify

- Segment 276: the English «simple, multi-input» could denote two separate transaction classes or one class of simple transactions with multiple inputs. The Spanish chooses the latter («simple de varias entradas»); the protocol's category list is needed to verify that choice.
- I could check the on-page cross-references shown in the segments, but not whether wording matches headings on linked pages whose contents were not supplied.

# Translation review: /es/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `01f1fe0c5c0f3af3d1bebd73857cbf855693cef9ec006fc2a95dfc88a7976b54`; 26185 tokens in, 12235 out; about $0.09.

## Verdict

Solo después de aplicar las correcciones indicadas. La traducción altera la comparación principal en dos títulos, pierde una comparación en una pregunta de investigación y presenta como realizada una prueba aún pendiente. También hay pasajes en los que no queda claro qué se mide o a qué se atribuye el resultado.

## Findings

- **F1** (major, segment 1): «Datos de la investigación» añade un referente que el título inglés no tiene y, leído por separado, parece remitir a una investigación concreta.  
  Proposed fix: Datos
- **F2** (major, segment 2): «Pregunta, columnas explicadas y código» no deja claro que cada conjunto incluye su propia pregunta, una explicación de todas sus columnas y el código.  
  Proposed fix: Conjuntos de datos CC0 gratuitos sobre la economía de Bitcoin para clases de economía y estadística: cada uno con su pregunta, una explicación de cada columna y código en Python y R.
- **F3** (major, segment 6): «Una descripción legible por máquina de cada archivo por estudio» puede leerse como una descripción independiente por archivo, en lugar de una por estudio que cubre todos sus archivos.  
  Proposed fix: una descripción por estudio, legible por máquina, que abarca todos sus archivos (<code>datapackage.json</code>)
- **F4** (critical, segment 8): «Cargan con muchas más comisiones que valor» puede entenderse como que el importe de las comisiones supera el valor de las monedas. El hallazgo compara dos proporciones. También falta la definición de «moneda» en su primera aparición.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [A las monedas de bitcoin de bajo valor (piezas separadas de bitcoin) se les asigna una proporción de las comisiones muy superior a la proporción del valor total que representan]
- **F5** (major, segment 9): «Cargan [...] con más de su parte» puede leerse como un juicio sobre lo que les correspondería pagar. La pregunta compara la proporción de las comisiones asignadas con la proporción del valor.  
  Proposed fix: <strong>La pregunta.</strong> En Bitcoin, ¿se asigna a las monedas de menos de 0.01 bitcoin una proporción de las comisiones mayor que la proporción del valor que representan?
- **F6** (major, segment 10): «Salidas de transacción gastadas» usa «gastadas» por primera vez sin aclarar que significa que se movió bitcoin, no necesariamente que se hizo un pago.  
  Proposed fix: <strong>Qué se mide.</strong> Monedas (salidas de transacción gastadas, es decir, usadas para mover bitcoin, no necesariamente para realizar un pago), por tramo de valor. Cada comisión se reparte entre las monedas gastadas en la transacción correspondiente, en proporción al valor de cada una; un cociente por año natural.
- **F7** (major, segment 11): «2015 to 20» deja en inglés el conector que delimita el periodo.  
  Proposed fix: <strong>Periodo.</strong> Del 1 de enero de 2015 al 20 de diciembre de 2026
- **F8** (major, segment 29): «Mueven monedas de muchas personas» afirma que las monedas pertenecen a esas personas. El inglés dice que los servicios las mueven por cuenta de muchas personas.  
  Proposed fix: En Bitcoin, ¿qué parte de las comisiones asignadas a las monedas de bajo valor procede de transacciones de casas de cambio y otros servicios que mueven monedas por cuenta de muchas personas?
- **F9** (major, segment 30): «El bitcoin nuevo emitido para los mineros sigue reduciéndose» puede sugerir que se reduce el bitcoin ya emitido. Lo que disminuye es la cantidad de bitcoin nuevo que se emite.  
  Proposed fix: A medida que sigue disminuyendo la cantidad de bitcoin nuevo que se emite para los mineros, ¿sube o baja la proporción de las comisiones asignada a las monedas de bajo valor?
- **F10** (major, segment 32): En el título, «monedas [...] más grandes» y «bloqueos con más claves» pueden sugerir tamaño físico y monedas inmovilizadas. La pregunta se refiere al valor de las monedas y a las claves que figuran en sus condiciones de gasto.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [¿Incluyen más claves las condiciones para gastar las monedas de bitcoin de mayor valor?]
- **F11** (major, segment 33): «Un bloqueo que nombra varias claves» no identifica con claridad una condición que especifica claves para gastar la moneda; puede entenderse como una inmovilización de fondos.  
  Proposed fix: <strong>La pregunta.</strong> ¿Es más frecuente que las monedas de bitcoin de mayor valor tengan una condición de gasto que especifique varias claves?
- **F12** (major, segment 34): «Monedas gastadas solas» puede referirse a monedas que se gastaron de forma aislada. El paréntesis explica que en cada transacción de la muestra se gasta una sola moneda.  
  Proposed fix: <strong>Qué se mide.</strong> Entradas de transacciones de una sola entrada (en cada transacción se gasta una sola moneda), por tramo de valor de las monedas y por periodo
- **F13** (major, segment 35): «2013 to 17» deja en inglés el conector que delimita el periodo.  
  Proposed fix: <strong>Periodo.</strong> Del 1 de enero de 2013 al 17 de diciembre de 2025
- **F14** (major, segment 63): «Un fallo de billetera muy difundido» puede significar que el fallo era generalizado, no que recibió amplia cobertura. «Bloqueos multifirma» tampoco deja claro que se trata de condiciones de gasto.  
  Proposed fix: Tras un robo de bitcoin o un fallo en una billetera, en cualquiera de los dos casos con amplia cobertura, ¿se mueven más monedas de un valor dado a salidas con condiciones de gasto multifirma? ¿Persiste esa variación?
- **F15** (major, segment 64): «Tienen monedas de muchas personas» expresa de quién son las monedas, pero pierde la relación de custodia por cuenta de esas personas.  
  Proposed fix: ¿En qué medida se debe a las casas de cambio y otros servicios que custodian monedas por cuenta de muchas personas el patrón observado en el uso de condiciones de gasto multifirma según el valor de las monedas de bitcoin?
- **F16** (major, segment 66): «Podrían ralentizarlo» puede leerse como una posibilidad actual y deja implícito el referente de «lo». El título pregunta si los mineros hicieron uso de esa posibilidad en el pasado.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [Los mineros de Bitcoin podían ralentizar la red si actuaban juntos. ¿Lo hicieron?]
- **F17** (major, segment 67): «Llevan [...] horas más tardías» no distingue bien entre el momento en que se produjo un bloque y el que indica su sello de tiempo.  
  Proposed fix: <strong>La pregunta.</strong> Cerca del final de un periodo de dos semanas, ¿indican los sellos de tiempo de los bloques momentos posteriores a los esperados?
- **F18** (major, segment 69): «2009 to 12» deja en inglés el conector que delimita el intervalo de fechas.  
  Proposed fix: <strong>Periodo.</strong> Del 30 de diciembre de 2009 al 12 de diciembre de 2026 (periodos de dificultad 16 a 485)
- **F19** (major, segment 87): «Fijan [...] las horas de sus bloques o sus sellos de tiempo» confunde dos acciones distintas: cuándo producen los bloques y cómo los fechan. «Reinicio» también puede sugerir que se reinicia la red, en lugar de reajustarse la dificultad.  
  Proposed fix: En torno al reajuste de dificultad de cada dos semanas, ¿hay diferencias entre los pools de minería en cuándo producen sus bloques o en cómo les asignan sellos de tiempo que no se aprecian en el promedio de toda la red?
- **F20** (critical, segment 92): «Mediana del periodo de la tasa de comisión de los percentiles 10, 50 y 90» puede leerse como una sola mediana que reúne los tres percentiles. Se calcula una mediana por separado para cada percentil. Además, «sats» aparece por primera vez sin definición.  
  Proposed fix: <strong>Qué se mide.</strong> Periodos de dificultad completos de 2016 bloques; bloques por día; para cada uno de los percentiles 10, 50 y 90 de la tasa de comisión de cada bloque, la mediana entre los bloques del periodo (se incluyen todas las transacciones; la unidad es sats por byte virtual y un sat es la cienmillonésima parte de un bitcoin); cambios logarítmicos entre periodos consecutivos
- **F21** (major, segment 93): «2025–26 descriptivo (suelo de comisiones)» no identifica con claridad qué se describe y puede sugerir un mínimo de los importes pagados, en lugar de un mínimo de la tasa de comisión.  
  Proposed fix: <strong>Periodo.</strong> 2016–2024 (periodo de la prueba); 2025–26 (análisis descriptivo de la tasa de comisión mínima)
- **F22** (major, segment 109): «Cada bloque [...] es un minero distinto» y «todos ellos son un solo minero» confunden bloques con mineros. Son supuestos de atribución para calcular las dos cotas.  
  Proposed fix: índice de Herfindahl de los bloques del periodo según el pool de minería al que se asignan: cota inferior (se atribuye cada bloque sin etiqueta o sin correspondencia a un minero distinto) y cota superior (se atribuyen todos esos bloques a un solo minero)
- **F23** (major, segment 111): «Cada bloque [...] es un minero distinto» y «todos ellos son un solo minero» presentan como identidades lo que son supuestos de atribución.  
  Proposed fix: índice de Herfindahl de los bloques del periodo según el pool de minería al que se asignan: cota inferior (se atribuye cada bloque sin etiqueta o sin correspondencia a un minero distinto) y cota superior (se atribuyen todos esos bloques a un solo minero)
- **F24** (critical, segment 115): «Mediana [...] de la tasa de comisión de los percentiles 10, 50 y 90» puede leerse como una mediana conjunta. Cada percentil se resume por separado entre los bloques que cumplen el mínimo de transacciones.  
  Proposed fix: para cada uno de los percentiles 10, 50 y 90 de la tasa de comisión de cada bloque, la mediana entre los bloques del periodo con al menos dos transacciones, en sats por byte virtual
- **F25** (critical, segment 117): «Mediana [...] de la tasa de comisión de los percentiles 10, 50 y 90» no distingue las tres medianas calculadas por separado.  
  Proposed fix: para cada uno de los percentiles 10, 50 y 90 de la tasa de comisión de cada bloque, la mediana entre los bloques del periodo con al menos dos transacciones, en sats por byte virtual
- **F26** (critical, segment 119): «Mediana [...] de la tasa de comisión de los percentiles 10, 50 y 90» no distingue las tres medianas calculadas por separado.  
  Proposed fix: para cada uno de los percentiles 10, 50 y 90 de la tasa de comisión de cada bloque, la mediana entre los bloques del periodo con al menos dos transacciones, en sats por byte virtual
- **F27** (critical, segment 121): «Probado en los periodos de 2027» da a entender que ya se hizo la prueba, aunque el original plantea hacerla con periodos que aún no se han observado.  
  Proposed fix: Si se repite la prueba con los periodos de 2027, que nadie ha visto aún, ¿se sigue observando que las comisiones suben cuando los bloques llegan con menos frecuencia?
- **F28** (major, segment 122): «Las transacciones que están por encima» no especifica que lo que supera el mínimo es su tasa de comisión, no el importe de la comisión ni la posición de las transacciones.  
  Proposed fix: Cuando la tasa de comisión está en el mínimo (la tasa más baja observada), ¿cuánto espacio de bloque queda sin usar y qué ofrecen las transacciones con una tasa superior a ese mínimo?
- **F29** (critical, segment 124): El título traducido omite «2014–25» y «pero menos en los últimos tiempos» puede significar que bajó la frecuencia de gasto de las monedas grandes, en vez de que se acortó la diferencia con las pequeñas. Además, «monedas grandes» no identifica bitcoin en el título traducido.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [En 2014–25, las monedas de bitcoin de alto valor se gastaron con más frecuencia que las de bajo valor, pero la diferencia se redujo en los últimos años]
- **F30** (critical, segment 125): «¿Y se siguen gastando?» pregunta si todavía se gastan las monedas grandes. El inglés pregunta si todavía se gastan con mayor frecuencia que las pequeñas.  
  Proposed fix: <strong>La pregunta.</strong> ¿Se gastaron las monedas de bitcoin de alto valor con más frecuencia que las de bajo valor durante doce años, y sigue siendo así?
- **F31** (major, segment 141): «El bloque que gasta» y «el bloque que crea» atribuyen esas acciones a los bloques. La fórmula usa las alturas de los bloques en que se gastó y se creó cada salida.  
  Proposed fix: suma, para todas esas salidas gastadas, de la diferencia entre la altura del bloque en que se gastó cada salida y la del bloque en que se creó
- **F32** (major, segment 147): «Se asentó tanto más bitcoin» puede sugerir la liquidación de transacciones. La pregunta se refiere a que una cantidad mucho mayor de bitcoin pasó a estar en monedas del intervalo indicado.  
  Proposed fix: ¿Por qué pasó a concentrarse una cantidad mucho mayor de bitcoin en monedas de 0.001 a 1 BTC después de 2020?
- **F33** (major, segment 148): «Se aceleraron las monedas» puede sugerir que se confirmaron antes las transacciones, no que aumentó el ritmo al que se gastaban las monedas de menor valor.  
  Proposed fix: ¿Aumentó el ritmo al que se gastaban las monedas de menor valor después de 2022 porque las condiciones de las comisiones permitían moverlas, o por cómo se crearon?
- **F34** (major, segment 153): «2020–22 informado; 2026 hasta el 11 de diciembre descriptivo» no distingue con claridad el periodo del que se presentan resultados y el tramo de 2026 que solo se describe.  
  Proposed fix: <strong>Periodo.</strong> Trimestres de 2012 a 2026; periodo de referencia 2013–16; periodo inicial 2016–17; periodo final 2023–25; se presentan resultados de 2020–22; análisis descriptivo de 2026 hasta el 11 de diciembre
- **F35** (major, segment 167): «Décadas de sats 0 a 2» puede leerse como una clasificación temporal. Los códigos corresponden a órdenes de magnitud del valor expresado en sats.  
  Proposed fix: menos de 1000 sats (0-2: órdenes de magnitud 0 a 2 del valor en sats)
- **F36** (critical, segment 177): «Las monedas gastadas en 2009 deducidas» describe la eliminación de monedas, en vez de especificar que se descontaron los gastos efectuados en 2009. «Emisión prevista» puede sugerir una previsión, cuando la referencia es la emisión programada.  
  Proposed fix: <b>En qué se diferencia este archivo:</b> Es el mismo agregado, elaborado a partir de los mismos archivos por intervalos, tras descontar cada gasto de una salida efectuado en 2009. Tiene las mismas columnas y 3499 filas (una fila del primer trimestre de 2010 existía solo por el error). Las existencias ya no superan la emisión programada. «Corregido en el cargador» significa solo eso: la conciliación a nivel de nodo de los límites de trimestre, las salidas previas y la instantánea completa (véase Validación) sigue pendiente.
- **F37** (major, segment 190): «Décadas de sats 0 a 2» puede leerse como una clasificación temporal. Los códigos corresponden a órdenes de magnitud del valor expresado en sats.  
  Proposed fix: menos de 1000 sats (0-2: órdenes de magnitud 0 a 2 del valor en sats)
- **F38** (major, segment 204): «Las monedas pequeñas parecían fijadas en dólares» puede sugerir que las monedas estaban vinculadas al dólar. La pregunta es si sus importes parecían haberse fijado en dólares o en bitcoin.  
  Proposed fix: <strong>La pregunta.</strong> En 2025, ¿parecía que los importes de las monedas de bitcoin de bajo valor se habían fijado en dólares estadounidenses, por ejemplo 20.00 dólares, o en bitcoin?
- **F39** (critical, segment 205): «Parte redonda en dólares (neta del azar)» no identifica qué se cuenta: son las salidas cuyos importes en dólares son redondos, con un ajuste por coincidencias al azar. También falta la definición de «coinbase» en su primera aparición.  
  Proposed fix: <strong>Qué se mide.</strong> Salidas de transacción de 1000 sats o más (se excluyen las salidas OP_RETURN y las de transacciones coinbase, que asignan la recompensa del bloque); proporción de salidas con importes redondos en dólares estadounidenses, descontando las coincidencias por azar, y proporción de salidas con importes que son múltiplos de 10 000 o de 1000 sats
- **F40** (major, segment 206): «2010 to 9» deja en inglés el conector que delimita el intervalo de fechas.  
  Proposed fix: <strong>Periodo.</strong> Del 16 de agosto de 2010 al 9 de diciembre de 2026 (bloques 0 a 979 414; 2026 parcial)
- **F41** (critical, segment 232): «A un 3–5% de esos niveles» puede entenderse como un porcentaje del nivel, no como distancia respecto a él. «Parte neta en dólares» tampoco deja claro que la fórmula calcula una proporción de salidas, no una cantidad de dólares.  
  Proposed fix: salidas en los tramos de referencia situados a una distancia del 3–5 % respecto de esos niveles (con una anchura de aproximadamente el doble), que se usan para descontar las coincidencias por azar: proporción neta de salidas cercanas a importes redondos en dólares = (usd_near − usd_bg / 2) / n
- **F42** (major, segment 234): «Log-simétrico» no aclara que el margen es simétrico en escala logarítmica. La enumeración también permite leer que el factor 10ⁿ se aplica solo a 5.  
  Proposed fix: salidas cuyo valor al cierre del día queda dentro de un margen de ±1 %, simétrico en escala logarítmica, respecto de los niveles en dólares de la forma (1, 2, 2.5 o 5) × 10ⁿ, con niveles a partir de 0.50 dólares
- **F43** (major, segment 236): «Una prueba de redondeo [...] que escala» puede parecer una prueba que redondea el importe. El inglés pregunta por una prueba que detecta importes redondos con un criterio que se ajusta a su magnitud.  
  Proposed fix: ¿Apunta a la misma conclusión una prueba que detecta importes redondos en bitcoin con un criterio que se ajusta al tamaño del importe?

## Could not verify

- En los segmentos 218, 220, 222, 224, 226 y 228, el inglés facilitado termina en «adds bt». No se puede verificar el nombre completo de la columna que se añade.
- No se facilitó el encabezado de destino de «Validation» (177), por lo que no se puede comprobar que «Validación» coincida con él.
- En el segmento 200, «do fee conditions change when they move?» admite dos lecturas: si las condiciones de las comisiones alteran el momento en que se mueven las monedas, o si esas condiciones varían cuando las monedas se mueven. La traducción opta por la primera; el texto facilitado no permite confirmar cuál se quiso expresar.

## Minimal-diff review, 2026-12-28

Segments [6, 7, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 71, 72, 74, 93, 96, 97, 98, 126, 127, 130, 132, 150, 154, 155, 156, 172, 174, 178, 180, 182, 184, 185, 188, 204, 210, 211, 214, 216, 230, 240, 253, 267, 268, 269, 295, 297, 299] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to distinguish the cost of adding a transaction input from the value of a coin, make clear what the corrected file deducts, and resolve several ambiguities in the standalone questions.

- **F44** (major, segment 9): The citation replaces the study’s English title instead of retaining it with a Spanish translation in brackets. In the Spanish title, «las monedas diminutas» does not identify the coins themselves as pieces of bitcoin.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [¿Costarían las nuevas firmas de Bitcoin más de lo que contienen las monedas de bitcoin de valor muy bajo?]
- **F45** (major, segment 11): «Cada una valorada con una comisión fija» can make the fee sound like a way of valuing the coin. The fee is the estimated cost of adding one input, separate from the value the coin contains.  
  Proposed fix: cada una con un costo de incorporación calculado aplicando una comisión fija por añadir una entrada
- **F46** (major, segment 69): «Como un coste único» can mean a single combined charge, although the question asks for a cost per coin incurred only once. «Pasar las monedas antiguas a firmas nuevas» also leaves unclear what is being moved.  
  Proposed fix: ¿Cuál sería, moneda por moneda, el costo por única vez de mover las monedas antiguas de bitcoin para que queden protegidas mediante firmas nuevas?
- **F47** (major, segment 96): «Un bloqueo que especifica varias claves» can suggest that the funds are blocked or frozen. The question is about a spending condition that lists several keys, not whether the funds are frozen or all the listed keys are required.  
  Proposed fix: <strong>La pregunta.</strong> ¿Es más común que las monedas de bitcoin de mayor valor tengan una condición de desbloqueo que enumere varias claves?
- **F48** (major, segment 126): «Se mueven … a bloqueos multifirma» can sound like the coins are moved into a blocked state. The question asks whether more coins are moved so that multifirma conditions govern their subsequent use.  
  Proposed fix: Tras un robo de Bitcoin o un fallo de billetera que haya recibido amplia cobertura, ¿se mueven más monedas de un tamaño dado para que queden protegidas mediante condiciones de desbloqueo multifirma, y se mantiene esa variación?
- **F49** (major, segment 127): «Bloqueos multifirma de Bitcoin» can be read as freezes imposed on funds, rather than the spending conditions whose relationship with coin size is being studied.  
  Proposed fix: ¿Qué parte del patrón por tamaño en las condiciones de desbloqueo multifirma de Bitcoin se debe a las casas de cambio y otros servicios que custodian monedas por cuenta de muchas personas?
- **F50** (major, segment 184): «Los bloques llegan más lentos» can suggest slower propagation of individual blocks. Here the comparison is about blocks arriving less frequently.  
  Proposed fix: Si se prueba con los periodos de 2027, que nadie ha visto aún, ¿siguen subiendo las comisiones cuando los bloques llegan con menos frecuencia?
- **F51** (major, segment 185): «Las comisiones están en el suelo» reads as a vague claim about low fees. The question concerns the lowest observed fee rate, not a low total fee.  
  Proposed fix: Cuando la tasa de comisión está en su mínimo observado, ¿cuánto espacio de bloque queda sin usar y qué ofrecen las transacciones con una tasa de comisión superior a ese mínimo?
- **F52** (major, segment 210): «La cantidad guardada» suggests that someone deliberately stored or saved bitcoin. The English refers to the quantity of bitcoin contained in coins of the stated sizes.  
  Proposed fix: ¿Por qué creció tanto entre 2016 y 2025 la cantidad de bitcoin contenida en monedas de 0.001 a 1 BTC?
- **F53** (major, segment 214): «Con más frecuencia para su antigüedad» does not clearly convey that the spending frequency is being compared with age taken into account.  
  Proposed fix: <strong>La pregunta.</strong> Se gasta menos bitcoin existente que antes. Entonces, ¿por qué las monedas pequeñas de bitcoin se gastan con más frecuencia aun teniendo en cuenta su antigüedad?
- **F54** (critical, segment 240): «Los gastos efectuados en 2009» reads as purchases or expenditures. What the file deducts is on-chain spending activity in 2009, which need not involve a payment.  
  Proposed fix: El mismo agregado, tras descontar el movimiento en la cadena de las salidas gastadas en 2009, construido a partir de los mismos archivos con datos desglosados por intervalos.
- **F55** (major, segment 240): «Sus stocks» does not make clear that the comparison with scheduled issuance concerns the amounts of bitcoin that the file records as still existing.  
  Proposed fix: Las cantidades de bitcoin registradas como existentes en el archivo ya no superan la emisión programada.
- **F56** (major, segment 240): «Corregido en el cargador» does not identify the data-loading software, making it harder to distinguish the correction already made from the node-level reconciliation still pending.  
  Proposed fix: «Corregido en el código de carga de datos» significa solo eso: la conciliación a nivel de nodo de los límites de trimestre, las salidas previas y la instantánea completa (véase Validación) sigue pendiente.
- **F57** (critical, segment 268): «Parte que son múltiplos de 10 000 o 1000 sats» makes the multiples refer to the outputs themselves. The measure is the proportion of outputs whose amounts are multiples of either stated unit.  
  Proposed fix: y proporción de salidas cuyos importes son múltiplos de 10 000 o 1000 sats
- **F58** (major, segment 295): «Corrección por azar» can suggest that the correction is random, rather than that it adjusts for chance matches. «Proporción neta en dólares» can also be read as a share of dollar value rather than a share of outputs with round dollar amounts.  
  Proposed fix: salidas en los tramos de referencia a una distancia del 3–5% respecto de esos niveles (cerca del doble de anchos), usadas para descontar las coincidencias debidas al azar: proporción neta de salidas con importes redondos en dólares = (usd_near − usd_bg / 2) / n

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 70 is faithful enough to publish as a labelled translation without changes.

None.

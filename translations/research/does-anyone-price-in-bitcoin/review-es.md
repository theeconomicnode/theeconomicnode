# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `0b3dbda223a94831cc0273abfdae4cf5b4d55e4bd1356cbffa392eb8eda1e75c`; 26042 tokens in, 19724 out; about $0.12.

## Verdict

Only after the fixes below. Several passages blur what was counted, which transactions were included, or what the tests establish. In particular, the Spanish can turn an exact-multiple rule into a rounding operation, a pooled comparison into a claim about each day, and an untested hypothesis into one that has merely not been proven.

## Findings

- **F1** (critical, segment 2): «Cada bloque desde 2010, con predicciones congeladas» omits that the predictions were tested.  
  Proposed fix: Se analizaron todos los bloques desde 2010 para poner a prueba predicciones congeladas antes de abrir los datos.
- **F2** (critical, segment 6): «Cada vez más redondos» can mean that amounts are becoming rounder in degree, rather than that round amounts are becoming more frequent.  
  Proposed fix: <b>La cadena de bloques ofrece pocas señales de que los importes pequeños sean redondos en bitcoin cada vez con mayor frecuencia.</b>
- **F3** (minor, segment 6): «Se han ido apagando» is a literal rendering of fading; here the amounts have become less frequent.  
  Proposed fix: La mayor parte del cambio a largo plazo se debe a que los importes redondos en bitcoin se han vuelto menos frecuentes.
- **F4** (major, segment 6): «En qué se fija el precio de algo» can ask what determines a price rather than which currency it is denominated in.  
  Proposed fix: Estas cifras describen cómo se escriben los importes, no en qué moneda se fijan los precios.
- **F5** (major, segment 8): «Las salidas del segundo escaneo» uses the fixed term for transaction outputs where the source means the data produced by the scan.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo
- **F6** (critical, segment 8): «Probado a 1000 sats» can mean proven rather than tested; «(descriptivo)» does not clearly attach to the 10 000-sat result.  
  Proposed fix: El descenso se mantiene en la prueba del nivel de 1000 sats; la proporción de múltiplos de 10 000 sats también cayó (resultado descriptivo).
- **F7** (major, segment 8): «2023–24 quedaron empatados» can sound as if the two years tied with each other.  
  Proposed fix: En los días tranquilos, los dólares también iban por delante entre las transacciones simples en 2020–22, y en 2023–24 las dos medidas se clasificaron como empate.
- **F8** (major, segment 8): «Se han respondido un equipo rojo de IA y dos rondas» makes the team and the rounds the direct objects of «responder». The next clause makes clear that the responses address findings.  
  Proposed fix: Ya respondimos a los hallazgos de un equipo rojo de IA y de dos rondas de revisión externa por IA (revisión por IA, no revisión por pares); cada hallazgo y nuestra respuesta figuran en la capa 3.
- **F9** (minor, segment 14): «Las principales unidades redondas de bitcoin» and «una medida de bitcoin más fina» obscure that the comparison uses two criteria for rounding, not different units of currency.  
  Proposed fix: <b>Cuando la gente envía importes pequeños de bitcoin, hoy esos importes son redondos en dólares con más frecuencia que en bitcoin según el criterio principal de redondeo, sobre todo porque los importes redondos en bitcoin son mucho menos frecuentes que hace diez años; con un criterio de redondeo en bitcoin más fino, bitcoin sigue por delante.</b>
- **F10** (major, segment 16): «En el dinero con el que cuenta» can mean the funds someone has available, not the currency they count in.  
  Proposed fix: Cuando la gente decide cuánto enviar, tiende a elegir números redondos en la moneda en la que hace sus cuentas.
- **F11** (major, segment 16): «Las cifras redondas en dólares han oscilado» and «los dólares redondos superan a la principal medida de bitcoin redondo» make it sound as though dollar amounts, rather than the share of amounts meeting the criteria, fluctuated and pulled ahead.  
  Proposed fix: En los importes pequeños, los redondos en bitcoin son mucho menos frecuentes que hace diez años, mientras que la proporción de importes redondos en dólares ha oscilado en niveles bajos, entre aproximadamente el 2 % y el 5 % al año desde 2014. Así, esa proporción supera hoy la obtenida con el criterio principal de redondeo en bitcoin.
- **F12** (major, segment 16): «En qué se fija el precio de nada» obscures the limitation about the currency in which prices are set.  
  Proposed fix: pero no permite saber en qué moneda se fijan los precios ni qué moneda tenía la gente en mente
- **F13** (major, segment 18): In «(excluidas las salidas OP_RETURN y coinbase, en días con precio)», the days-with-a-price condition can be read as modifying only the exclusions, rather than restricting the whole population.  
  Proposed fix: Usando todos los bloques del 0 al 979 414, clasificamos como redondas en dólares o redondas en bitcoin las salidas de 1000 sats o más en días con precio, excluidas las salidas OP_RETURN y las de transacciones coinbase.
- **F14** (major, segment 18): «Las salidas del segundo escaneo» confuses scan-generated data with transaction outputs.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo
- **F15** (critical, segment 18): «Sigue baja» describes a low level, not whether the decline survives. «Una sensibilidad exploratoria del denominador para las salidas de tokens» also obscures what the analysis varies.  
  Proposed fix: El descenso se mantiene al excluir los meses de spam de 2015 o al iniciar el período en 2016 (ambas comprobaciones prerregistradas), y también en un análisis exploratorio de sensibilidad que ajusta el denominador para tener en cuenta las salidas de tokens.
- **F16** (critical, segment 21): «Redondas a 10 000 sats» can imply amounts were rounded to that value; «contando hasta 1000 sats» can imply an upper limit. Both figures refer to exact multiples.  
  Proposed fix: El 3.9 % eran redondas en dólares y el 2.0 % eran múltiplos exactos de 10 000 sats. Si se cuentan los múltiplos de 1000 sats, el 5.6 % eran redondas en bitcoin.
- **F17** (critical, segment 22): «La proporción redonda a 1000 sats» does not clearly say that the percentages refer to outputs whose amounts are exact multiples of 1000 sats.  
  Proposed fix: La proporción de salidas con importes que eran múltiplos exactos de 1000 sats fue en promedio del 21.5 % en 2015–19 y del 6.7 % en 2022–26.
- **F18** (minor, segment 22): «En una sensibilidad exploratoria» omits the noun that makes this an analysis rather than a property.  
  Proposed fix: El descenso se mantiene en las dos comprobaciones prerregistradas y en un análisis exploratorio de sensibilidad (tabla en la capa 2).
- **F19** (critical, segment 24): «Se han apagado» can suggest the amounts disappeared, not that they became less frequent.  
  Proposed fix: Los importes redondos en bitcoin son menos frecuentes entre las salidas pequeñas
- **F20** (critical, segment 26): «Redondo a 1000 sats cae» and «Redondo a 10 000 sats cae» leave the percentage referent implicit and can suggest amounts rounded to those values.  
  Proposed fix: Gráfico de líneas, escala logarítmica. La proporción de salidas con importes que son múltiplos exactos de 1000 sats cae del 37 % en 2014 al 2.5 % en 2026. La de múltiplos exactos de 10 000 sats cae del 31 % al 0.9 %. La proporción de salidas redondas en dólares se mantiene entre el 1.7 % y el 5.1 % sin una tendencia clara. Supera la línea de 10 000 sats en 2021–22, queda por detrás en 2023–24 y vuelve a estar por delante en 2025 y 2026.
- **F21** (minor, segment 27): «El lado de bitcoin» and «monedas pequeñas» are literal renderings that obscure what is inflated and what is small.  
  Proposed fix: Las cifras de redondeo en bitcoin de 2023 podrían estar infladas por salidas de <dfn>inscripciones</dfn> (monedas de poco valor que llevan datos, como imágenes, escritos en Bitcoin), cuyo importe predeterminado habitual es exactamente 10 000 sats.
- **F22** (minor, segment 27): «La escala estira los números pequeños» sounds as if the scale changes the numbers themselves.  
  Proposed fix: La escala amplía visualmente el tramo de valores bajos para que las tres líneas sigan siendo visibles.
- **F23** (minor, segment 29): «2026 es parcial» attaches partiality to the year rather than to the data.  
  Proposed fix: Los datos de 2026 son parciales (del 1 de enero al 9 de diciembre).
- **F24** (major, segment 31): «En el dinero con el que cuenta» can mean funds available; «importe irregular» can imply an anomaly; «unos limpios 0.001 BTC» sounds approximate and loses the contrast between non-round and round amounts.  
  Proposed fix: La gente tiende a elegir números redondos en la moneda en la que hace sus cuentas. Quien hace sus cuentas en dólares envía 50 dólares, que aparecen en la cadena como un importe no redondo, por ejemplo, 0.00052381 BTC. Quien hace sus cuentas en bitcoin envía un importe redondo de 0.001 BTC.
- **F25** (major, segment 31): «Una moneda que crea una transacción» can say that the coin creates the transaction, reversing the definition.  
  Proposed fix: <dfn>salida</dfn> (una moneda creada por una transacción)
- **F26** (critical, segment 32): «Una o dos salidas, que no sean una consolidación» applies the consolidation exclusion to the outputs instead of the transaction.  
  Proposed fix: Las cifras principales se basan en <b>transacciones simples</b> (con una o dos salidas y que no sean de consolidación).
- **F27** (major, segment 32): «No una etiqueta de pagos ni de quién los envió» obscures the distinction between a structural class and identification of a payment or its sender.  
  Proposed fix: La forma es una categoría estructural: no identifica pagos ni dice quién los envió.
- **F28** (major, segment 34): «Por tamaño al cierre diario» leaves the basis of the size classification unclear; the close determines the dollar value, not the size of the output in sats or bytes.  
  Proposed fix: Proporción de salidas en transacciones simples con importes redondos en cada moneda, 2025, por categoría de valor en dólares al cierre diario
- **F29** (major, segment 35): «El azul es redondo» and «el naranja sólido es redondo a 10 000 sats» attach roundness to colors and obscure the exact-multiple criterion.  
  Proposed fix: La barra azul representa los importes redondos en dólares. La barra naranja de color sólido representa los múltiplos exactos de 10 000 sats, y la barra más clara cuenta también los múltiplos de 1000 sats.
- **F30** (critical, segment 39): «Los importes redondos en bitcoin se apagaron» can imply they vanished rather than became less frequent.  
  Proposed fix: A largo plazo, los dólares tomaron la delantera sobre todo porque los importes redondos en bitcoin se volvieron menos frecuentes.
- **F31** (critical, segment 39): «Los dólares subieron 2.3 puntos y bitcoin bajó 0.7» can be read as a change in currency prices. The numbers are changes in output shares, in percentage points.  
  Proposed fix: Entre 2015–19 y 2022–26, la proporción de múltiplos de 10 000 sats cayó unos 13 puntos porcentuales, mientras que la de importes redondos en dólares subió menos de 1 punto porcentual. El último cambio, de 2024 a 2025, se debió a ambas medidas: la proporción en dólares subió 2.3 puntos porcentuales y la de bitcoin bajó 0.7.
- **F32** (minor, segment 39): «Sobre en qué dinero cuenta la gente» is a literal rendering of the currency people count in.  
  Proposed fix: sobre la moneda en la que la gente hace sus cuentas
- **F33** (major, segment 41): «Los importes [...] superan ya en número a la principal medida de bitcoin redondo» compares a count of amounts with a measure rather than with the amounts captured by that measure.  
  Proposed fix: los importes redondos en dólares ya superan en número a los que cumplen el criterio principal de redondeo en bitcoin
- **F34** (minor, segment 42): «Podrían estar derivando» is an unclear calque of statistical drift.  
  Proposed fix: Las dos medidas podrían estar cambiando por razones mecánicas, no de comportamiento.
- **F35** (major, segment 43): «La detección del dólar» names the currency as the object of detection instead of round-dollar amounts.  
  Proposed fix: <b>Detección de importes redondos en dólares.</b>
- **F36** (major, segment 45): «Se pierden menos importes» can suggest money is lost. The limitation concerns amounts that go undetected.  
  Proposed fix: cuando el precio se mueve menos y quedan sin detectar menos importes redondos en dólares (menos, no cero)
- **F37** (major, segment 46): «Subió algo en los días volátiles» can imply a rise over time within volatile days, rather than a difference between quieter and more volatile days.  
  Proposed fix: La proporción en bitcoin también fue algo mayor en los días volátiles: del 1.9 % al 2.8 % en esa comparación.
- **F38** (critical, segment 46): «Sigue sin probarse» can mean not yet proven. English says the effect has not been tested.  
  Proposed fix: El efecto del paso fijo aún no se ha sometido a prueba.
- **F39** (critical, segment 47): «Unos 50 dólares redondos» introduces approximation into an example about a round amount of $50.  
  Proposed fix: y si un importe redondo de 50 dólares corresponde a un precio o a una compra de bitcoin por valor de 50 dólares.
- **F40** (major, segment 49): «Ensayo divulgativo» recasts an advocacy essay as a popular explanatory piece.  
  Proposed fix: Un influyente ensayo de defensa de bitcoin de Vijay Boyapati (2018), basado en Menger y Mises,
- **F41** (critical, segment 49): «Una hipótesis que este estudio no puede probar» can say the study cannot prove it, not that the study cannot test it.  
  Proposed fix: Esa explicación es una hipótesis que este estudio no puede poner a prueba:
- **F42** (minor, segment 50): «Valores predeterminados» can narrow wallet defaults to numeric values; the source does not specify that.  
  Proposed fix: como listas de precios de comercios y configuraciones predeterminadas de las billeteras
- **F43** (major, segment 52): «El cambio puede caer en el recuento de bitcoin» obscures that a change output can qualify under the bitcoin rounding criterion.  
  Proposed fix: Una salida de cambio puede contar como redonda en bitcoin, quedar cerca de una cifra redonda en dólares o caer en la banda de referencia por azar, de modo que podría alterar cualquiera de las dos proporciones. Estos datos no permiten distinguir las salidas de cambio de las demás.
- **F44** (major, segment 53): «Cuentas custodiadas» can mean accounts that are safeguarded, rather than accounts held with a custodian.  
  Proposed fix: Los pagos por Lightning o dentro de cuentas con servicios de custodia no son visibles uno a uno en la cadena
- **F45** (critical, segment 54): «Unos 50 dólares» adds approximation, and «una billetera en la que se introducen dólares» can mean depositing dollars rather than entering a dollar-denominated amount.  
  Proposed fix: Un importe redondo de 50 dólares podría corresponder a una compra de bitcoin por valor de 50 dólares o a un importe introducido en dólares en una billetera, y no a un precio de 50 dólares.
- **F46** (major, segment 54): «Sin ningún cambio en los precios» refers to price levels rather than how prices are set. «Valores predeterminados» also narrows wallet defaults.  
  Proposed fix: Las convenciones de los servicios pueden alterar cualquiera de las dos proporciones sin que cambie la forma de fijar precios: retiros y pagos de exchanges, configuraciones predeterminadas de las billeteras, descuento de la comisión del importe y selección de monedas.
- **F47** (critical, segment 56): «En todos los días» can mean that dollars led on each day. The finding is annual, with all days included in the comparison.  
  Proposed fix: Al incluir todos los días en la comparación, los dólares van por delante en cada año desde 2025 (con datos parciales de 2026), y también fueron por delante en 2021 y 2022.
- **F48** (major, segment 56): «2023–24 estuvieron demasiado igualados» can imply the years were too close to each other, rather than that neither measure could be declared ahead in those years.  
  Proposed fix: En los días tranquilos, los dólares también iban por delante en 2020–22; en 2023–24, las dos medidas quedaron demasiado cerca para determinar cuál iba por delante.
- **F49** (critical, segment 57): «Ninguna salida por encima del nivel de 2022» can sound like an amount threshold for individual outputs. The assumption concerns the excess output count. «No es un límite del verdadero efecto» should explicitly preserve the distinction between a sensitivity analysis and a bound.  
  Proposed fix: Si se supone que el exceso en el número de salidas respecto de 2022 no aporta ningún importe redondo en bitcoin, el descenso se mantiene: 21.5 % en 2015–19 frente a 8.7 % en 2022–26. Es un análisis de sensibilidad bajo un supuesto, no una cota del efecto real de los tokens (capa 2).
- **F50** (minor, segment 58): «Cadena de bloques» repeats the first-use glossary form; at this point the glossary specifies «blockchain».  
  Proposed fix: El escaneo confirmatorio volvió a leer la misma blockchain que el escaneo exploratorio
- **F51** (minor, segment 58): «Con divisiones» can be read as arithmetic rather than breakdowns of the data.  
  Proposed fix: con desgloses que no estaban disponibles en el primer escaneo.
- **F52** (major, segment 60): «Apuntaba en contra de que bitcoin se convirtiera» can sound as though the trend worked against adoption rather than providing evidence against that interpretation.  
  Proposed fix: lo que era un indicio en contra de que bitcoin se estuviera convirtiendo en una unidad de cuenta
- **F53** (major, segment 61): «La proporción neta redonda» attaches roundness to the share rather than to the amounts; «apagamiento del redondeo» obscures the decline in its frequency.  
  Proposed fix: Entre las salidas pequeñas en la cadena, la proporción neta de importes redondos en dólares supera la obtenida con el criterio principal de redondeo en bitcoin. En diez años, la mayor parte del cambio en la brecha se debió a que los importes redondos en bitcoin se hicieron menos frecuentes.
- **F54** (major, segment 62): «Cuánto impulsa el patrón el paso fijo» leaves it unclear whether the step drives the pattern or the pattern drives the step.  
  Proposed fix: en qué medida el paso fijo en sats explica el patrón
- **F55** (minor, segment 65): «Los importes [...] son lo que cuenta este estudio» can be read as what matters, rather than what the study counts.  
  Proposed fix: Si tú mismo usas bitcoin, este estudio contabiliza los importes que introduces en tu billetera, ya sea en dólares o en sats.
- **F56** (critical, segment 68): «Salidas simples pequeñas» attaches the structural classification to outputs rather than transactions. «Importes de 1000 sats» can mean amounts equal to 1000 sats; «frente a» also leaves the stated decline implicit.  
  Proposed fix: En 2025, el 2.0 % de las salidas pequeñas en transacciones simples eran múltiplos exactos de 10 000 sats, frente al 3.9 % de salidas redondas en dólares. Si se cuentan también los múltiplos de 1000 sats, el redondeo en bitcoin llega al 5.6 %, por debajo de aproximadamente el 21 % de 2015–19.
- **F57** (major, segment 73): «¿Identifican a quién envía el dinero?» can be read as asking who receives the money. The question is about the sender.  
  Proposed fix: ¿Identifican quién envía el dinero?
- **F58** (critical, segment 76): «Salidas simples grandes» applies «simple» to outputs. «Por debajo de la cuadrícula» does not clearly identify the minimum amount that can qualify.  
  Proposed fix: Alrededor del 11 % de las salidas grandes en transacciones simples son múltiplos exactos de 10 000 sats, como 0.25 o 1.5 BTC, frente al 0.4 % de salidas redondas en dólares. Las salidas pequeñas pueden tener importes inferiores a 10 000 sats, el primer múltiplo positivo que cumple el criterio; las grandes nunca quedan por debajo de ese mínimo.
- **F59** (major, segment 76): «Evidencia sobre precios en ningún sentido» obscures what «either way» refers to: pricing in bitcoin or in dollars.  
  Proposed fix: Por eso no lo interpretamos como evidencia de que se fijen precios en una moneda u otra.
- **F60** (minor, segment 81): «¿Nuevo en nuestra forma de trabajar?» is a literal English construction.  
  Proposed fix: <b>¿Es la primera vez que lees sobre nuestra forma de trabajar?</b>
- **F61** (minor, segment 84): «Cómo se comprobó todo» adds a claim of comprehensiveness; «se sostiene por sí solo» can sound like a claim about the strength of the article's argument rather than whether readers need this layer.  
  Proposed fix: y cómo se comprobó el estudio. Para especialistas; el artículo anterior se entiende sin leer esta capa.
- **F62** (minor, segment 89): «Nada las separa» sounds like physical separation rather than the lack of a distinction in the data or method.  
  Proposed fix: Se incluyen las salidas de cambio: no se distinguen de las demás
- **F63** (major, segment 91): «Una o dos salidas, que no sea una consolidación» has no explicit singular referent for the exclusion. It is the transaction that must not be a consolidation.  
  Proposed fix: Transacción con una o dos salidas, excluidas las consolidaciones. Lote: diez o más salidas. Consolidación: una salida a partir de tres o más entradas
- **F64** (major, segment 95): «Según la hora del bloque» can mean the time of day alone. Matching to a daily UTC price uses the block timestamp.  
  Proposed fix: asignado según el sello de tiempo del bloque
- **F65** (major, segment 101): «Salidas contadas de la misma forma» can mean outputs counted in the same manner, losing transaction shape as a denominator restriction.  
  Proposed fix: Recuento dividido entre el total de salidas contabilizadas en la misma categoría de forma de transacción, tamaño y año
- **F66** (major, segment 104): «Por debajo de esa cuadrícula» is an unclear calque where the issue is that an output cannot reach the first qualifying multiple. «Aplicada a ambas monedas» can also sound like a completed application.  
  Proposed fix: Replace «quedaron por debajo de esa cuadrícula» with «quedaron por debajo de ese mínimo de 10 000 sats», «Por encima de la cuadrícula» with «Por encima de ese mínimo», and «demasiado pequeñas para la cuadrícula de 10 000 sats» with «con importes inferiores a ese mínimo de 10 000 sats». End with: «Para el próximo escaneo se prevé una prueba que varíe con la magnitud del importe y se aplique a ambas monedas.»
- **F67** (major, segment 105): «El conjunto de dólares es estrecho» obscures that the set of eligible round dollar figures is narrow. «Probado» can also be read as proven rather than tested.  
  Proposed fix: <b>Factores que desfavorecen la medida en dólares:</b> la volatilidad oculta importes redondos en dólares (efecto evaluado en días tranquilos). Las salidas de inscripciones inflan la medida en bitcoin en 2023. El conjunto de importes que cuentan como redondos en dólares es reducido (30, 40 y 75 dólares no cuentan), mientras que todos los múltiplos de 10 000 sats sí cuentan.
- **F68** (major, segment 106): «Comprar X dólares» can mean buying dollars; «sin ningún precio» can mean free of charge; «billeteras denominadas en sats» denominates the wallets, not their amounts.  
  Proposed fix: Las billeteras que permiten introducir importes en moneda fiduciaria y los retiros del tipo «comprar el equivalente a X dólares en bitcoin» generan salidas redondas en dólares que no corresponden a un precio. Las billeteras que expresan los importes en sats suelen usar importes como 5000 o 21 000 sats, que solo cuentan en el nivel de 1000 sats.
- **F69** (critical, segment 107): «Restar el 0.01 % a 10 000 sats y el 0.1 % a 1000» reads as subtraction from sat amounts, not from the measured shares at those levels. The remaining lead is also a difference in shares.  
  Proposed fix: El ajuste del protocolo para los sats, basado en un supuesto de azar uniforme (restar 0.01 puntos porcentuales de la proporción del nivel de 10 000 sats y 0.1 puntos porcentuales de la del nivel de 1000 sats), no invierte ningún resultado, pero reduce a 0.03 puntos porcentuales la ventaja de los importes redondos al nivel de 1000 sats sobre los redondos en dólares en 2026.
- **F70** (minor, segment 107): «Neta de un fondo de azar» is an opaque calque of the chance baseline adjustment.  
  Proposed fix: La cifra en dólares está corregida por el nivel de referencia esperado por azar, mientras que la cifra en bitcoin es bruta.
- **F71** (critical, segment 110): «1.933 veces más anchas» can mean 1.933 times wider in addition to the original width. «No cambia ninguna prueba» can refer to the test design rather than the result.  
  Proposed fix: En escala logarítmica, el ancho de las bandas de azar es 1.933 veces el de la banda cercana, no exactamente 2. Usar esa razón exacta reduce la proporción en dólares de cada año en unos 0.1 puntos porcentuales (2025: del 3.94 % al 3.82 %) y no cambia el resultado de ninguna prueba ni el orden de las medidas.
- **F72** (minor, segment 110): «La fuente de precios y su momento» makes the timing sound like a property of the source rather than of the price used.  
  Proposed fix: <b>Medición:</b> la fuente de precios, el momento al que corresponden esos precios y la corrección por azar.
- **F73** (major, segment 111): «Los intervalos [...] remuestrean días» confuses the intervals with the procedure used to calculate them. «Error [...] del momento» does not identify the timing at issue.  
  Proposed fix: Para calcular los intervalos de los días tranquilos se remuestrean días. Esos intervalos no cubren errores debidos a la fuente de precios, al momento al que corresponden los precios ni a la especificación.
- **F74** (minor, segment 112): «Cercana menos la mitad del fondo» does not clearly identify the two shares in the calculation.  
  Proposed fix: (la proporción de salidas en la banda cercana menos la mitad de la proporción en las bandas de azar).
- **F75** (minor, segment 117): «9 dic.» omits the Spanish date connector and does not follow the glossary's date form.  
  Proposed fix: 2026 (hasta el 9 de diciembre)
- **F76** (major, segment 119): «Las salidas del segundo escaneo» can be mistaken for Bitcoin transaction outputs, rather than the data the scan produced.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo
- **F77** (critical, segment 127): «Salidas simples pequeñas» misattaches the structural class; «dólares por delante de bitcoin a 10 000 sats» obscures which two shares T2 compares.  
  Proposed fix: Salidas pequeñas en transacciones simples: la proporción redonda en dólares supera la de múltiplos de 10 000 sats en 2025 y 2026
- **F78** (major, segment 133): «Salidas pequeñas, con forma de lote frente a simples» classifies outputs rather than transactions. «Sin criterio de superación» is less explicit than stating that no pass/fail result is assigned.  
  Proposed fix: Salidas pequeñas en transacciones con forma de lote frente a salidas pequeñas en transacciones simples (se informa el resultado, sin clasificar la prueba como superada o no superada)
- **F79** (major, segment 136): «Proporción de 1000 sats» can refer to outputs of exactly 1000 sats instead of all exact multiples.  
  Proposed fix: Proporción de salidas con importes que son múltiplos exactos de 1000 sats más baja en 2022–26 que en 2015–19
- **F80** (critical, segment 139): «Y desde 2016» can mean that the result has held since 2016, rather than that one check starts the comparison period in 2016.  
  Proposed fix: T5 se mantiene al excluir los meses de apuestas y spam de 2015 y también al iniciar el período de comparación en 2016
- **F81** (major, segment 142): «Salidas simples grandes» applies the structural label to outputs rather than transactions.  
  Proposed fix: Salidas grandes en transacciones simples: bitcoin por delante de los dólares
- **F82** (critical, segment 146): «En todos los días» can be read as a result for each individual day, rather than for a comparison pooling all days.  
  Proposed fix: Clase C1: 2025 al incluir todos los días, al limitarse a los días tranquilos y al limitarse a los días muy tranquilos
- **F83** (critical, segment 147): «Se cuenta a 10 000 sats o más» can be read as counting all outputs at or above 10 000 sats. «El descenso de 10 000 sats» can mean the magnitude of the decline was 10 000 sats.  
  Proposed fix: La ventaja del dólar solo se mantiene cuando se usa el nivel de redondeo en bitcoin de 10 000 sats o uno superior. […] El descenso de la proporción de múltiplos de 10 000 sats (16.24 % en 2015–19 frente a 2.99 % en 2022–26) no se evaluó en una prueba congelada y se presenta solo como resultado descriptivo.
- **F84** (critical, segment 149): «A menos de un 3 % aproximadamente» introduces a strict less-than comparison where the source says within about 3%.  
  Proposed fix: Aquí, un día tranquilo es aquel en que la diferencia entre el máximo y el mínimo diarios del precio de bitcoin (Kraken XBTUSD) queda dentro de un margen de aproximadamente el 3 %.
- **F85** (major, segment 149): «Salidas simples pequeñas» applies the structural class to the outputs.  
  Proposed fix: La tabla repite, solo para los días tranquilos, la comparación entre las medidas de redondeo para las salidas pequeñas en transacciones simples
- **F86** (minor, segment 149): «Intervalo bootstrap por días al 95 % de la diferencia» makes the object and level of the interval difficult to parse. «Algo demasiado estrechos» is a calque of the limitation.  
  Proposed fix: «Empate» significa que el intervalo del 95 % para la diferencia, calculado mediante remuestreo bootstrap de días (10 000 extracciones, semilla fija), incluye el cero; no significa que las proporciones sean iguales. El bootstrap remuestrea días individuales, así que ignora los vínculos entre días contiguos y los intervalos quedan un poco más estrechos de lo que deberían.
- **F87** (major, segment 153): «Redondo a 10 000 sats» can suggest rounding to a target amount rather than testing for exact multiples.  
  Proposed fix: Múltiplos exactos de 10 000 sats
- **F88** (minor, segment 154): «Puntos» leaves the unit implicit in a standalone column heading. The interval is for a difference between percentage shares.  
  Proposed fix: Intervalo del 95 %, dólares menos bitcoin (puntos porcentuales)
- **F89** (minor, segment 193): «8 dic.» omits the Spanish date connector and does not follow the glossary's date form.  
  Proposed fix: 2026 (hasta el 8 de diciembre)
- **F90** (critical, segment 197): «En todos los días» and «respecto a todos los días» can imply a result on each day, rather than estimates that include all days.  
  Proposed fix: Use «al incluir todos los días en la comparación» for both occurrences of «en todos los días», and «respecto al análisis que incluye todos los días» for «respecto a todos los días».
- **F91** (minor, segment 197): «2021 tiene demasiados pocos días para juzgar» is an unidiomatic rendering of the insufficient number of qualifying days.  
  Proposed fix: También es 2025 en los días muy tranquilos (rango dentro del 2 %); con ese criterio hay muy pocos días de 2021 para determinar qué medida va por delante, y en 2023 van por delante los dólares.
- **F92** (critical, segment 198): «Población de los días tranquilos» can refer to days rather than outputs; «usó las transacciones simples como principal» leaves out the population label. «Se confirmó en el código» turns committing an implementation choice into confirming it.  
  Proposed fix: La enmienda define como población para la comprobación en días tranquilos las salidas de menos de 100 dólares de todas las formas de transacción combinadas, con el desglose por forma como análisis secundario. Nuestro código usó las transacciones simples como población principal. Esa elección quedó asentada en un commit del código y en el registro antes de la ejecución, pero no figura en el texto congelado. Ambas poblaciones dan 2025 y la clase C1.
- **F93** (critical, segment 198): «En todos los días» can imply day-by-day results, and «estado del bootstrap» does not identify the classification used to date the calm-day crossover.  
  Proposed fix: Use «tanto al incluir todos los días (3.66 % frente a 2.34 %) como al limitarse a los días tranquilos (4.74 % frente a 2.30 %)». Then: «El año de cruce al incluir todos los días se determina con estimaciones puntuales; para los días tranquilos se usa la clasificación que resulta del bootstrap.»
- **F94** (critical, segment 198): «Los primeros días de Kraken [...] son escasos» suggests there are few dates. «Thin» refers to sparse trading, which explains the mention of single-trade days.  
  Proposed fix: En los primeros días con datos de Kraken (octubre de 2013) hubo pocas operaciones, y los días con una sola operación cuentan como tranquilos.
- **F95** (major, segment 200): «Redondas a 1000 sats» can be read as rounded to a target rather than qualifying as exact multiples.  
  Proposed fix: Cada fila compara la proporción de salidas pequeñas con importes que son múltiplos exactos de 1000 sats en un período inicial con la misma proporción en 2022–26.
- **F96** (minor, segment 207): «Ataque de inundación» is a literal rendering that can sound like a physical flood rather than network saturation.  
  Proposed fix: Se excluyen del período inicial los meses de julio a septiembre de 2015 (el ataque de saturación de 2015)
- **F97** (minor, segment 210): «Sensibilidad a los tokens» can sound like a property of the measure rather than the label for an exploratory analysis.  
  Proposed fix: Análisis de sensibilidad a los tokens (exploratorio)
- **F98** (critical, segment 211): «Salidas simples pequeñas» applies «simple» to outputs. «Toda salida por encima de ese nivel» can be read as an amount cutoff rather than as excess outputs above a count cap.  
  Proposed fix: El recuento de salidas pequeñas en transacciones simples en 2022–26 se limita al nivel de 2022 (60.0 millones al año, con un límite proporcional a los 343 días incluidos en 2026), y se supone que las salidas que exceden ese recuento no aportan ningún importe redondo en bitcoin. Esto reduce los denominadores recientes, por lo que aumentan las proporciones recientes.
- **F99** (critical, segment 214): «Todo el crecimiento [...] no tiene redondeo» obscures the assumption about additional outputs; «no es un límite» does not clearly distinguish a sensitivity result from a bound.  
  Proposed fix: La fila sobre los tokens supone que ninguna de las salidas adicionales respecto al recuento de 2022 es redonda en bitcoin. Muestra el resultado bajo ese supuesto; no constituye una cota del efecto real de las salidas de tokens.
- **F100** (major, segment 216): «Salidas» confuses generated research artefacts with transaction outputs. «Independiente» asserts more than «separate» about the AI red team.  
  Proposed fix: Una revisión de artefactos técnicos examinó línea por línea los resultados generados. Después, en una revisión aparte, un equipo rojo de IA contrastó el borrador de la página con el protocolo, el código y los resultados generados. Ninguna de las dos revisiones cambió el resultado de ninguna prueba.
- **F101** (major, segment 218): «Contó la precisión decimal» suggests counting rather than measuring precision, and «salidas distintas de cero» leaves implicit that nonzero refers to the outputs' amounts.  
  Proposed fix: Midió la precisión decimal de unos 1.28 mil millones de salidas con importes distintos de cero hasta el bloque 613 999.
- **F102** (major, segment 218): «En los últimos años» can anchor the reported figure to the present study rather than the years covered by the 2020 work.  
  Proposed fix: a más del 70 % en los últimos años analizados por ese trabajo (60.1 % en el conjunto de todos los años)
- **F103** (minor, segment 218): «Las primeras anomalías» can refer to the first anomalies identified, not necessarily anomalies in the early years. «Ataque de inundación» repeats the calque in segment 207.  
  Proposed fix: Atribuyó las anomalías de los primeros años a las recompensas coinbase, las apuestas con dados y el ataque de saturación de julio de 2015
- **F104** (major, segment 219): «Kappos y coautores [...], un estudio» puts a study in apposition to its authors. «Una cuadrícula de satoshis escalada a aproximadamente 1 dólar» does not clearly say that about $1 is the spacing.  
  Proposed fix: En su estudio sobre métodos de agrupación de direcciones, Kappos y sus coautores (2024, arXiv 2403.00523) parten del supuesto de que "users frequently think in terms of dollars" («los usuarios piensan con frecuencia en dólares»): una de sus reglas identifica el pago dentro de una transacción como la salida cuyo importe es un múltiplo de un paso en satoshis equivalente a aproximadamente 1 dólar al precio de ese día.
- **F105** (major, segment 219): «Transferencias [...] enteras» can describe entire transfers, rather than amounts in whole dollars.  
  Proposed fix: las transferencias individuales tienen importes en dólares enteros con mucha más frecuencia que las transferencias incluidas en transacciones con varias transferencias
- **F106** (major, segment 219): «Resultados de datos» is a calque, and «resultados de la revisión» can mean findings from a review rather than results from the revision.  
  Proposed fix: (código, datos generados y resultados de la versión revisada)
- **F107** (major, segment 220): «Descontado el azar en el lado del dólar, dividido por forma» makes it unclear what is split. The breakdown is of the measurements by transaction shape and size.  
  Proposed fix: Nosotros medimos ambos tipos de redondeo, con un ajuste por azar para los dólares y un desglose por forma de transacción y tamaño, usando todos los bloques desde 2010
- **F108** (critical, segment 220): «En todos los días y en los días tranquilos» can be read as a lead on each day, not as a lead in two pooled comparisons.  
  Proposed fix: tanto al incluir todos los días como al considerar solo los días tranquilos
- **F109** (minor, segment 220): «Apagamiento de los importes» is a calque; the measured change is a fall in frequency.  
  Proposed fix: La mayor parte del cambio a largo plazo se debe a que los importes redondos en bitcoin se hicieron menos frecuentes, algo que BitMEX ya había observado al medir el redondeo en bitcoin.
- **F110** (minor, segment 236): «Cada uno respondido» is an unidiomatic passive calque.  
  Proposed fix: Hecho (10 de diciembre de 2026): 25 hallazgos; se respondió a cada uno (capa 3)
- **F111** (minor, segment 238): «Cada uno respondido» is an unidiomatic passive calque.  
  Proposed fix: Hecho (10 de diciembre de 2026): 15 hallazgos; se respondió a cada uno (capa 3)
- **F112** (minor, segment 240): «Cada uno respondido» is an unidiomatic passive calque.  
  Proposed fix: Hecho (10 de diciembre de 2026): 12 hallazgos; se respondió a cada uno (capa 3)
- **F113** (major, segment 249): «La salida congelada» confuses the product of a check with a transaction output. «No son nuestras para cambiarles la licencia» obscures the disclosure that the project cannot relicense the two series.  
  Proposed fix: Use «y el resultado congelado de la comprobación en días tranquilos». Begin the next sentence with «No tenemos derecho a publicar las dos series de precios con otra licencia:».
- **F114** (minor, segment 250): «Vuelve a dibujar cada tabla y gráfico» sounds like drawing tables rather than regenerating the published artefacts.  
  Proposed fix: regenera todas las tablas y todos los gráficos
- **F115** (minor, segment 251): «Registro de protocolos» drops the fixed glossary term «registro contable» for «ledger».  
  Proposed fix: registro contable de protocolos
- **F116** (minor, segment 252): «El equipo rojo de IA [...] sin editar» can refer to the team itself rather than to its review being published unedited.  
  Proposed fix: la revisión de artefactos, el informe del equipo rojo de IA (25 hallazgos) y las dos revisiones externas por IA

## Could not verify

- The supplied segments end at the «How to cite» heading, so the citation text and its compliance with the glossary's title rule could not be checked.
- The contents of linked files, logs, data, and reviews were not supplied; references to them were checked against the English segments only.

# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `62b483b45b5ab2853aa1fb553ec376a7cd7d414e41bfb082c95f60999eddb220`; 31926 tokens in, 16107 out; about $0.11.

## Verdict

Publicable como traducción etiquetada solo después de aplicar las correcciones indicadas. Los cambios más importantes afectan a la definición del redondeo en sats, el umbral de los días tranquilos y la identificación de los datos que aún no se habían abierto al fijar las predicciones.

## Findings

- **F1** (critical, segment 2): «Predicciones fijadas» no conserva el estado de «frozen», para el que el glosario prescribe «congeladas». Además, «cada bloque […], probado» hace que la prueba parezca recaer sobre cada bloque, no sobre las predicciones.  
  Proposed fix: Se analizaron todos los bloques desde 2010 y se pusieron a prueba predicciones congeladas antes de abrir los datos.
- **F2** (minor, segment 9): «Una medida de bitcoin más fina» puede leerse como una medición del valor o la cantidad de bitcoin. La medida más fina es la del redondeo.  
  Proposed fix: con una medida más fina del redondeo en bitcoin, bitcoin sigue por delante.
- **F3** (major, segment 11): «Los dólares redondos superan a la principal medida de bitcoin redondo» contrapone una moneda a una medida. Se comparan los importes que cumplen cada criterio.  
  Proposed fix: Así que hoy los importes redondos en dólares son más frecuentes que los que cumplen el criterio principal de redondeo en bitcoin.
- **F4** (critical, segment 13): «Antes de abrir los datos del segundo escaneo» no distingue los datos generados por el escaneo de los datos que se usaron para ejecutarlo. «The second scan’s outputs» se refiere a los primeros.  
  Proposed fix: Las predicciones se congelaron y se sellaron en el tiempo antes de abrir los datos generados por el segundo escaneo, y se pusieron a prueba en una sola ejecución.
- **F5** (major, segment 13): «Con una sensibilidad exploratoria del denominador» suena a una propiedad del denominador, no a una comprobación que lo modifica.  
  Proposed fix: y también en un análisis exploratorio de sensibilidad que ajusta el denominador para tener en cuenta las salidas de tokens.
- **F6** (minor, segment 20): «En ninguna de las dos» deja tácito un sustantivo que no aparece en la oración anterior.  
  Proposed fix: La mayoría no son redondas en ninguna de las dos monedas.
- **F7** (critical, segment 21): «Son cada vez menos frecuentes» afirma que la frecuencia sigue disminuyendo. «Have faded» solo dice que han perdido frecuencia.  
  Proposed fix: Los importes redondos en bitcoin se han vuelto menos frecuentes entre las salidas pequeñas
- **F8** (minor, segment 23): En «Redondo en dólares se mantiene entre…», lo que se mantiene en ese intervalo es la proporción, no el criterio.  
  Proposed fix: La proporción de salidas redondas en dólares se mantiene entre el 1.7 % y el 5.1 % sin una tendencia clara.
- **F9** (minor, segment 24): «Las cifras de bitcoin redondo de 2023» puede confundirse con los propios importes. Lo que podría estar inflado es la proporción que mide el redondeo.  
  Proposed fix: La proporción de salidas redondas en bitcoin en 2023 puede estar inflada por salidas de <dfn>inscripciones</dfn>
- **F10** (minor, segment 32): «La naranja sólida» es un calco de «solid orange»; se refiere al relleno de la barra, no a su consistencia.  
  Proposed fix: La barra naranja de relleno sólido cuenta los múltiplos exactos de 10 000 sats
- **F11** (minor, segment 38): «Principal medida de bitcoin redondo» no sigue la formulación clara «redondeo en bitcoin» usada en otros segmentos.  
  Proposed fix: los importes redondos en dólares superan ya en número a los que cumplen el criterio principal de redondeo en bitcoin.
- **F12** (minor, segment 40): «Un pago tecleado como exactamente 50 dólares» es un calco. Lo que se introduce es el importe del pago.  
  Proposed fix: un pago cuyo importe se introduce como 50 dólares exactos puede quedar fuera de nuestra banda de ±1 % y no contarse.
- **F13** (major, segment 42): «Una prueba de bitcoin que se ajuste al importe» no deja claro que el criterio de redondeo debe variar con la magnitud del importe.  
  Proposed fix: En cuanto al paso en sats, hace falta una prueba de redondeo en bitcoin que varíe con la magnitud del importe.
- **F14** (major, segment 44): «Una compra de 50 dólares de bitcoin» puede hacer que los dólares parezcan lo comprado. Se compran bitcoin por ese valor.  
  Proposed fix: y si un importe redondo de 50 dólares es un precio o una compra de bitcoin por 50 dólares.
- **F15** (major, segment 49): «Estos datos no permiten separarlo» deja sin referente claro el pronombre. La limitación es que no se pueden separar las salidas de cambio de las demás.  
  Proposed fix: Estos datos no permiten separar las salidas de cambio de las demás.
- **F16** (minor, segment 50): «Aquí solo hay salidas pequeñas» suena a una descripción de lo que existe, no a una delimitación de lo que se analiza.  
  Proposed fix: Aquí solo se analizan salidas pequeñas <i>en la cadena</i>.
- **F17** (major, segment 51): En «un importe […] podría ser alguien comprando […] o una billetera», el importe se equipara con una persona o una billetera. Son dos orígenes posibles del importe observado.  
  Proposed fix: Un importe redondo de 50 dólares podría corresponder a una compra de bitcoin por 50 dólares o al uso de una billetera que acepta importes en dólares, en vez de a un precio de 50 dólares.
- **F18** (minor, segment 51): «Descuento de la comisión del importe» añade que la deducción se hace del importe. Aquí el inglés solo dice «fee deduction»; en el segmento 246 sí especifica de qué se deduce.  
  Proposed fix: deducción de comisiones
- **F19** (minor, segment 53): «Data la ventaja duradera en 2025» no indica con naturalidad que la regla fecha el inicio de esa ventaja.  
  Proposed fix: Por eso la regla que fijamos de antemano sitúa en 2025 el inicio de la ventaja sostenida.
- **F20** (critical, segment 54): «Las salidas que exceden el número de 2022» puede leerse como un umbral aplicado al importe de cada salida. El supuesto se aplica al excedente en el número de salidas respecto del nivel de 2022.  
  Proposed fix: Si se supone que ninguna de las salidas que se cuentan por encima del nivel de 2022 es redonda en bitcoin, el descenso se mantiene: 21.5 % en 2015–19 frente a 8.7 % en 2022–26.
- **F21** (minor, segment 54): «Es una sensibilidad bajo un supuesto» no nombra la comprobación que se hizo.  
  Proposed fix: Es un análisis de sensibilidad basado en un supuesto, no una cota del efecto real de los tokens (capa 2).
- **F22** (minor, segment 55): «Cadena de bloques» vuelve a usarse para «blockchain» después de su primera aparición en el segmento 6. El glosario prescribe «blockchain» en los usos posteriores.  
  Proposed fix: volvió a leer la misma blockchain que el escaneo anterior que las sugirió
- **F23** (major, segment 58): «La proporción neta […] está por encima de la principal medida» compara una proporción con un criterio. El inglés compara dos proporciones.  
  Proposed fix: la proporción neta de importes redondos en dólares supera la proporción de importes que cumplen el criterio principal de redondeo en bitcoin.
- **F24** (minor, segment 59): «Hasta donde encontramos» y «un recuento, uno junto al otro» son calcos; no queda claro que se trata de un solo recuento comparativo y que la afirmación de novedad se limita a la búsqueda de los autores.  
  Proposed fix: <b>Qué aporta este estudio:</b> según lo que encontramos, es el primer recuento comparativo de importes redondos en dólares y en bitcoin en las mismas salidas en la cadena, por tamaño, a lo largo de toda la historia de Bitcoin.
- **F25** (major, segment 62): «Que se ajuste al importe» puede entenderse como ajustar la prueba a posteriori para cada caso. La pregunta es si una prueba que varía con la magnitud del importe da el mismo resultado.  
  Proposed fix: ¿Una prueba de redondeo en bitcoin que varíe con la magnitud del importe muestra el mismo patrón?
- **F26** (major, segment 65): «No es lo que cobra ninguna tienda» deja impreciso el referente de «es» y puede leerse como si se negara que los importes observados puedan coincidir con precios. La frase delimita lo que el estudio muestra.  
  Proposed fix: Eso no muestra lo que cobra ninguna tienda ni dice nada sobre bitcoin como inversión.
- **F27** (minor, segment 68): «Por debajo de alrededor del 21 %» es un encadenamiento poco natural. Debe quedar claro que la aproximación se aplica a la cifra anterior.  
  Proposed fix: Si se cuentan también los múltiplos de 1000 sats, la proporción de salidas redondas en bitcoin llega al 5.6 %, frente a aproximadamente el 21 % en 2015–19.
- **F28** (major, segment 72): «A 1000 sats» puede leerse como un importe individual. Se refiere al nivel del criterio de redondeo.  
  Proposed fix: Con el criterio de múltiplos de 1000 sats, el redondeo en bitcoin sigue por delante.
- **F29** (minor, segment 74): «Salidas elegibles» es un calco poco claro en este contexto: son las salidas que cumplen los criterios de inclusión. La misma expresión aparece en el segmento 141.  
  Proposed fix: Contamos importes y fechas de las salidas que cumplen los criterios de inclusión y solo publicamos totales.
- **F30** (minor, segment 81): La cita de la página propia «Why Bitcoin fees are more on small transactions» conserva el título inglés, pero omite la traducción entre corchetes que exige el glosario.  
  Proposed fix: <a href="/research/why-bitcoin-fees-weigh-more-on-small-transactions/">Why Bitcoin fees are more on small transactions [Por qué las comisiones de Bitcoin pesan más en las transacciones pequeñas]</a>
- **F31** (critical, segment 81): «Las comisiones se llevan la mayor proporción de las transacciones pequeñas» puede significar que las comisiones afectan al mayor número de transacciones pequeñas. El hallazgo se refiere a la proporción del importe que representan las comisiones.  
  Proposed fix: y encuentra que las comisiones representan la mayor proporción del importe en las transacciones pequeñas.
- **F32** (minor, segment 85): El enlace a la nota metodológica propia deja solo la traducción de la frase que la identifica. Cuando se cita una página propia, el glosario pide conservar el título inglés y añadir la traducción.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results [Por qué fijamos nuestras pruebas antes de mirar los resultados].</a>
- **F33** (minor, segment 86): «Se vuelve a ejecutar […] cada hallazgo» presenta el hallazgo como algo ejecutable. Lo que se repite es la prueba o ejecución que lo sustenta.  
  Proposed fix: <a href="/methods/">Nuestros métodos: cómo ponemos a prueba cada hallazgo, repetimos la prueba y revisamos el hallazgo.</a>
- **F34** (minor, segment 87): «Sugiera» cambia a «usted», frente al tuteo de las llamadas a la acción del resto de la página.  
  Proposed fix: Sugiere una pregunta de investigación
- **F35** (minor, segment 88): «Sugiera» cambia a «usted», frente al tuteo de las llamadas a la acción del resto de la página.  
  Proposed fix: Sugiere una pregunta de investigación
- **F36** (minor, segment 89): «Cada una tiene que superar» omite el matiz de «still»: entrar en la lista no exime de las comprobaciones habituales.  
  Proposed fix: y, aun así, cada pregunta debe superar nuestras comprobaciones habituales de investigación.
- **F37** (minor, segment 89): «Su nombre», «su dirección» y «Puede» continúan el cambio a «usted» en una página que por lo demás tutea al lector.  
  Proposed fix: Solo guardamos la pregunta, nunca tu nombre ni tu dirección. Puedes <a href="https://github.com/theeconomicnode/theeconomicnode/issues/new?template=reader-question.yml&amp;study=does-anyone-price-in-bitcoin&amp;title=Question%3A%20">sugerirla en GitHub</a> o <a href="mailto:research@theeconomicnode.com?subject=Research%20question%3A%20Does%20anyone%20price%20in%20bitcoin%3F">por correo electrónico</a>.
- **F38** (critical, segment 101): «Antes de abrir los resultados del segundo escaneo» puede confundirse con los resultados de las pruebas. Lo que se abrió antes de ejecutar las pruebas fueron los datos generados por el escaneo.  
  Proposed fix: Redactamos nuestras predicciones y las sellamos en el tiempo en Bitcoin antes de abrir los datos generados por el segundo escaneo; después ejecutamos las pruebas una sola vez.
- **F39** (major, segment 102): «La proporción neta redonda en dólares» hace que «redonda» modifique a «proporción», no a las salidas o sus importes.  
  Proposed fix: la proporción neta de salidas con importes redondos en dólares está por encima de la de salidas con importes que son múltiplos exactos de 10 000 sats en 2025 y 2026.
- **F40** (major, segment 104): «Pero la prueba de bitcoin más fina no» deja entender que la prueba no se mantuvo, en lugar de decir que no se superó.  
  Proposed fix: cuando se mantienen el cruce principal y el descenso, pero no se supera la prueba con el criterio más fino de redondeo en bitcoin.
- **F41** (minor, segment 105): «2023–24 quedaron empatados» presenta los años como los contendientes. Lo que se clasifica como empate es la comparación entre las dos medidas en esos años.  
  Proposed fix: y en 2023–24 la comparación se clasificó como empate.
- **F42** (major, segment 107): «Una clasificación ordena los resultados» puede implicar que los coloca en un orden, no que les asigna categorías. «Una interpretación lee lo que significa el patrón» es un calco poco claro.  
  Proposed fix: una clasificación asigna los resultados a categorías según reglas fijadas de antemano, una inferencia va más allá de los datos contados con una comprobación estadística y una interpretación propone una lectura del significado del patrón.
- **F43** (critical, segment 108): «Eran redondas a 10 000 sats» puede significar que se redondearon las salidas a ese nivel. El dato cuenta importes que ya son múltiplos exactos.  
  Proposed fix: el 3.9 % tenía un importe redondo en dólares (descontado el azar) y el 2.0 % tenía un importe que era múltiplo exacto de 10 000 sats.
- **F44** (critical, segment 109): «Contando hasta 1000 sats» parece fijar un límite superior de importe. La cifra corresponde al criterio que cuenta los múltiplos exactos de 1000 sats.  
  Proposed fix: Con el criterio de múltiplos exactos de 1000 sats, el 5.6 % de esas mismas salidas eran redondas en bitcoin, así que a ese nivel más fino el redondeo en bitcoin sigue por delante.
- **F45** (critical, segment 110): «Salidas simples pequeñas» atribuye la clase «simple» a las salidas y «redondas a 1000 sats» no indica que se miden múltiplos exactos del importe.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción con importes que eran múltiplos exactos de 1000 sats promedió el 21.5 % en 2015–19 y el 6.7 % en 2022–26.
- **F46** (critical, segment 112): «Eran redondas a 10 000 sats» no distingue una operación de redondeo de la condición de ser un múltiplo exacto.  
  Proposed fix: el 10.9 % tenía un importe que era múltiplo exacto de 10 000 sats, frente al 0.4 % con un importe redondo en dólares.
- **F47** (minor, segment 113): «2023–24 quedaron empatados» atribuye el empate a los años en lugar de a la comparación entre medidas.  
  Proposed fix: y en 2023–24 la comparación se clasificó como empate.
- **F48** (critical, segment 114): «Redondeo a 10 000 sats» y «redondeo a 1000 sats» sugieren que se modifican los importes. La clasificación compara las proporciones de importes que ya son múltiplos exactos.  
  Proposed fix: La ventaja del dólar se mantiene frente a la proporción de importes que son múltiplos exactos de 10 000 sats, no frente a la de los que son múltiplos exactos de 1000 sats.
- **F49** (minor, segment 125): «Los máximos y mínimos diarios de Kraken XBTUSD» deja unido el nombre de la fuente al identificador sin indicar qué representa este último.  
  Proposed fix: los máximos y mínimos diarios del par XBTUSD de <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>
- **F50** (critical, segment 127): «Bandas […] que son aproximadamente el doble de anchas» puede atribuir ese ancho a cada banda por separado. La relación de anchos que justifica descontar la mitad se refiere al ancho combinado de las bandas de azar.  
  Proposed fix: La proporción presentada es la proporción de la banda cercana menos la mitad de la proporción en las bandas situadas a un 3–5 % de distancia. En conjunto, esas bandas tienen aproximadamente el doble del ancho de la banda cercana.
- **F51** (minor, segment 136): «A favor del lado del dólar» es un calco y rompe el paralelismo con «En contra de la medida en dólares» del segmento anterior.  
  Proposed fix: <b>A favor de la medida en dólares:</b>
- **F52** (critical, segment 137): «Restar 0.01 puntos […] y 0.1» y «0.03 puntos» dejan sin identificar la unidad. Son restas absolutas de proporciones expresadas como porcentajes y una diferencia en puntos porcentuales, no cambios porcentuales relativos. «Importes redondos a 1000 sats» también puede sugerir una operación de redondeo.  
  Proposed fix: El ajuste del protocolo para los sats bajo un supuesto de azar uniforme (restar 0.01 puntos porcentuales a la proporción de múltiplos exactos de 10 000 sats y 0.1 puntos porcentuales a la de múltiplos exactos de 1000 sats) no invierte ningún resultado, pero reduce a 0.03 puntos porcentuales la ventaja de los múltiplos exactos de 1000 sats sobre los importes redondos en dólares en 2026.
- **F53** (minor, segment 138): «Cómo cuenta la gente» puede entenderse como una forma de contar números en general. En este contexto, la inferencia se refiere a la moneda en que las personas hacen sus cuentas.  
  Proposed fix: no como un hecho establecido sobre la moneda en la que la gente hace sus cuentas.
- **F54** (minor, segment 140): «El ancho de las bandas de azar» no indica si se habla del ancho de cada banda o del conjunto. «0.1 puntos» deja implícita la unidad.  
  Proposed fix: En términos logarítmicos, el ancho conjunto de las bandas de azar es 1.933 veces el de la banda cercana, no exactamente 2. Usar la razón exacta reduce la proporción en dólares de cada año en unos 0.1 puntos porcentuales (2025: del 3.94 % al 3.82 %) y no cambia el resultado de ninguna prueba ni el orden de las medidas.
- **F55** (minor, segment 141): «A qué se generalizan las cifras» es un calco, y «salidas elegibles» no identifica con claridad el alcance de la población analizada.  
  Proposed fix: Usar «<b>A qué se aplican las cifras.</b>» como encabezado y «Los resultados se aplican a las salidas en la cadena que cumplen los criterios de inclusión, y solo a la comparación entre dólares y bitcoin» para delimitar el alcance.
- **F56** (major, segment 142): «Bandas de azar del 3–5 %» no aclara que el intervalo mide la distancia a la cifra redonda, no el ancho de una banda ni la proporción observada.  
  Proposed fix: proporción en las bandas de azar situadas a un 3–5 % de la cifra redonda
- **F57** (critical, segment 149): «Antes de abrir los datos del segundo escaneo» no distingue los datos generados por el escaneo de los datos de entrada. Esa distinción delimita qué materiales todavía no se habían abierto al sellar el protocolo y la enmienda.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo.
- **F58** (minor, segment 163): «Sin criterio de superación» afirma que no hay criterio. «Reported, not pass/fail» dice que se informa la comparación sin asignarle un resultado de superación o no superación.  
  Proposed fix: Salidas pequeñas, transacciones con forma de lote frente a transacciones simples (se informa la comparación sin calificarla como superada o no superada)
- **F59** (minor, segment 175): «Rango diario dentro de un 3 % aproximadamente» no expresa el límite con la misma claridad que el inglés.  
  Proposed fix: El año de cruce se mantiene en días tranquilos (rango diario de hasta aproximadamente el 3 %)
- **F60** (critical, segment 177): «Múltiplos de 10 000 sats o mayores» puede incluir cualquier importe superior a 10 000 sats. «Or above» modifica el nivel con que se mide el redondeo, no los importes individuales.  
  Proposed fix: La ventaja del dólar solo se mantiene cuando se usa un paso de 10 000 sats o mayor para medir el redondeo en bitcoin
- **F61** (critical, segment 179): «Estuvieron a un 3 % aproximadamente uno del otro» exige una diferencia cercana al 3 %. «Within about 3%» incluye las diferencias menores.  
  Proposed fix: Aquí, un día tranquilo es aquel en que el máximo y el mínimo diarios de bitcoin (<a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> XBTUSD) no difirieron en más de aproximadamente el 3 %.
- **F62** (minor, segment 179): «Intervalo bootstrap por días al 95 % de la diferencia» tiene un orden que dificulta identificar qué se estima y a qué corresponde el 95 %.  
  Proposed fix: «Empate» significa que el intervalo del 95 % para la diferencia, calculado mediante bootstrap con remuestreo de días (10 000 extracciones, semilla fija), incluye el cero; no significa que las proporciones sean iguales.
- **F63** (major, segment 179): «Más de un tercio de los años quedara fuera de 0.8–1.25» deja tácito qué valor debe estar fuera del intervalo: el cociente entre las dos proporciones de redondeo en bitcoin.  
  Proposed fix: La última columna muestra el cociente entre la proporción de salidas redondas en bitcoin en días tranquilos y la de todos los días. El indicador de composición de la enmienda se activaría si ese cociente quedara fuera del intervalo de 0.8 a 1.25 en más de un tercio de los años. No queda fuera en ningún año.
- **F64** (minor, segment 186): «Proporción de bitcoin» puede referirse a una cantidad de bitcoin; aquí se refiere a la proporción de salidas con importes redondos en bitcoin.  
  Proposed fix: Proporción de salidas redondas en bitcoin: días tranquilos / todos los días
- **F65** (minor, segment 227): «Donde 2021 tiene muy pocos días para juzgar» es un calco que deja sin decir qué no puede determinarse.  
  Proposed fix: También es 2025 en los días muy tranquilos (rango de hasta el 2 %). En ese grupo no hay suficientes días en 2021 para determinar qué medida va por delante, y en 2023 van por delante los dólares.
- **F66** (minor, segment 241): «Las salidas que exceden ese número se tratan como sin redondeo» está calcado del inglés y puede leerse como una condición sobre el importe de cada salida, no sobre el recuento.  
  Proposed fix: y se supone que ninguna salida del excedente respecto de ese recuento tiene un importe redondo en bitcoin.
- **F67** (minor, segment 242): «Todas las formas (exploratoria)» no identifica qué es exploratorio: la comprobación, no las formas.  
  Proposed fix: Todas las formas (análisis exploratorio)
- **F68** (major, segment 244): «Las salidas pequeñas añadidas desde 2022» sugiere que se identificaron salidas concretas. El supuesto se aplica al crecimiento del recuento.  
  Proposed fix: La fila de tokens supone que todo el aumento del número de salidas pequeñas desde 2022 corresponde a salidas sin redondeo en bitcoin.
- **F69** (minor, segment 246): «La sensibilidad a los tokens» se puede leer como un efecto medido de los tokens. El inglés remite al análisis de sensibilidad.  
  Proposed fix: el análisis de sensibilidad sobre las salidas de tokens
- **F70** (minor, segment 248): «Escrita hasta el último satoshi» suena a una expresión sobre agotar un saldo, cuando se habla de precisión.  
  Proposed fix: La proporción de salidas con importes expresados con precisión de un satoshi
- **F71** (minor, segment 248): «Nuestra caída» atribuye el descenso a los autores en lugar de decir que ellos lo observaron.  
  Proposed fix: El descenso de los importes redondos en bitcoin que medimos coincide con lo observado en ese trabajo.
- **F72** (minor, segment 249): En «Kappos y coautores […], un estudio […], parten», la aposición identifica a los autores con el estudio que escribieron.  
  Proposed fix: En un estudio sobre métodos de agrupación de direcciones, <a href="https://arxiv.org/abs/2403.00523">Kappos y coautores</a> (2024, arXiv 2403.00523) parten del supuesto de que
- **F73** (minor, segment 249): «Satoshis» modifica la forma «satoshi», que el glosario indica dejar sin cambios.  
  Proposed fix: un paso expresado en unidades de satoshi, equivalente a aproximadamente 1 dólar al precio de ese día
- **F74** (major, segment 249): «Transacciones simples y por lotes» sugiere que se identificaron lotes efectivos. El contraste del estudio usa una clasificación por forma, como se explica en el segmento 29.  
  Proposed fix: Nuestro desglose entre transacciones simples y transacciones con forma de lote establece el mismo tipo de contraste.
- **F75** (major, segment 250): «La proporción neta redonda en dólares» atribuye el redondeo a la proporción y no a los importes.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción neta de salidas con importes redondos en dólares supera la de los múltiplos exactos de 10 000 sats en 2025 y en lo que va de 2026, tanto contando todos los días como solo en los días tranquilos, pero no supera la de los múltiplos exactos de 1000 sats.
- **F76** (minor, segment 250): En «se hicieron menos frecuentes, que BitMEX ya había visto», «que» no tiene un antecedente nominal claro. Lo observado antes fue el descenso.  
  Proposed fix: La mayor parte del cambio a largo plazo se debe a que los importes redondos en bitcoin se hicieron menos frecuentes, un descenso que <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> ya había observado al estudiar los importes en bitcoin.
- **F77** (major, segment 256): «Se han respondido un equipo rojo […] y dos rondas» presenta al equipo y a las rondas como las cosas que se contestaron. Se dio respuesta a sus hallazgos.  
  Proposed fix: Hemos respondido a los hallazgos de un equipo rojo de IA y de dos rondas de revisión externa por IA (revisión por IA, no revisión por pares); la carpeta de revisiones contiene cada hallazgo y nuestra respuesta.
- **F78** (minor, segment 265): «Código y datos fijados» no indica con claridad que «pinned» se refiere a las versiones específicas utilizadas para reproducir las ejecuciones.  
  Proposed fix: Reejecución independiente de ambas ejecuciones a partir de versiones fijadas del código y de los datos
- **F79** (minor, segment 280): «De 2010-08-16 a 2026-12-09» conserva el formato ISO en una fecha en prosa, en lugar del formato de fecha en español indicado en el glosario.  
  Proposed fix: del 16 de agosto de 2010 al 9 de diciembre de 2026
- **F80** (major, segment 280): «No tenemos derecho a cambiar la licencia» se puede leer como una prohibición de modificar la licencia existente. El inglés dice que el proyecto no es titular de las series para poder otorgarles otra licencia.  
  Proposed fix: Las dos series de precios no son nuestras y no podemos ofrecerlas bajo otra licencia:
- **F81** (minor, segment 286): En «cada estudio que las usa en nuestra página», «en nuestra página» parece indicar dónde los estudios usan las definiciones. Indica dónde se publica la lista.  
  Proposed fix: En nuestra <a href="/methods/measures/">página de medidas</a> se enumeran las definiciones compartidas junto con cada estudio que las usa.
- **F82** (minor, segment 305): «Cada fuente citada» puede restringirse a las citas formales, mientras que «every named source» abarca todas las fuentes que se mencionan por su nombre.  
  Proposed fix: se incluyeron enlaces a todas las fuentes mencionadas por su nombre
- **F83** (major, segment 305): «Para mejorar la legibilidad y abrir los enlaces» convierte la accesibilidad de los enlaces en la acción de abrirlos.  
  Proposed fix: <span class="muted">Por qué: el fundador revisó la página publicada para comprobar la legibilidad y el acceso a las fuentes enlazadas.</span>

## Could not verify

- En el segmento 113, «first lead in 2025» puede referirse al inicio de la ventaja sostenida definida en los segmentos 53 y 227, pero la frase también menciona ventajas anteriores. No se puede confirmar solo con ese segmento si corresponde sustituir «por primera vez» por una referencia explícita a la ventaja sostenida.
- En el segmento 85, no se pudo comprobar si el texto inglés visible del enlace coincide con el título oficial de la nota metodológica. La propuesta conserva el texto inglés suministrado.

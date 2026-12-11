# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `9001e70d0f4e80216e08ed13a4150773ac96d32c84fa9927ef5dca248f805d77`; 31312 tokens in, 16283 out; about $0.11.

## Verdict

Solo después de aplicar las correcciones indicadas. Hay que preservar con más precisión qué se contó, qué umbrales se compararon, cómo se fechó la ventaja sostenida y qué permiten concluir los datos sobre la fijación de precios.

## Findings

- **F1** (major, segment 2): «Cada bloque desde 2010, probado» hace que cada bloque parezca ser el objeto de una prueba. Los bloques son los datos con los que se ponen a prueba las predicciones. «Fijadas» tampoco conserva explícitamente que las predicciones quedaron congeladas.  
  Proposed fix: Se usaron todos los bloques desde 2010 para poner a prueba predicciones congeladas antes de abrir los datos.
- **F2** (major, segment 11): «Los dólares redondos superan a la principal medida de bitcoin redondo» compara dólares con una medida; el inglés compara las proporciones de importes que cumplen los dos criterios.  
  Proposed fix: Así que hoy la proporción de importes redondos en dólares supera a la de los que cumplen el criterio principal de redondeo en bitcoin.
- **F3** (major, segment 13): «Antes de abrir los datos del segundo escaneo» no distingue los resultados generados por el escaneo de los datos que este leyó. La distinción importa para identificar qué seguía sin examinarse al congelar las predicciones.  
  Proposed fix: antes de abrir los resultados generados por el segundo escaneo
- **F4** (major, segment 13): «Con una sensibilidad exploratoria del denominador para las salidas de tokens» presenta la sensibilidad como una propiedad del denominador, no como un análisis exploratorio que lo modifica.  
  Proposed fix: y también en un análisis exploratorio de sensibilidad que ajusta el denominador para tener en cuenta las salidas de tokens.
- **F5** (critical, segment 21): «Son cada vez menos frecuentes» sugiere que la frecuencia sigue disminuyendo de forma progresiva. «Have faded» afirma que se han vuelto menos frecuentes, sin caracterizar así la trayectoria.  
  Proposed fix: Los importes redondos en bitcoin se han vuelto menos frecuentes entre las salidas pequeñas
- **F6** (minor, segment 23): «Redondo en dólares se mantiene» deja sin nombrar la proporción a la que corresponden los porcentajes.  
  Proposed fix: La proporción de salidas redondas en dólares se mantiene entre el 1.7 % y el 5.1 % sin una tendencia clara.
- **F7** (minor, segment 24): «Las cifras de bitcoin redondo» no nombra con claridad las cifras de la medida de redondeo en bitcoin.  
  Proposed fix: Las cifras de redondeo en bitcoin de 2023 pueden estar infladas por salidas de <dfn>inscripciones</dfn>
- **F8** (minor, segment 29): «Servicio custodio» suena a calco de «custodial service» y no designa el servicio con la misma claridad que «de custodia».  
  Proposed fix: Los lotes pueden proceder de cualquier exchange, procesador de pagos o servicio de custodia.
- **F9** (major, segment 32): «Superan los dólares a la medida de 10 000 sats» no dice con claridad que se comparan dos proporciones de salidas.  
  Proposed fix: Solo por debajo de 100 dólares es mayor la proporción de salidas redondas en dólares que la de salidas con importes que son múltiplos exactos de 10 000 sats.
- **F10** (minor, segment 32): «La naranja sólida» no describe con naturalidad el relleno con el que se distingue esa barra de la más clara.  
  Proposed fix: La barra naranja de relleno sólido cuenta los múltiplos exactos de 10 000 sats
- **F11** (minor, segment 38): «La principal medida de bitcoin redondo» es un calco: el redondeo se aplica a los importes, no a bitcoin.  
  Proposed fix: los importes redondos en dólares superan ya en número a los que cumplen el criterio principal de redondeo en bitcoin.
- **F12** (minor, segment 40): «Un pago tecleado como exactamente 50 dólares» calca la construcción inglesa y no expresa con naturalidad que se introdujo ese importe exacto.  
  Proposed fix: un pago cuyo importe se introdujo como 50 dólares exactos puede caer fuera de nuestra banda de ±1 % y quedar sin contar.
- **F13** (major, segment 42): «Una prueba de bitcoin que se ajuste al importe» no precisa que lo que debe variar con el importe es la escala de la prueba de redondeo.  
  Proposed fix: Para evaluar el efecto del paso en sats, hace falta una prueba de redondeo en bitcoin cuya escala varíe con el importe.
- **F14** (minor, segment 42): «Qué permitiría distinguirlas» no deja claro el referente de «las» después de que se han enumerado dos mecanismos.  
  Proposed fix: <b>Qué permitiría distinguir entre las explicaciones:</b>
- **F15** (critical, segment 47): «Tengan precios en dólares, ni en bitcoin» puede aludir a que los precios se muestran en esas monedas. La limitación se refiere específicamente a la moneda en que se fijan.  
  Proposed fix: <b>Ningún resultado de este estudio muestra que los precios de bienes o servicios se fijen en dólares ni en bitcoin.</b>
- **F16** (minor, segment 49): «Estos datos no permiten separarlo» deja impreciso qué no puede separarse, después de haber mencionado varias categorías del recuento.  
  Proposed fix: Estos datos no permiten distinguir las salidas de cambio de las demás.
- **F17** (minor, segment 51): «Un importe redondo de 50 dólares podría ser alguien […] o una billetera» identifica gramaticalmente el importe con una persona o con una billetera, en vez de vincularlo con la operación que lo pudo generar.  
  Proposed fix: Un importe redondo de 50 dólares podría corresponder a una compra de bitcoin por 50 dólares o al uso de una billetera que permite introducir importes en dólares, y no a un precio de 50 dólares.
- **F18** (minor, segment 51): «Descuento de la comisión del importe» especifica de qué se deduce la comisión. En esta lista el inglés solo dice «fee deduction».  
  Proposed fix: deducción de comisiones
- **F19** (minor, segment 53): «Data la ventaja duradera en 2025» es un calco que no expresa con claridad que la regla sitúa el inicio de esa ventaja.  
  Proposed fix: Por eso, la regla que fijamos de antemano sitúa en 2025 el inicio de la ventaja sostenida.
- **F20** (major, segment 54): «Las salidas que exceden el número de 2022» puede leerse como un umbral aplicado a cada salida. El supuesto se aplica al excedente en el recuento de salidas.  
  Proposed fix: Si se supone que el excedente de salidas respecto del recuento de 2022 no contiene ninguna salida con un importe redondo en bitcoin, el descenso se mantiene: 21.5 % en 2015–19 frente a 8.7 % en 2022–26.
- **F21** (minor, segment 54): «Es una sensibilidad bajo un supuesto» no designa claramente el resultado como producto de un análisis de sensibilidad.  
  Proposed fix: Es un análisis de sensibilidad bajo un solo supuesto, no una cota del efecto real de los tokens (capa 2).
- **F22** (minor, segment 55): «La misma cadena de bloques» repite la forma que el glosario reserva para la primera aparición de «blockchain», ya usada en el segmento 6.  
  Proposed fix: volvió a leer la misma blockchain que el escaneo anterior
- **F23** (major, segment 58): «La proporción neta […] está por encima de la principal medida» compara una proporción con una medida, en vez de comparar las proporciones obtenidas con las dos medidas.  
  Proposed fix: la proporción neta de salidas con importes redondos en dólares supera a la de salidas con importes que cumplen el criterio principal de redondeo en bitcoin.
- **F24** (minor, segment 59): «Hasta donde encontramos» y «el primer recuento, uno junto al otro» son calcos. El primero debe limitar el alcance de la afirmación de novedad y el segundo indicar que el recuento es comparativo.  
  Proposed fix: <b>Qué aporta este estudio:</b> según los trabajos que encontramos, este es el primer recuento comparativo de importes redondos en dólares y en bitcoin en las mismas salidas en la cadena, por tamaño, a lo largo de toda la historia de Bitcoin.
- **F25** (major, segment 62): «Que se ajuste al importe» deja inespecífica la relación técnica: el inglés pregunta por una prueba cuya escala varía con el importe.  
  Proposed fix: ¿Se obtiene el mismo resultado con una prueba de redondeo en bitcoin cuya escala varíe con el importe?
- **F26** (minor, segment 68): «Frente al 3.9 % redondas en dólares» y «por debajo de alrededor del 21 %» dificultan la lectura de la comparación y del descenso respecto del período anterior.  
  Proposed fix: En 2025, el 2.0 % de las salidas pequeñas en transacciones simples eran múltiplos exactos de 10 000 sats, mientras que el 3.9 % eran redondas en dólares. Contando también los múltiplos de 1000 sats, el redondeo en bitcoin llega al 5.6 %, tras bajar de cerca del 21 % en 2015–19.
- **F27** (minor, segment 83): «Se vuelve a ejecutar […] cada hallazgo» es un calco: lo que se vuelve a ejecutar es el análisis que produjo el hallazgo.  
  Proposed fix: <a href="/methods/">Nuestros métodos: cómo ponemos a prueba y revisamos cada hallazgo y cómo volvemos a ejecutar el análisis.</a>
- **F28** (minor, segment 89): «Se entiende sin leer esta capa» limita la afirmación a la capa 2. «Stands on its own» dice que el artículo es autónomo.  
  Proposed fix: Para especialistas; el artículo anterior se entiende por sí solo.
- **F29** (major, segment 96): «La proporción neta redonda en dólares» atribuye el redondeo a la proporción. La proporción es neta y lo que es redondo en dólares son los importes de las salidas.  
  Proposed fix: la proporción neta de salidas con importes redondos en dólares está por encima de la de salidas con importes que son múltiplos exactos de 10 000 sats en 2025 y 2026.
- **F30** (major, segment 98): «Pero la prueba de bitcoin más fina no» deja como verbo implícito «se mantiene», como si la prueba dejara de sostenerse. El criterio más fino es una prueba que no se supera.  
  Proposed fix: cuando el cruce principal y el descenso se mantienen, pero no se supera la prueba con el criterio más fino de redondeo en bitcoin.
- **F31** (major, segment 99): «2023–24 quedaron empatados» puede leerse como igualdad entre las proporciones. «Tied» es aquí la categoría estadística definida en el segmento 173.  
  Proposed fix: y el resultado de 2023–24 se clasificó como «empate».
- **F32** (major, segment 101): «Una clasificación ordena los resultados» puede entenderse como que los dispone en una jerarquía. «Sorts results by rules» se refiere a asignarlos a categorías.  
  Proposed fix: una clasificación agrupa los resultados en categorías según reglas fijadas de antemano
- **F33** (minor, segment 101): «Una interpretación lee lo que significa el patrón» calca «reads» de una forma que no expresa con naturalidad la función de una interpretación.  
  Proposed fix: una interpretación explica qué significa el patrón.
- **F34** (critical, segment 102): «Eran redondas a 10 000 sats» puede entenderse como que se redondearon a ese importe. El 2.0 % se refiere a salidas cuyos importes ya eran múltiplos exactos.  
  Proposed fix: el 3.9 % tenían importes redondos en dólares (descontado el azar) y el 2.0 % tenían importes que eran múltiplos exactos de 10 000 sats.
- **F35** (critical, segment 103): «Contando hasta 1000 sats» sugiere un importe máximo. El inglés se refiere a usar el paso más fino de 1000 sats para clasificar esas mismas salidas.  
  Proposed fix: Con el criterio más fino, el 5.6 % de esas mismas salidas tenían importes que eran múltiplos exactos de 1000 sats, así que a ese nivel el redondeo en bitcoin sigue por delante.
- **F36** (critical, segment 104): «Salidas simples pequeñas redondas a 1000 sats» atribuye la clase estructural a las salidas, no a las transacciones, y puede confundirse con redondear a un importe de 1000 sats.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción con importes que eran múltiplos exactos de 1000 sats promedió el 21.5 % en 2015–19 y el 6.7 % en 2022–26.
- **F37** (critical, segment 106): «Eran redondas a 10 000 sats» no identifica con claridad el criterio al que corresponde el 10.9 %: ser un múltiplo exacto, no redondear hasta un valor.  
  Proposed fix: el 10.9 % tenían importes que eran múltiplos exactos de 10 000 sats, mientras que el 0.4 % tenían importes redondos en dólares.
- **F38** (critical, segment 107): «Pasan por delante por primera vez en 2025» puede leerse como la primera ventaja de la serie y contradice la ventaja anterior de la misma frase. «First lead» es ambiguo en este segmento; la regla descrita en los segmentos 53 y 221 fecha el inicio de la ventaja sostenida. «Quedaron empatados» también puede confundirse con igualdad exacta.  
  Proposed fix: El primer año de la ventaja sostenida de los dólares fue 2025, tanto contando todos los días como contando solo los días tranquilos; en los días tranquilos, los dólares también iban por delante en 2020–22 y el resultado de 2023–24 se clasificó como «empate».
- **F39** (major, segment 108): «Frente al redondeo a 10 000 sats […] a 1000 sats» puede leerse como una operación de redondeo, no como la comparación de dos criterios de clasificación por múltiplos exactos.  
  Proposed fix: La ventaja del dólar se mantiene frente a la proporción de salidas con importes que son múltiplos exactos de 10 000 sats, pero no frente a la proporción correspondiente a múltiplos exactos de 1000 sats.
- **F40** (critical, segment 110): «No es evidencia de precios» puede entenderse como una afirmación sobre si hay precios. La limitación se refiere a si el redondeo aporta evidencia de cómo se fijan.  
  Proposed fix: El redondeo en bitcoin de las salidas grandes es coherente con movimientos de custodia, de exchanges y de tesorería; no aporta evidencia sobre la fijación de precios. Los datos no permiten distinguir unos movimientos de otros.
- **F41** (critical, segment 121): «Las bandas […] son aproximadamente el doble de anchas» puede atribuir el doble de ancho a cada banda. La comparación que justifica restar la mitad corresponde al ancho conjunto de las bandas de azar respecto de la banda cercana, como se cuantifica en el segmento 134.  
  Proposed fix: La proporción presentada es la proporción de salidas en la banda cercana menos la mitad de la proporción en las bandas situadas a un 3–5 % de distancia, cuyo ancho conjunto es aproximadamente el doble del ancho de la banda cercana.
- **F42** (major, segment 125): «Con la misma forma de transacción, tamaño y año» puede leerse como si el denominador incluyera solo salidas del mismo importe exacto. «Size» remite a la clase de tamaño.  
  Proposed fix: Recuento dividido entre todas las salidas contadas del mismo año, con la misma forma de transacción y en la misma clase de tamaño.
- **F43** (minor, segment 131): «En ambos sentidos» apunta a dos direcciones. «Either way» introduce una salvedad aplicable en cualquier caso.  
  Proposed fix: <b>En cualquier caso:</b>
- **F44** (critical, segment 131): «Restar 0.01 puntos […] y 0.1» y «0.03 puntos» dejan implícita la unidad. Los dos primeros números son tasas de azar que se restan de las proporciones, no reducciones relativas; 0.03 es la diferencia restante en puntos porcentuales.  
  Proposed fix: El ajuste del protocolo para los sats bajo el supuesto de azar uniforme (restar de cada proporción la tasa esperada por azar: 0.01 % para el nivel de 10 000 sats y 0.1 % para el de 1000 sats) no invierte ningún resultado, pero reduce a 0.03 puntos porcentuales la ventaja en 2026 de la proporción de múltiplos exactos de 1000 sats sobre la proporción de importes redondos en dólares.
- **F45** (minor, segment 134): «Unos 0.1 puntos» deja implícita la unidad de la reducción de una proporción. Son puntos porcentuales, no un cambio relativo en porcentaje.  
  Proposed fix: reduce la proporción en dólares de cada año en unos 0.1 puntos porcentuales
- **F46** (major, segment 136): «Bandas de azar del 3–5 %» puede leerse como una probabilidad de azar del 3–5 %. El intervalo indica la distancia respecto de una cifra redonda en dólares.  
  Proposed fix: proporción en las bandas de azar situadas a un 3–5 % de esa cifra y proporción neta usada en esta página (la proporción en la banda cercana menos la mitad de la proporción en las bandas de azar).
- **F47** (major, segment 143): «Antes de abrir los datos del segundo escaneo» amplía la afirmación a los datos en general. El inglés especifica que aún no se habían abierto los resultados generados por ese escaneo.  
  Proposed fix: antes de abrir los resultados generados por el segundo escaneo
- **F48** (minor, segment 157): «Sin criterio de superación» formula la salvedad como ausencia de un criterio. «Reported, not pass/fail» indica cómo se informa la comparación: sin clasificar la prueba como superada o no superada.  
  Proposed fix: Salidas pequeñas en transacciones con estructura de lote frente a transacciones simples (se informa la comparación, sin clasificar la prueba como superada o no superada)
- **F49** (major, segment 169): «Rango diario dentro de un 3 % aproximadamente» no expresa con claridad que se trata de un máximo aproximado.  
  Proposed fix: El año de cruce se mantiene en días tranquilos (rango diario de hasta aproximadamente el 3 %)
- **F50** (critical, segment 171): «Múltiplos de 10 000 sats o mayores» puede entenderse como un mínimo del importe de cada salida. «At 10,000 sats or above» se refiere al paso de la medida de redondeo.  
  Proposed fix: La ventaja del dólar solo se mantiene cuando se usa un paso de 10 000 sats o más para medir el redondeo en bitcoin
- **F51** (critical, segment 171): «Tengan precios en dólares» puede referirse a precios mostrados en dólares, en vez de a precios fijados en esa moneda.  
  Proposed fix: Ningún resultado de este estudio muestra que los precios de bienes o servicios se fijen en dólares.
- **F52** (critical, segment 173): «Estuvieron a un 3 % aproximadamente uno del otro» define días con una diferencia cercana al 3 %. «Within about 3%» incluye diferencias menores, hasta ese máximo aproximado.  
  Proposed fix: Aquí, un día tranquilo es aquel en que la diferencia entre el máximo y el mínimo diarios del precio de bitcoin (<a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> XBTUSD) no superó aproximadamente el 3 %.
- **F53** (major, segment 173): «Así que no puede afectar al año de cruce» no aclara si el sujeto es bitcoin o el año 2014. La salvedad se refiere a las fechas faltantes; los 28 puntos son puntos porcentuales.  
  Proposed fix: En 2014, bitcoin va por delante por unos 28 puntos porcentuales, de modo que las fechas faltantes no pueden cambiar el año de cruce.
- **F54** (major, segment 173): «Si más de un tercio de los años quedara fuera de 0.8–1.25» no explicita qué se compara con el intervalo: el cociente entre las proporciones de días tranquilos y de todos los días.  
  Proposed fix: El indicador de composición de la enmienda se activaría si, en más de un tercio de los años, ese cociente quedara fuera del intervalo de 0.8 a 1.25. En ningún año queda fuera.
- **F55** (major, segment 180): «Proporción de bitcoin» puede leerse como una proporción de BTC. El encabezado identifica un cociente entre dos proporciones de salidas redondas en bitcoin.  
  Proposed fix: Proporción de salidas redondas en bitcoin: días tranquilos / todos los días
- **F56** (minor, segment 221): «Donde 2021 tiene muy pocos días para juzgar» es un calco que no deja claro que faltan días de esa categoría para determinar cuál de las medidas va por delante.  
  Proposed fix: También es 2025 si solo se cuentan los días muy tranquilos (rango de hasta el 2 %): en 2021 hay muy pocos días de ese tipo para determinar cuál de las dos medidas va por delante, y en 2023 van por delante los dólares.
- **F57** (major, segment 222): «Pasan por primera vez a ir por delante en todos los años posteriores desde 2025» oscurece que 2025 es el primer año de la ventaja sostenida, no necesariamente el primer año con ventaja.  
  Proposed fix: Al agrupar todas las formas salvo las consolidaciones, 2025 es el primer año a partir del cual los dólares se mantienen por delante año tras año, tanto contando todos los días (3.66 % frente a 2.34 %) como en los días tranquilos (4.74 % frente a 2.30 %), y no se activa el indicador de composición.
- **F58** (minor, segment 235): «Prorrateado sobre 343 días en 2026» y «se tratan como sin redondeo» son calcos que dificultan la lectura del ajuste al recuento y del supuesto aplicado al excedente.  
  Proposed fix: El recuento de salidas pequeñas en transacciones simples en 2022–26 se limita al nivel de 2022 (60.0 millones al año, con un prorrateo para los 343 días de 2026). Se considera que ninguna de las salidas que exceden ese recuento tiene un importe redondo en bitcoin.
- **F59** (minor, segment 236): «Todas las formas (exploratoria)» deja sin referente el adjetivo singular. Lo exploratorio es la comprobación, no una forma de transacción.  
  Proposed fix: Todas las formas (análisis exploratorio)
- **F60** (major, segment 238): «Las salidas pequeñas añadidas desde 2022» puede sugerir que se identificaron salidas concretas como nuevas. El supuesto se aplica al crecimiento del recuento.  
  Proposed fix: La fila de tokens supone que todo el aumento del recuento de salidas pequeñas desde 2022 corresponde a salidas con importes no redondos en bitcoin.
- **F61** (major, segment 238): «Los dólares también van por delante a 10 000 sats» no identifica claramente la medida con la que se compara la proporción en dólares.  
  Proposed fix: Al agrupar todas las formas, la proporción en dólares también supera a la proporción de múltiplos exactos de 10 000 sats en 2025 (3.66 % frente a 2.34 %) y en 2026 (2.63 % frente a 1.65 %).
- **F62** (minor, segment 240): «La sensibilidad a los tokens» puede leerse como una propiedad de la medida. En la lista se alude al análisis de sensibilidad sobre las salidas de tokens.  
  Proposed fix: el análisis de sensibilidad relativo a las salidas de tokens
- **F63** (minor, segment 242): «Nuestra caída de los importes redondos» atribuye el descenso a los autores y puede sugerir que bajaron los importes, no que se hicieron menos frecuentes.  
  Proposed fix: El descenso que observamos en la frecuencia de los importes redondos en bitcoin concuerda con ese trabajo.
- **F64** (minor, segment 243): «Kappos y coautores […], un estudio […], parten» presenta a los autores como si fueran el estudio. «Piensan […] en dólares» también puede leerse como pensar acerca de los dólares, en vez de usarlos como referencia.  
  Proposed fix: En un estudio sobre métodos de agrupación de direcciones, <a href="https://arxiv.org/abs/2403.00523">Kappos y coautores</a> (2024, arXiv 2403.00523) parten del supuesto de que «los usuarios suelen pensar en términos de dólares»:
- **F65** (minor, segment 243): «Un paso en satoshis» no conserva «satoshi» en la forma fijada por el glosario.  
  Proposed fix: la salida cuyo importe es múltiplo de un paso expresado en unidades de satoshi y ajustado para equivaler a aproximadamente 1 dólar al precio de ese día.
- **F66** (major, segment 243): «Transferencias individuales» no distingue necesariamente las transferencias que son las únicas de su transacción de las que forman parte de una transacción con varias transferencias.  
  Proposed fix: con importes en dólares enteros mucho más frecuentes cuando la transferencia es la única de su transacción que cuando forma parte de una transacción con varias transferencias.
- **F67** (major, segment 244): «La proporción neta redonda en dólares» atribuye el redondeo a la proporción, no a los importes de las salidas.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción neta de salidas con importes redondos en dólares supera a la de salidas con importes que son múltiplos exactos de 10 000 sats en 2025 y en lo que va de 2026, tanto contando todos los días como contando solo los días tranquilos, pero no supera a la proporción correspondiente a múltiplos exactos de 1000 sats.
- **F68** (minor, segment 244): «Se hicieron menos frecuentes, que BitMEX ya había visto desde el lado de bitcoin» deja mal enlazado el relativo y oculta que lo ya observado era el descenso.  
  Proposed fix: La mayor parte del cambio a largo plazo se debe a que los importes redondos en bitcoin se hicieron menos frecuentes, un descenso que <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> ya había observado al estudiar los importes en bitcoin.
- **F69** (major, segment 250): «Se han respondido un equipo rojo de IA y dos rondas» no expresa con claridad que se respondió a lo planteado por el equipo y en ambas rondas de revisión.  
  Proposed fix: Hemos respondido a las observaciones del equipo rojo de IA y de las dos rondas de revisión externa por IA (revisión por IA, no revisión por pares). Cada hallazgo y nuestra respuesta correspondiente figuran en la carpeta de revisiones.
- **F70** (minor, segment 259): «Código y datos fijados» no deja claro que «pinned» se refiere a versiones concretas del código y de los datos, identificadas para poder repetir ambas ejecuciones.  
  Proposed fix: Repetición independiente de las dos ejecuciones a partir de las versiones fijadas del código y de los datos
- **F71** (minor, segment 274): «Que leen las pruebas» cambia al presente una referencia a la tabla que leyó la ejecución publicada. «De 2010-08-16 a 2026-12-09» conserva el formato ISO en prosa en lugar del formato español del glosario.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/materials/#data">la tabla diaria agregada</a> que leyeron las pruebas (recuentos por día, forma de transacción y tamaño, del 16 de agosto de 2010 al 9 de diciembre de 2026)
- **F72** (major, segment 274): «No tenemos derecho a cambiar la licencia» puede entenderse como que el equipo no puede modificar las licencias originales. «Not ours to relicense» dice que el equipo no puede volver a publicar esas series de terceros bajo otra licencia.  
  Proposed fix: No nos corresponde conceder otra licencia para las dos series de precios:
- **F73** (minor, segment 299): «Cada fuente citada» no equivale exactamente a «every named source»: el registro dice que se enlazó cada fuente mencionada por su nombre.  
  Proposed fix: se añadió un enlace a cada fuente mencionada por su nombre
- **F74** (major, segment 299): «Para mejorar la legibilidad y abrir los enlaces» convierte la revisión de la legibilidad y de la accesibilidad de los enlaces en una acción de abrirlos.  
  Proposed fix: <span class="muted">Por qué: el fundador revisó la página publicada para comprobar su legibilidad y que los enlaces fueran accesibles.</span>

## Could not verify

- Si el texto del enlace del segmento 82 es el título oficial de la página enlazada o una descripción. Si es el título, el glosario exige conservarlo en inglés y añadir la traducción entre corchetes.
- Si «challenger and edit» en el segmento 267 son nombres oficiales de roles o fases de revisión. Los segmentos no incluyen el material de esa ronda.
- El texto que pueda aparecer únicamente en gráficos, tablas descargables o materiales enlazados que no se incluyeron entre los segmentos.

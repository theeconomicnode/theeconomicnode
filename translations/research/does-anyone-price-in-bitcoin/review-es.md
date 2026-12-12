# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `632d98d69d26119d56170cfd35444893af93cc59e55e44280a38ae37268df12d`; 31798 tokens in, 16625 out; about $0.11.

## Verdict

Solo después de aplicar las correcciones. La traducción todavía puede llevar a interpretar algunos criterios de redondeo como importes exactos o límites de inclusión, presenta 2025 como el primer año de ventaja en vez del inicio de la ventaja sostenida y no siempre distingue los resultados generados por el escaneo de los datos que este analizó.

## Findings

- **F1** (minor, segment 2): «Cada bloque desde 2010, probado con predicciones fijadas» suena a que se puso a prueba cada bloque por separado y no conserva la distinción entre predicciones fijadas y predicciones congeladas.  
  Proposed fix: Se analizaron todos los bloques desde 2010 y se pusieron a prueba predicciones congeladas antes de abrir los datos.
- **F2** (minor, segment 9): «Con una medida de bitcoin más fina» no deja claro que se refina el criterio de redondeo, no la medición de bitcoin en general.  
  Proposed fix: con un criterio más fino de redondeo en bitcoin, bitcoin sigue por delante
- **F3** (major, segment 11): «Los dólares redondos superan a la principal medida de bitcoin redondo» compara literalmente una moneda con una medida; el inglés compara las dos proporciones.  
  Proposed fix: Así que hoy la proporción de importes redondos en dólares supera la que da la medida principal de redondeo en bitcoin.
- **F4** (critical, segment 13): «Antes de abrir los datos del segundo escaneo» no especifica que se abrieron los resultados generados por el escaneo, no los datos de entrada. Esa distinción delimita qué no se había consultado al congelar las predicciones.  
  Proposed fix: Las predicciones se congelaron y se sellaron en el tiempo antes de abrir los resultados generados por el segundo escaneo, y se pusieron a prueba en una sola ejecución.
- **F5** (critical, segment 13): «La proporción de 1000 sats» y «la de 10 000 sats» pueden leerse como proporciones de salidas con esos importes exactos. Las cifras corresponden a todos sus múltiplos exactos.  
  Proposed fix: En las frases que presentan los resultados, usar «la proporción de salidas redondas en dólares», «la proporción de múltiplos exactos de 10 000 sats» y «la proporción de múltiplos exactos de 1000 sats» al introducir cada comparación.
- **F6** (minor, segment 13): «Con una sensibilidad exploratoria del denominador para las salidas de tokens» no suena a una comprobación realizada variando el denominador.  
  Proposed fix: y en un análisis exploratorio de sensibilidad que ajusta el denominador para tener en cuenta las salidas de tokens
- **F7** (critical, segment 18): «Si se cuentan también los múltiplos de 1000 sats» puede sugerir que se suman dos recuentos. El 5.6 % corresponde al criterio de 1000 sats, que ya incluye los múltiplos de 10 000 sats.  
  Proposed fix: Con el criterio más fino, que cuenta los múltiplos exactos de 1000 sats, el 5.6 % eran redondas en bitcoin.
- **F8** (minor, segment 20): «En ninguna de las dos» deja sin antecedente expreso aquello a lo que se refiere «las dos».  
  Proposed fix: La mayoría no son redondas en ninguna de las dos monedas.
- **F9** (critical, segment 21): «Son cada vez menos frecuentes» sugiere un descenso continuado. «Have faded» constata que han perdido frecuencia, sin afirmar que sigan disminuyendo.  
  Proposed fix: Los importes redondos en bitcoin se han vuelto menos frecuentes entre las salidas pequeñas
- **F10** (minor, segment 23): «Redondo en dólares se mantiene» usa el nombre del criterio como si fuera la magnitud que se mantiene en ese intervalo.  
  Proposed fix: La proporción de salidas redondas en dólares se mantiene entre el 1.7 % y el 5.1 % sin una tendencia clara.
- **F11** (major, segment 24): «Dentro del 1 % de una cifra redonda» no expresa con claridad que el 1 % es la desviación máxima respecto de esa cifra.  
  Proposed fix: La línea azul cuenta las salidas cuyo valor al precio de ese día se aparta como máximo un 1 % de una cifra redonda en dólares, menos las que cabría esperar en ese margen por azar.
- **F12** (major, segment 32): «La barra azul cuenta los importes» y «la naranja sólida cuenta» describen recuentos, aunque las barras representan proporciones de salidas.  
  Proposed fix: La barra azul representa la proporción de salidas redondas en dólares. La barra naranja de relleno sólido representa la proporción de múltiplos exactos de 10 000 sats, y la más clara representa la proporción con el criterio más fino, que incluye todos los múltiplos de 1000 sats.
- **F13** (minor, segment 36): «El último paso […] vino de ambos lados» es un calco que no dice con claridad que ambas proporciones contribuyeron al cambio.  
  Proposed fix: Al último cambio, de 2024 a 2025, contribuyeron ambas proporciones: la de importes redondos en dólares subió 2.3 puntos porcentuales y la de importes redondos en bitcoin bajó 0.7 puntos porcentuales.
- **F14** (minor, segment 39): «Podrían estar cambiando» conserva la cautela, pero pierde el matiz gradual de «could be drifting».  
  Proposed fix: las dos medidas podrían estar variando gradualmente por razones mecánicas, no de comportamiento
- **F15** (minor, segment 40): «Un pago tecleado como exactamente 50 dólares» es un calco que dificulta identificar qué se introdujo: el importe del pago.  
  Proposed fix: Cuando el precio de bitcoin fluctúa a lo largo del día, un pago cuyo importe se tecleó como 50 dólares exactos puede quedar fuera de nuestra banda de ±1 % y no contarse.
- **F16** (minor, segment 41): «La prueba de bitcoin es un paso fijo» identifica la prueba con el incremento que utiliza.  
  Proposed fix: La prueba de redondeo en bitcoin usa un paso fijo de 10 000 sats.
- **F17** (minor, segment 42): «Menos, no ninguno» es un calco poco natural en una salvedad metodológica.  
  Proposed fix: cuando el precio se mueve menos y quedan sin detectar menos importes redondos en dólares, aunque todavía se pasa por alto alguno
- **F18** (major, segment 42): «Una prueba de bitcoin que se ajuste al importe» permite entender un ajuste cualquiera. El inglés pide que el criterio de redondeo varíe con la magnitud del importe.  
  Proposed fix: Para evaluar el efecto del paso en sats, hace falta una prueba de redondeo en bitcoin cuyo criterio varíe con la magnitud del importe.
- **F19** (minor, segment 46): «Ensayo de defensa de bitcoin» hace explícito el objeto de la defensa, que «advocacy essay» no enuncia en el texto.  
  Proposed fix: En un influyente ensayo en el que defiende su postura, <a href="https://nakamotoinstitute.org/mempool/the-bullish-case-for-bitcoin/">Vijay Boyapati</a> (2018), apoyándose en <a href="https://mises.org/library/book/origins-money">Menger</a> y <a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>, sostiene que el dinero madura por etapas:
- **F20** (minor, segment 49): «Banda de fondo» no usa el mismo nombre que «bandas de azar» en las definiciones, y «separarlo» no deja claro que lo que no puede distinguirse son las salidas de cambio.  
  Proposed fix: Una salida de cambio puede contar como redonda en bitcoin, quedar cerca de una cifra redonda en dólares o caer en la banda de azar, así que podría afectar a cualquiera de las dos proporciones. Estos datos no permiten distinguir las salidas de cambio de las demás.
- **F21** (minor, segment 50): «Aquí solo hay salidas pequeñas» puede leerse como una afirmación sobre qué salidas existen en los datos, no sobre el alcance de la afirmación.  
  Proposed fix: Esto se refiere únicamente a las salidas pequeñas <i>en la cadena</i>.
- **F22** (minor, segment 51): «Pagos de exchanges» pierde la distinción entre «payouts» y los pagos en general; «descuento de la comisión del importe» añade de dónde se deduce, algo que el inglés no especifica aquí.  
  Proposed fix: retiros y desembolsos de exchanges, configuraciones predeterminadas de billeteras, deducción de comisiones y selección de monedas
- **F23** (minor, segment 53): «Data la ventaja duradera en 2025» es un calco poco claro: la regla sitúa el comienzo de la ventaja sostenida.  
  Proposed fix: Por eso la regla que fijamos de antemano sitúa en 2025 el inicio de la ventaja sostenida.
- **F24** (critical, segment 54): «Las salidas que exceden el número de 2022» puede leerse como un umbral aplicado a cada salida. El supuesto se aplica al excedente en el recuento total. «Es una sensibilidad bajo un supuesto» tampoco identifica con claridad el tipo de comprobación.  
  Proposed fix: Si se supone que ninguna de las salidas correspondientes al excedente sobre el recuento de 2022 es redonda en bitcoin, el descenso se mantiene: 21.5 % en 2015–19 frente a 8.7 % en 2022–26. Es un análisis de sensibilidad basado en un solo supuesto, no una cota del efecto real de los tokens (capa 2).
- **F25** (minor, segment 55): «Cadena de bloques» se repite después de la primera aparición en el segmento 6; el glosario pide «blockchain» en las siguientes.  
  Proposed fix: volvió a leer la misma blockchain que el escaneo anterior
- **F26** (major, segment 58): «La proporción […] está por encima de la principal medida» compara una proporción con un criterio, en lugar de comparar las proporciones obtenidas.  
  Proposed fix: la proporción neta de importes redondos en dólares supera la proporción obtenida con la medida principal de redondeo en bitcoin
- **F27** (minor, segment 58): «El paso final […] vino de ambos lados» y «la caída resiste al quitar» son calcos que oscurecen qué cambió y qué comprobaciones se hicieron.  
  Proposed fix: Al cambio final, de 2024 a 2025, contribuyeron ambas proporciones. El descenso se mantiene al excluir los meses de spam de 2015 o al iniciar la comparación en 2016.
- **F28** (major, segment 59): «Hasta donde encontramos» y «el primer recuento, uno junto al otro» no expresan con naturalidad ni la cautela sobre la prioridad ni la comparación en las mismas salidas.  
  Proposed fix: <b>Qué aporta este estudio:</b> hasta donde pudimos determinar, es el primer recuento que compara los importes redondos en dólares con los redondos en bitcoin en las mismas salidas en la cadena, por tamaño, a lo largo de toda la historia de Bitcoin.
- **F29** (major, segment 62): «Que se ajuste al importe» repite la imprecisión del segmento 42: no dice que el criterio varíe con la magnitud del importe.  
  Proposed fix: ¿Una prueba de redondeo en bitcoin cuyo criterio varíe con la magnitud del importe cuenta la misma historia?
- **F30** (major, segment 70): «Una salida que está dentro del 1 % de una cifra» no expresa bien la distancia respecto de la cifra; «el número esperado ahí» tampoco identifica lo que se resta.  
  Proposed fix: Una salida cuenta como redonda en dólares si, al precio de cierre de ese día, su valor se aparta como máximo un 1 % de una cifra redonda en dólares (1, 2, 2.5 o 5 × 10ⁿ dólares). Del recuento se resta el número de salidas que cabría esperar en ese margen por azar.
- **F31** (major, segment 83): «Se vuelve a ejecutar […] cada hallazgo» hace que el objeto de la reejecución sea la conclusión, no el análisis que la sustenta.  
  Proposed fix: <a href="/methods/">Nuestros métodos: cómo se pone a prueba cada hallazgo, se vuelve a ejecutar el análisis que lo sustenta y se revisa el hallazgo.</a>
- **F32** (minor, segment 84): «Sugiera» cambia a usted en una navegación que trata al lector de tú.  
  Proposed fix: Sugiere una pregunta de investigación
- **F33** (minor, segment 85): «Sugiera» repite en el encabezado el cambio a usted del segmento 84.  
  Proposed fix: Sugiere una pregunta de investigación
- **F34** (minor, segment 86): «Su nombre ni su dirección. Puede» mantiene el cambio no motivado a usted de los dos encabezados anteriores.  
  Proposed fix: Solo guardamos la pregunta, nunca tu nombre ni tu dirección. Puedes
- **F35** (minor, segment 93): «Si le resulta útil, puede» vuelve a cambiar a usted tras el tuteo del bloque de suscripción.  
  Proposed fix: Si te resulta útil, puedes ayudar a financiar el próximo estudio.
- **F36** (minor, segment 95): «Se entiende sin leer esta capa» dice que esta capa no es necesaria para entender el artículo; «stands on its own» dice además que el artículo es autónomo.  
  Proposed fix: Para especialistas; el artículo de arriba puede leerse por sí solo.
- **F37** (minor, segment 101): «Los resultados del segundo escaneo» es correcto en contexto, pero conviene nombrar el mismo objeto de la divulgación metodológica de forma uniforme en los segmentos 13, 101 y 149.  
  Proposed fix: antes de abrir los resultados generados por el segundo escaneo
- **F38** (critical, segment 102): «La proporción de 1000 sats» y «la proporción de 10 000 sats» pueden referirse a salidas de esos importes exactos, no al conjunto de sus múltiplos.  
  Proposed fix: Usar «la proporción de múltiplos exactos de 1000 sats» y «la proporción de múltiplos exactos de 10 000 sats»; para la medida en dólares, «la proporción neta de salidas redondas en dólares».
- **F39** (major, segment 104): «Pero la prueba de bitcoin más fina no» puede entenderse como un fallo de la prueba en sí. Lo que no se mantiene con el criterio más fino es la ventaja en dólares.  
  Proposed fix: la tabla de resultados del protocolo asigna esa etiqueta cuando se mantienen el cruce principal y el descenso, pero no la ventaja en dólares con el criterio más fino de redondeo en bitcoin
- **F40** (minor, segment 105): «Se explican más abajo» no conserva del todo el sentido de divulgación de «disclosed below»: más abajo se dan a conocer la población y la regla que efectivamente usó el código.  
  Proposed fix: la población y la regla para fechar el cruce fijadas en nuestro código antes de la ejecución (ambas se dan a conocer más abajo)
- **F41** (major, segment 107): «Una clasificación ordena los resultados» puede sugerir que los pone en orden, no que los separa en clases. «Una interpretación lee lo que significa el patrón» es un calco.  
  Proposed fix: una clasificación agrupa los resultados según reglas fijadas de antemano, una inferencia va más allá de los recuentos mediante una comprobación estadística, y una interpretación propone una lectura del patrón
- **F42** (critical, segment 108): «Eran redondas a 10 000 sats» suena a importes redondeados hasta ese valor, no a importes que ya son múltiplos exactos.  
  Proposed fix: y el 2.0 % eran múltiplos exactos de 10 000 sats
- **F43** (critical, segment 109): «Contando hasta 1000 sats» presenta 1000 sats como un tope. Es el paso de la medida más fina, no un máximo.  
  Proposed fix: Al contar los múltiplos exactos de 1000 sats, el 5.6 % de esas mismas salidas eran redondas en bitcoin, así que a ese nivel más fino el redondeo en bitcoin sigue por delante.
- **F44** (critical, segment 110): «Salidas simples pequeñas redondas a 1000 sats» atribuye la clase «simple» a las salidas y no identifica con claridad el criterio de múltiplos exactos.  
  Proposed fix: Entre las salidas pequeñas de transacciones simples, la proporción de múltiplos exactos de 1000 sats fue, en promedio, del 21.5 % en 2015–19 y del 6.7 % en 2022–26.
- **F45** (critical, segment 112): «Eran redondas a 10 000 sats» no deja claro que el 10.9 % corresponde a múltiplos exactos de ese paso, no a salidas redondeadas hasta ese valor.  
  Proposed fix: el 10.9 % eran múltiplos exactos de 10 000 sats, frente al 0.4 % de salidas redondas en dólares
- **F46** (critical, segment 113): «Por primera vez en 2025» toma literalmente un «first» ambiguo en el inglés y contradice la ventaja de 2020–22 que se enuncia en la misma frase. Los segmentos 53 y 227 definen 2025 como el comienzo de la ventaja sostenida.  
  Proposed fix: La ventaja sostenida de los dólares comienza en 2025, tanto al contar todos los días como al contar solo los días tranquilos; en los días tranquilos los dólares también iban por delante en 2020–22, y 2023–24 quedaron empatados.
- **F47** (major, segment 114): «Redondeo a 10 000 sats» y «redondeo a 1000 sats» pueden entenderse como operaciones que cambian el importe. Se comparan criterios para clasificar importes sin modificarlos.  
  Proposed fix: La ventaja en dólares se mantiene frente al criterio de múltiplos exactos de 10 000 sats, pero no frente al de múltiplos exactos de 1000 sats.
- **F48** (major, segment 116): «No es evidencia de precios» desdibuja la limitación: «not evidence of pricing» se refiere a la fijación de precios.  
  Proposed fix: no constituye evidencia sobre la fijación de precios
- **F49** (critical, segment 127): «Las bandas […] son aproximadamente el doble de anchas» puede entenderse como el ancho de cada banda lateral. El factor se aplica al ancho conjunto de las bandas de azar frente a la banda cercana.  
  Proposed fix: La proporción presentada es la proporción en la banda cercana menos la mitad de la proporción en las bandas situadas a un 3–5 % de distancia, cuyo ancho combinado es aproximadamente el doble del de la banda cercana.
- **F50** (major, segment 134): «Dentro del 1 % de una cifra redonda, igual de estricta a cualquier tamaño» no expresa con claridad que la tolerancia es relativa al importe y se aplica por igual en todas las clases.  
  Proposed fix: La prueba en dólares es relativa: admite una desviación de hasta el 1 % respecto de una cifra redonda y es igual de estricta para importes de cualquier magnitud.
- **F51** (minor, segment 136): «A favor del lado del dólar» es un calco y no mantiene el paralelismo terminológico con «En contra de la medida en dólares» del segmento 135.  
  Proposed fix: <b>A favor de la medida en dólares:</b>
- **F52** (minor, segment 137): «Puntos» deja implícita la unidad en dos restas absolutas y en la diferencia final. «Redondos a 1000 sats» también puede confundirse con una operación de redondeo.  
  Proposed fix: El ajuste del protocolo bajo el supuesto de azar uniforme para los sats (restar 0.01 puntos porcentuales a la proporción de múltiplos de 10 000 sats y 0.1 puntos porcentuales a la de múltiplos de 1000 sats) no invierte ningún resultado, pero reduce a 0.03 puntos porcentuales la ventaja en 2026 de la proporción de múltiplos de 1000 sats frente a la de importes redondos en dólares.
- **F53** (minor, segment 140): «Unos 0.1 puntos» deja implícita la unidad de la diferencia entre dos proporciones porcentuales.  
  Proposed fix: unos 0.1 puntos porcentuales
- **F54** (minor, segment 141): «Los intervalos de los días tranquilos» puede referirse a intervalos de tiempo, no a los intervalos estadísticos para ese análisis.  
  Proposed fix: Los intervalos del análisis de días tranquilos se calculan remuestreando días.
- **F55** (major, segment 142): «Bandas de azar del 3–5 %» no aclara que ese porcentaje es una distancia respecto de la cifra redonda. «La proporción cercana» tampoco identifica la banda de la que procede el primer término de la resta.  
  Proposed fix: proporción en las bandas de azar situadas a un 3–5 % de la cifra redonda y proporción neta usada en esta página (la proporción en la banda cercana menos la mitad de la proporción en las bandas de azar)
- **F56** (critical, segment 148): «Qué probamos, antes de mirar» permite entender que se ejecutaron las pruebas antes de mirar, cuando lo que se hizo antes fue decidir qué se pondría a prueba.  
  Proposed fix: Qué decidimos poner a prueba antes de examinar los resultados
- **F57** (critical, segment 149): «Antes de abrir los datos del segundo escaneo» confunde el objeto de la limitación temporal: se refiere a los resultados generados por el escaneo.  
  Proposed fix: antes de abrir los resultados generados por el segundo escaneo
- **F58** (major, segment 163): «Sin criterio de superación» afirma que no hay criterio. El inglés dice que la comparación se informa sin calificarla como superada o no superada.  
  Proposed fix: Salidas pequeñas en transacciones con forma de lote frente a salidas pequeñas en transacciones simples (se informa el resultado, sin calificar la prueba como superada o no superada)
- **F59** (critical, segment 175): «Rango diario dentro de un 3 % aproximadamente» no identifica con claridad el 3 % aproximado como límite superior del rango.  
  Proposed fix: El año de cruce se mantiene en días tranquilos (rango diario de hasta aproximadamente un 3 %)
- **F60** (critical, segment 177): «Múltiplos de 10 000 sats o mayores» puede leerse como un mínimo para los importes contados. «Or above» modifica el paso del criterio de redondeo.  
  Proposed fix: La ventaja del dólar solo se mantiene al usar un criterio de múltiplos exactos con un paso de 10 000 sats o más
- **F61** (critical, segment 179): «Estuvieron a un 3 % aproximadamente uno del otro» describe una diferencia cercana al 3 %, no una diferencia de hasta aproximadamente el 3 %. Eso cambia qué días califican.  
  Proposed fix: Aquí, un día tranquilo es aquel en que el máximo y el mínimo diarios de bitcoin (<a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> XBTUSD) difirieron como máximo en torno a un 3 %.
- **F62** (major, segment 179): «Así que no puede afectar al año de cruce» deja sin identificar qué no puede afectarlo. La salvedad se refiere a las fechas de 2014 que faltan del archivo.  
  Proposed fix: En 2014 bitcoin va por delante por unos 28 puntos porcentuales, así que esas fechas faltantes no pueden afectar al año de cruce.
- **F63** (critical, segment 179): «El intervalo bootstrap por días al 95 % de la diferencia» puede leerse como un intervalo para el 95 % de la diferencia. El 95 % es el nivel del intervalo calculado para la diferencia.  
  Proposed fix: «Empate» significa que el intervalo del 95 % para la diferencia, calculado mediante bootstrap por días, incluye el cero (10 000 extracciones, semilla fija); no significa que las proporciones sean iguales.
- **F64** (critical, segment 179): «Más de un tercio de los años quedara fuera de 0.8–1.25» deja implícito qué magnitud se compara con ese intervalo. Es el cociente de las proporciones, no el año ni cada proporción por separado.  
  Proposed fix: El indicador de composición de la enmienda se activaría si, en más de un tercio de los años, el cociente quedara fuera del intervalo de 0.8 a 1.25. No queda fuera en ningún año.
- **F65** (major, segment 186): «Proporción de bitcoin, tranquilos / todos los días» puede interpretarse como una proporción del total de bitcoin; el encabezado corresponde al cociente de dos proporciones de salidas redondas en bitcoin.  
  Proposed fix: Proporción de salidas redondas en bitcoin: días tranquilos / todos los días
- **F66** (major, segment 228): «Pasan por primera vez a ir por delante en todos los años posteriores desde 2025» oscurece el alcance de «por primera vez» y puede sugerir que no hubo ventaja en años anteriores.  
  Proposed fix: Con todas las formas salvo las consolidaciones, 2025 es el primer año a partir del cual los dólares van por delante todos los años, tanto contando todos los días (3.66 % frente a 2.34 %) como contando solo los días tranquilos (4.74 % frente a 2.30 %), y no se activa ningún indicador de composición.
- **F67** (major, segment 228): «Una regla de estimación puntual» suena a una regla para calcular estimaciones. Es una regla para fechar el cruce que se basa en esas estimaciones en vez de en la clasificación del bootstrap.  
  Proposed fix: Una regla basada en estimaciones puntuales para fechar el cruce en días tranquilos también da 2025.
- **F68** (minor, segment 241): «Prorrateado sobre 343 días en 2026» no dice con claridad que se prorratea el tope anual para ese período parcial. «Se tratan como sin redondeo» es un calco.  
  Proposed fix: El número de salidas pequeñas en transacciones simples en 2022–26 se limita al nivel de 2022 (60.0 millones al año, con el tope prorrateado para los 343 días de 2026 incluidos en el estudio), y se supone que ninguna de las salidas correspondientes al excedente es redonda en bitcoin.
- **F69** (minor, segment 242): «Todas las formas (exploratoria)» deja sin referente el adjetivo; lo exploratorio es la comprobación.  
  Proposed fix: Todas las formas (comprobación exploratoria)
- **F70** (major, segment 244): «Las salidas pequeñas añadidas desde 2022» sugiere un conjunto de salidas nuevas identificadas. El supuesto se refiere al crecimiento del recuento total.  
  Proposed fix: La fila de tokens atribuye todo el aumento del recuento de salidas pequeñas desde 2022 a salidas que, por supuesto de análisis, no son redondas en bitcoin.
- **F71** (critical, segment 248): «Los importes de bitcoins enteros cayeron» puede sugerir que disminuyó el valor de esos importes. Lo que disminuyó fue la proporción de salidas con importes en bitcoins enteros.  
  Proposed fix: y la proporción de salidas con importes en bitcoins enteros cayó de alrededor del 10 % en 2012 a alrededor del 0.6 % desde 2019
- **F72** (minor, segment 249): «Kappos y coautores […], un estudio […]» pone «un estudio» en aposición a los autores, como si estos fueran el estudio.  
  Proposed fix: En su estudio sobre métodos de agrupación de direcciones, <a href="https://arxiv.org/abs/2403.00523">Kappos y coautores</a> (2024, arXiv 2403.00523) parten del supuesto de que
- **F73** (minor, segment 249): «Satoshis» modifica la forma «satoshi», que el glosario pide conservar.  
  Proposed fix: la salida cuyo importe es múltiplo de un paso medido en la unidad satoshi y ajustado para equivaler a aproximadamente 1 dólar al precio de ese día
- **F74** (minor, segment 249): «Resultados de la versión revisada» introduce una versión específica que «revision results» no identifica.  
  Proposed fix: código, datos generados y resultados correspondientes a la revisión del trabajo
- **F75** (major, segment 250): «Con un ajuste por azar para los dólares» no especifica que se descuenta la parte esperada por azar.  
  Proposed fix: Lo hacemos descontando lo esperado por azar en la medida en dólares y desglosando por forma de transacción y tamaño
- **F76** (major, segment 250): En «se hicieron menos frecuentes, que BitMEX ya había visto», el relativo no tiene un antecedente claro. El trabajo anterior había observado el descenso del redondeo en bitcoin, no el cambio en la comparación con dólares.  
  Proposed fix: La mayor parte del cambio a largo plazo se debe al descenso de los importes redondos en bitcoin, un descenso que <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> ya había observado al estudiar los importes en bitcoin.
- **F77** (major, segment 256): «Se han respondido un equipo rojo de IA y dos rondas» construye como objetos directos aquello a lo que se respondió y oscurece la divulgación.  
  Proposed fix: Se ha respondido a un equipo rojo de IA y a dos rondas de revisión externa por IA (revisión por IA, no revisión por pares); en la carpeta de revisiones están todos los hallazgos, cada uno con nuestra respuesta.
- **F78** (minor, segment 265): «Reejecución […] de ambas ejecuciones» es un calco. «Código y datos fijados» no deja tan claro que se usaron versiones específicas de ambos.  
  Proposed fix: Repetición independiente de las dos ejecuciones a partir de las versiones fijadas del código y de los datos
- **F79** (minor, segment 280): «De 2010-08-16 a 2026-12-09» conserva el formato ISO del inglés en un intervalo narrativo; el glosario indica el orden y formato de fecha en español.  
  Proposed fix: del 16 de agosto de 2010 al 9 de diciembre de 2026
- **F80** (minor, segment 305): «Cada fuente citada» restringe «every named source» a las fuentes citadas, aunque el inglés abarca todas las mencionadas por su nombre.  
  Proposed fix: todas las fuentes mencionadas por su nombre tienen un enlace
- **F81** (major, segment 305): «Para mejorar la legibilidad y abrir los enlaces» convierte «open links» en la acción de abrirlos, no en una propiedad que se revisó.  
  Proposed fix: <span class="muted">Por qué: el fundador revisó la página publicada para comprobar su legibilidad y que los enlaces fueran accesibles.</span>

## Could not verify

- El alcance formal de «× 10ⁿ» en los segmentos 13, 70 y 127: la notación inglesa no lleva paréntesis. Los ejemplos apuntan a que el factor se aplica a los cuatro coeficientes, pero no se proporcionó el código de la prueba para confirmarlo.
- Si el texto enlazado del segmento 82 es el título oficial de la página propia o solo un rótulo de navegación. Solo en el primer caso corresponde conservar el título en inglés y añadir la traducción entre corchetes.
- Si «committed» en el segmento 228 se refiere específicamente a un commit de código y si «reviews» en el segmento 256 es un nombre literal de carpeta. Los segmentos no incluyen el historial ni la estructura de archivos necesarios para distinguirlo.

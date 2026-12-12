# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `b7e7c5aa66771f466f53da5c6cfa4408034058ecc1656e505c9ea65aa76367f3`; 31670 tokens in, 15391 out; about $0.11.

## Verdict

Solo después de aplicar las correcciones indicadas. Antes de publicar, hay que precisar qué datos se abrieron en el segundo escaneo, cómo se definen los dos criterios en sats y el umbral de los días tranquilos, y qué permiten afirmar los resultados sobre la fijación de precios.

## Findings

- **F1** (minor, segment 2): «Cada bloque desde 2010, probado» presenta cada bloque como objeto de la prueba, y «predicciones fijadas» no conserva el sentido de «frozen»: quedaron cerradas antes de abrir los datos.  
  Proposed fix: Se analizaron todos los bloques desde 2010 con predicciones congeladas antes de abrir los datos.
- **F2** (minor, segment 9): «Una medida de bitcoin más fina» puede leerse como una medición de bitcoin, no como un criterio más fino para identificar importes redondos.  
  Proposed fix: con un criterio más fino de redondeo en bitcoin, bitcoin sigue por delante.
- **F3** (major, segment 11): «Los dólares redondos superan a la principal medida de bitcoin redondo» compara dólares con una medida. Se comparan dos proporciones de salidas.  
  Proposed fix: Así que hoy la proporción de salidas con importes redondos en dólares supera a la que se obtiene con el criterio principal de redondeo en bitcoin.
- **F4** (critical, segment 13): «Antes de abrir los datos del segundo escaneo» no distingue los datos generados por el escaneo de los datos de entrada. «The second scan's outputs» especifica qué se mantuvo sin abrir.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo
- **F5** (major, segment 13): «Con una sensibilidad exploratoria del denominador» no deja claro que se hizo un análisis adicional variando el denominador.  
  Proposed fix: y también en un análisis exploratorio de sensibilidad que ajusta el denominador para tener en cuenta las salidas de tokens.
- **F6** (critical, segment 21): «Son cada vez menos frecuentes» afirma que la frecuencia sigue disminuyendo. «Have faded» constata una disminución ya observada, sin decir que continúe.  
  Proposed fix: Los importes redondos en bitcoin se han vuelto menos frecuentes entre las salidas pequeñas
- **F7** (minor, segment 23): «Redondo en dólares se mantiene entre» deja sin nombrar la magnitud que se mantiene en ese intervalo.  
  Proposed fix: La proporción de salidas con importes redondos en dólares se mantiene entre el 1.7 % y el 5.1 % sin una tendencia clara.
- **F8** (minor, segment 24): «Las cifras de bitcoin redondo» no identifica con claridad que lo que podría estar inflado es la medición del redondeo en bitcoin.  
  Proposed fix: Las cifras de redondeo en bitcoin de 2023 pueden estar infladas
- **F9** (minor, segment 29): «Servicio custodio» suena a traducción literal y dificulta reconocer la categoría «custodial service».  
  Proposed fix: servicio de custodia
- **F10** (major, segment 32): «Solo por debajo de 100 dólares superan los dólares a la medida de 10 000 sats» no explicita que el umbral se aplica al valor de las salidas y que lo que se compara son proporciones.  
  Proposed fix: Solo entre las salidas de menos de 100 dólares la proporción de importes redondos en dólares supera a la de múltiplos exactos de 10 000 sats.
- **F11** (minor, segment 36): «Subió 2.3 puntos y la de bitcoin bajó 0.7» deja implícita la unidad. El glosario exige «puntos porcentuales» para estas diferencias entre proporciones.  
  Proposed fix: la proporción en dólares subió 2.3 puntos porcentuales y la de bitcoin bajó 0.7 puntos porcentuales.
- **F12** (minor, segment 38): «La principal medida de bitcoin redondo» suena a una medida del propio bitcoin. Lo que cumplen los importes es un criterio de redondeo.  
  Proposed fix: los importes redondos en dólares superan ya en número a los que cumplen el criterio principal de redondeo en bitcoin.
- **F13** (minor, segment 40): «Un pago tecleado como exactamente 50 dólares» suena a traducción literal: lo que se introduce es el importe.  
  Proposed fix: un pago cuyo importe se introdujo como 50 dólares exactos
- **F14** (minor, segment 42): «Menos, no ninguno» no concuerda con «importes» y oscurece la salvedad de que todavía pueden quedar importes sin detectar.  
  Proposed fix: cuando el precio se mueve menos y quedan sin detectar menos importes redondos en dólares, aunque algunos todavía pueden pasar inadvertidos.
- **F15** (major, segment 42): «Que se ajuste al importe» no deja claro que la escala del criterio debe variar con la magnitud del importe.  
  Proposed fix: Para el paso en sats, hace falta una prueba de redondeo en bitcoin cuyo criterio varíe con la magnitud del importe.
- **F16** (minor, segment 46): «Ensayo de defensa de bitcoin» explicita el objeto de la defensa, que el inglés deja implícito en «advocacy essay».  
  Proposed fix: En un influyente ensayo en defensa de su postura, <a href="https://nakamotoinstitute.org/mempool/the-bullish-case-for-bitcoin/">Vijay Boyapati</a> (2018), apoyándose en <a href="https://mises.org/library/book/origins-money">Menger</a> y <a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>, sostiene que el dinero madura por etapas:
- **F17** (critical, segment 47): «Tengan precios en dólares, ni en bitcoin» puede referirse a precios expresados o convertidos a esas monedas. La limitación se refiere específicamente a la moneda en la que se fijan los precios.  
  Proposed fix: <b>Ningún resultado de este estudio muestra que los precios de bienes o servicios se fijen en dólares ni en bitcoin.</b>
- **F18** (minor, segment 49): En «estos datos no permiten separarlo», el pronombre no identifica qué no se puede separar: las salidas de cambio.  
  Proposed fix: Estos datos no permiten distinguir las salidas de cambio de las demás.
- **F19** (major, segment 50): «Aquí solo hay salidas pequeñas» puede leerse como una descripción del estudio entero, que también analiza salidas grandes. La frase limita a la cadena el análisis de los importes pequeños.  
  Proposed fix: En el caso de los importes pequeños, solo se analizan salidas <i>en la cadena</i>.
- **F20** (minor, segment 51): «Un importe […] podría ser alguien comprando […] o una billetera» equipara el importe con una persona o una billetera, en vez de indicar qué podría haber dado lugar a ese importe.  
  Proposed fix: Un importe redondo de 50 dólares podría corresponder a una compra de 50 dólares de bitcoin o haberse introducido en dólares en una billetera, sin que se trate de un precio de 50 dólares.
- **F21** (critical, segment 54): «Las salidas que exceden el número de 2022» puede leerse como una condición sobre el importe de cada salida. El número de referencia es el recuento de salidas, no su valor.  
  Proposed fix: Si se supone que ninguna de las salidas que se cuentan por encima del total de 2022 tiene un importe redondo en bitcoin, el descenso se mantiene: 21.5 % en 2015–19 frente a 8.7 % en 2022–26.
- **F22** (major, segment 54): «Es una sensibilidad bajo un supuesto» no identifica con claridad un análisis de sensibilidad y «límite del verdadero efecto» no expresa con precisión la noción estadística de cota.  
  Proposed fix: Es un análisis de sensibilidad basado en un supuesto, no una cota del efecto real de los tokens (capa 2).
- **F23** (minor, segment 55): «Cadena de bloques» repite la forma que el glosario reserva para la primera aparición de «blockchain», ya usada en el segmento 6.  
  Proposed fix: volvió a leer la misma blockchain que el escaneo anterior que las sugirió
- **F24** (major, segment 58): «La proporción neta […] está por encima de la principal medida» compara una proporción directamente con una medida. El inglés compara dos proporciones.  
  Proposed fix: la proporción neta de importes redondos en dólares supera a la proporción que cumple el criterio principal de redondeo en bitcoin.
- **F25** (minor, segment 58): «El paso final de 2024–25 vino de ambos lados» calca el inglés y no deja claro que cambiaron las dos proporciones.  
  Proposed fix: el último cambio, de 2024 a 2025, se debió a cambios en ambas proporciones.
- **F26** (minor, segment 59): «Hasta donde encontramos» y «el primer recuento, uno junto al otro» son calcos; el segundo deja sin referente claro la comparación.  
  Proposed fix: <b>Qué aporta este estudio:</b> por lo que pudimos encontrar, este es el primer recuento que compara los importes redondos en dólares y en bitcoin en las mismas salidas en la cadena, por tamaño, a lo largo de toda la historia de Bitcoin.
- **F27** (major, segment 62): «Que se ajuste al importe» no precisa que lo que cambia es la escala del criterio de redondeo a medida que cambia la magnitud del importe.  
  Proposed fix: ¿Una prueba de redondeo en bitcoin cuyo criterio varíe con la magnitud del importe cuenta la misma historia?
- **F28** (critical, segment 65): «No es lo que cobra ninguna tienda» puede leerse como una afirmación de que los importes observados no coinciden con los precios de las tiendas. El pasaje limita lo que muestran los datos, no descarta que haya coincidencias.  
  Proposed fix: Eso no indica cuánto cobra ninguna tienda ni dice nada sobre bitcoin como inversión.
- **F29** (minor, segment 68): «Por debajo de alrededor del 21 %» dificulta ver que «alrededor de» califica el valor del período anterior, no el tamaño de la caída.  
  Proposed fix: Contando también los múltiplos de 1000 sats, el redondeo en bitcoin llega al 5.6 %, frente a cerca del 21 % en 2015–19.
- **F30** (minor, segment 83): «Se vuelve a ejecutar […] cada hallazgo» suena a calco: se vuelve a ejecutar el análisis, no el hallazgo.  
  Proposed fix: Nuestros métodos: cómo se pone a prueba y se revisa cada hallazgo y cómo se vuelve a ejecutar el análisis correspondiente.
- **F31** (minor, segment 84): «Sugiera» cambia a usted en una llamada al lector; las demás llamadas cercanas usan tú.  
  Proposed fix: Sugiere una pregunta de investigación
- **F32** (minor, segment 85): «Sugiera» cambia a usted en la versión visible de la misma llamada al lector.  
  Proposed fix: Sugiere una pregunta de investigación
- **F33** (minor, segment 86): «Cada una tiene que superar» omite el énfasis de «still»: entrar en la lista no exime a una pregunta de las comprobaciones.  
  Proposed fix: y cada una debe superar de todos modos nuestras comprobaciones de investigación habituales.
- **F34** (minor, segment 86): «Su nombre», «su dirección» y «Puede» mantienen un cambio aislado a usted respecto del tuteo de las llamadas cercanas.  
  Proposed fix: Solo guardamos la pregunta, nunca tu nombre ni tu dirección. Puedes
- **F35** (critical, segment 98): «Antes de abrir los resultados del segundo escaneo» puede confundirse con los resultados de las pruebas, que se ejecutaron después. El inglés se refiere a los datos que produjo el escaneo.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo
- **F36** (major, segment 99): «La proporción neta redonda en dólares» hace que «redonda» califique a la proporción, no a los importes de las salidas.  
  Proposed fix: la proporción neta de salidas con importes redondos en dólares supera a la de salidas con importes que son múltiplos exactos de 10 000 sats en 2025 y 2026.
- **F37** (major, segment 101): «Pero la prueba de bitcoin más fina no» deja implícito que la prueba misma no «se mantiene». Lo que no se sostiene con el criterio más fino es la ventaja en dólares.  
  Proposed fix: cuando se sostienen el cruce principal y el descenso, pero la prueba con el criterio más fino de redondeo en bitcoin no confirma la ventaja de los dólares.
- **F38** (minor, segment 102): «2023–24 quedaron empatados» puede sugerir que se compararon los dos años entre sí. En cada uno de esos años hubo un empate entre las medidas.  
  Proposed fix: y hubo empate entre las dos medidas en 2023–24.
- **F39** (major, segment 104): «Una clasificación ordena los resultados» puede entenderse como establecer un orden o una jerarquía, no como asignar los resultados a categorías mediante reglas.  
  Proposed fix: una clasificación agrupa los resultados en categorías según reglas fijadas de antemano
- **F40** (minor, segment 104): «Una interpretación lee lo que significa el patrón» calca el inglés y no suena natural en español.  
  Proposed fix: una interpretación ofrece una lectura del significado del patrón.
- **F41** (major, segment 105): «Eran redondas a 10 000 sats» puede sugerir que se redondearon los importes o que valían 10 000 sats. El criterio es ser múltiplo exacto.  
  Proposed fix: y el 2.0 % tenían importes que eran múltiplos exactos de 10 000 sats.
- **F42** (critical, segment 106): «Contando hasta 1000 sats» convierte el nivel de múltiplos en un posible máximo para el importe. El 5.6 % se refiere a los múltiplos exactos de 1000 sats.  
  Proposed fix: Al contar también los múltiplos exactos de 1000 sats, el 5.6 % de esas mismas salidas eran redondas en bitcoin, así que a ese nivel más fino el redondeo en bitcoin sigue por delante.
- **F43** (major, segment 107): «Salidas simples pequeñas redondas a 1000 sats» aplica «simples» a las salidas y no aclara que sus importes son múltiplos exactos de 1000 sats.  
  Proposed fix: La proporción de salidas pequeñas en transacciones simples cuyos importes eran múltiplos exactos de 1000 sats promedió el 21.5 % en 2015–19 y el 6.7 % en 2022–26.
- **F44** (major, segment 109): «Eran redondas a 10 000 sats» no distingue los múltiplos exactos de los importes redondeados a ese valor.  
  Proposed fix: el 10.9 % tenían importes que eran múltiplos exactos de 10 000 sats, frente a un 0.4 % con importes redondos en dólares.
- **F45** (critical, segment 110): «Por primera vez en 2025» se lee como la primera ventaja de toda la serie, pese a que la misma frase menciona ventajas anteriores. «First lead» no explicita la regla aquí; los segmentos 53 y 224 aclaran que se trata del inicio de la ventaja sostenida.  
  Proposed fix: 2025 es el primer año a partir del cual los dólares van por delante todos los años, tanto al contar todos los días como al contar solo los días tranquilos; en los días tranquilos también iban por delante en 2020–22, y hubo empate en 2023–24.
- **F46** (major, segment 111): «Redondeo a 10 000 sats» y «redondeo a 1000 sats» pueden sugerir que se modificaron los importes. La prueba cuenta importes que ya son múltiplos exactos.  
  Proposed fix: La ventaja de los importes redondos en dólares se mantiene frente a los múltiplos exactos de 10 000 sats, pero no frente a los de 1000 sats.
- **F47** (major, segment 113): «No es evidencia de precios» pierde la distinción entre observar un patrón de importes y saber si esos importes corresponden a precios fijados.  
  Proposed fix: no constituye evidencia de que esos importes correspondan a precios; los datos no permiten distinguir esos tipos de movimientos.
- **F48** (minor, segment 133): «A favor del lado del dólar» es un calco y no conserva el nombre de la medida usado en el encabezado opuesto del segmento 132.  
  Proposed fix: <b>A favor de la medida en dólares:</b>
- **F49** (critical, segment 134): «Restar 0.01 puntos […] y 0.1» cambia la notación de las proporciones que se restan, «0.01%» y «0.1%», y deja sin especificar que la diferencia final de «0.03 puntos» se mide en puntos porcentuales.  
  Proposed fix: El ajuste del protocolo por azar uniforme para los sats (restar una proporción de 0.01 % en el nivel de 10 000 sats y de 0.1 % en el de 1000 sats) no invierte ningún resultado, pero reduce a 0.03 puntos porcentuales la ventaja de los múltiplos exactos de 1000 sats sobre los importes redondos en dólares en 2026.
- **F50** (minor, segment 137): «Unos 0.1 puntos» deja implícita la unidad de la diferencia entre proporciones.  
  Proposed fix: en unos 0.1 puntos porcentuales
- **F51** (minor, segment 138): «A qué se generalizan las cifras» calca la construcción inglesa y dificulta entender que el encabezado introduce el alcance de los resultados.  
  Proposed fix: <b>Hasta dónde se pueden generalizar las cifras.</b>
- **F52** (major, segment 139): «Bandas de azar del 3–5 %» puede sugerir que ese intervalo mide el ancho de las bandas. Indica su distancia con respecto a una cifra redonda en dólares.  
  Proposed fix: proporción en las bandas de azar situadas a un 3–5 % de una cifra redonda en dólares
- **F53** (major, segment 145): «Qué probamos, antes de mirar» puede leerse como si la ejecución de las pruebas hubiera ocurrido antes de abrir los datos. Lo que se decidió antes fue qué se iba a probar.  
  Proposed fix: Qué decidimos probar antes de mirar los resultados
- **F54** (critical, segment 146): «Antes de abrir los datos del segundo escaneo» no distingue los datos de entrada de los datos producidos por el escaneo, que son los que el protocolo indica que aún no se habían abierto.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo
- **F55** (minor, segment 160): «Sin criterio de superación» añade una afirmación sobre el diseño. «Reported, not pass/fail» especifica cómo se informa el resultado.  
  Proposed fix: Salidas pequeñas, transacciones con forma de lote frente a simples (se informa el resultado, sin calificar la prueba como superada o no superada)
- **F56** (critical, segment 174): «Múltiplos de 10 000 sats o mayores» puede interpretarse como una condición sobre el tamaño de los importes o de los múltiplos. «Or above» se refiere al tamaño del paso con que se mide el redondeo.  
  Proposed fix: La ventaja del dólar solo se mantiene cuando el redondeo en bitcoin se mide con un paso de 10 000 sats o mayor, el resultado de 1000 sats se indica junto a la cifra principal y el descenso se mantiene.
- **F57** (critical, segment 174): «Tengan precios en dólares» no distingue entre expresar precios en dólares y fijarlos en esa moneda, que es lo que el estudio no demuestra.  
  Proposed fix: Ningún resultado de este estudio muestra que los precios de bienes o servicios se fijen en dólares.
- **F58** (critical, segment 176): «Estuvieron a un 3 % aproximadamente uno del otro» describe una diferencia cercana al 3 %. «Within about 3%» fija un máximo aproximado e incluye diferencias menores.  
  Proposed fix: Aquí, un día tranquilo es aquel en que el máximo y el mínimo diarios de bitcoin (<a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> XBTUSD) difirieron como máximo en aproximadamente un 3 %.
- **F59** (minor, segment 176): «Unos 28 puntos» no explicita la unidad de la diferencia entre las dos proporciones.  
  Proposed fix: unos 28 puntos porcentuales
- **F60** (major, segment 176): «El intervalo bootstrap por días al 95 % de la diferencia» permite leer «95 % de la diferencia» como una cantidad. El 95 % es el nivel del intervalo calculado para la diferencia.  
  Proposed fix: «Empate» significa que el intervalo del 95 % para la diferencia, calculado mediante bootstrap por días, incluye el cero (10 000 extracciones, semilla fija); no significa que las proporciones sean iguales.
- **F61** (minor, segment 183): «Proporción de bitcoin, tranquilos / todos los días» no identifica la proporción como la de importes redondos en bitcoin y deja «tranquilos» sin sustantivo.  
  Proposed fix: Proporción de importes redondos en bitcoin: días tranquilos / todos los días
- **F62** (minor, segment 224): «Donde 2021 tiene muy pocos días para juzgar» no especifica que faltan días muy tranquilos ni qué se intenta determinar.  
  Proposed fix: También es 2025 en los días muy tranquilos (rango dentro del 2 %). En 2021 no hubo suficientes días de ese tipo para determinar qué medida iba por delante, y en 2023 van por delante los dólares.
- **F63** (minor, segment 225): «Pasan por primera vez a ir por delante en todos los años posteriores desde 2025» enreda el inicio de la ventaja sostenida con el conjunto de años que cubre.  
  Proposed fix: Con todas las formas salvo las consolidaciones, 2025 es el primer año a partir del cual los dólares van por delante todos los años, tanto contando todos los días (3.66 % frente a 2.34 %) como en los días tranquilos (4.74 % frente a 2.30 %), y no se activa ningún indicador de composición.
- **F64** (minor, segment 238): «Se tratan como sin redondeo en bitcoin» es una construcción calcada que oscurece el supuesto aplicado a cada salida excedente.  
  Proposed fix: y se supone que ninguna de las salidas que se cuentan por encima de ese total tiene un importe redondo en bitcoin.
- **F65** (minor, segment 239): «Todas las formas (exploratoria)» deja el adjetivo sin referente expreso. Lo exploratorio es el análisis, no una forma de transacción.  
  Proposed fix: Todas las formas (análisis exploratorio)
- **F66** (critical, segment 241): «Las salidas pequeñas añadidas desde 2022» sugiere que se identificó un conjunto de salidas nuevas. El supuesto se aplica al aumento del recuento respecto del nivel de 2022.  
  Proposed fix: La fila de tokens supone que todo el aumento del número de salidas pequeñas respecto del nivel de 2022 corresponde a salidas con importes no redondos en bitcoin.
- **F67** (minor, segment 243): «Un equipo rojo de IA aparte revisó el borrador de la página frente al protocolo» es un calco que dificulta leer que hubo una segunda revisión, hecha por separado y cotejada con el material de investigación.  
  Proposed fix: y después, por separado, un equipo rojo de IA cotejó el borrador de la página con el protocolo, el código y los datos generados.
- **F68** (minor, segment 245): «Nuestra caída de los importes redondos» suena como si la caída correspondiera a los autores, no a la frecuencia observada en su análisis.  
  Proposed fix: La disminución que observamos en la frecuencia de los importes redondos en bitcoin concuerda con ese trabajo.
- **F69** (minor, segment 246): «Kappos y coautores […], un estudio […], parten» pone a los autores y al estudio en aposición y confunde quién parte del supuesto.  
  Proposed fix: En su estudio de métodos de agrupación de direcciones, <a href="https://arxiv.org/abs/2403.00523">Kappos y coautores</a> (2024, arXiv 2403.00523) parten del supuesto de que
- **F70** (major, segment 247): «La proporción neta redonda en dólares» hace que «redonda» parezca calificar a la proporción, no a los importes.  
  Proposed fix: la proporción neta de salidas con importes redondos en dólares
- **F71** (minor, segment 247): En «se hicieron menos frecuentes, que BitMEX ya había visto», el relativo no deja claro que lo observado por BitMEX fue la disminución de la frecuencia.  
  Proposed fix: se hicieron menos frecuentes, una disminución que <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> ya había observado al analizar los importes en bitcoin.
- **F72** (major, segment 253): «Se han respondido un equipo rojo de IA y dos rondas» trata al equipo como si fuera una pregunta y oscurece la declaración de que los autores respondieron a las evaluaciones.  
  Proposed fix: Hemos respondido al equipo rojo de IA y a las dos rondas de revisión externa por IA (revisión por IA, no revisión por pares); cada hallazgo y nuestra respuesta correspondiente están en la carpeta de revisiones.
- **F73** (minor, segment 262): «Código y datos fijados» no precisa el sentido reproducible de «pinned»: se usaron versiones concretas del código y de los datos.  
  Proposed fix: Reejecución independiente de ambas ejecuciones a partir de versiones fijadas del código y de los datos
- **F74** (minor, segment 277): «La tabla […] que leen las pruebas» pasa al presente una lectura que el inglés atribuye a las pruebas ya ejecutadas.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/materials/#data">la tabla diaria agregada</a> que leyeron las pruebas
- **F75** (major, segment 277): «Cambiar la licencia» puede entenderse como modificar las condiciones de la licencia original. El inglés dice que el proyecto no puede conceder otra licencia para esas series.  
  Proposed fix: No tenemos derecho a conceder otra licencia para las dos series de precios:
- **F76** (minor, segment 302): «Cada fuente citada» amplía «every named source» a todas las fuentes citadas, no solo a las mencionadas por su nombre.  
  Proposed fix: se enlazaron todas las fuentes mencionadas por su nombre
- **F77** (major, segment 302): «Para mejorar la legibilidad y abrir los enlaces» atribuye a la revisión la acción de abrir o habilitar enlaces. El inglés habla de revisar la legibilidad y el acceso a los enlaces.  
  Proposed fix: <span class="muted">Por qué: el fundador revisó la página publicada para comprobar la legibilidad y el acceso a los enlaces.</span>

## Could not verify

- No se incluyeron los gráficos, las tablas completas, el texto de la cita del estudio ni los materiales enlazados; no pude comprobar el contenido que no figura en los segmentos.
- En el segmento 277, el glosario no indica si el intervalo ISO de la descripción de los datos debe conservarse tal cual o localizarse, dado que también exige conservar en dígitos los números escritos en dígitos en el original.

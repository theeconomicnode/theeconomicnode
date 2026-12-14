# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c74ba1fdd6afc90bc60f4cbf866d811a5856054d7c231aff0256e7cde1a34018`; 32881 tokens in, 10822 out; about $0.09.

## Verdict

Solo después de las correcciones indicadas. La traducción cambia el sentido de algunos resultados y limitaciones: confunde la frecuencia con la cantidad de movimiento, presenta una brecha que se redujo como si se hubiera cerrado y deja imprecisos varios cocientes y criterios de prueba.

## Findings

- **F1** (major, segment 1): «Monedas grandes» omite «bitcoin» y deja sin identificar el objeto del estudio en el título.  
  Proposed fix: Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido
- **F2** (critical, segment 2): «Cuánto se mueve» pregunta por la cantidad, no por la frecuencia. «Una moneda» omite que es de bitcoin, y «de 54 a 6.5 veces» presenta 54 como una cifra exacta.  
  Proposed fix: ¿Permite el tamaño de una moneda de bitcoin predecir con qué frecuencia se mueve? Las monedas grandes rotaron mucho más rápido en 2014–2025, pero la brecha pasó de unas 54 veces a 6.5 veces en 2023–25.
- **F3** (major, segment 11): «Trazando una sola línea a través de los ocho tamaños» puede entenderse como unir los puntos observados. La comparación procede de un ajuste que usa los ocho tamaños.  
  Proposed fix: al ajustar una sola recta a los datos de los ocho tamaños
- **F4** (critical, segment 12): «Sin vuelta atrás» sugiere que el cambio es irreversible. El original solo dice que hasta entonces no se había vuelto al nivel de actividad anterior.  
  Proposed fix: <b>Por ahora, no se ha vuelto al nivel de actividad de 2020–22:</b>
- **F5** (major, segment 16): «Las monedas grandes se mueven más» convierte una relación gradual con el tamaño en una afirmación sobre un grupo.  
  Proposed fix: La regla aparente: cuanto mayor es la moneda, más se mueve
- **F6** (critical, segment 19): «Las ocho franjas se ordenaron por tamaño» parece describir cómo se organizaron los datos. El resultado es que el orden observado de las tasas de gasto coincidió con el orden por tamaño.  
  Proposed fix: En el conjunto del periodo, la tasa de gasto aumentó con el tamaño a lo largo de las ocho franjas: la de mayor tamaño registró una tasa unas 39 veces superior a la de menor tamaño.
- **F7** (critical, segment 21): «Ya no eran las más viejas» solo dice que las monedas pequeñas dejaron de ocupar el primer lugar por edad. El original dice que ya no eran más antiguas que las grandes al gastarse en ese tipo de envío.  
  Proposed fix: En 2023–25, en los envíos más simples de una sola moneda, las monedas pequeñas ya no tenían mayor edad al gastarse que las grandes.
- **F8** (critical, segment 22): «La brecha se cerró» da a entender que desapareció, cuando el resultado es que se redujo. «El medio» tampoco identifica las franjas intermedias.  
  Proposed fix: Año a año: las franjas intermedias perdieron ritmo y la brecha se redujo
- **F9** (major, segment 24): «100+ BTC alcanza su máximo de 106.8» no identifica qué se mide y puede leerse como un importe en BTC. Las cifras son tasas de rotación anual de esa franja.  
  Proposed fix: La rotación de la franja de 100 BTC o más alcanza un máximo de 106.8 veces al año en 2022 y se sitúa entre 12.7 y 19.1 veces al año desde 2023.
- **F10** (major, segment 36): «100+ BTC alcanza su máximo de 106.8» no identifica qué se mide y puede leerse como un importe en BTC. Las cifras son tasas de rotación anual de esa franja.  
  Proposed fix: La rotación de la franja de 100 BTC o más alcanza un máximo de 106.8 veces al año en 2022 y se sitúa entre 12.7 y 19.1 veces al año desde 2023.
- **F11** (major, segment 48): «El mismo múltiplo más rápido» no explica que cada paso de oscuridad representa aproximadamente el mismo factor multiplicativo en la rotación.  
  Proposed fix: Con cada paso hacia un tono más oscuro, la rotación se multiplica aproximadamente por el mismo factor.
- **F12** (critical, segment 52): «2023–25 es mucho menor» no identifica la magnitud que disminuyó. «La diferencia entre el periodo más alto y el más bajo» tampoco deja claro que las 6 a 11 veces son un cociente entre la mayor y la menor brecha por tamaño.  
  Proposed fix: Si se comparan solo las franjas de menor y mayor tamaño, los cocientes son de unas 66, 115 y 9 veces: los dos primeros periodos intercambian su orden, pero en ambos casos la brecha es mucho menor en 2023–25. Incluso teniendo en cuenta cuánto pueden variar estas cifras por efecto de meses concretos, la mayor brecha entre los tres periodos sigue siendo entre unas 6 y 11 veces la menor.
- **F13** (major, segment 73): «Ese tamaño cambió mucho» atribuye el cambio al tamaño de la moneda, no a su frecuencia de gasto. «Cada paso de la escala multiplica: 1, 3, 10, 30, 100» puede presentar las marcas como factores sucesivos.  
  Proposed fix: Si los puntos de una fila están muy separados, la frecuencia de gasto de ese tamaño cambió mucho. La escala es multiplicativa, con marcas en 1, 3, 10, 30 y 100. En 2023–25 (puntos oscuros), las frecuencias de gasto de los distintos tamaños están mucho más cerca entre sí que antes.
- **F14** (critical, segment 75): «Entre una quinta y una tercera parte de veces [...] que» no expresa con claridad que la tasa de 2023–25 fue entre un quinto y un tercio de la tasa anterior.  
  Proposed fix: En 2023–25, las monedas de 0.01 a 1 BTC se gastaron con una frecuencia de entre un quinto y un tercio de la observada en 2014–19.
- **F15** (critical, segment 77): «Gran parte se debió a» presenta como causa lo que el original describe como un componente importante de la actividad observada. «No lo hemos probado» puede significar que no se demostró la hipótesis, cuando la limitación es que no se puso a prueba.  
  Proposed fix: Sustituir «Gran parte se debió a monedas muy grandes que se gastaban poco después de crearse» por «Las monedas muy grandes que se gastaron poco después de crearse representaron una parte importante de esa actividad», y «No lo hemos probado» por «No pusimos a prueba esa hipótesis».
- **F16** (major, segment 78): «Las monedas más grandes» no distingue el extremo de 10 000 BTC o más de la franja de 100 BTC o más. «Regastos» no comunica con claridad que se trata de monedas gastadas poco después de su creación.  
  Proposed fix: Las monedas más grandes de todas: un repunte breve del gasto poco después de su creación
- **F17** (critical, segment 92): «Poner un suelo al recorte» oscurece la limitación estadística: los registros no permiten establecer un límite inferior para la reducción de la tasa.  
  Proposed fix: Nuestros registros tampoco permiten establecer un límite inferior para esa reducción:
- **F18** (critical, segment 94): «Los tamaños de las monedas se acercaron entre sí» se lee como una convergencia de los importes de las monedas. Lo que se acercó fueron las tasas de rotación de las distintas franjas.  
  Proposed fix: Después de 2022, las tasas de rotación se acercaron entre las distintas franjas de tamaño, no solo entre las de mayor tamaño.
- **F19** (major, segment 95): «Las monedas grandes y pequeñas convergieron» deja sin identificar qué convergió y puede leerse como un cambio en el tamaño de las monedas.  
  Proposed fix: Las tasas de rotación de las monedas grandes y pequeñas se acercaron
- **F20** (critical, segment 97): «Las monedas [...] pasan por» no identifica las cifras como tasas de rotación. «Brecha ajustada de arriba abajo» tampoco indica que las últimas cifras son cocientes estimados entre las dos franjas extremas.  
  Proposed fix: Gráfico de pendientes de la rotación por tamaño de moneda en tres periodos, en escala logarítmica. La rotación de las monedas de 100 BTC o más es de 43.7, 74.4 y 16.8; la de las más pequeñas, de 0.66, 0.65 y 1.95. Las líneas convergen en 2023-25: el cociente estimado mediante el ajuste entre la rotación de la franja de mayor tamaño y la de menor tamaño es de 54 veces, 38 veces y luego 6.5 veces.
- **F21** (major, segment 106): «Brecha ajustada de arriba abajo» no identifica las dos franjas comparadas ni deja claro que se trata de un cociente, no de una diferencia.  
  Proposed fix: Cociente de rotación estimado mediante el ajuste, de la franja de mayor tamaño a la de menor tamaño: 54× en 2014–19, 38× en 2020–22 y 6.5× en 2023–25.
- **F22** (critical, segment 107): «Las monedas [...] pasan por» no identifica las cifras como tasas de rotación. «Brecha ajustada de arriba abajo» tampoco indica que las últimas cifras son cocientes estimados entre las dos franjas extremas.  
  Proposed fix: Gráfico de pendientes de la rotación por tamaño de moneda en tres periodos, en escala logarítmica. La rotación de las monedas de 100 BTC o más es de 43.7, 74.4 y 16.8; la de las más pequeñas, de 0.66, 0.65 y 1.95. Las líneas convergen en 2023-25: el cociente estimado mediante el ajuste entre la rotación de la franja de mayor tamaño y la de menor tamaño es de 54 veces, 38 veces y luego 6.5 veces.
- **F23** (major, segment 116): «Brecha ajustada de arriba abajo» no identifica las dos franjas comparadas ni deja claro que se trata de un cociente, no de una diferencia.  
  Proposed fix: Cociente de rotación estimado mediante el ajuste, de la franja de mayor tamaño a la de menor tamaño: 54×, 38×, 6.5×.
- **F24** (critical, segment 121): «Muestra que no hubo vuelta al periodo activo más que poner a prueba el patrón de nuevo» oscurece una limitación: la comprobación constata que no se volvió al nivel de actividad anterior, pero no vuelve a poner a prueba el patrón.  
  Proposed fix: Era una comprobación fácil de superar: 2023–25 ya estaba muy por debajo del umbral. Por eso, muestra que no se volvió al nivel de actividad de 2020–22, pero no vuelve a poner a prueba el patrón.
- **F25** (major, segment 124): En «hasta el 8 de diciembre, que se reservó hasta la prueba», la relativa puede referirse al día de corte. Lo que se reservó fue todo el tramo de datos de 2026 indicado.  
  Proposed fix: y 18.0 para los datos de 2026 hasta el 8 de diciembre, que se reservaron hasta la prueba.
- **F26** (major, segment 127): En «hasta el 8 de diciembre, que se reservó hasta la prueba», la relativa puede referirse al día de corte. Lo que se reservó fue todo el tramo de datos de 2026 indicado.  
  Proposed fix: y 18.0 para los datos de 2026 hasta el 8 de diciembre, que se reservaron hasta la prueba.
- **F27** (critical, segment 134): «Entre medio centavo y cinco centavos» y «entre 1 y 10 dólares» omiten «about» y hacen que ambos rangos de equivalencia parezcan exactos.  
  Proposed fix: Las franjas están denominadas en bitcoin, así que su valor en dólares cambió mucho con el tiempo: 1000–10 000 sats valían aproximadamente entre medio centavo y cinco centavos de dólar en 2014, y aproximadamente entre 1 y 10 dólares en 2025, según el promedio de los precios de cierre diarios de cada año.
- **F28** (critical, segment 136): «Sin ningún cambio en la frecuencia con que alguien gasta» puede referirse solo a alguna persona, no a que no cambie la frecuencia de gasto de nadie. «También podrían influir» dice que los mecanismos podrían contribuir, no que podrían explicar la reducción. «Ninguno se prueba aquí» no distingue entre no evaluar un mecanismo y no demostrarlo.  
  Proposed fix: Usar «sin que cambie la frecuencia con que gasta ninguna persona»; «La reducción también podría explicarse por los valores predeterminados de las billeteras para seleccionar monedas y generar cambio, la agrupación de pagos, la consolidación o las variaciones del precio que desplazan importes entre franjas fijas en bitcoin»; y «aquí no se pone a prueba ninguno de estos mecanismos».
- **F29** (major, segment 138): «Saldos de trabajo» puede entenderse como capital de trabajo, en vez de los saldos que se mantienen para hacer pagos. «Billetes grandes» puede referirse al tamaño físico, en lugar de a la denominación.  
  Proposed fix: Sustituir «saldos de trabajo» por «saldos destinados a pagos» y «los billetes grandes se guardaban mucho como ahorro» por «era común guardar los billetes de mayor denominación como ahorro».
- **F30** (major, segment 141): «Las monedas más grandes» pierde la distinción entre la franja mayor y el subconjunto de monedas de tamaño extremo al que se aplican las cotas.  
  Proposed fix: y acota cuánto del pico de 2020–22 se atribuye a las monedas más grandes de todas.
- **F31** (major, segment 162): La cita de un estudio propio sustituye su título en inglés por la traducción. El glosario exige el título original seguido de la traducción entre corchetes.  
  Proposed fix: <b>Da contexto a:</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small coins move more, while bitcoin as a whole moves less [Las monedas pequeñas se mueven más, mientras que el bitcoin en su conjunto se mueve menos]</a>.
- **F32** (critical, segment 177): «La suma del stock de final del día del periodo» puede leerse como si se usara el saldo del último día, no la suma de los saldos de cierre diarios. En H2, «entre b1 y b8» puede sugerir que la pendiente se calcula solo con los extremos, y «exp de 7 × la pendiente» no delimita el argumento de la exponencial.  
  Proposed fix: Usar «Rotación en valor = 365.25 × sats gastados en un periodo ÷ la suma de los saldos al cierre de cada día del periodo» y «H2 el cociente de rotación estimado para la franja de mayor tamaño respecto de la menor, exp(7 × la pendiente del ln de la rotación ajustada a las ocho franjas, de b1 a b8), fue».
- **F33** (major, segment 179): «La salida del análisis scan-2» no distingue claramente los resultados del escaneo de las salidas de transacción que estudia la página. «Construcción, el gradiente se mantiene» no indica que el gradiente persiste tras ajustar por el tipo de transacción.  
  Proposed fix: Usar «P09 se congeló antes de abrir los resultados del segundo escaneo (scan-2)» y «P009b (el gradiente persiste tras ajustar por el tipo de transacción)».
- **F34** (major, segment 191): «Brecha de edad ajustada por construcción» no identifica la variable de ajuste: cómo están construidas las transacciones.  
  Proposed fix: La brecha de edad al gastarse, ajustada por el tipo de transacción, se redujo de 9.63 veces en 2014–2022 a 1.98 veces en 2023–2025 (cociente 0.21, intervalo del 95 % 0.15–0.30).
- **F35** (major, segment 192): «Transferencias de servicios» puede leerse como transferencias de los propios servicios, en vez de transferencias hechas por servicios. «Se probó la construcción de las transacciones» sugiere que se ensayó cómo construirlas, no que se evaluó su contribución a la brecha.  
  Proposed fix: Las transferencias realizadas por servicios, el cambio, la selección de monedas y las comisiones son mecanismos posibles. Se evaluó el efecto de la estructura de las transacciones (P009b): explica parte de la brecha de edad, pero no la mayor parte; no se puede identificar a los tenedores.
- **F36** (major, segment 194): «Cociente ajustado de rotación de arriba abajo» no identifica el numerador ni el denominador.  
  Proposed fix: El cociente entre las rotaciones estimadas mediante el ajuste para la franja de mayor tamaño y la de menor tamaño fue 53.9 (2014–19), 38.5 (2020–22) y 6.5 (2023–25); máx ÷ mín 8.3 (5.9–11.3).
- **F37** (critical, segment 195): «El 54 % del valor gastado de 100+ BTC» no deja claro que el denominador es todo el valor gastado desde monedas de 100 BTC o más. «No fijan un suelo al recorte» oscurece que no se puede establecer un límite inferior para la reducción.  
  Proposed fix: Usar «supusieron el 54 % de todo el valor gastado desde monedas de 100 BTC o más en 2020–22» y «los datos no permiten establecer un límite inferior para la reducción».
- **F38** (critical, segment 225): «Difiere en ≥ 2» expresa una diferencia aditiva, pero el criterio es un factor multiplicativo. «Entre b1 y b8» puede entenderse como un cálculo que usa solo los extremos, no un ajuste a las ocho franjas.  
  Proposed fix: H2 dependencia del periodo: el cociente de rotación estimado para la franja de mayor tamaño respecto de la menor, exp(7 × la pendiente del ln de la rotación ajustada a las ocho franjas, de b1 a b8), difiere entre periodos por un factor de al menos 2 (cota inferior del 95 % de máx ÷ mín).
- **F39** (critical, segment 235): «No hay rotación superior finita» no dice que lo que falta es una cota superior finita. La distinción es parte de la corrección del resultado.  
  Proposed fix: indica que, si el stock residual no es positivo, la rotación no tiene una cota superior finita; eso no significa que sea negativa.
- **F40** (major, segment 238): «Acotar las monedas más grandes» sugiere delimitar qué monedas entran en el grupo. Los registros se usan para calcular cotas relativas a ese grupo, no para definirlo.  
  Proposed fix: El estudio usa la tabla diaria para calcular la rotación y los registros de cohortes solo para establecer las cotas relativas a las monedas más grandes.
- **F41** (critical, segment 244): «Ningún día de franja negativo» no identifica qué no puede ser negativo. La condición de parada se refiere al stock de cada franja en cada día.  
  Proposed fix: T0: stock reconstruido entre el 99.9 % y el 100 % de la emisión en el bloque 979 414, sin stock negativo en ninguna franja en ningún día; si no se cumplen ambas condiciones, detener la ejecución. Prueba superada (99.9996 %).
- **F42** (major, segment 276): «Comprobación de construcción» parece referirse a comprobar cómo se construyó algo, sin identificar que la prueba trata de la estructura de las transacciones.  
  Proposed fix: Comprobación del efecto de la estructura de las transacciones (P009b)
- **F43** (critical, segment 281): «ρ de Spearman ≤ −0.7 entre b1 y b8» puede entenderse como una condición calculada solo con las dos franjas extremas. El criterio se aplica a las ocho.  
  Proposed fix: H1: cota inferior del 95 % de R estandarizado ≥ 2 y ρ de Spearman ≤ −0.7 en las ocho franjas, de b1 a b8
- **F44** (major, segment 289): «Respaldada (se debilita)» no indica qué se debilita; puede leerse como una reserva sobre el respaldo a H3, en vez de como el resultado sobre el gradiente.  
  Proposed fix: Respaldada (el gradiente se debilita)
- **F45** (major, segment 290): «El gradiente sobrevive a la construcción» no comunica que la categoría de resultado exige que el gradiente persista tras ajustar por el tipo de transacción.  
  Proposed fix: Clase de resultado fijada de antemano: <b>el gradiente persiste tras ajustar por el tipo de transacción</b>.
- **F46** (major, segment 292): «Las monedas más grandes» pierde la distinción entre la franja mayor y el subconjunto de monedas de tamaño extremo al que se aplican las cotas.  
  Proposed fix: y acota cuánto del pico de 2020–22 se atribuye a las monedas más grandes de todas.
- **F47** (critical, segment 293): «Solo las salidas de cambio pueden» puede excluir otros factores, cuando el original dice que las salidas de cambio bastan por sí solas. «En aproximadamente una hora» no conserva el límite de «within about an hour». «Paneles de pago» puede entenderse como paneles sobre pagos, no como paneles cuyo acceso es de pago.  
  Proposed fix: Usar «estima que las salidas de cambio, por sí solas, pueden sobrestimar el valor transferido por un factor de entre cinco y diez, y clasifica como movimientos internos los reenvíos de monedas que se producen dentro de un plazo de aproximadamente una hora» y «no se consultaron paneles de acceso restringido por suscripción o pago».
- **F48** (major, segment 302): «Comprobación de construcción P009b» no identifica qué se evaluó y puede leerse como una comprobación del proceso de construcción.  
  Proposed fix: Comprobación del efecto de la estructura de las transacciones P009b
- **F49** (major, segment 303): «El gradiente sobrevive a la construcción» no dice que el resultado se mantiene tras ajustar por el tipo de transacción.  
  Proposed fix: Hecho (12 de diciembre de 2026, 19:08 UTC): el gradiente persiste tras ajustar por el tipo de transacción

## Could not verify

- No se pudo comprobar qué muestra el gráfico publicado para las monedas de 10 000 BTC o más en 2026. Los textos alternativos de los segmentos 80 y 85 dan una proporción y una edad para ese año, mientras que el segmento 236 dice que la página no las muestra. La traducción reproduce ambas afirmaciones.
- El segmento 306 no identifica qué se abrió en «stage A at opening», por lo que no se pudo precisar el referente de «fase A al abrir».

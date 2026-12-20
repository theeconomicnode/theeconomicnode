# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `9e82461d4bfa004d01bd955a565760a77a3f46e32f644786baefa59cc60b6d1e`; 38766 tokens in, 7263 out; about $0.08.

## Verdict

Solo después de aplicar las correcciones indicadas. El título y la descripción deben distinguir la frecuencia de movimiento de la cantidad movida o de la velocidad de una transacción. También hay que aclarar la referencia a la emisión acumulada y hacer comprensibles por sí solos varios textos alternativos de los gráficos.

## Findings

- **F1** (critical, segment 1): «Se mueven más» puede significar que se mueve una mayor cantidad de bitcoin. El título se refiere a la frecuencia de movimiento, no al volumen.  
  Proposed fix: Las monedas grandes de bitcoin se mueven con más frecuencia, pero la brecha se ha reducido
- **F2** (critical, segment 2): «Se gastaron mucho más» puede leerse como un mayor volumen gastado, no como una mayor frecuencia en relación con el saldo. Además, «de 54 veces» omite el matiz de «about».  
  Proposed fix: ¿Predice el tamaño de una moneda de bitcoin la frecuencia con que se mueve? En 2014–2025, el bitcoin de las monedas grandes se gastó con mucha más frecuencia en relación con su saldo, pero la brecha se redujo de unas 54 veces a 6.5 veces en 2023–25.
- **F3** (major, segment 4): «Se mueven más rápido» puede sugerir que las transacciones tardan menos. El hallazgo se refiere a la frecuencia con que se mueve el bitcoin, no al tiempo que tarda en moverse.  
  Proposed fix: Las monedas grandes de bitcoin se mueven con más frecuencia, pero la brecha se ha reducido
- **F4** (critical, segment 23): «Las franjas de tamaño intermedio se gastaron menos» puede indicar una caída del importe gastado. «The middle slowed» indica una caída del ritmo de gasto en relación con el saldo.  
  Proposed fix: Año a año: bajó el ritmo de gasto de las monedas medianas y se redujo la brecha
- **F5** (major, segment 56): «Rotación anual por tamaño de moneda» no explica por sí solo qué representan los puntos: el bitcoin gastado al año en relación con el saldo medio, no un recuento de monedas.  
  Proposed fix: Gráfico de puntos del gasto anual de monedas de bitcoin por tamaño, expresado en múltiplos del saldo medio de cada franja. Se comparan tres periodos; en 2023–25, los puntos de todos los tamaños están mucho más juntos.
- **F6** (major, segment 65): El texto alternativo repite «rotación anual por tamaño de moneda» sin explicar qué mide cada punto.  
  Proposed fix: Gráfico de puntos del gasto anual de monedas de bitcoin por tamaño, expresado en múltiplos del saldo medio de cada franja. Se comparan tres periodos; en 2023–25, los puntos de todos los tamaños están mucho más juntos.
- **F7** (major, segment 98): «Gráfico de pendientes de la rotación» no aclara la unidad de las cifras. Además, «el ajuste entre la rotación» de las dos franjas extremas puede sugerir que solo se ajustaron esas dos franjas, cuando la recta se ajustó a las ocho.  
  Proposed fix: Gráfico de líneas en escala logarítmica del gasto anual de monedas de bitcoin por tamaño en tres periodos, expresado en múltiplos del saldo medio de cada franja. Para las monedas de 100 BTC o más, los valores son 43.7, 74.4 y 16.8; para las más pequeñas, 0.66, 0.65 y 1.95. Las líneas se acercan en 2023-25: al ajustar una recta a las ocho franjas, el cociente entre la mayor y la menor es de 54 veces, 38 veces y, por último, 6.5 veces.
- **F8** (major, segment 108): «Gráfico de pendientes de la rotación» deja sin explicar la unidad, y «el ajuste entre la rotación» de las franjas extremas puede confundirse con un ajuste hecho solo con esas dos franjas.  
  Proposed fix: Gráfico de líneas en escala logarítmica del gasto anual de monedas de bitcoin por tamaño en tres periodos, expresado en múltiplos del saldo medio de cada franja. Para las monedas de 100 BTC o más, los valores son 43.7, 74.4 y 16.8; para las más pequeñas, 0.66, 0.65 y 1.95. Las líneas se acercan en 2023-25: al ajustar una recta a las ocho franjas, el cociente entre la mayor y la menor es de 54 veces, 38 veces y, por último, 6.5 veces.
- **F9** (major, segment 125): «Gráfico de piruletas de la rotación anual» no permite a un lector general latinoamericano saber qué muestran los puntos ni en qué unidad se expresan las cifras.  
  Proposed fix: Gráfico con un punto al final de una línea para cada periodo. En las monedas de bitcoin de 100 BTC o más, el gasto anual equivalió a 43.7 veces el saldo medio en 2014-19, 74.4 en 2020-22, 16.8 en 2023-25 y 18.0 en 2026 hasta el 8 de diciembre. Los datos de ese último periodo se reservaron hasta la prueba.
- **F10** (major, segment 128): El texto alternativo repite «gráfico de piruletas de la rotación anual» sin explicar la representación ni la unidad de las cifras.  
  Proposed fix: Gráfico con un punto al final de una línea para cada periodo. En las monedas de bitcoin de 100 BTC o más, el gasto anual equivalió a 43.7 veces el saldo medio en 2014-19, 74.4 en 2020-22, 16.8 en 2023-25 y 18.0 en 2026 hasta el 8 de diciembre. Los datos de ese último periodo se reservaron hasta la prueba.
- **F11** (critical, segment 249): «La emisión en el bloque 979 414» se puede leer como lo emitido en ese único bloque. La prueba usa como referencia la emisión acumulada hasta esa altura de bloque.  
  Proposed fix: T0: stock reconstruido entre el 99.9 % y el 100 % de la emisión acumulada hasta el bloque 979 414
- **F12** (major, segment 298): «Agentes identificados mediante agrupamiento» puede sugerir que se estableció la identidad de los agentes. «Clustered agents» se refiere a agentes inferidos mediante agrupamiento, no a titulares identificados.  
  Proposed fix: los agentes con mayores tenencias, inferidos mediante agrupamiento, presentaban una mayor velocidad de circulación

## Could not verify

Nothing listed.

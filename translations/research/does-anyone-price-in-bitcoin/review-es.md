# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `cfdc37632be552167ed2a1ae100dfaaa988bff0c0ba825ed2f2c80ee9782b661`; 31963 tokens in, 8831 out; about $0.08.

## Verdict

Publicable como traducción identificada solo después de aplicar las correcciones indicadas. Varias afectan a la definición de las medidas, al criterio para seleccionar días tranquilos y a la distinción entre la primera ventaja observada y el inicio de la ventaja sostenida.

## Findings

- **F1** (major, segment 13): «Antes de abrir los datos del segundo escaneo» no distingue los datos que produjo el escaneo de los datos que este leyó. El original vincula la congelación y el sellado de las predicciones con la apertura de los datos generados por el escaneo.  
  Proposed fix: Las predicciones se congelaron y se sellaron en el tiempo antes de abrir los datos generados por el segundo escaneo, y se pusieron a prueba en una sola ejecución.
- **F2** (major, segment 13): «Una sensibilidad exploratoria del denominador para las salidas de tokens» no deja claro que se hizo un análisis de sensibilidad variando el denominador para examinar el posible efecto de las salidas de tokens.  
  Proposed fix: y también en un análisis exploratorio de sensibilidad que ajusta el denominador para examinar el posible efecto de las salidas de tokens.
- **F3** (critical, segment 21): «Son cada vez menos frecuentes» presenta el descenso como una tendencia que sigue en curso. «Have faded» solo afirma que esos importes se han vuelto menos frecuentes.  
  Proposed fix: Los importes redondos en bitcoin se han vuelto menos frecuentes entre las salidas pequeñas
- **F4** (major, segment 44): «Una compra de 50 dólares de bitcoin» no deja claro que lo que se compra es bitcoin y que los 50 dólares expresan el valor de la compra. Esa distinción es el punto del ejemplo.  
  Proposed fix: y si un importe redondo de 50 dólares corresponde a un precio o a una compra de bitcoin por valor de 50 dólares.
- **F5** (major, segment 51): «Alguien comprando 50 dólares de bitcoin» deja impreciso qué se compra y qué mide el importe: el ejemplo es una compra de bitcoin por valor de 50 dólares, no una compra de dólares.  
  Proposed fix: Un importe redondo de 50 dólares podría corresponder a una compra de bitcoin por valor de 50 dólares o al uso de una billetera que permite introducir el importe en dólares, en vez de corresponder a un precio de 50 dólares.
- **F6** (major, segment 54): «Es una sensibilidad bajo un supuesto, no un límite» no identifica con claridad la naturaleza del resultado: procede de un análisis de sensibilidad y no establece una cota para el efecto real.  
  Proposed fix: Ese resultado procede de un análisis de sensibilidad con un solo supuesto; no establece una cota para el efecto real de los tokens (capa 2).
- **F7** (major, segment 103): «Una clasificación ordena los resultados» puede entenderse como ponerlos en orden. El original define la clasificación como la asignación de los resultados a categorías según reglas fijadas de antemano.  
  Proposed fix: una clasificación agrupa los resultados en categorías según reglas fijadas de antemano
- **F8** (critical, segment 104): «El 2.0 % eran redondas a 10 000 sats» puede leerse como si las salidas se hubieran redondeado a un valor de 10 000 sats. El porcentaje corresponde a salidas cuyos importes ya eran múltiplos exactos de 10 000 sats.  
  Proposed fix: y el 2.0 % tenía importes que eran múltiplos exactos de 10 000 sats.
- **F9** (critical, segment 105): «Contando hasta 1000 sats» convierte el paso de la medida en un tope para los importes. El 5.6 % corresponde a los múltiplos exactos de 1000 sats entre las mismas salidas, sin ese tope.  
  Proposed fix: Al usar el criterio más fino de los múltiplos exactos de 1000 sats, el 5.6 % de esas mismas salidas eran redondas en bitcoin, así que el redondeo en bitcoin sigue por delante con ese criterio.
- **F10** (critical, segment 106): «Salidas simples pequeñas redondas a 1000 sats» atribuye a las salidas una clasificación que corresponde a las transacciones y no identifica con claridad el criterio de múltiplos exactos que da lugar a los porcentajes.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción con importes que eran múltiplos exactos de 1000 sats fue, en promedio, del 21.5 % en 2015–19 y del 6.7 % en 2022–26.
- **F11** (critical, segment 108): «El 10.9 % eran redondas a 10 000 sats» puede leerse como si los importes se hubieran redondeado a ese valor. El 10.9 % corresponde a salidas con importes que ya eran múltiplos exactos de 10 000 sats.  
  Proposed fix: Entre las salidas grandes (más de 10 000 dólares) en transacciones simples en 2025, el 10.9 % tenía importes que eran múltiplos exactos de 10 000 sats, frente al 0.4 % con importes redondos en dólares.
- **F12** (critical, segment 109): «Por primera vez en 2025» afirma que no hubo ventajas anteriores, pero el mismo segmento las señala. La expresión inglesa «first lead» es ambigua de forma aislada; la regla descrita en los segmentos 53 y 223 aclara que 2025 marca el inicio de la ventaja sostenida.  
  Proposed fix: La ventaja sostenida de los dólares comienza en 2025, tanto contando todos los días como contando solo los días tranquilos; en los días tranquilos, los dólares también iban por delante en 2020–22, y 2023–24 se clasificaron como empate.
- **F13** (major, segment 112): «No es evidencia de precios» no conserva con claridad la distinción entre observar el redondeo y obtener evidencia sobre la fijación de precios.  
  Proposed fix: El redondeo en bitcoin de las salidas grandes es coherente con movimientos de custodia, de exchanges y de tesorería, pero no aporta evidencia sobre la fijación de precios; los datos no permiten distinguir esos tipos de movimientos.
- **F14** (major, segment 145): «Antes de abrir los datos del segundo escaneo» puede referirse a los datos usados como entrada. La afirmación verificable se refiere a cuándo se abrieron los datos que el escaneo produjo.  
  Proposed fix: antes de abrir los datos generados por el segundo escaneo.
- **F15** (critical, segment 173): «Múltiplos de 10 000 sats o mayores» permite leer que los importes superiores al umbral cuentan aunque no sean múltiplos exactos. «O mayores» se refiere al paso de la medida de redondeo, no al importe de una salida.  
  Proposed fix: La ventaja del dólar solo se mantiene cuando se consideran redondos en bitcoin los múltiplos exactos de un paso de 10 000 sats o más
- **F16** (critical, segment 175): «Estuvieron a un 3 % aproximadamente uno del otro» define días con una diferencia cercana al 3 %. El original fija un máximo aproximado y también incluye los días con diferencias menores.  
  Proposed fix: Aquí, un día tranquilo es aquel en que la diferencia entre el máximo y el mínimo diarios de bitcoin (<a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> XBTUSD) no superó aproximadamente el 3 %.
- **F17** (critical, segment 240): «Las salidas pequeñas añadidas desde 2022» puede abarcar todas las salidas nuevas desde esa fecha. El supuesto se aplica solo al exceso en el recuento respecto del nivel de 2022.  
  Proposed fix: La fila de tokens supone que ninguna de las salidas pequeñas que constituyen el exceso sobre el nivel de 2022 es redonda en bitcoin.
- **F18** (major, segment 246): «Transferencias individuales» puede referirse a cualquier transferencia observada por separado, incluso dentro de una transacción con varias. La comparación es entre transferencias que van solas en su transacción y transferencias incluidas en transacciones con varias.  
  Proposed fix: con importes en dólares enteros mucho más frecuentes en las transferencias que van solas en su transacción que en las incluidas en transacciones con varias transferencias.
- **F19** (major, segment 253): «Se han respondido un equipo rojo de IA y dos rondas» no deja claro quién respondió a quién. La divulgación indica que los autores respondieron a los hallazgos de las tres revisiones.  
  Proposed fix: Hemos respondido a los hallazgos de un equipo rojo de IA y de dos rondas de revisión externa por IA (revisión por IA, no revisión por pares); cada hallazgo y nuestra respuesta figuran en la carpeta de revisiones.
- **F20** (major, segment 277): «No tenemos derecho a cambiar la licencia» puede entenderse solo como la imposibilidad de modificar la licencia original. La precisión relevante bajo el encabezado «Datos (CC0)» es que los autores no pueden distribuir las dos series de terceros bajo una licencia nueva.  
  Proposed fix: Las dos series de precios no son nuestras y no podemos distribuirlas bajo otra licencia:
- **F21** (major, segment 302): «Para mejorar la legibilidad y abrir los enlaces» presenta abrir los enlaces como una acción que motivó el cambio. El original describe una revisión de la legibilidad de la página publicada y de la accesibilidad de sus enlaces.  
  Proposed fix: <span class="muted">Por qué: revisión del fundador para comprobar la legibilidad de la página publicada y que sus enlaces fueran accesibles.</span>

## Could not verify

- No se puede determinar si el texto del enlace del segmento 81 reproduce el título oficial de la página interna o es solo una descripción. Si es el título, el glosario exige conservarlo en inglés y añadir la traducción entre corchetes.

# Translation review: /es/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `763af43c02484fad2e1d0c531861fbfd4ab1280bd9e94327ced275ec160f15e7`; 43908 tokens in, 8661 out; about $0.17.

## Verdict

Solo después de aplicar las correcciones indicadas. La traducción necesita precisar la divisa en la descripción, el margen del 1 % en el método y el periodo al que se aplica la limitación del euro. También debe mantener la diferencia entre no haber encontrado una prueba en la bibliografía y no haber encontrado ningún trabajo que buscara el patrón.

## Findings

- **F1** (major, segment 1): «Como 50» deja el ejemplo sin unidad explícita en el título. Además, «son redondos» pierde la formulación del original, que pregunta si los importes coinciden con cifras redondas en dólares.  
  Proposed fix: ¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como 50 dólares?
- **F2** (major, segment 2): «Al dólar» omite «US». En una descripción que se publica por separado para lectores latinoamericanos, no identifica inequívocamente la divisa.  
  Proposed fix: Importes redondos en unos mil millones de transacciones de Bitcoin, de 2020 a 2026, apuntan sobre todo al dólar estadounidense; no se detectó ningún patrón en yenes, libras ni yuanes.
- **F3** (major, segment 4): «Son redondos en dólares, como 50» no expresa claramente la coincidencia entre el importe de Bitcoin y una cifra en dólares; «50» aparece sin unidad en el ejemplo.  
  Proposed fix: ¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como 50 dólares?
- **F4** (major, segment 17): En «Los importes muy grandes apenas los muestran», «los» puede remitir a los importes pequeños de la frase anterior. Lo que apenas se observa entre los importes muy grandes es el exceso de cifras redondas en dólares.  
  Proposed fix: Entre los importes muy grandes apenas se observa un exceso de cifras redondas en dólares.
- **F5** (major, segment 23): «La unidad en que la gente cuenta […] hay que leerla» es un calco que oscurece la pregunta económica: en qué unidad monetaria hace sus cuentas la gente y cómo podemos inferirla.  
  Proposed fix: Así que, para saber en qué unidad hace sus cuentas la gente —una pregunta básica sobre cualquier forma de dinero—, hay que recurrir a pistas.
- **F6** (critical, segment 46): «Su resultado para el euro no es interpretable» puede atribuir la limitación al resultado combinado de 0.22 %. El tramo identificado como no interpretable para el euro es 2020–22, como se explicita en el segmento 131.  
  Proposed fix: 0.22 % (incluye 2020–22, un periodo cuyo resultado para el euro no se puede interpretar)
- **F7** (major, segment 53): «Esto es contexto, no una prueba» puede leerse como «no constituye una demostración». El original distingue el contexto de una comprobación de la relación, no una prueba débil de una prueba concluyente.  
  Proposed fix: El volumen negociado y el redondeo de los importes de Bitcoin miden cosas distintas, así que la comparación se presenta como contexto y no se usa para comprobar esa relación.
- **F8** (critical, segment 79): «Dentro del 1 % de 100 dólares» puede leerse como un importe dentro de una fracción de 100 dólares. El 1 % es la distancia máxima respecto de la cifra de referencia, a uno u otro lado.  
  Proposed fix: Convertimos cada importe de Bitcoin a dólares al precio de cierre de ese día y contamos los que se apartaban como máximo un 1 % de la cifra de 100 dólares.
- **F9** (major, segment 102): «El nivel del dólar» se puede entender como el nivel del tipo de cambio. Aquí lo que se vuelve a medir es el exceso de importes redondos en dólares.  
  Proposed fix: Para estimar el exceso de importes redondos en dólares, se repite la medición del primer estudio con un estimador refinado, como comprobación de coherencia.
- **F10** (critical, segment 106): «Entre esos años» deja el periodo fuera de la traducción del título y obliga al lector a recuperarlo del enlace en inglés. «Pero menos en los últimos tiempos» también puede leerse como un descenso absoluto, en vez de una reducción de la diferencia.  
  Proposed fix: [En 2014–25, las monedas grandes se gastaron más, pero la diferencia se redujo en los últimos años]
- **F11** (major, segment 126): «El nivel del dólar (H1)» puede identificarse con la cotización del dólar, aunque H1 mide el exceso de importes redondos en dólares.  
  Proposed fix: Para estimar el exceso de importes redondos en dólares (H1), se repite en la misma cadena, con un estimador refinado y usando todas las salidas en lugar de las transacciones simples, una medida publicada en
- **F12** (major, segment 129): «Una clasificación ordena los resultados» sugiere que se establece un orden o una clasificación jerárquica. El original dice que se asignan los resultados a categorías según reglas previas.  
  Proposed fix: Una clasificación agrupa los resultados en categorías según reglas fijadas de antemano
- **F13** (critical, segment 145): «Salidas dentro del 1 % de un importe redondo» no deja claro que el porcentaje mide la distancia entre el importe de la salida y la cifra redonda. La definición debe identificar tanto el margen como lo que se cuenta.  
  Proposed fix: <b>Exceso:</b> el número de salidas cuyos importes se apartan como máximo un 1 % de una cifra redonda, menos el número esperado a partir de las bandas situadas a una distancia del 3 % al 5 % (ajustado según los anchos utilizables), dividido por el número total de salidas elegibles.
- **F14** (critical, segment 155): «Dentro del 1 % de un número redondo» puede confundirse con el 1 % del valor en sí. El recuento usa un margen alrededor de cada cifra redonda.  
  Proposed fix: Luego contamos cuántos importes se apartaban como máximo un 1 % de una cifra redonda como 20, 50, 100 o 250.
- **F15** (major, segment 158): «Los nulos» no identifica qué se fijó de antemano y puede entenderse como resultados nulos. Aquí se refiere a los tipos de cambio de control.  
  Proposed fix: Sustituir «los nulos» por «los tipos de cambio de control».
- **F16** (major, segment 300): «Por encima de todos los nulos» puede entenderse como una comparación con resultados de valor cero. La estimación supera los resultados obtenidos con los tipos de cambio de control.  
  Proposed fix: <b>El euro de 10 000 dólares en adelante, 2023–26:</b> 0.099 puntos, por encima de todos los resultados obtenidos con los tipos de cambio de control, pero justo por debajo del umbral mínimo de 0.1 puntos, por lo que no se clasifica como firma.
- **F17** (critical, segment 329): «No encontramos ningún estudio que buscara» amplía la afirmación de novedad. El original dice que no encontraron un estudio que pusiera a prueba el patrón con ese diseño, no que nadie lo hubiera buscado.  
  Proposed fix: No encontramos ningún estudio que pusiera a prueba la presencia de importes redondos en varias divisas nacionales en las salidas de Bitcoin, con tipos de cambio diarios y divisas placebo; nuestra búsqueda no fue exhaustiva, así que no afirmamos ser los primeros.
- **F18** (critical, segment 330): «No encontramos ninguno que buscara» cambia la ausencia de una prueba en los trabajos revisados por la ausencia de cualquier trabajo que buscara el patrón.  
  Proposed fix: Entre los trabajos que revisamos, no encontramos ninguna prueba del patrón de importes redondos en varias divisas nacionales en los importes de Bitcoin que usara tipos de cambio diarios y tipos de cambio inventados como comparación; este estudio aporta esa prueba para el periodo de 2020 a 2026 y aparta los importes redondos en dólares al analizar las demás divisas.
- **F19** (major, segment 368): «En qué dinero cuenta la gente» es un calco que no expresa con claridad que la pregunta es qué unidad monetaria usa la gente para hacer sus cuentas.  
  Proposed fix: Una pregunta central de la economía monetaria es qué unidad usa la gente para hacer sus cuentas.

## Could not verify

- No se incluye la versión española de las páginas enlazadas, por lo que no se pudo cotejar con ellas la redacción oficial de sus títulos y etiquetas.

# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `b7e476380d2286c7e8a04605480e97af453297e6f1a609df70405481fab64c53`; 24343 tokens in, 8887 out; about $0.07.

## Verdict

Solo después de las correcciones indicadas. La descripción omite dónde fue mayor la respuesta y qué tipo de concentración se estudió. Además, varios pasajes confunden las comisiones con las tasas de comisión, permiten interpretar mal las medidas de concentración o alteran el alcance de una limitación metodológica.

## Findings

- **F1** (major, segment 1): «Bloques de bitcoin más lentos» puede sugerir que cada bloque tarda más en procesarse o propagarse. El título se refiere a que los bloques llegan con menor frecuencia.  
  Proposed fix: Cuando los bloques de bitcoin llegan con menor frecuencia, suben las comisiones
- **F2** (critical, segment 2): Se omite «most at the cheap end», un hallazgo sobre dónde fue mayor la variación, y «concentración» pierde la referencia a los pools de minería.  
  Proposed fix: Entre 2016 y 2024, las tasas de comisión de Bitcoin subieron cuando los bloques llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. Las mayores variaciones se dieron en el extremo más barato del mercado. Ocupación de los bloques y concentración de los pools de minería: sin resolver.
- **F3** (major, segment 4): «Bloques de bitcoin más lentos» no indica que lo que cambia es la frecuencia con que llegan los bloques.  
  Proposed fix: Cuando los bloques de bitcoin llegan con menor frecuencia, suben las comisiones
- **F4** (critical, segment 11): «Las transacciones más baratas se movieron más» atribuye el cambio a las transacciones, y «un 79 % más» y «un 16 % más» dejan sin identificar la variable. Los porcentajes indican cuánto más altas fueron las tasas de comisión.  
  Proposed fix: <b>Las tasas de comisión de las transacciones más baratas fueron las que más cambiaron:</b> fueron alrededor de un 79 % más altas en el extremo barato del mercado (<dfn>intervalo del 95 %</dfn>: de 46 % a 104 %) y alrededor de un 16 % más altas en el extremo caro (<dfn>intervalo del 95 %</dfn>: de 8 % a 24 %).
- **F5** (major, segment 33): «Dispersión de 241 pares» puede leerse como una medida estadística de dispersión, no como la identificación del tipo de gráfico en el texto alternativo.  
  Proposed fix: Gráfico de dispersión de 241 pares de periodos de dificultad consecutivos
- **F6** (major, segment 39): «Dispersión de 241 pares» no identifica claramente la visualización como un gráfico de dispersión.  
  Proposed fix: Gráfico de dispersión de 241 pares de periodos de dificultad consecutivos
- **F7** (major, segment 48): «Las transacciones más baratas se movieron más» se lee como un cambio en el movimiento de las transacciones, no en sus tasas de comisión.  
  Proposed fix: Las tasas de comisión de las transacciones más baratas fueron las que más cambiaron
- **F8** (critical, segment 50): «Con bloques un 10 % más lentos» no deja claro que el 10 % corresponde al ritmo de llegada, no al tiempo de procesamiento de cada bloque.  
  Proposed fix: Cuando los bloques llegaron con una frecuencia un 10 % menor,
- **F9** (major, segment 73): «Concentración (baja)» parece nombrar un grupo de periodos de baja concentración. Es el escenario de asignación que da el límite inferior de concentración.  
  Proposed fix: Concentración (límite inferior)
- **F10** (major, segment 74): «Concentración (alta)» parece nombrar un grupo de periodos de alta concentración. Es el escenario de asignación que da el límite superior de concentración.  
  Proposed fix: Concentración (límite superior)
- **F11** (major, segment 79): «Concentración (baja)» puede confundirse con un nivel observado bajo, en vez del escenario del límite inferior.  
  Proposed fix: Concentración (límite inferior)
- **F12** (major, segment 80): «Concentración (alta)» puede confundirse con un nivel observado alto, en vez del escenario del límite superior.  
  Proposed fix: Concentración (límite superior)
- **F13** (critical, segment 82): «La medida alta» y «la medida baja» pueden leerse como valores altos y bajos de concentración. Lo que queda a un lado del cero o lo cruza son los intervalos de dos escenarios de asignación distintos.  
  Proposed fix: Para la concentración, nuestra regla exigía que coincidieran los resultados de ambas medidas: el intervalo del escenario del límite superior queda por completo a la derecha de cero (una respuesta más débil, lo contrario de lo que predice la hipótesis de restricción), pero el intervalo del escenario del límite inferior cruza el cero, así que esa pregunta también sigue abierta.
- **F14** (major, segment 84): «Un solo pool que lo hiciera no aparecería necesariamente» sugiere que el pool podría no figurar en los totales. La limitación es que su conducta podría no reflejarse en ellos.  
  Proposed fix: No puede demostrar que los pools nunca retengan espacio y, si un solo pool lo hiciera, esa conducta no se reflejaría necesariamente en estos totales.
- **F15** (critical, segment 86): «Casi siempre» es más fuerte que «mostly»: pasa de indicar lo que ocurrió la mayor parte del tiempo a decir que hubo muy pocas excepciones.  
  Proposed fix: En 2025 y 2026, las comisiones en el punto medio del mercado se mantuvieron la mayor parte del tiempo en el nivel más bajo que suelen pagar las billeteras.
- **F16** (critical, segment 88): «No podemos descartar cualquier otra influencia» puede entenderse como que no es posible descartar ninguna. El inglés dice que no se pueden descartar todas.  
  Proposed fix: pero no podemos descartar todas las demás influencias que puedan afectar a ambas variables.
- **F17** (critical, segment 92): «La prueba de la concentración quedó sin resolver» puede sugerir que la prueba quedó pendiente. «En sentido contrario a la restricción» tampoco distingue entre un resultado contrario a la predicción de la hipótesis y un resultado que descarte la restricción.  
  Proposed fix: La prueba sobre la concentración dejó la pregunta sin resolver; un análisis de sensibilidad que tuvo en cuenta el paso del tiempo apuntó en el sentido contrario al que predice la hipótesis de restricción.
- **F18** (critical, segment 99): «Puesto a prueba en los periodos de 2027» suena a una comprobación ya realizada y no indica qué se pondrá a prueba. Es una pregunta para un estudio futuro con datos aún no examinados.  
  Proposed fix: Al poner a prueba esta relación con los datos de los periodos de 2027, que nadie ha visto aún, ¿se seguirá observando que las comisiones suben cuando los bloques llegan con menor frecuencia?
- **F19** (major, segment 100): «Cuando el piso de comisiones se impone» puede sugerir que alguien impone un mínimo. «When the fee floor binds» se refiere a cuando el piso limita efectivamente cuánto pueden bajar las comisiones.  
  Proposed fix: Cuando el piso de comisiones limita cuánto pueden bajar las comisiones, ¿cuánto espacio de bloque queda sin usar y quién paga por encima del piso?
- **F20** (major, segment 110): «Nuestra prueba […] quedó sin resolver» puede hacer pensar que la prueba no se completó. Se completó, pero no resolvió si se cumplía la predicción.  
  Proposed fix: Nuestra prueba no permitió resolver si se cumplía la predicción de que la restricción haría las comisiones más sensibles cuando la minería está concentrada, y nada de lo que hay aquí mide las intenciones de nadie.
- **F21** (critical, segment 112): «Casi siempre» refuerza «mostly» y, con ello, la premisa de que las comisiones tenían poco margen para responder.  
  Proposed fix: Las comisiones en el punto medio del mercado se mantuvieron la mayor parte del tiempo en el piso, donde quizá tenían poco margen para responder a la oferta.
- **F22** (critical, segment 131): «Δlog comisión<sub>q</sub>» identifica la variable dependiente como la comisión total. La definición inmediatamente anterior establece que es la tasa de comisión del percentil q.  
  Proposed fix: Δlog(tasa de comisión<sub>q</sub>) = a + b·Δlog(bloques/día) + c·(rendimiento logarítmico del precio de BTC)
- **F23** (critical, segment 139): «Salgan de los bloques confirmados» sugiere que se retiran transacciones ya confirmadas. El mecanismo de selección consiste en que las transacciones con tasas más bajas dejen de incluirse en esos bloques, aun sin cambios en las pujas.  
  Proposed fix: Que las transacciones con tasas de comisión más bajas dejen de incluirse en los bloques confirmados puede subir el p10 del bloque aunque nadie cambie su puja, así que tanto la puja como la selección son mecanismos posibles.
- **F24** (major, segment 141): «Sus reajustes de precio» puede entenderse como cambios en el precio de las billeteras, y «agrupamiento de pagos» restringe «exchange batching» a pagos, algo que el original no especifica. Además, «algunos» puede referirse solo a los cambios de protocolo, cuando el alcance es la lista de alternativas.  
  Proposed fix: las comisiones predeterminadas de las billeteras y el reajuste de comisiones, el procesamiento por lotes de las plataformas de intercambio y la demanda de servicios, el aumento de comisiones y la selección de paquetes, y cambios de protocolo como SegWit pueden cambiar la distribución de las tasas de comisión de las transacciones confirmadas o cuánto cabe en un bloque. Algunos de estos factores inciden sobre todo en el extremo barato.
- **F25** (major, segment 142): «Variantes de longitud de bloque» puede entenderse como variantes del tamaño de los bloques de Bitcoin. Aquí se trata de la longitud de los bloques de remuestreo.  
  Proposed fix: Una auditoría que repitió los 2000 remuestreos (también con las variantes de longitud de los bloques de remuestreo y de definición de bloque lleno)
- **F26** (critical, segment 160): «Dividiendo en la mediana de la ventana de la proporción de bloques llenos (≥ 3 998 000 WU)» no distingue claramente el criterio para separar los periodos del umbral de peso que define un bloque lleno.  
  Proposed fix: H2: pendiente(más llenos) − pendiente(menos llenos) como proporción de |pendiente de la mediana|. Los periodos se separan según si su proporción de bloques llenos supera o no la mediana de la ventana de prueba. Se consideran llenos los bloques con peso ≥ 3 998 000 WU. Respaldada si el límite superior ≤ −25 %; otras clases en el protocolo.
- **F27** (critical, segment 163): «Dirección material de restricción» no distingue el sentido de la interacción de su magnitud. «Ambos son opuestos» también puede leerse como que los dos escenarios apuntan en sentidos opuestos entre sí, en vez de en sentido contrario a la predicción.  
  Proposed fix: Cinco clases mutuamente excluyentes por límite. En conjunto, «compatible» solo si ambos límites muestran una interacción de magnitud relevante en el sentido que predice la hipótesis de restricción; «no respaldada» solo si, para ambos límites, la clasificación es «dirección opuesta a la predicción» o «sin interacción material»; en otro caso, sin resolver.
- **F28** (critical, segment 168): «El denominador de la pendiente» indica que se mantiene fijo un componente del cálculo de la pendiente. Lo que se mantiene fijo es la pendiente que se usa como denominador al expresar los efectos de concentración.  
  Proposed fix: los intervalos de concentración tratan como fija la pendiente que se usa como denominador.
- **F29** (critical, segment 176): «Un percentil de comisión igual a cero» puede entenderse como un percentil de las comisiones totales. El criterio de exclusión se aplica al percentil de la tasa de comisión definido en el segmento anterior.  
  Proposed fix: Se descartan los pares sin rendimiento del precio o con un percentil de la tasa de comisión igual a cero.
- **F30** (critical, segment 178): «Registrada antes de ver cualquier resultado» permite que los resultados ya se hubieran producido y solo no se hubieran visto. El original sitúa el commit de la lista antes de que hubiera resultados sobre comisiones.  
  Proposed fix: cotejadas con una lista de pools guardada mediante un commit antes de que se obtuviera ningún resultado sobre comisiones.
- **F31** (major, segment 178): «Cada bloque […] es un minero distinto» y «todos ellos son un único minero» presentan como identidades lo que el método trata como asignaciones hipotéticas.  
  Proposed fix: Límite inferior: cada bloque sin etiqueta o sin coincidencia se asigna a un minero distinto; límite superior: todos esos bloques se asignan a un único minero aparte.
- **F32** (critical, segment 179): «Poco informativo» atribuye alguna utilidad a la medida. «Uninformative» dice que no aporta información útil como medida de la oferta.  
  Proposed fix: <b>Excluido de la interpretación:</b> el peso utilizado de los bloques por día como medida de la oferta (depende de la demanda, por lo que no aporta información útil sobre la oferta); se registró durante la exploración.
- **F33** (major, segment 181): «Esa prueba quedó sin resolver» puede sugerir que la prueba no se completó. El original indica que se completó sin resolver la pregunta.  
  Proposed fix: y esa prueba dejó la pregunta sin resolver.
- **F34** (major, segment 201): «Percentiles de comisión» puede hacer que se busquen percentiles de comisiones totales en la tabla. La medida definida y utilizada en el estudio es el percentil de la tasa de comisión.  
  Proposed fix: percentiles de la tasa de comisión

## Could not verify

- No se proporcionaron los gráficos ni los materiales enlazados, por lo que la revisión se limita a los rótulos, las descripciones y los enlaces de los segmentos.
- No consta si el texto del enlace del segmento 120 coincide con el título oficial de la página citada o si es solo una descripción del enlace.

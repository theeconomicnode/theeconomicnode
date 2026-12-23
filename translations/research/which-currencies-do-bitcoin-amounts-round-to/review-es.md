# Translation review: /es/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ff22e19311d376574651121dae258f2f17f7afec331192f5b3841fb981a52661`; 22609 tokens in, 8799 out; about $0.13.

Segments reviewed this round: [6, 7, 12, 15, 16, 27, 33, 39, 46, 76, 85, 90, 102, 106, 120, 126, 127, 130, 133, 136, 142, 143, 145, 150, 160, 173, 186, 193, 199, 297, 299, 301, 304, 305, 307, 312, 315, 318, 329, 330, 333, 344, 348, 349, 364, 366, 370, 373, 392] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Solo después de aplicar las correcciones indicadas. En los segmentos revisados, algunos pasajes pueden confundir el exceso estimado con la proporción observada, alterar la descripción del método o presentar como falta de evidencia lo que en inglés es la ausencia de una prueba comparable en la bibliografía revisada.

## Findings

- **F1** (major, segment 76): «El papel del software más que el de las personas» puede sugerir que el software pesa más que las personas. El inglés plantea que el software podría explicar parte de la ventaja, sin comparar el peso de ambas explicaciones. Además, «aplicaciones que contienen bitcoin» sugiere que el bitcoin está almacenado dentro de la aplicación.  
  Proposed fix: La ventaja del dólar puede reflejar en parte el funcionamiento del software en lugar del comportamiento de las personas. Muchas billeteras (aplicaciones que permiten guardar y enviar bitcoin) y plataformas de intercambio muestran los saldos en dólares por defecto
- **F2** (major, segment 85): «La negociación dentro de un exchange» puede entenderse como las conversaciones para acordar un precio. La limitación abarca las operaciones de compraventa efectuadas dentro de la plataforma.  
  Proposed fix: Las operaciones de compraventa realizadas dentro de una plataforma de intercambio no se registran allí y no dejan rastro aquí.
- **F3** (critical, segment 120): «Excluyendo el límite inferior de 1000 sats» puede leerse como si se descartara el propio umbral o se excluyeran las salidas de exactamente 1000 sats. El mínimo se aplica al ancho utilizable y las salidas de exactamente 1000 sats cumplen el requisito de elegibilidad.  
  Proposed fix: recuento esperado en la banda cercana = recuento de fondo × razón de anchos utilizables, sin contar las partes de las bandas por debajo del mínimo de 1000 sats ni, para las divisas distintas del dólar, las zonas a una distancia de hasta el 5 % de un importe redondo en dólares
- **F4** (critical, segment 120): «Por debajo de 10k», «por debajo de 3k menos 30k+» y «el euro por debajo de 10k» omiten la unidad de los umbrales justo donde se identifican los tramos de cada prueba y del resultado descriptivo. En el caso del euro, el límite podría leerse como 10 000 euros.  
  Proposed fix: Use «H1: exceso del dólar en el tramo de menos de 10 000 dólares», «H3: exceso del dólar en el tramo de menos de 3000 dólares menos el exceso del dólar en el tramo de 30 000 dólares o más» y «el euro en el tramo de menos de 10 000 dólares en 2023–26».
- **F5** (major, segment 120): «16 nulos de tipo de cambio emparejado» puede entenderse como 16 resultados nulos. Son 16 comparaciones con tipos de cambio de control derivados del tipo diario de cada divisa.  
  Proposed fix: cada divisa por periodo (2020–22, 2023–26) y tamaño, frente a los resultados de 16 tipos de cambio de control emparejados
- **F6** (major, segment 143): «La negociación dentro de un exchange» puede entenderse como las conversaciones para acordar un precio, no como las operaciones de compraventa que quedan fuera del registro público.  
  Proposed fix: Las operaciones de compraventa realizadas dentro de una plataforma de intercambio no se registran allí y no dejan rastro aquí.
- **F7** (major, segment 145): «Un recálculo en paralelo necesita histogramas por salida que permanecen en nuestra máquina y no se ejecutó» sugiere cómputo en paralelo y no deja claro de inmediato qué no se ejecutó. El inglés dice que no se hizo un nuevo cálculo para comparar los resultados de ambas definiciones de las bandas.  
  Proposed fix: Para recalcular el resultado y comparar ambas definiciones se necesitan histogramas por salida que permanecen en nuestra máquina; ese recálculo no se hizo.
- **F8** (critical, segment 145): «Las asignaciones a los tramos pueden diferir ligeramente» vuelve hipotética una distinción que el inglés afirma: las dos formas de asignar los importes a los tramos son parecidas, pero no idénticas.  
  Proposed fix: una banda puede cruzar el límite de un tramo, por lo que las dos formas de asignar los importes a los tramos son parecidas, pero no idénticas
- **F9** (major, segment 145): «Nulos de tipo de cambio emparejado» puede confundirse con resultados nulos. Además, en «se mueven exactamente como la divisa» no queda claro que lo que varía son los tipos de control, no las 16 constantes.  
  Proposed fix: <b>Tipos de cambio de control emparejados:</b> se obtienen multiplicando el tipo de cambio diario de cada divisa por 16 constantes elegidas de modo que, al aplicar esos tipos, ningún número redondo quede cerca de otro. Los tipos de control varían exactamente igual que el tipo de la divisa, pero sus cifras redondas no tienen un significado propio.
- **F10** (major, segment 297): «El yuan por debajo de 10 000 dólares [...] es de 0.154 puntos» y «La libra por debajo de 10 000 dólares [...] es de −0.095 puntos» atribuyen las cifras a las divisas, no a las estimaciones para ese tramo. «Su estimación está por encima de los 16 placebos» tampoco identifica explícitamente las magnitudes que se comparan.  
  Proposed fix: Use «su estimación supera las obtenidas con los 16 tipos de cambio de control». En las dos filas, use «Para los importes de menos de 10 000 dólares en 2023–26, la estimación para el yuan es de 0.154 puntos» y «Para los importes de menos de 10 000 dólares en 2023–26, la estimación para la libra es de −0.095 puntos».
- **F11** (critical, segment 299): «Solo contaba los importes correspondientes a cifras redondas» puede leerse como si la versión más estricta contara únicamente importes exactamente redondos. El inglés restringe las cifras redondas de referencia que se incluyen: solo las que tienen un fondo claro en los importes cercanos.  
  Proposed fix: una versión más estricta de la medida (que solo incluía las cifras redondas de referencia para las que había un nivel de fondo claro en los importes cercanos)
- **F12** (major, segment 299): «Por encima de los 16 nulos» puede sugerir 16 resultados nulos. La condición es que la estimación supere los 16 resultados obtenidos con los tipos de cambio de control.  
  Proposed fix: por encima de cero, por encima de las estimaciones obtenidas con los 16 tipos de cambio de control y al menos igual al umbral mínimo
- **F13** (major, segment 312): El texto alternativo sustituye «the round dollar line» y «the round euro line» por «el exceso» y omite que el gráfico presenta una línea para cada divisa.  
  Proposed fix: Gráfico de importes de Bitcoin de menos de 10 000 dólares por año, de 2020 a noviembre de 2026. La línea de los importes redondos en dólares queda claramente por encima de cero todos los años, entre 1.9 y 3.2 de cada 100 importes. La línea de los importes redondos en euros se mantiene por debajo de 0.4, y sus puntos de 2020 a 2022 son demasiado inciertos para ser fiables.
- **F14** (major, segment 315): El texto alternativo sustituye «the round dollar line» y «the round euro line» por «el exceso» y omite que el gráfico presenta una línea para cada divisa.  
  Proposed fix: Gráfico de importes de Bitcoin de menos de 10 000 dólares por año, de 2020 a noviembre de 2026. La línea de los importes redondos en dólares queda claramente por encima de cero todos los años, entre 1.9 y 3.2 de cada 100 importes. La línea de los importes redondos en euros se mantiene por debajo de 0.4, y sus puntos de 2020 a 2022 son demasiado inciertos para ser fiables.
- **F15** (major, segment 329): «Qué salida es cambio» no deja claro que se trata de la salida que devuelve el sobrante, no de una conversión de divisas ni de una variación.  
  Proposed fix: usaron los importes redondos en bitcoin como pista para identificar la salida de cambio (vuelto), de nuevo en unidades de bitcoin
- **F16** (critical, segment 329): «Ningún estudio que pruebe importes redondos» puede entenderse como que ningún estudio demuestra su existencia. El inglés dice que no se encontró ningún estudio que hiciera esa prueba con el método y el alcance descritos.  
  Proposed fix: No encontramos ningún estudio que buscara importes redondos en varias divisas nacionales en las salidas de Bitcoin, usando tipos de cambio diarios y divisas placebo; nuestra búsqueda no fue exhaustiva, así que no afirmamos ser los primeros.
- **F17** (critical, segment 330): «No encontramos ninguna prueba de importes redondos» se lee como ausencia de evidencia de esos importes. El inglés dice que, entre los trabajos revisados, no se encontró ninguno que hiciera ese análisis.  
  Proposed fix: Entre los trabajos que revisamos, no encontramos ninguno que buscara importes redondos en varias divisas nacionales entre los importes de Bitcoin, usando tipos de cambio diarios y tipos de cambio inventados para la comparación; este estudio aporta ese análisis para el periodo de 2020 a 2026, dejando de lado los importes redondos en dólares al analizar las demás divisas.
- **F18** (critical, segment 366): «La proporción de importes redondos por encima de la esperada por azar» puede entenderse como la proporción total observada, calificada como superior a la esperada. Cada punto representa la diferencia respecto de lo esperado, no la proporción total.  
  Proposed fix: Cada punto muestra, para un año, la diferencia entre la proporción observada de importes redondos y la proporción esperada por azar. Para el dólar, esa diferencia estuvo entre 1.9 % y 3.2 % todos los años de 2020 a 2026, con un descenso en 2024.
- **F19** (major, segment 370): «El papel del software más que el de las personas» puede sugerir que el software pesa más que las personas, en lugar de presentarlo como una explicación parcial alternativa. «Aplicaciones que contienen bitcoin» sugiere que el bitcoin está almacenado dentro de la aplicación.  
  Proposed fix: La ventaja del dólar puede reflejar en parte el funcionamiento del software en lugar del comportamiento de las personas. Muchas billeteras (aplicaciones que permiten guardar y enviar bitcoin) y plataformas de intercambio muestran los saldos en dólares por defecto
- **F20** (major, segment 370): «Entre épocas de las billeteras» puede leerse como distintas etapas de la vida de cada billetera. El inglés se refiere a periodos históricos asociados con la evolución de las billeteras.  
  Proposed fix: Los niveles de comisión y la composición de las transacciones también pueden diferir entre distintas etapas en la evolución de las billeteras; tampoco comprobamos si era así.
- **F1@r1** (major, segment 2): The standalone description reduces “the US dollar” to “el dólar,” leaving the currency less specific for Latin American readers.  
  Proposed fix: Los importes redondos en unos mil millones de transacciones de Bitcoin entre 2020 y 2026 apuntan sobre todo al dólar estadounidense. No se detectó ningún patrón para el yen, la libra ni el yuan.
- **F26@r1** (major, segment 158): “Se sellaron en el tiempo” is an opaque calque that obscures the documented timestamp, a distinct step from fixing the analysis rules.  
  Proposed fix: Las tres pruebas, el estimador, los nulos, el umbral mínimo de 0.1 puntos porcentuales para una «firma» secundaria, el bootstrap y la regla de decisión se fijaron y se les puso un sello de tiempo antes de leer los datos de confirmación.
- **F27@r1** (major, segment 159): “El protocolo sellado en el tiempo” obscures that the unchanged protocol has a timestamp.  
  Proposed fix: <b>Aclaraciones al protocolo, registradas después de la ejecución</b> (el protocolo con sello de tiempo no se edita; estas notas se incluyen junto a él en los materiales):
- **F52@r1** (major, segment 374): “El protocolo sellado en el tiempo” obscures that the materials include a protocol with a documented timestamp.  
  Proposed fix: <span class="lt">Materiales de investigación, código y datos</span><span class="ld">Los datos, el código, el protocolo con sello de tiempo y todas las revisiones con nuestras respuestas, además de la información para citar este estudio.</span>
- **F54@r1** (major, segment 401): “Sellado en el tiempo en Bitcoin” obscures the separate claim that a timestamp was placed on Bitcoin before the confirmation data were read.  
  Proposed fix: Protocolo P006 congelado y con sello de tiempo en Bitcoin antes de la lectura de los datos de confirmación
- **F55@r1** (major, segment 414): “Cada hallazgo respondido” uses the glossary's term for a research finding. Here “finding” is an issue raised by the reviewers, not a result of the study.  
  Proposed fix: Hecho (11 de diciembre de 2026): primera ronda de revisión metodológica y editorial; se respondió a cada observación de la revisión

## Could not verify

- Los extractos no permiten comprobar cuáles son las primeras apariciones de los términos que requieren glosa en la página completa.

# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `e63c4bc9c47f2704c8af43c0598551ea81a8141307019bacf122b17702a81e0b`; 26363 tokens in, 14820 out; about $0.10.

## Verdict

Solo después de aplicar las correcciones indicadas. Antes de publicar la traducción, hay que precisar qué resultados del segundo escaneo se abrieron, qué niveles de redondeo se comparan, qué significa «empate» y cómo se expresan el ajuste por azar y el umbral de los días tranquilos.

## Findings

- **F1** (major, segment 2): «Predicciones fijadas» no conserva que las predicciones quedaron congeladas antes de abrir los datos.  
  Proposed fix: Se analizaron todos los bloques desde 2010 con predicciones congeladas antes de abrir los datos.
- **F2** (major, segment 8): «Los datos del segundo escaneo» no distingue los resultados que produjo el escaneo de los datos que utilizó.  
  Proposed fix: Las pruebas se redactaron y se sellaron en el tiempo en Bitcoin antes de abrir los resultados generados por el segundo escaneo, y después se ejecutaron una sola vez.
- **F3** (critical, segment 8): «Ambas medidas quedaron empatadas» puede leerse como igualdad de las proporciones. «Tied» es la clasificación de esos años según el intervalo descrito en el segmento 149.  
  Proposed fix: En los días tranquilos, los dólares también iban por delante en 2020–22 entre las transacciones simples, y 2023–24 se clasificaron como años de empate.
- **F4** (minor, segment 16): «Los dólares redondos» y «la principal medida de bitcoin redondo» son calcos que dificultan distinguir los importes de la medida con la que se clasifican.  
  Proposed fix: Así que hoy la proporción de importes redondos en dólares supera la proporción que da la medida principal de redondeo en bitcoin.
- **F5** (major, segment 18): «Los datos del segundo escaneo» vuelve a borrar la distinción entre los datos de entrada y lo que produjo el escaneo.  
  Proposed fix: Las predicciones se congelaron y se sellaron en el tiempo antes de abrir los resultados generados por el segundo escaneo, y se probaron en una sola ejecución.
- **F6** (major, segment 18): «Una sensibilidad exploratoria del denominador para las salidas de tokens» no deja claro qué se modifica y puede sugerir que se identificaron salidas de tokens.  
  Proposed fix: y en un análisis exploratorio de sensibilidad que ajusta el denominador para evaluar el posible efecto de las salidas de tokens.
- **F7** (major, segment 18): «La proporción de 1000 sats» puede entenderse como la proporción de salidas de exactamente 1000 sats, no de todos sus múltiplos.  
  Proposed fix: La proporción de salidas cuyos importes son múltiplos de 1000 sats cayó de una media del 21.5 % en 2015–19 al 6.7 % en 2022–26.
- **F8** (major, segment 21): «Si se cuentan también los múltiplos de 1000 sats» puede sugerir que se suman dos recuentos. El 5.6 % corresponde al criterio de 1000 sats, que ya incluye los múltiplos de 10 000 sats.  
  Proposed fix: Con el criterio de múltiplos de 1000 sats, el 5.6 % eran redondas en bitcoin.
- **F9** (critical, segment 24): «Son cada vez menos frecuentes» sugiere que el descenso continúa. «Have faded» afirma que la frecuencia ha disminuido, no que siga disminuyendo.  
  Proposed fix: Los importes redondos en bitcoin se han vuelto menos frecuentes entre las salidas pequeñas
- **F10** (minor, segment 26): «Redondo en dólares se mantiene» deja implícito qué se mide en porcentajes.  
  Proposed fix: La proporción de importes redondos en dólares se mantiene entre el 1.7 % y el 5.1 % sin una tendencia clara.
- **F11** (minor, segment 27): En «No podemos separarlas», el pronombre puede referirse tanto a «las cifras» como a las salidas de inscripciones. La limitación se refiere a estas últimas.  
  Proposed fix: Con estos datos no podemos distinguir las salidas de inscripciones de las demás.
- **F12** (minor, segment 31): «Preguntamos» puede sugerir que se consultó a alguien. El estudio planteó una pregunta sobre cada salida.  
  Proposed fix: Así que recorrimos todos los bloques de la historia de Bitcoin para determinar, para cada <dfn>salida</dfn> (una moneda creada por una transacción), en qué moneda era redondo su importe.
- **F13** (minor, segment 32): «Servicio custodio» es un calco; el segmento 53 usa «servicios de custodia» para el mismo concepto.  
  Proposed fix: Los lotes pueden proceder de cualquier exchange, procesador de pagos o servicio de custodia.
- **F14** (minor, segment 34): «En dólares» hace explícita en el pie una unidad que el inglés solo deja implícita.  
  Proposed fix: Proporción de salidas en transacciones simples que son redondas en cada moneda, 2025, por tamaño al cierre diario
- **F15** (critical, segment 35): «La barra azul cuenta los importes redondos en dólares» presenta como recuento de importes identificados lo que la barra representa como proporción estimada. El inglés no introduce ese verbo.  
  Proposed fix: La barra azul representa la proporción estimada de importes redondos en dólares.
- **F16** (minor, segment 41): «La principal medida de bitcoin redondo» es un calco que no identifica con claridad qué importes cumplen el criterio.  
  Proposed fix: y los importes redondos en dólares ya son más numerosos que los que se clasifican como redondos en bitcoin según la medida principal.
- **F17** (minor, segment 42): «Podrían estar cambiando» omite el matiz gradual de «could be drifting».  
  Proposed fix: las dos medidas podrían estar variando gradualmente por razones mecánicas y no de comportamiento.
- **F18** (minor, segment 43): «Un pago tecleado como exactamente 50 dólares» es un calco: lo que se introduce es el importe del pago.  
  Proposed fix: Si el precio de bitcoin fluctúa durante el día, un pago cuyo importe se haya introducido como 50 dólares exactos puede quedar fuera de nuestra banda de ±1 % y no contarse.
- **F19** (major, segment 45): «Qué permitiría distinguirlas» tiene un antecedente ambiguo: puede remitir a las dos medidas en vez de a las explicaciones que se intenta distinguir.  
  Proposed fix: <b>Qué permitiría distinguir entre las explicaciones:</b>
- **F20** (minor, segment 45): «Menos, no ninguno» reproduce de forma poco natural una salvedad sobre la detección.  
  Proposed fix: para la detección, repetir la comparación en días tranquilos, cuando el precio se mueve menos y se pasan por alto menos importes redondos en dólares (aunque algunos siguen sin detectarse).
- **F21** (minor, segment 47): «Una compra de 50 dólares de bitcoin» dificulta distinguir lo que se compra del importe gastado.  
  Proposed fix: y si un importe redondo de 50 dólares corresponde a un precio o a una compra de bitcoin por 50 dólares.
- **F22** (minor, segment 49): «De defensa de bitcoin» especifica el objeto de la defensa. «Advocacy essay» caracteriza el ensayo, pero no nombra ese objeto en la frase.  
  Proposed fix: En un influyente ensayo en el que defiende su postura, Vijay Boyapati (2018) se apoya en Menger y Mises para sostener que el dinero madura por etapas:
- **F23** (minor, segment 49): «La moneda en la que piensa nadie» es un calco que dificulta la lectura de una limitación.  
  Proposed fix: el redondeo no permite identificar precios, ni saber en qué moneda piensa la gente, ni determinar una etapa monetaria.
- **F24** (major, segment 52): «Estos datos no permiten separarlo» puede referirse al efecto sobre las proporciones. El inglés dice que no se pueden separar las salidas de cambio de las demás.  
  Proposed fix: Estos datos no permiten distinguir las salidas de cambio de las demás.
- **F25** (minor, segment 53): «Aquí solo hay» puede leerse como una afirmación sobre lo que existe en los datos, en vez de una restricción sobre las salidas a las que se refiere el pasaje.  
  Proposed fix: Aquí solo se consideran salidas pequeñas <i>en la cadena</i>.
- **F26** (minor, segment 54): «Un importe […] podría ser alguien […] o una billetera» equipara el importe con una persona o una billetera, en lugar de presentar dos posibles explicaciones.  
  Proposed fix: Un importe redondo de 50 dólares podría reflejar una compra de bitcoin por 50 dólares o el uso de una billetera en la que se introducen importes en dólares, en vez de un precio de 50 dólares.
- **F27** (minor, segment 54): «Descuento de la comisión del importe» especifica de dónde se deduce la comisión; «fee deduction» no lo especifica en esta lista.  
  Proposed fix: deducción de comisiones
- **F28** (minor, segment 56): «Data la ventaja duradera en 2025» es un calco que no distingue con claridad la ventaja de su fecha de inicio.  
  Proposed fix: Por eso la regla congelada sitúa en 2025 el inicio de la ventaja duradera.
- **F29** (major, segment 57): «Las salidas que exceden el número de 2022» puede leerse como un umbral aplicado al importe de cada salida. El supuesto se refiere al exceso en el recuento total.  
  Proposed fix: Si se supone que ninguna de las salidas contabilizadas por encima del recuento de 2022 tiene un importe redondo en bitcoin, el descenso se mantiene: 21.5 % en 2015–19 frente a 8.7 % en 2022–26.
- **F30** (major, segment 57): «Es una sensibilidad bajo un supuesto, no un límite del verdadero efecto» oscurece que se trata de un análisis bajo un solo supuesto y que no establece una cota.  
  Proposed fix: Es un análisis de sensibilidad basado en un solo supuesto, no una cota del efecto real de los tokens (capa 2).
- **F31** (minor, segment 58): «Cadena de bloques» repite la forma que el glosario reserva para la primera mención de «blockchain», que ya aparece en el segmento 6.  
  Proposed fix: El escaneo confirmatorio volvió a leer la misma blockchain que el escaneo exploratorio, así que no es una muestra independiente.
- **F32** (critical, segment 61): «La proporción neta […] está por encima de la principal medida» compara una proporción con una medida. El hallazgo compara dos proporciones.  
  Proposed fix: <b>Ahora:</b> podemos decir que, entre las salidas pequeñas en la cadena, la proporción neta de importes redondos en dólares supera la proporción de importes redondos en bitcoin según la medida principal.
- **F33** (minor, segment 65): «Cuenta precisamente los importes que tecleas» añade un énfasis de exactitud que no hace falta para conservar el foco de la frase inglesa.  
  Proposed fix: Si tú usas bitcoin, los importes que introduces en tu billetera, en dólares o en sats, son los que cuenta este estudio.
- **F34** (minor, segment 68): «Por debajo de alrededor del 21 %» es un calco que diluye la referencia explícita a un descenso desde 2015–19.  
  Proposed fix: Con el criterio de múltiplos de 1000 sats, la proporción redonda en bitcoin es del 5.6 %, frente a cerca del 21 % en 2015–19.
- **F35** (minor, segment 76): «Por debajo del mínimo de 10 000 sats» puede confundirse con el mínimo de inclusión en el estudio, que es de 1000 sats. Aquí se habla del primer múltiplo del criterio de 10 000 sats.  
  Proposed fix: Las salidas pequeñas pueden quedar por debajo del primer múltiplo de 10 000 sats; las grandes, nunca.
- **F36** (minor, segment 84): «Se entiende sin leer esta capa» limita la afirmación a la capa 2. El inglés dice que el artículo puede leerse por sí solo.  
  Proposed fix: Para especialistas; el artículo anterior se puede leer por sí solo.
- **F37** (minor, segment 88): «Salida contada» suena a calco como rótulo de una definición que establece qué salidas se incluyen.  
  Proposed fix: Salida incluida en el recuento
- **F38** (minor, segment 104): «Igual de estricta a cualquier tamaño» es un calco de «equally strict at any size».  
  Proposed fix: La prueba del dólar es relativa: dentro del 1 % de una cifra redonda, con la misma exigencia para importes de cualquier tamaño.
- **F39** (minor, segment 106): «A favor del lado del dólar» rompe el paralelismo con «En contra de la medida en dólares» del segmento anterior y suena a calco.  
  Proposed fix: <b>A favor de la medida en dólares:</b>
- **F40** (critical, segment 107): «Restar 0.01 puntos […] y 0.1» cambia la unidad en que el inglés expresa las proporciones esperadas por azar. En cambio, «0.03 puntos» sí se refiere a una diferencia entre proporciones.  
  Proposed fix: El ajuste del protocolo por azar uniforme para los sats (restar la proporción esperada por azar: 0.01 % al nivel de 10 000 sats y 0.1 % al nivel de 1000 sats) no invierte ningún resultado, pero reduce a 0.03 puntos porcentuales la ventaja de 2026 de la proporción de múltiplos de 1000 sats sobre la proporción de importes redondos en dólares.
- **F41** (minor, segment 108): «Sobre cómo cuenta la gente» puede leerse como una referencia a su modo de contar, en vez de a la moneda en la que hace sus cuentas.  
  Proposed fix: no como un hecho establecido sobre la moneda en la que la gente hace sus cuentas.
- **F42** (major, segment 110): «El orden de las medidas» puede referirse al orden en que se aplican o presentan. «Ordering» se refiere a cuál proporción queda por encima de la otra. El descenso de «0.1 puntos» también debe quedar expresado como diferencia entre porcentajes.  
  Proposed fix: Usar la razón exacta reduce la proporción en dólares de cada año en unos 0.1 puntos porcentuales (2025: del 3.94 % al 3.82 %) y no cambia el resultado de ninguna prueba ni cuál de las dos proporciones queda por encima de la otra.
- **F43** (minor, segment 111): «A qué se generalizan las cifras» es un calco en un rótulo que presenta el alcance de los resultados.  
  Proposed fix: <b>A qué se aplican las cifras.</b>
- **F44** (major, segment 112): «Las bandas de azar del 3–5 %» no deja claro que ese porcentaje es la distancia a una cifra redonda, y «la proporción cercana» no indica que la proporción corresponde a una banda.  
  Proposed fix: <b>Proporciones brutas en dólares.</b> Salidas pequeñas en transacciones simples: proporción dentro de ±1 % de una cifra redonda en dólares, proporción en las bandas de azar situadas a un 3–5 % de esa cifra y proporción neta usada en esta página (la proporción en la banda cercana menos la mitad de la proporción en las bandas de azar).
- **F45** (major, segment 119): «Antes de abrir los datos del segundo escaneo» no distingue los resultados generados de los datos usados en el escaneo.  
  Proposed fix: antes de abrir los resultados generados por el segundo escaneo.
- **F46** (major, segment 133): «Sin criterio de superación» afirma que no hay criterio. El inglés especifica que la comparación se informa sin clasificarla como superada o no superada.  
  Proposed fix: Salidas pequeñas: transacciones con forma de lote frente a transacciones simples (se informa el resultado sin clasificar la prueba como superada o no superada)
- **F47** (critical, segment 147): «Múltiplos de 10 000 sats o mayores» puede interpretarse como una condición sobre el importe de las salidas. «Or above» modifica el nivel con el que se mide el redondeo.  
  Proposed fix: La ventaja del dólar solo se mantiene cuando se usa un nivel de 10 000 sats o más para medir el redondeo en bitcoin
- **F48** (minor, segment 147): «El descenso […] no fue una prueba congelada» confunde la observación con la prueba que habría podido evaluarla.  
  Proposed fix: El descenso de la proporción de múltiplos de 10 000 sats (16.24 % en 2015–19 frente a 2.99 % en 2022–26) no se evaluó mediante una prueba congelada y es solo descriptivo.
- **F49** (critical, segment 149): «Estuvieron a un 3 % aproximadamente uno del otro» puede significar que la diferencia debía rondar el 3 %. El inglés establece un umbral máximo aproximado, que también incluye diferencias menores.  
  Proposed fix: Aquí, un día tranquilo es aquel en que la diferencia entre el máximo y el mínimo diarios de bitcoin (Kraken XBTUSD) no superó aproximadamente el 3 %.
- **F50** (major, segment 149): «Más de un tercio de los años quedara fuera de 0.8–1.25» no identifica con claridad qué se compara con el rango. Es la razón entre las dos proporciones, calculada para cada año.  
  Proposed fix: El indicador de composición de la enmienda se activaría si la razón entre la proporción en días tranquilos y la proporción en todos los días quedara fuera del intervalo de 0.8 a 1.25 en más de un tercio de los años. Eso no ocurre en ningún año.
- **F51** (minor, segment 155): «Quién va por delante» presenta como persona lo que la columna identifica: la moneda cuya medida queda por delante.  
  Proposed fix: Qué moneda va por delante
- **F52** (major, segment 156): «Proporción de bitcoin, tranquilos / todos los días» no deja claro que el cociente usa proporciones de importes redondos, no cantidades de bitcoin; además, omite «días» en el numerador.  
  Proposed fix: Proporción de importes redondos en bitcoin: días tranquilos / todos los días
- **F53** (minor, segment 198): «En un commit del código» hace explícito un mecanismo de registro que «committed and logged» no identifica inequívocamente.  
  Proposed fix: Esa elección quedó fijada y registrada antes de la ejecución, pero no figura en el texto congelado.
- **F54** (minor, segment 211): «Se tratan como sin redondeo en bitcoin» es un calco que oscurece cómo se clasifican las salidas que exceden el recuento.  
  Proposed fix: y se considera que ninguna de las salidas por encima de ese recuento tiene un importe redondo en bitcoin.
- **F55** (minor, segment 212): «Exploratoria» queda sin referente expreso y parece calificar a «formas». Lo exploratorio es el análisis.  
  Proposed fix: Todas las formas (análisis exploratorio)
- **F56** (major, segment 214): «Las salidas pequeñas añadidas desde 2022» puede sugerir que se identificaron salidas concretas. El supuesto se aplica al crecimiento del recuento.  
  Proposed fix: La fila de tokens supone que todo el aumento del número de salidas pequeñas desde 2022 corresponde a salidas con importes no redondos en bitcoin.
- **F57** (major, segment 216): «Ninguno cambió el resultado de una prueba» puede leerse como referencia a una prueba en particular. El inglés excluye cambios en todos los resultados, por parte de ambas revisiones.  
  Proposed fix: Ni la revisión técnica ni el equipo rojo cambiaron el resultado de ninguna prueba.
- **F58** (minor, segment 218): «Los importes de bitcoins enteros cayeron» pone el descenso en los importes. Las cifras dadas se refieren a la proporción de salidas con esos importes.  
  Proposed fix: y la proporción de salidas con importes en bitcoins enteros cayó de alrededor del 10 % en 2012 a alrededor del 0.6 % desde 2019.
- **F59** (minor, segment 219): «Satoshis» cambia la forma «satoshi», que el glosario indica conservar sin cambios.  
  Proposed fix: la salida cuyo importe es múltiplo de un paso expresado en satoshi equivalente a aproximadamente 1 dólar al precio de ese día.
- **F60** (major, segment 219): «Transferencias individuales» también puede designar las transferencias consideradas por separado dentro de una transacción múltiple. El contraste es entre transacciones con una sola transferencia y transacciones con varias.  
  Proposed fix: con importes en dólares enteros mucho más frecuentes en las transacciones con una sola transferencia que en las transferencias dentro de transacciones con varias.
- **F61** (critical, segment 220): «La proporción neta redonda en dólares» hace que «redonda» califique a la proporción en vez de a los importes.  
  Proposed fix: Entre las salidas pequeñas en transacciones simples, la proporción neta de importes redondos en dólares supera la proporción de múltiplos de 10 000 sats en 2025 y en lo que va de 2026, tanto contando todos los días como solo en los días tranquilos, pero no supera la proporción de múltiplos de 1000 sats.
- **F62** (minor, segment 220): En «los importes redondos en bitcoin se hicieron menos frecuentes, que BitMEX ya había visto desde el lado de bitcoin», el relativo no señala con claridad que BitMEX observó la disminución.  
  Proposed fix: La mayor parte del cambio a largo plazo se debe a la disminución de los importes redondos en bitcoin, una tendencia que BitMEX ya había observado al analizar los importes en bitcoin.
- **F63** (minor, segment 231): «Código y datos fijados» no deja claro que «pinned» se refiere a versiones concretas utilizadas para la reproducción.  
  Proposed fix: Reejecución independiente de ambas ejecuciones a partir de versiones fijas del código y de los datos
- **F64** (minor, segment 249): «De 2010-08-16 a 2026-12-09» conserva el orden ISO en texto corrido, en vez del orden día–mes–año indicado para español.  
  Proposed fix: del 16/08/2010 al 09/12/2026
- **F65** (major, segment 249): «No tenemos derecho a cambiar la licencia» habla de modificar una licencia existente. «Not ours to relicense» indica que el proyecto no puede volver a licenciar por su cuenta las series ajenas.  
  Proposed fix: No nos corresponde otorgar una nueva licencia para ninguna de las dos series de precios:
- **F66** (minor, segment 250): «Un cálculo exploratorio etiquetado» no dice qué se indica en la etiqueta. El inglés se refiere a cálculos identificados como exploratorios.  
  Proposed fix: o a un cálculo identificado como exploratorio.
- **F67** (minor, segment 252): «El informe del equipo rojo de IA» introduce un tipo de documento singular que el inglés no especifica.  
  Proposed fix: la revisión de artefactos, el trabajo del equipo rojo de IA (25 hallazgos) y las dos revisiones externas por IA

## Could not verify

- Los segmentos no identifican qué archivos concretos eran los resultados del segundo escaneo ni permiten determinar si «committed» alude específicamente a un commit de control de versiones.
- No se incluyeron los gráficos renderizados, las tablas completas, los archivos enlazados ni el contenido posterior a «How to cite». La revisión se limita al texto y al marcado suministrados.

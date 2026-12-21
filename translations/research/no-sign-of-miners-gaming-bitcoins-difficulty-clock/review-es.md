# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5693eb0cbc4108caa336918a1ea0927791ba94ee8bc07f66ee86b0e5b87ad6e1`; 37201 tokens in, 13022 out; about $0.10.

## Verdict

Solo después de las correcciones indicadas. La descripción y varios resúmenes confunden la magnitud práctica de los efectos con la significación estadística; otros pasajes oscurecen el sentido del desplazamiento horario, el orden de las comprobaciones o el alcance de una afirmación sobre trabajos previos. El dictamen no cubre los pasajes operativos señalados en «could_not_verify».

## Findings

- **F1** (major, segment 1): «Revisamos» queda sin objeto en el título aislado y no dice claramente que se investigó la pregunta anterior.  
  Proposed fix: ¿Alguien burla las reglas de Bitcoin para ganar más? Lo investigamos
- **F2** (major, segment 2): «El próximo reajuste» omite que se reajusta la dificultad de minar. La descripción aislada ya no identifica la regla que se estudió.  
  Proposed fix: para que sea más fácil minar tras el siguiente reajuste de dificultad
- **F3** (critical, segment 2): «No se descartan» dice que los efectos no se excluyeron, pero no conserva la limitación expresa de «can't be ruled out»: los datos no permiten excluirlos.  
  Proposed fix: no se pueden descartar efectos pequeños o aislados.
- **F4** (major, segment 4): «Revisamos» queda sin objeto y no dice claramente que se investigó la pregunta del encabezado.  
  Proposed fix: ¿Alguien burla las reglas de Bitcoin para ganar más? Lo investigamos
- **F5** (major, segment 5): «Empuje en las horas registradas» no expresa con claridad que se midió un desplazamiento en los tiempos anotados.  
  Proposed fix: No encontramos una desaceleración ni un desplazamiento de las horas registradas lo bastante grandes como para importar.
- **F6** (major, segment 6): «Cuánto hayan tardado las dos últimas semanas» presenta como variable la duración de las semanas, no el tiempo que se tardó en producir sus bloques.  
  Proposed fix: Aproximadamente cada dos semanas, Bitcoin hace que minar sea más fácil o más difícil, según cuánto se haya tardado en producir los bloques del período anterior.
- **F7** (critical, segment 11): «Ninguna señal significativa» puede leerse como un resultado de significación estadística; «no meaningful sign» no afirma eso.  
  Proposed fix: <b>En la mitad de los períodos de dos semanas de Bitcoin, de 2009 a 2026, no encontramos indicios de peso de que los mineros, en conjunto, hubieran ralentizado la llegada de los bloques o desplazado hacia horas posteriores las horas registradas para facilitar la minería.</b>
- **F8** (critical, segment 14): «Ninguna desaceleración significativa» puede confundirse con la ausencia de significación estadística. Aquí se habla de magnitud respecto de un umbral fijado de antemano.  
  Proposed fix: <b>No encontramos una desaceleración de magnitud relevante antes del reajuste.</b>
- **F9** (major, segment 15): «2018 a 2021 fue un 5.1 % más lento» aplica la cifra a los años, en vez de identificarla como la desaceleración estimada para ese tramo en los períodos analizados.  
  Proposed fix: Considerado por separado, el tramo de 2018 a 2021 registró una desaceleración del 5.1 % en los períodos analizados.
- **F10** (critical, segment 16): «Ningún empuje significativo del reloj» puede leerse como ausencia de significación estadística, aunque se detectó un desplazamiento por debajo del umbral. «Dónde habría estado de otro modo» tampoco identifica claramente la hora estimada con la que se compara la registrada.  
  Proposed fix: <b>No encontramos un desplazamiento de magnitud relevante hacia horas posteriores.</b> La hora escrita en el último bloque de cada período fue, en promedio, 74 segundos posterior a la que estimamos que habría figurado sin ese desplazamiento. Eso es aproximadamente un octavo de los 600 segundos que importarían.
- **F11** (major, segment 23): «El reajuste de dos semanas» puede indicar que el reajuste dura dos semanas, no que se repite con esa frecuencia.  
  Proposed fix: Si usted tiene o usa bitcoin, el reajuste que ocurre cada dos semanas es una de las reglas que hacen que los bloques lleguen aproximadamente cada diez minutos.
- **F12** (major, segment 24): «Si cada uno bajara la calefacción» añade que todos tendrían que actuar para que bajara la factura. El ejemplo original no impone esa condición.  
  Proposed fix: Piense en un departamento compartido donde la factura de todos bajaría si se redujera la calefacción, pero a cada persona le resulta más cálido dejar encendida la suya.
- **F13** (critical, segment 24): «Ninguna señal significativa» puede leerse como una afirmación sobre significación estadística. «Se contuvieran» tampoco identifica con claridad qué habrían reducido los mineros.  
  Proposed fix: En los períodos que analizamos, a lo largo de diecisiete años, no encontramos, en promedio, indicios de peso de que los mineros de Bitcoin hubieran reducido juntos el ritmo de minado.
- **F14** (critical, segment 25): El título aislado «ninguna desaceleración significativa» puede comunicar un resultado de significación estadística en vez de un resultado sobre la magnitud de la desaceleración.  
  Proposed fix: No hubo una desaceleración de magnitud relevante en la llegada de bloques de Bitcoin antes de un reajuste de dificultad
- **F15** (major, segment 47): «Apenas se fechó tarde en ninguna era» puede referirse a cuándo se anotó la hora, no a si la hora anotada era posterior a la esperada. La construcción negativa oscurece además que el resultado se aplica a todos los tramos.  
  Proposed fix: En todos los tramos, la hora registrada del último bloque de Bitcoin antes de un reajuste fue apenas posterior a la esperada
- **F16** (critical, segment 48): «Se adelantó [...] la hora registrada» puede indicar una hora anterior. El gráfico mide un desplazamiento hacia horas posteriores.  
  Proposed fix: Por tramo de años, cuántos segundos se desplazó, en promedio, la hora registrada del último bloque de cada período hacia una hora posterior. La línea discontinua marca 600 segundos, el menor desplazamiento que fijamos de antemano como relevante
- **F17** (major, segment 49): «El último sello de tiempo por era» no identifica en el texto alternativo aislado que se trata de la hora registrada en el último bloque de cada período, no de un único sello por tramo de años.  
  Proposed fix: Reajustes de dificultad de Bitcoin: gráfico de columnas del desplazamiento promedio hacia una hora posterior del sello de tiempo del último bloque de cada período, agrupado por tramos de años: hasta 2012, 35 segundos (48 períodos); 2013–17, 73 segundos (69 períodos); 2018–21, 32 segundos (49 períodos); 2022–26, 131 segundos (69 períodos). Una línea discontinua marca 600 segundos.
- **F18** (major, segment 60): «El último sello de tiempo por era» no identifica en el texto alternativo aislado que se trata de la hora registrada en el último bloque de cada período, no de un único sello por tramo de años.  
  Proposed fix: Reajustes de dificultad de Bitcoin: gráfico de columnas del desplazamiento promedio hacia una hora posterior del sello de tiempo del último bloque de cada período, agrupado por tramos de años: hasta 2012, 35 segundos (48 períodos); 2013–17, 73 segundos (69 períodos); 2018–21, 32 segundos (49 períodos); 2022–26, 131 segundos (69 períodos). Una línea discontinua marca 600 segundos.
- **F19** (major, segment 80): «Pools» aparece por primera vez sin explicar qué designa. En español, el préstamo no comunica por sí solo que se trata de grupos de mineros que trabajan juntos.  
  Proposed fix: O supongamos que unos pocos pools de minería (grupos de mineros que comparten el trabajo y las recompensas) registraron horas posteriores y que la mayoría no lo hizo.
- **F20** (major, segment 84): «El intervalo hasta el último bloque del período» no dice desde qué bloque empieza la medición y puede leerse como todo el tiempo transcurrido hasta ese bloque.  
  Proposed fix: Para la prueba del reloj, comparamos el intervalo entre el penúltimo y el último bloque del período con el intervalo entre ese último bloque y el primero del período siguiente.
- **F21** (major, segment 99): «La corrección de time-warp» no deja claro para el lector no especializado que «time-warp» es el ataque que la corrección busca impedir.  
  Proposed fix: ¿Significa esto que no hace falta corregir la regla para impedir el ataque de «time-warp»?
- **F22** (critical, segment 119): «1.6 % más lento, descartado» y «74 s [...], descartado» pueden presentar las estimaciones observadas como las cifras descartadas. «Ruled out» es la clasificación respecto del efecto fijado para cada hipótesis.  
  Proposed fix: Resultados (confirmación): H1, D1 = 0.0155 (intervalo del 95 % de −0.0074 a 0.0386), 1.6 % más lento; clasificación: «descartada». H2, D2 = 74 s (18 a 132 s); clasificación: «descartada». Exploración: H1 −0.0080, H2 −48 s; ambas recibirían la clasificación «descartada».
- **F23** (major, segment 130): «La cadena» aparece sin la aclaración de primer uso y sin un antecedente que la identifique inequívocamente como la cadena de bloques de Bitcoin.  
  Proposed fix: una observación cuenta lo que muestra la cadena de bloques de Bitcoin
- **F24** (major, segment 136): En la definición de la medida, «el intervalo hasta el último bloque» no fija el extremo inicial y «lo eleva» no distingue el valor de la medida del propio sello de tiempo.  
  Proposed fix: <b>Desplazamiento del sello de tiempo:</b> la mitad de la diferencia entre el intervalo del penúltimo al último bloque del período y el intervalo de ese último bloque al primero del período siguiente (este segundo intervalo se escala a la dificultad anterior). Si el sello de tiempo indica una hora posterior a la real, aumenta el valor de la medida.
- **F25** (critical, segment 139): «Antes de plantear esta pregunta» sitúa la recopilación antes de que se formulara la pregunta. El original solo la sitúa antes de su registro formal.  
  Proposed fix: <b>Extracción:</b> la tabla de bloques se recopiló para nuestro estudio sobre las comisiones y la oferta de bloques, antes de que se registrara esta pregunta. El análisis lee dos de sus columnas, altura y hora.
- **F26** (major, segment 150): «A través de una compuerta» suena a un dispositivo físico o lógico y no identifica el control que debía verificar la atestación antes de permitir la ejecución.  
  Proposed fix: primer intento de ejecución en la mitad par, sujeto a un control que verifica primero la atestación
- **F27** (critical, segment 151): «El único resultado de confirmación registrado» puede leerse como que hubo un solo resultado científico. La restricción se refiere al único archivo de salida registrado de la ejecución de confirmación.  
  Proposed fix: <b>Diez segundos después:</b> segundo intento idéntico; los resultados se escribieron y se leyeron. Este es el único archivo de resultados registrado de la ejecución de confirmación.
- **F28** (major, segment 202): «Un intervalo más largo hasta el último bloque» deja abierta la posibilidad de que se trate de toda la duración del período, en vez del intervalo entre sus dos últimos bloques.  
  Proposed fix: un intervalo más largo entre el penúltimo y el último bloque del período o uno más corto entre el último bloque y el primero del período siguiente
- **F29** (major, segment 222): «Último bloque fechado más tarde» puede indicar que el acto de fecharlo ocurrió más tarde; los segundos se refieren a la hora registrada frente a la esperada.  
  Proposed fix: <tspan font-weight="650">Hora del último bloque respecto de la esperada (prueba principal):</tspan> +74 s (+18 a +132 s)
- **F30** (major, segment 224): «Último bloque fechado más tarde» puede referirse al acto de fecharlo y no establece una referencia clara para el valor negativo.  
  Proposed fix: <tspan font-weight="650">Hora del último bloque respecto de la esperada (otra mitad de los datos):</tspan> −48 s (−103 a +5 s)
- **F31** (major, segment 229): «Último bloque fechado más tarde» puede indicar que el acto de fecharlo ocurrió más tarde, en vez de identificar la diferencia entre dos horas.  
  Proposed fix: Hora del último bloque respecto de la esperada
- **F32** (major, segment 233): «Último bloque fechado más tarde» puede referirse al acto de fecharlo y no establece una referencia clara para el valor negativo.  
  Proposed fix: Hora del último bloque respecto de la esperada
- **F33** (critical, segment 235): «Una prueba se considera “descartada”» puede indicar que se excluye la prueba del análisis. Lo que recibe esa clasificación es el resultado frente al umbral especificado.  
  Proposed fix: Una prueba recibe la clasificación «descartada» cuando todo su intervalo queda a la izquierda de esa línea.
- **F34** (major, segment 258): «Un pequeño empujón en el reloj» sugiere una intervención en el reloj. El encabezado anuncia el pequeño desplazamiento observado en la hora registrada.  
  Proposed fix: Un pequeño desplazamiento en la hora registrada
- **F35** (major, segment 259): «Tenía una fecha 74 segundos posterior» presenta como fecha de calendario una comparación en segundos entre la hora registrada y la hora esperada.  
  Proposed fix: En promedio, la hora registrada del último bloque del período fue 74 segundos posterior a la esperada (lo más probable, entre 18 y 132 segundos).
- **F36** (critical, segment 262): «Ninguna desaceleración significativa» confunde relevancia práctica con significación estadística en el encabezado de un perfil descriptivo.  
  Proposed fix: <b>No hubo una desaceleración de magnitud relevante antes del reajuste.</b>
- **F37** (critical, segment 262): «Tiene en cuenta que la potencia de cálculo crece» da por hecho que la potencia crece durante el período. «Allows for» dice que el ajuste permite tener en cuenta un posible crecimiento.  
  Proposed fix: frente a una recta ajustada a los datos de los catorce días (lo que permite tener en cuenta un posible aumento de la potencia de cálculo durante el período).
- **F38** (critical, segment 263): «La mitad anterior» puede leerse como la mitad cronológicamente más antigua. El original se refiere a la mitad de períodos alternos que se exploró primero.  
  Proposed fix: Los tramos se describieron de antemano, pero no se sometieron a pruebas por separado, y la mitad que exploramos primero dio cifras distintas por tramo.
- **F39** (major, segment 266): «Un intervalo más largo hasta el último bloque» no fija el comienzo del intervalo y puede confundirse con la duración de todo el período.  
  Proposed fix: Un intervalo más largo entre el penúltimo y el último bloque del período, o uno más corto entre el último bloque y el primero del período siguiente, eleva la medida
- **F40** (major, segment 272): «La corrección propuesta de time-warp» no distingue entre el nombre del ataque y la finalidad de la propuesta.  
  Proposed fix: La corrección propuesta busca impedir el ataque conocido como «time-warp».
- **F41** (critical, segment 273): «Ninguna señal significativa» puede leerse como un resultado sobre significación estadística, no como la falta de indicios de peso sobre una reducción conjunta del ritmo de minado.  
  Proposed fix: En los períodos que analizamos, a lo largo de diecisiete años, no encontramos, en promedio, indicios de peso de que los mineros de Bitcoin hubieran reducido juntos el ritmo de minado.
- **F42** (major, segment 284): «Las monedas» es el primer uso de «coin», pero no lleva la aclaración obligatoria. Puede entenderse como monedas en el sentido de divisas o como unidades enteras de bitcoin.  
  Proposed fix: y sostuvieron que la estrategia expone a ataques las monedas de bitcoin (piezas separadas de bitcoin de cualquier tamaño);
- **F43** (critical, segment 285): «No encontramos ninguna prueba [...] de ralentización» puede entenderse como que no se encontró evidencia del fenómeno. El original dice que, entre los trabajos revisados, no se encontró ninguno que sometiera la cuestión a prueba con datos de la cadena.  
  Proposed fix: Entre los trabajos que revisamos, no encontramos ninguno que hubiera usado datos de la cadena para poner a prueba si en los reajustes de dificultad de Bitcoin se ralentizaba la llegada de los bloques o se registraban horas posteriores a las esperadas. Este estudio aporta una prueba que abarca todos los reajustes que cumplían los criterios del 30 de diciembre de 2009 al 12 de diciembre de 2026, con los efectos mínimos de relevancia práctica fijados de antemano.

## Could not verify

- No puedo proponer correcciones a las instrucciones operativas para manipular el reajuste de dificultad en los segmentos 214 y 215.
- No se incluyeron los gráficos renderizados ni las páginas enlazadas. La revisión de rótulos, pies, textos alternativos y nombres de secciones se limita a los segmentos suministrados.

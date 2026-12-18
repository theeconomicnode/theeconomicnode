# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `50b4585003e1ebfd60688fcfc23b522d7637334234988107723f6c115e318074`; 27085 tokens in, 8783 out; about $0.07.

## Verdict

Solo después de las correcciones indicadas. El título y la descripción omiten información que delimita el estudio, y varios pasajes necesitan precisar qué se midió, qué efecto se descartó y qué resultados proceden únicamente de un modelo.

## Findings

- **F1** (major, segment 1): «El reajuste» no identifica el reajuste de dificultad de Bitcoin, y «sin señal de que actúen» no dice que la acción sería una respuesta a esa tentación.  
  Proposed fix: El reajuste de dificultad de Bitcoin tienta a los mineros. No hay señales de que cedan a esa tentación
- **F2** (critical, segment 2): «Los mineros» omite que son los de Bitcoin; «adelanten» restringe «move» a una dirección; «facilitar el reajuste» omite que se trata de reducir la dificultad que resultaría del próximo reajuste. «No se descartan» tampoco explicita que el estudio no permite descartar esos efectos.  
  Proposed fix: No hay evidencia de que los mineros de Bitcoin reduzcan su ritmo o modifiquen el reloj para reducir la dificultad que resultaría del próximo reajuste, de 2009 a 2026; no se pueden descartar efectos pequeños o aislados.
- **F3** (major, segment 5): «Cuánto tardaron las dos semanas anteriores» presenta el período como dos semanas fijas y hace difícil entender qué duración determina el reajuste.  
  Proposed fix: Aproximadamente cada dos semanas, Bitcoin hace ese trabajo más fácil o más difícil según cuánto haya durado el período anterior.
- **F4** (major, segment 11): «Los bloques del último día llegaron alrededor de un 1.6 % más lentos» atribuye la lentitud a los bloques en vez de identificar el tiempo que tardaron en llegar como la medida comparada con la tendencia.  
  Proposed fix: los bloques del último día tardaron en llegar alrededor de un 1.6 % más de lo que indicaba la tendencia.
- **F5** (major, segment 12): «Nuestra estimación de dónde habría estado de otro modo» suena a una posición y no identifica con claridad la hora de referencia estimada.  
  Proposed fix: el sello de tiempo final del período indicó, en promedio, una hora 74 segundos posterior a la que estimamos que habría indicado sin ese desplazamiento, cerca de una octava parte de los 600 segundos que importarían.
- **F6** (major, segment 26): «Mantener las fechas bajas» y «fechar solo su último bloque muy por delante» ocultan el contraste entre mantener rezagadas las horas registradas y adelantar solo la del último bloque.  
  Proposed fix: mantener rezagados los sellos de tiempo durante el período, adelantar mucho solo el del último bloque y hacer bajar la dificultad período tras período.
- **F7** (major, segment 42): «Una prueba queda “descartada”» puede entenderse como si se invalidara la prueba. Aquí se descarta el efecto especificado para esa prueba, como aclara el segmento 170.  
  Proposed fix: El efecto especificado para una prueba se considera «descartado» cuando todo el intervalo queda a la izquierda de ese umbral.
- **F8** (major, segment 63): «Los bloques llegaron en promedio un 1.6 % más lentos» no identifica claramente la duración como la magnitud comparada con la tendencia y ajustada por la medición de mitad del período.  
  Proposed fix: En el último día de un período, los bloques tardaron en llegar, en promedio, un 1.6 % más de lo que indicaba la tendencia de los días anteriores, tras restar la misma medida tomada a mitad del período (rango de −0.7 % a +3.9 %).
- **F9** (major, segment 139): «Programan [...] sus bloques o sus sellos de tiempo» sugiere que los pools los programan de antemano. La pregunta es si manejan de otra manera los tiempos de los bloques o sus sellos de tiempo.  
  Proposed fix: ¿Hay pools de minería que manejan de manera distinta los tiempos de sus bloques o sus sellos de tiempo en torno al reajuste de cada dos semanas, de formas que el promedio de toda la red no deja ver?
- **F10** (major, segment 158): En «se repite el análisis y se revisa», el referente más próximo de «se revisa» es el análisis. El inglés dice que se revisa cada hallazgo.  
  Proposed fix: <b>Mira cómo se hace la investigación.</b> <a href="/methods/">Nuestros métodos: cómo se pone a prueba cada hallazgo, cómo se vuelve a ejecutar el análisis correspondiente y cómo se revisa el hallazgo.</a>
- **F11** (major, segment 168): «Fecha en 2024 a Kim y Seo» atribuye el año a los autores, en vez de indicar que ese es el año que el protocolo da para su trabajo.  
  Proposed fix: El protocolo congelado también da 2024 como año de publicación del trabajo de <a href="https://arxiv.org/abs/2606.03153">Kim y Seo</a>; el artículo apareció en 2026 (<i>Quantitative Finance</i> 26(2), 213–233).
- **F12** (major, segment 168): «Llegó al límite ¼–4» presenta un intervalo de acotación como si fuera un solo límite. La comprobación se refiere a si la regla de acotación llegó a aplicarse.  
  Proposed fix: La razón no se contrastó con los objetivos de dificultad de los encabezados de bloque; la acotación al intervalo de ¼ a 4 no se aplicó en ningún período de confirmación (sí en uno de exploración).
- **F13** (major, segment 171): «Emergencia y coordinación» puede leerse como un ámbito sobre situaciones de emergencia. «Emergence» se refiere aquí a fenómenos emergentes.  
  Proposed fix: Ámbito: fenómenos emergentes y coordinación
- **F14** (major, segment 178): «Una observación cuenta lo que muestra la cadena» se puede leer como que la observación relata lo que aparece en la cadena. «Counts» distingue la observación como un recuento de lo que muestran los datos.  
  Proposed fix: una observación cuantifica lo que muestra la cadena
- **F15** (major, segment 184): En «una hora consignada en el sello de tiempo posterior a la hora real la eleva», no queda claro qué es posterior a la hora real ni qué medida aumenta.  
  Proposed fix: de modo que, si el sello de tiempo indica una hora posterior a la real, el desplazamiento aumenta.
- **F16** (major, segment 240): «Un intervalo más corto al salir de él» no identifica el bloque que cierra el segundo intervalo, y «en el límite» no identifica el cambio de período.  
  Proposed fix: <b>Qué más mueve H2:</b> un intervalo más largo entre el penúltimo bloque y el último, o uno más corto entre el último bloque y el primero del período siguiente, eleva la medida sin ningún cambio del reloj, como lo harían los cambios de potencia de cálculo en el paso de un período al siguiente, las convenciones de temporización de los pools o de las plantillas de bloque, o los errores en cualquiera de los dos sellos de tiempo vecinos.
- **F17** (critical, segment 245): «Y solo aparecen después de varios halvings más» puede leerse como una predicción sobre lo que ocurrirá, no como un resultado del modelo de Kılıç y Akar.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç y Akar</a> modelan cuándo aparecerían huecos de minería dependientes de las comisiones. Su modelo no muestra ninguno en las condiciones de 2026 y solo los muestra después de varios halvings más.

## Could not verify

- Si los textos de los enlaces de navegación coinciden con los títulos oficiales de las páginas de destino, que no se incluyeron.
- El texto de los gráficos y las tablas que no figura en los segmentos suministrados.

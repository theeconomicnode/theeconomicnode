# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dcf181b3d7bb9cc92e738714f2521def8b03e1c623b90658535ebd2b278d17e8`; 39358 tokens in, 14048 out; about $0.11.

## Verdict

Only after the fixes below. The translation sometimes blurs the distinction between how long blocks took to arrive and the times written on them. It also obscures what some figures measure and changes the wording of key limitations, especially what the recorded sequence can establish about access to the confirmation data.

## Findings

- **F1** (critical, segment 2): «El próximo reajuste» omits what is adjusted, leaving the standalone description unclear. «No se descartan» does not say that the evidence cannot rule out small or isolated effects.  
  Proposed fix: Entre 2009 y 2026 no se encontró evidencia de que los mineros de Bitcoin redujeran el ritmo de llegada de los bloques o alteraran las horas registradas en ellos para facilitar el siguiente reajuste de dificultad. No se pueden descartar efectos pequeños o aislados.
- **F2** (critical, segment 5): «Comprobamos el momento en que llegan los bloques» says the study checked actual arrival times, whereas the English refers to the network-wide timing measures. «Empuje en las horas registradas» obscures the second measure.  
  Proposed fix: Analizamos los tiempos de los bloques en toda la red. En promedio, no encontramos una desaceleración ni un adelanto de las horas registradas en los bloques de magnitud relevante.
- **F3** (major, segment 8): «Un minero que se apaga» makes the miner sound like the machine being switched off, rather than the actor giving up a chance at a reward.  
  Proposed fix: El problema: un <a href="/glossary/#miner">minero</a> que apaga sus máquinas renuncia a sus propias posibilidades de ganar una recompensa, mientras que todos los demás mineros comparten el beneficio.
- **F4** (major, segment 12): In the standalone finding, «los tiempos de los bloques» can be read as the same thing as «las horas escritas en ellos». The English distinguishes block spacing from the recorded times.  
  Proposed fix: <b>En 235 períodos de dos semanas de Bitcoin, el promedio de toda la red no mostró ningún patrón de magnitud relevante ni en los intervalos entre bloques ni en las horas registradas en ellos.</b>
- **F5** (major, segment 15): «Más lentos» leaves a masculine plural subject unstated, so the figure can be read as referring to the miners rather than to the pace of the blocks.  
  Proposed fix: El último día de cada período de dos semanas, los bloques llegaron en promedio solo un 1.6 % más despacio que en los días intermedios. Esa diferencia no alcanza el umbral del 5 % que habíamos fijado.
- **F6** (critical, segment 16): «Estaba fechado 74 segundos tarde» can mean the block was stamped 74 seconds late. The figure describes how much later the recorded time was than expected, not when the stamp was applied.  
  Proposed fix: ¿Cuánto más tarde de lo esperado eran las horas escritas en los bloques? En promedio, la hora registrada en el último bloque de cada período de dos semanas era 74 segundos posterior a la esperada. Habíamos dicho que una diferencia de 600 segundos sería relevante.
- **F7** (major, segment 17): «Un grupo de años pareció más lento» makes the years themselves the thing that slowed down and leaves the percentages without a clear measured subject.  
  Proposed fix: En un grupo de años, los bloques parecieron llegar más despacio el último día: un 5.1 % en la mitad que pusimos a prueba y un 0.8 % en la otra. No sometimos ese grupo a una prueba por separado.
- **F8** (major, segment 23): «Empuje en las horas registradas» is unclear, and «apunta a cerrar uno» does not clearly say that BIP 54 aims to prevent a particular attack. The last sentence also needs to distinguish the two things the study does not test.  
  Proposed fix: En toda la red, en promedio, no encontramos una desaceleración ni un adelanto de las horas registradas de magnitud relevante. Un grupo de mineros aún podría haber influido en el promedio, pero estos datos no permiten determinar qué hizo ningún grupo. Esto tampoco significa que sea imposible atacar la regla. Un cambio propuesto de la regla, <a href="https://bips.dev/54">BIP 54</a>, busca impedir un tipo de ataque en el que mineros con la mayor parte de la potencia de cálculo registran horas incorrectas en los bloques. Este estudio no pone a prueba ese ataque ni evalúa si el cambio funcionaría.
- **F9** (major, segment 25): «Los lotes de transacciones […] fueron […] más lentos» can be read as transactions taking longer to process rather than batches arriving less frequently. «El último de 14 días» also makes the period hard to place in the standalone title.  
  Proposed fix: Los lotes de transacciones de Bitcoin llegaron un 1.4 % más despacio de lo habitual el último día del período de 14 días
- **F10** (major, segment 26): «Fueron más lentos los bloques» does not make clear that the chart shows how long new blocks took to arrive. «235 tramos» leaves the averaging periods unclear.  
  Proposed fix: ¿Tardaron más en llegar los bloques nuevos de Bitcoin hacia el final de cada período de dos semanas? Promedio diario de 235 períodos
- **F11** (major, segment 27): «Bitcoin nunca fue […] más lento» reads as a claim about Bitcoin's overall speed, rather than the pace of blocks in the daily averages plotted.  
  Proposed fix: Gráfico de líneas con un punto por día durante 14 días. Cada punto es el promedio de 235 períodos de dos semanas. En esos promedios, los bloques de Bitcoin nunca llegaron más de un 1.4 % más despacio de lo habitual, y el día 14 fue el más lento. La línea discontinua del 5 % solo sirve de referencia para la escala.
- **F12** (major, segment 33): The repeated alt text again uses «Bitcoin nunca fue […] más lento», which does not name the pace of block arrival as the measure.  
  Proposed fix: Gráfico de líneas con un punto por día durante 14 días. Cada punto es el promedio de 235 períodos de dos semanas. En esos promedios, los bloques de Bitcoin nunca llegaron más de un 1.4 % más despacio de lo habitual, y el día 14 fue el más lento. La línea discontinua del 5 % solo sirve de referencia para la escala.
- **F13** (critical, segment 45): «Tras restar la misma comparación del medio del período, fue […]» obscures both what was subtracted and what the two percentages represent: the adjusted last-day differences.  
  Proposed fix: Después de restar el resultado de la misma comparación hecha a mitad del período, la diferencia ajustada del último día fue de −0.8 % en una mitad y de +1.6 % en la otra, en ambos casos dentro del 2 % en valor absoluto.
- **F14** (critical, segment 48): «Los bloques […] iban […] atrasados» presents the 32–131 seconds as a delay in the blocks themselves. In the chart, the figures refer to the times written on the blocks.  
  Proposed fix: Las horas registradas en los bloques de cierre de Bitcoin fueron entre 32 y 131 segundos posteriores a lo esperado
- **F15** (major, segment 49): «Segundos de atraso» does not distinguish a late recorded time from a block arriving late. «Años reunidos por tramos» is also unclear as a standalone chart label.  
  Proposed fix: Bloque de Bitcoin que cierra cada período de dos semanas: segundos de diferencia entre la hora registrada y la esperada, en promedio por grupo de años
- **F16** (critical, segment 50): «Estaba fechado tarde en promedio 35 segundos» can describe when the block was stamped, rather than how far its recorded time was above the expected time. That distinction applies to all four figures.  
  Proposed fix: Gráfico de barras. La hora registrada en el bloque de Bitcoin que cierra cada período de dos semanas fue posterior a la esperada en un promedio de 35 segundos hasta 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 y 131 de 2022 a 2026. La línea discontinua de 600 segundos marca la diferencia que sería relevante. Todas las barras quedan muy por debajo.
- **F17** (critical, segment 61): The repeated alt text again uses «estaba fechado tarde», obscuring that the seconds quantify a difference in the recorded time, not a delay in stamping or receiving the block.  
  Proposed fix: Gráfico de barras. La hora registrada en el bloque de Bitcoin que cierra cada período de dos semanas fue posterior a la esperada en un promedio de 35 segundos hasta 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 y 131 de 2022 a 2026. La línea discontinua de 600 segundos marca la diferencia que sería relevante. Todas las barras quedan muy por debajo.
- **F18** (major, segment 84): «Medimos el tiempo de los 144 bloques» can refer to the individual block times rather than the elapsed time for the group. The next clause then appears to compare a duration directly with a pace.  
  Proposed fix: Para la prueba de desaceleración, medimos cuánto tardaron los 144 bloques del último día y comparamos su ritmo con el de los cinco días anteriores.
- **F19** (major, segment 87): «Lo que no podemos saber» can imply that the answers are unknowable, rather than that the study cannot determine them. It also departs from the fixed wording for “we cannot tell.”  
  Proposed fix: Lo que no podemos determinar
- **F20** (critical, segment 99): «No necesariamente» answers whether slowing down always pays. “Not obviously” says that whether it pays is not clear.  
  Proposed fix: No está claro.
- **F21** (major, segment 99): «Los mineros que se apagan […] mientras están apagados» makes the miners themselves the equipment that shuts down.  
  Proposed fix: Los mineros que apagan sus máquinas renuncian a sus propios bloques mientras las máquinas están apagadas, y la mayor parte de la ganancia va a todos los demás.
- **F22** (major, segment 101): «El momento promedio de toda la red» suggests a single average point in time. «Empuje promedio relevante» does not identify the result as a shift in the times recorded on blocks.  
  Proposed fix: Medimos los tiempos de los bloques en toda la red durante los períodos analizados y no encontramos un adelanto promedio de magnitud relevante en las horas registradas.
- **F23** (major, segment 121): «Las horas de sus fronteras» obscures the disclosure that the two data halves share specific block timestamps at period boundaries.  
  Proposed fix: Las medidas de cada período usan también el primer bloque del período siguiente, que pertenece a la otra mitad. Por eso, las dos mitades comparten los sellos de tiempo de los bloques que marcan los límites entre períodos.
- **F24** (critical, segment 123): «No demuestra que nadie haya mirado» can mean the record does not prove that anyone looked. The source's limitation runs the other way: the record does not establish that the confirmation data went unexamined. «Demuestra» also introduces a proof standard absent from “does not show.”  
  Proposed fix: (el orden registrado no permite afirmar que los datos de confirmación no se hayan consultado)
- **F25** (major, segment 127): «La misma cifra» says the numerical value is the same, even though the values differ. The English refers to the same detection benchmark recalculated for the confirmation half.  
  Proposed fix: El análisis congelado también informa los valores de ese mismo indicador calculados con la dispersión de la propia mitad de confirmación: 3.4 % (0.033 en logaritmos) y 80 s.
- **F26** (major, segment 132): «Lo que muestra la cadena» uses “chain” on first use without identifying it or giving the required gloss.  
  Proposed fix: una observación cuenta lo que muestra la cadena de bloques de Bitcoin, su registro público
- **F27** (major, segment 136): «Medidas del momento promedio» suggests measures of a single point in time. «Comportamiento compensatorio» can suggest intentional compensation, whereas the English leaves open whether different pools' behavior simply offset each other.  
  Proposed fix: Las dos medidas de tiempo, promediadas para toda la red, no mostraron en la mitad analizada una desaceleración ni un adelanto de las horas registradas de magnitud económicamente relevante. Sigue sin resolverse si el comportamiento de distintos grupos de minería se contrarresta y oculta efectos más pequeños o aislados.
- **F28** (major, segment 142): «Los períodos vecinos se mueven juntos» does not say what varies together, and «ese supuesto» can point to that joint movement rather than to the independence assumption on which the verdicts depend.  
  Proposed fix: <b>Períodos vinculados.</b> Los intervalos se calculan suponiendo que los períodos son independientes. Si los valores de períodos consecutivos tienden a variar juntos, los intervalos podrían ser demasiado estrechos. No se sabe en qué medida, y ambos veredictos dependen del supuesto de independencia.
- **F29** (critical, segment 147): «Antes de plantear esta pregunta» says the data were collected before the question was first raised. The English dates collection relative to the question's formal filing.  
  Proposed fix: antes de que se registrara esta pregunta
- **F30** (critical, segment 150): «Altura divisible por 2016, menos uno» does not make the order of the operations clear. «Tres horas no bastan» can mean three hours of elapsed time rather than three recorded block times.  
  Proposed fix: Cualquier explorador de bloques muestra la hora del último bloque de un período (cuya altura es uno menos que un múltiplo de 2016) y las de sus dos vecinos. […] Por eso, los sellos de tiempo de solo esos tres bloques no bastan para reproducir la medida.
- **F31** (major, segment 158): «A través de una puerta» is a literal rendering of “through a gate” that obscures the software check performed before the run.  
  Proposed fix: primer intento de ejecución en la mitad par, mediante un control que verifica primero la atestación
- **F32** (critical, segment 159): «El único resultado de confirmación registrado» can mean only one test result was recorded. The English counts one recorded output containing the confirmation results.  
  Proposed fix: Este es el único conjunto de resultados registrado de la ejecución de confirmación.
- **F33** (critical, segment 160): «No demuestra que nadie haya mirado» can reverse the disclosure by suggesting that the record does not prove anyone looked. The English says the record does not show that nobody looked.  
  Proposed fix: El orden de estos pasos está registrado, pero no permite afirmar que los datos de confirmación no se hayan consultado.
- **F34** (major, segment 207): «Excluir el cero no fue una decisión congelada por separado» sounds like a decision on whether to exclude zero was made but not frozen. The source says that exclusion of zero was not a separate pre-established decision criterion.  
  Proposed fix: La exclusión del cero no era un criterio de decisión independiente del protocolo congelado.
- **F35** (critical, segment 208): «El exceso promedio […] fue un 5.1 % más lento» makes the excess itself the thing that slowed. «Rangos de altura en 225 000, 500 000 y 700 000» also obscures that the three heights delimit the groups.  
  Proposed fix: En el tramo de 2018 a 2021 (bloques 500 000 a 699 999; los tramos se delimitan en las alturas de bloque 225 000, 500 000 y 700 000), el exceso promedio del último día en la mitad analizada equivalió a una desaceleración del 5.1 % (49 períodos).
- **F36** (major, segment 210): «Convenciones de los pools o de las plantillas» drops the restriction to timing conventions and thus broadens the list of possible explanations.  
  Proposed fix: como también podrían elevarla los cambios en la potencia de cálculo en el límite entre períodos, las convenciones de los pools o de las plantillas de bloques sobre los tiempos, o los errores en cualquiera de los dos sellos de tiempo vecinos
- **F37** (critical, segment 212): «Dos ejecuciones idénticas y un resultado registrado» can count one individual result rather than one recorded output from the two runs.  
  Proposed fix: Así que hubo dos ejecuciones idénticas y se registró un solo conjunto de resultados.
- **F38** (major, segment 215): «Un minero […] podría sacar provecho de apagarse» blurs the distinction between the miner in the model and the machines the miner switches off.  
  Proposed fix: un minero suficientemente grande podría beneficiarse de apagar sus máquinas durante parte de cada período para reducir la dificultad del siguiente
- **F39** (major, segment 215): «No encuentran ninguna con las condiciones de 2026, y solo tras varios halvings más» leaves unstated what the model finds after further halvings.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç y Akar</a> modelan cuándo aparecerían brechas de minería que dependen de las comisiones. Según su modelo, no aparece ninguna en las condiciones de 2026 y solo aparecerían tras varios halvings más.
- **F40** (major, segment 215): «Propuesta de limpieza de consenso» turns the named proposal Consensus Cleanup into a generic description.  
  Proposed fix: La <a href="https://bips.dev/54">propuesta Consensus Cleanup (BIP 54)</a>
- **F41** (major, segment 216): «Frenado o empuje de sellos de tiempo» obscures the distinction between slowing block arrival and writing later times on blocks.  
  Proposed fix: Entre los trabajos que revisamos, no encontramos ninguna prueba basada en datos de la cadena que buscara una desaceleración en la llegada de los bloques o un adelanto de las horas registradas en ellos en los reajustes de dificultad de Bitcoin.
- **F42** (major, segment 221): «Un minero que se apaga» makes the miner sound like the equipment, even though the same sentence distinguishes the miner from its machines.  
  Proposed fix: Un minero que apaga sus máquinas renuncia a sus propios bloques mientras están inactivas.
- **F43** (major, segment 226): «Limpieza de consenso» replaces the proper name of the proposal.  
  Proposed fix: Un cambio de regla propuesto, <a href="https://bips.dev/54">Consensus Cleanup (BIP 54)</a>,
- **F44** (major, segment 228): «El atraso de la hora registrada de Bitcoin» can be read as a clock running behind. The chart concerns the last block carrying a later-than-expected recorded time.  
  Proposed fix: En Bitcoin, ni la desaceleración de los bloques ni el adelanto de las horas registradas se acercaron a una magnitud relevante
- **F45** (major, segment 229): «Porcentaje del tamaño que importaría que alcanzó cada resultado» obscures the denominator: each result is shown as a percentage of its own threshold for relevance.  
  Proposed fix: Porcentaje del umbral de relevancia de cada medida que alcanzó su resultado en 235 períodos analizados
- **F46** (critical, segment 246): «Compare cada punto solo con su propia barra» directs readers to a graphical bar. Here “bar” means the threshold for the corresponding measure, shown by the dashed line.  
  Proposed fix: Las dos pruebas se miden de manera distinta (la desaceleración en logaritmos y el desplazamiento del sello de tiempo en segundos), así que compare cada punto solo con el umbral de su propia medida.
- **F47** (critical, segment 267): «Los bloques no se frenaron antes de los reajustes ni cerca del umbral» can be read as denying any slowdown. The English says the observed slowdown did not come close to the threshold.  
  Proposed fix: La desaceleración en la llegada de los bloques antes de los reajustes no se acercó al umbral.
- **F48** (major, segment 270): «Excluir el cero no fue una decisión congelada por separado» obscures that excluding zero was not a separate criterion specified in the frozen decision rules.  
  Proposed fix: El intervalo excluye el cero, pero la exclusión del cero no era un criterio de decisión independiente del protocolo congelado.
- **F49** (critical, segment 273): «Tiene en cuenta el crecimiento» can imply that computing power was known to have grown. The English says the line allows for growth, not that the study established it.  
  Proposed fix: una recta ajustada con los datos de los catorce días (lo que permite tener en cuenta un posible aumento de la potencia de cálculo durante el período)
- **F50** (major, segment 274): «La mitad anterior» can mean the earlier half chronologically. The comparison is with the alternating periods that were explored first, not with an earlier date range.  
  Proposed fix: Las eras son descriptivas, no se probaron por separado y las cifras por era fueron distintas en la mitad que se exploró primero.
- **F51** (major, segment 281): «El momento promedio de toda la red» suggests a single average time, and «empuje en las horas registradas» obscures the other measured effect.  
  Proposed fix: En los 235 períodos analizados, los promedios de toda la red no mostraron una desaceleración en la llegada de los bloques ni un adelanto de las horas registradas de magnitud económicamente relevante.
- **F52** (critical, segment 283): «Desaceleración promedio de toda la red ni empuje en las horas registradas» attaches the network-wide average only to the slowdown. The source limits both findings to network-wide averages.  
  Proposed fix: En los promedios de toda la red, este estudio no encontró una desaceleración en la llegada de los bloques ni un adelanto de las horas registradas de magnitud relevante.
- **F53** (major, segment 284): «Momento promedio» makes the result sound like an average point in time, and «empuje» does not identify the second measure at all.  
  Proposed fix: En los períodos analizados, los promedios de toda la red no mostraron una desaceleración en la llegada de los bloques ni un adelanto de las horas registradas de magnitud relevante.
- **F54** (major, segment 286): «El momento de llegada» and «dan forma a ese momento» turn timing into a single arrival time. The earlier study concerns the pace of block arrival; this study asks whether miners influence block timing.  
  Proposed fix: Allí, el ritmo de llegada de los bloques era la causa. Aquí, la pregunta era si los propios mineros influían en los tiempos de los bloques. En promedio, en toda la red no encontramos una desaceleración ni un adelanto de las horas registradas de magnitud relevante.
- **F55** (critical, segment 319): «Un resultado registrado» can mean one individual test result. The parenthesis counts one recorded output from two identical attempts.  
  Proposed fix: Ejecución de confirmación en la mitad par, sin modificar el código congelado (dos intentos idénticos, un solo conjunto de resultados registrado)
- **F56** (major, segment 327): «Métodos y editorial» does not clearly identify the scopes of the external AI review and can make «editorial» sound like a publisher or a separate item.  
  Proposed fix: Revisión externa por IA de los métodos y del contenido editorial (revisión por IA, no revisión por pares)
- **F57** (major, segment 328): «Métodos y editorial, con nuestras respuestas» repeats the unclear scope labels in the completion record.  
  Proposed fix: Hecho (15 de diciembre de 2026): revisión de los métodos y del contenido editorial, con nuestras respuestas

## Could not verify

- Whether translated titles or headings match the published wording on linked pages not included in the supplied segments.
- How the translated chart labels and alternative text appear in the rendered page or in standalone embeds.

# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f01e0677de522b4edf8c3e3232db198d6f6739c245b9153fb7e94d388ce46433`; 14280 tokens in, 4921 out; about $0.08.

Segments reviewed this round: [2, 25, 48, 121, 208, 215, 281, 283] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description needs to identify Bitcoin and retain the reference to the next difficulty reset. The results also need to distinguish slower batch arrivals from longer delivery times, and a shift toward later timestamps from a shift in either direction.

## Findings

- **F1** (critical, segment 2): «Para bajar la dificultad» drops «the next difficulty reset». The English limits the proposed effect to the next adjustment, not difficulty in general.  
  Proposed fix: para reducir la dificultad en el siguiente reajuste
- **F2** (major, segment 2): «Los mineros» leaves out Bitcoin, so the description does not identify its subject when read on its own. «Muevan la hora de los bloques» also blurs the distinction between when blocks arrive and the time recorded for them.  
  Proposed fix: Sin evidencia de que los mineros de Bitcoin reduzcan el ritmo de minado o modifiquen la hora registrada de los bloques
- **F3** (critical, segment 25): «Tardaron un 1.4 % más de lo habitual en llegar» makes the figure sound like an increase in the time an individual batch took to arrive. The English describes how slowly batches arrived on the last day, not how long individual batches took to reach a destination.  
  Proposed fix: El último día del período de 14 días, los lotes de transacciones de Bitcoin llegaron a un ritmo un 1.4 % más lento de lo habitual
- **F4** (major, segment 208): «El protocolo prueba solo la estimación conjunta» can read as saying that the protocol proves the pooled estimate. The English says that the pooled estimate is the only one subjected to a test.  
  Proposed fix: el protocolo solo somete a prueba la estimación conjunta
- **F5** (major, segment 215): In «los 235 períodos pares que cumplían los criterios del 30 de diciembre de 2009 al 27 de noviembre de 2026», the dates can attach to «los criterios». They specify the span of the 235 eligible even-numbered periods, not the dates of the eligibility criteria.  
  Proposed fix: en los 235 períodos pares que cumplían los criterios, comprendidos entre el 30 de diciembre de 2009 y el 27 de noviembre de 2026
- **F6** (critical, segment 281): «Desplazamiento de las horas registradas» broadens the negative finding to shifts in either direction. «Un retraso de 74 segundos en la hora registrada» can also sound like a clock running behind or a delay in recording. The English reports that the final timestamp was 74 seconds later.  
  Proposed fix: En los 235 períodos analizados, los tiempos medios de toda la red no mostraron ni una desaceleración ni un desplazamiento hacia horas registradas más tardías que alcanzaran una magnitud económicamente relevante. El único efecto medible fue que la hora registrada del último bloque del período fue 74 segundos más tardía. Ese desplazamiento equivale a alrededor de un octavo del umbral, y no hemos identificado una causa.
- **F7** (critical, segment 283): «Desplazamiento de las horas registradas» makes the negative finding cover shifts in either direction. «Ese ataque, conocido como “time-warp”» also identifies the preceding generic reference to an attack with one specific attack, narrowing the limitation. The English leaves open the possibility of an attack on the rule and separately says that the study did not test the proposed time-warp fix.  
  Proposed fix: Este estudio no encontró, en el promedio de toda la red, ni una desaceleración en la llegada de los bloques ni un desplazamiento hacia horas registradas más tardías de magnitud suficiente para importar. Eso no significa que sea imposible atacar esa regla. La propuesta <a href="https://bips.dev/54">BIP 54</a> busca impedir el ataque de tipo «time-warp», y este estudio no pone a prueba la propuesta.
- **F11@r3** (major, segment 210): «Convenciones [...] sobre las horas registradas» narrows the possible explanations to conventions about timestamps. The English refers more broadly to timing conventions.  
  Proposed fix: las convenciones de temporización de los pools o de las plantillas de bloques
- **F19@r1@r2@r3** (major, segment 87): «Lo que no podemos saber» can imply that the answers are unknowable, rather than that the study cannot determine them. It also departs from the fixed wording for “we cannot tell.”  
  Proposed fix: Lo que no podemos determinar

## Could not verify

- Whether required glossary explanations appear at first use on the page, since only selected segments were supplied.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone chart text needs to make clear that the 1.4% refers to the time between blocks, and the related-research entry needs to distinguish a difficulty adjustment from a restart.

- **F10** (major, segment 27): «Los bloques … se ralentizaron» and «el día 14 fue un 1.4 % más lento» do not make clear that the measured change was in the time between blocks. «Una idea de tamaño» also leaves readers guessing what the dashed line is for.  
  Proposed fix: Los bloques (los lotes de pagos de Bitcoin) tardaron un poco más en llegar al final de cada período de dos semanas. En promedio, el día 14 transcurrió un 1.4 % más de tiempo de lo habitual entre bloques, el mayor intervalo promedio de los 14 días. La línea discontinua solo sirve como referencia de escala.
- **F11** (major, segment 33): «Los bloques … se ralentizaron» and «el día 14 fue un 1.4 % más lento» do not make clear that the measured change was in the time between blocks. «Una idea de tamaño» also leaves readers guessing what the dashed line is for.  
  Proposed fix: Los bloques (los lotes de pagos de Bitcoin) tardaron un poco más en llegar al final de cada período de dos semanas. En promedio, el día 14 transcurrió un 1.4 % más de tiempo de lo habitual entre bloques, el mayor intervalo promedio de los 14 días. La línea discontinua solo sirve como referencia de escala.
- **F12** (major, segment 106): «En el reinicio» suggests that the network restarted; the source means the difficulty adjustment. «Marcas de tiempo» also departs from the fixed term «sellos de tiempo», and «suministro de bloques» does not match «oferta de bloques» in the other reference to the same study.  
  Proposed fix: Reutiliza la tabla de bloques que se reunió originalmente para el estudio sobre comisiones y oferta de bloques: en este estudio se analizaron los mismos bloques, con los mismos períodos de dificultad de dos semanas, para detectar desaceleraciones en la llegada de los bloques y desplazamientos de las horas registradas en ellos (sus sellos de tiempo) en el momento del reajuste de dificultad.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 211, 219, 232, 284, 286] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The standalone description loses the Bitcoin context and the measurements being summarized, and the conclusion can be read as ruling out any slowdown rather than ruling out an economically meaningful slowdown on average.

- **F13** (major, segment 2): The standalone description drops «Bitcoin» and leaves «frenos» and «fechas tardías» without a referent. The English identifies Bitcoin’s two-week periods and refers to the pace of block arrivals and the times recorded on blocks.  
  Proposed fix: En 235 períodos de dos semanas de Bitcoin (2009-2026), no encontramos, en promedio, ni una desaceleración relevante en la llegada de los bloques ni un retraso relevante en las horas registradas en ellos.
- **F14** (critical, segment 2): «No se descartan» says small or isolated effects are not being ruled out; «can't be ruled out» says the evidence does not allow them to be ruled out.  
  Proposed fix: No se pueden descartar efectos pequeños o aislados.
- **F15** (major, segment 15): «Ajustado con una comprobación» leaves it unclear what was adjusted and makes the check sound like the instrument of adjustment. The English says the comparison with what earlier days suggested takes the mid-period check into account.  
  Proposed fix: En promedio, en los períodos que probamos, los bloques llegaron el último día de cada período de dos semanas solo un 1.6 % más despacio de lo que cabía esperar a partir de los días anteriores, tras ajustar la comparación para tener en cuenta la comprobación de mitad del período. Una desaceleración del 5 % habría sido relevante.
- **F16** (major, segment 27): In standalone alt text, «los bloques […] fueron […] más lentos» can be read as slower block processing rather than slower block arrivals, and «una idea de tamaño» can be read as referring to block size rather than the size of the differences shown.  
  Proposed fix: En promedio, en los períodos de dos semanas que probamos, los bloques de Bitcoin (lotes de transacciones) llegaron un 1.4 % más despacio de lo habitual el día 14, el más lento de los 14 días. La línea discontinua solo ayuda a apreciar la magnitud de las diferencias.
- **F17** (major, segment 33): In standalone alt text, «los bloques […] fueron […] más lentos» can be read as slower block processing rather than slower block arrivals, and «una idea de tamaño» can be read as referring to block size rather than the size of the differences shown.  
  Proposed fix: En promedio, en los períodos de dos semanas que probamos, los bloques de Bitcoin (lotes de transacciones) llegaron un 1.4 % más despacio de lo habitual el día 14, el más lento de los 14 días. La línea discontinua solo ayuda a apreciar la magnitud de las diferencias.
- **F18** (major, segment 46): «Elevar el último día» leaves out what would rise: the measured value for the last day, not the day itself.  
  Proposed fix: Una desaceleración antes del reajuste tendería a elevar el valor correspondiente al último día, aunque la recta absorbe parte de cualquier subida de ese tipo.
- **F19** (major, segment 48): «El último bloque […] se fechó algo tarde» can mean that the act of assigning the timestamp happened late. The chart title refers to the time recorded on the block being later than expected.  
  Proposed fix: En los períodos de dos semanas que probamos, la hora registrada en el último bloque de Bitcoin fue, en promedio, un poco posterior a la esperada.
- **F20** (major, segment 49): «Segundos de más […] para el bloque» does not identify the quantity measured and can be read as extra time taken to produce the block. The numbers compare its recorded time with its expected time.  
  Proposed fix: Retraso promedio, en segundos, de la hora registrada con respecto a la esperada para el bloque que cierra cada período de dos semanas analizado, por grupo de años
- **F21** (major, segment 50): «El bloque […] se fechó más tarde de lo esperado» can refer to when the act of dating the block took place. The bars show how much later than expected the recorded time was.  
  Proposed fix: Gráfico de barras. La hora registrada en el bloque que cierra cada período de dos semanas fue, en promedio, posterior a la esperada: 35 segundos hasta 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 y 131 de 2022 a 2026 (años aproximados). Una línea discontinua en 600 segundos indica qué retraso se consideraría relevante.
- **F22** (major, segment 61): «El bloque […] se fechó más tarde de lo esperado» can refer to when the act of dating the block took place. The bars show how much later than expected the recorded time was.  
  Proposed fix: Gráfico de barras. La hora registrada en el bloque que cierra cada período de dos semanas fue, en promedio, posterior a la esperada: 35 segundos hasta 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 y 131 de 2022 a 2026 (años aproximados). Una línea discontinua en 600 segundos indica qué retraso se consideraría relevante.
- **F23** (critical, segment 72): In «de la mitad probada; no se probó por separado», the omitted subject can be read as «la mitad». The limitation is that the individual stretches of years were not separately tested.  
  Proposed fix: Cada columna muestra el promedio de un tramo de años en la mitad de los datos usada para la prueba. No se hicieron pruebas por separado para esos tramos, y la otra mitad dio cifras distintas (−12 segundos para 2022–26).
- **F24** (major, segment 211): «Las estimaciones por era tienen mucha variabilidad» can be read as saying that estimates vary substantially from one era to the next. «Single eras are noisy» is a warning about the precision of estimates for individual eras.  
  Proposed fix: Las estimaciones de cada era por separado son imprecisas por el ruido estadístico.
- **F25** (critical, segment 284): In «ninguna desaceleración […] ni un desplazamiento […] económicamente significativo», the singular masculine qualifier attaches to «desplazamiento», leaving an unqualified claim of no slowdown. The English applies economic relevance to both effects. The sentence also omits that the network-wide averages are timing measures and adds «más tardías» to «timestamp push», which the reviewed text renders as «desplazamiento de las horas registradas».  
  Proposed fix: En los 235 períodos que probamos, los tiempos de los bloques, promediados para toda la red, no mostraron una desaceleración económicamente relevante en la llegada de los bloques ni un desplazamiento económicamente relevante de las horas registradas.
- **F26** (major, segment 286): «Desplazamiento hacia horas registradas más tardías» explicitly limits the statement to shifts towards later times. This English sentence does not specify a direction for «timestamp push», and the reviewed passage uses «desplazamiento de las horas registradas» for the same term.  
  Proposed fix: En toda la red, en promedio, este estudio no encontró ninguna desaceleración en la llegada de los bloques ni ningún desplazamiento de las horas registradas que fueran lo bastante grandes como para importar.

## Minimal-diff review, 2027-01-01

Segments [296, 297] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Sí. Los segmentos 296 y 297 son suficientemente fieles para publicarse como traducción etiquetada. No requieren correcciones críticas ni mayores.

None.

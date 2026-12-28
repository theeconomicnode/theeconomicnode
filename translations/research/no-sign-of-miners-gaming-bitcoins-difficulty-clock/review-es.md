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

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The description loses essential context and weakens a limitation, and several passages blur the distinction between how slowly blocks arrived and how late the times recorded on them were.

- **F13** (critical, segment 2): «En 235 periodos de dos semanas» omits Bitcoin, so the description does not name its subject when reused on its own. «Frenos» can suggest deliberate braking rather than a measured slowdown, and «fechas tardías» drops the reference to the times recorded on blocks.  
  Proposed fix: En 235 periodos de dos semanas de Bitcoin, de 2009 a 2026, no encontramos, en promedio, una desaceleración en la llegada de los bloques ni un retraso en las horas registradas en ellos lo bastante grandes como para importar.
- **F14** (critical, segment 2): «No se descartan» says small or isolated effects have not been ruled out; the English says they cannot be ruled out.  
  Proposed fix: No se pueden descartar efectos pequeños o aislados.
- **F15** (major, segment 15): «El último día [...] fue [...] más lento [...], ajustado» leaves «ajustado» attached to the day rather than to the comparison. It also leaves unclear what was slower: the arrival of blocks, not the day itself.  
  Proposed fix: En los periodos que analizamos, los bloques del último día de cada periodo de dos semanas llegaron, en promedio, solo un 1.6 % más despacio de lo que indicaban los días anteriores, tras ajustar la comparación para tener en cuenta una comprobación a mitad del periodo. Un 5 % habría importado.
- **F16** (major, segment 27): In standalone alt text, «los bloques [...] fueron [...] más lentos» can be read as slower processing of the batches of transactions, rather than slower arrival of blocks. «Una idea de tamaño» leaves it unclear what the dashed line helps the reader gauge.  
  Proposed fix: En los periodos de dos semanas que analizamos, los bloques de Bitcoin (lotes de transacciones) llegaron, en promedio, un 1.4 % más despacio de lo habitual el día 14, el más lento de los 14 días. La línea discontinua solo sirve para dar una idea de la magnitud de la diferencia.
- **F17** (major, segment 33): In standalone alt text, «los bloques [...] fueron [...] más lentos» can be read as slower processing of the batches of transactions, rather than slower arrival of blocks. «Una idea de tamaño» leaves it unclear what the dashed line helps the reader gauge.  
  Proposed fix: En los periodos de dos semanas que analizamos, los bloques de Bitcoin (lotes de transacciones) llegaron, en promedio, un 1.4 % más despacio de lo habitual el día 14, el más lento de los 14 días. La línea discontinua solo sirve para dar una idea de la magnitud de la diferencia.
- **F18** (major, segment 46): «Tendería a elevar el último día» does not say that the value plotted for the last day would rise; it makes the day itself the thing being raised.  
  Proposed fix: Una desaceleración antes del reajuste tendería a elevar el valor del último día en ese perfil, aunque la recta absorbe parte de cualquier aumento de ese tipo.
- **F19** (major, segment 48): «Se fechó algo tarde» can mean the act of dating the block took place late. The standalone title is about the time recorded on the block being later than expected.  
  Proposed fix: En los periodos de dos semanas analizados, la hora registrada en el último bloque de Bitcoin fue, en promedio, ligeramente posterior a la esperada
- **F20** (major, segment 49): «Segundos de más [...] para el bloque» can be read as extra time the block took, rather than how late its recorded time was. «El bloque que cierra cada dos semanas» also reads as though the same block closes something every two weeks.  
  Proposed fix: Retraso promedio, en segundos, de la hora registrada respecto de la esperada para el bloque que cierra cada periodo de dos semanas, por grupo de años, en los periodos analizados
- **F21** (major, segment 50): «El bloque que cierra cada dos semanas se fechó más tarde» can suggest a recurring action by the same block and a delay in dating it. The chart compares recorded and expected times for the block that closes each period.  
  Proposed fix: Gráfico de barras. La hora registrada en el bloque que cierra cada periodo de dos semanas fue, en promedio, posterior a la esperada: 35 segundos hasta 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 y 131 de 2022 a 2026 (años aproximados). Una línea discontinua en 600 segundos muestra qué diferencia importaría.
- **F22** (major, segment 61): «El bloque que cierra cada dos semanas se fechó más tarde» can suggest a recurring action by the same block and a delay in dating it. The chart compares recorded and expected times for the block that closes each period.  
  Proposed fix: Gráfico de barras. La hora registrada en el bloque que cierra cada periodo de dos semanas fue, en promedio, posterior a la esperada: 35 segundos hasta 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 y 131 de 2022 a 2026 (años aproximados). Una línea discontinua en 600 segundos muestra qué diferencia importaría.
- **F23** (major, segment 72): «Las horas registradas cercanas» can be read as timestamps selected because their clock readings are similar, rather than times recorded on nearby blocks.  
  Proposed fix: «Más tarde de lo esperado» se mide tomando como referencia las horas registradas en bloques cercanos, no la hora real.
- **F24** (critical, segment 211): «El exceso promedio de duración del último día [...] correspondió a una desaceleración del 5.1 %» can make the figure refer to how long the day itself lasted. The figure is the average slowdown relative to what was expected for blocks on the last day.  
  Proposed fix: En la mitad de los datos analizada, los bloques del último día llegaron, en promedio, un 5.1 % más despacio de lo esperado (49 periodos).

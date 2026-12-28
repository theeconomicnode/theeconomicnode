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

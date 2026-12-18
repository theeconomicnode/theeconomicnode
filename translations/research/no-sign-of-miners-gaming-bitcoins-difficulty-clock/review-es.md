# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4dfed63a863179b1d9a6f463a881220f1b72027c6a3007dff72dc9249f4c46da`; 26912 tokens in, 11317 out; about $0.08.

## Verdict

Only after the fixes below. The translation repeatedly makes thresholds of practical importance sound like tests of statistical significance. It also changes the scope of several claims, obscures some methodological limitations, and misstates what a few figures and time references describe.

## Findings

- **F1** (major, segment 1): “El reajuste” omits both Bitcoin and mining, leaving the title without a clear subject. “Que actúen” also omits what the miners would be acting on.  
  Proposed fix: El reajuste de la dificultad de minado de Bitcoin tienta a los mineros. No hay indicios de que cedan a esa tentación
- **F2** (critical, segment 2): “Los mineros” omits Bitcoin; “adelanten” narrows “move” to one direction; and “el reajuste” omits “next.” “No se descartan” does not explicitly preserve the limitation that small or isolated effects cannot be ruled out.  
  Proposed fix: No hay evidencia de que los mineros de Bitcoin reduzcan el ritmo de minado o alteren el reloj para facilitar el próximo reajuste de dificultad, de 2009 a 2026; no se pueden descartar efectos pequeños o aislados.
- **F3** (major, segment 4): “El reajuste de Bitcoin” does not say that this is a mining reset.  
  Proposed fix: El reajuste de la dificultad de minado de Bitcoin tienta a los mineros. No hay indicios de que cedan a esa tentación
- **F4** (critical, segment 8): “De forma significativa” can be read as a claim about statistical significance. “Meaningfully” refers to the size of the slowdown.  
  Proposed fix: <b>En 235 períodos de dos semanas desde 2009, no encontramos indicios de que los mineros lo hicieran en conjunto: antes de los reajustes no hubo una desaceleración de magnitud relevante en la llegada de bloques, y las horas registradas apenas se adelantaron.</b>
- **F5** (critical, segment 11): “Desaceleración significativa” can imply statistical significance rather than practical importance, and “un 1.6 %” drops “about.”  
  Proposed fix: <b>Sin desaceleración de magnitud relevante antes del reajuste:</b> en 235 períodos de dos semanas (uno de cada dos, de diciembre de 2009 a fines de noviembre de 2026), los bloques del último día tardaron en llegar alrededor de un 1.6 % más de lo que indicaba la tendencia. Habíamos fijado de antemano un 5 % como la desaceleración mínima que importaría.
- **F6** (critical, segment 12): “Ningún adelanto significativo” can mean no statistically significant shift, although the paragraph reports a measurable shift below the threshold of practical importance.  
  Proposed fix: <b>Sin adelanto del reloj de magnitud relevante:</b>
- **F7** (major, segment 24): “El último día de un período tardaría más” reads as if the day itself would take longer to arrive. The comparison is about the time taken by the blocks on that day.  
  Proposed fix: Si muchos mineros redujeran el ritmo, los bloques del último día del período tardarían más en llegar que los de los días anteriores.
- **F8** (critical, segment 26): “No prueba si es posible” can mean the study does not prove whether the attack is possible. The English excludes that question from what was tested.  
  Proposed fix: Este estudio no evalúa si unos mineros que controlen la mayor parte de la potencia de cálculo podrían llevar a cabo un ataque de time-warp.
- **F9** (critical, segment 30): “Efecto mínimo significativo” can make the chart's 100 % line sound like a statistical significance cutoff rather than a threshold of practical importance.  
  Proposed fix: Gráfico de puntos e intervalos, cada estimación como proporción del efecto mínimo de relevancia práctica.
- **F10** (critical, segment 31): “Efecto mínimo significativo” mislabels the 100 % line as a possible statistical significance cutoff.  
  Proposed fix: 100 % = efecto mínimo de relevancia práctica
- **F11** (critical, segment 36): “Efecto mínimo significativo” can make the chart's 100 % line sound like a statistical significance cutoff rather than a threshold of practical importance.  
  Proposed fix: Gráfico de puntos e intervalos, cada estimación como proporción del efecto mínimo de relevancia práctica.
- **F12** (critical, segment 37): “Efecto mínimo significativo” mislabels the 100 % line as a possible statistical significance cutoff.  
  Proposed fix: 100 % = efecto mínimo de relevancia práctica
- **F13** (critical, segment 48): “Efecto mínimo significativo” makes the denominator liable to be read as a statistical detection threshold rather than the smallest effect that would matter.  
  Proposed fix: Proporción del efecto mínimo de relevancia práctica
- **F14** (critical, segment 62): “Ninguna desaceleración significativa” can be read as a statistical null finding. The heading is about the magnitude of the slowdown.  
  Proposed fix: Sin desaceleración de magnitud relevante antes del reajuste
- **F15** (critical, segment 64): “A menos de un 1.5 %” turns an approximate band into a strict bound.  
  Proposed fix: Día por día, el perfil de las dos semanas es casi plano: todos los días quedan dentro de una banda de aproximadamente un 1.5 % a cada lado de la tendencia del período.
- **F16** (critical, segment 65): “Ninguna desaceleración significativa” can be read as a statistical null finding rather than a finding about the magnitude of the slowdown.  
  Proposed fix: Sin desaceleración de magnitud relevante antes del reajuste
- **F17** (critical, segment 67): “Llegó cada uno de los 14 días” makes the percentages describe when the days arrived. They describe how fast or slowly blocks arrived on each day.  
  Proposed fix: Gráfico de líneas que muestra cuánto más rápido o más lento llegaron los bloques en cada uno de los 14 días de un período de dificultad respecto de la tendencia del período, en promedio a lo largo de 235 períodos: día 1 +1.2 %, día 2 -0.3 %, día 3 -0.1 %, día 4 +1.0 %, día 5 -0.4 %, día 6 -0.7 %, día 7 -0.6 %, día 8 -0.4 %, día 9 -0.5 %, día 10 +0.0 %, día 11 -0.1 %, día 12 +0.1 %, día 13 -0.3 %, día 14 +1.4 %. Una línea discontinua marca una desaceleración del 5 %.
- **F18** (critical, segment 73): “Llegó cada uno de los 14 días” makes the percentages describe when the days arrived. They describe how fast or slowly blocks arrived on each day.  
  Proposed fix: Gráfico de líneas que muestra cuánto más rápido o más lento llegaron los bloques en cada uno de los 14 días de un período de dificultad respecto de la tendencia del período, en promedio a lo largo de 235 períodos: día 1 +1.2 %, día 2 -0.3 %, día 3 -0.1 %, día 4 +1.0 %, día 5 -0.4 %, día 6 -0.7 %, día 7 -0.6 %, día 8 -0.4 %, día 9 -0.5 %, día 10 +0.0 %, día 11 -0.1 %, día 12 +0.1 %, día 13 -0.3 %, día 14 +1.4 %. Una línea discontinua marca una desaceleración del 5 %.
- **F19** (critical, segment 79): “Tiene en cuenta que la potencia de cálculo crece” asserts that computing power grows during the period. The English says the fitted line allows for such growth.  
  Proposed fix: (lo que permite tener en cuenta un posible aumento de la potencia de cálculo durante el período)
- **F20** (major, segment 79): “Se compara con la tendencia de los cinco días anteriores, menos la misma medida” can make the second subtraction sound like an adjustment to the trend itself rather than to the result of the comparison.  
  Proposed fix: en la prueba, primero se calcula cuánto más tardó el último día respecto de la tendencia de los cinco días anteriores y luego se resta la misma medida tomada a mitad del período (+1.6 %).
- **F21** (major, segment 85): “Demasiado constante” can imply that the size of the shift was nearly constant across periods. The claim is that the pattern is too consistent to attribute to chance.  
  Proposed fix: El patrón es demasiado consistente para atribuirlo al azar.
- **F22** (critical, segment 90): “Adelanto mínimo significativo” can make 600 seconds sound like the smallest statistically significant shift. It is the threshold of practical importance.  
  Proposed fix: 600 segundos = adelanto mínimo de relevancia práctica
- **F23** (critical, segment 101): “Adelanto mínimo significativo” can make 600 seconds sound like the smallest statistically significant shift. It is the threshold of practical importance.  
  Proposed fix: 600 segundos = adelanto mínimo de relevancia práctica
- **F24** (critical, segment 111): “La mitad anterior” suggests a chronologically earlier half of the data. The two halves are interleaved; the reference is to the half explored first.  
  Proposed fix: Las eras se describieron de antemano, pero no se sometieron a pruebas por separado, y las cifras por era de la mitad explorada primero fueron distintas.
- **F25** (critical, segment 120): “A menos de un 2 %” excludes the boundary. “Within 2%” does not.  
  Proposed fix: El último día antes del reajuste se apartó de su tendencia, en promedio, no más de un 2 % en ambas mitades de los datos (−0.8 % en una, +1.6 % en la otra).
- **F26** (major, segment 123): “Sea alguien cambiando un reloj,” “hacia el último bloque” and “al salir de él” obscure the distinction between a clock change and what the measure can pick up from the two adjacent block intervals.  
  Proposed fix: El pequeño desplazamiento del sello de tiempo tampoco implica necesariamente que alguien haya cambiado un reloj. Un intervalo más largo entre el penúltimo bloque y el último, o uno más corto entre el último y el primero del período siguiente, aumenta el valor de la medida. El software de minería o las convenciones de los pools en el cambio de período podrían dar lugar a cualquiera de los dos casos.
- **F27** (critical, segment 128): “Coordinación sistemática y significativa” can suggest that the study tested the statistical significance of coordination itself. The evidence is against systematic coordination of a magnitude that would matter.  
  Proposed fix: Los resultados aportan evidencia en contra de una coordinación sistemática de magnitud relevante en torno al reloj de dificultad.
- **F28** (major, segment 132): “Apagones estacionales” means seasonal power outages. “Seasonal shutdowns” refers to operations shutting down, which is distinct from the outages already listed.  
  Proposed fix: Las caídas de precio, las interrupciones y las paradas estacionales de la actividad minera añaden ruido a todos los días de un período, incluido el último.
- **F29** (critical, segment 136): “El tiempo era la causa” and “moldean el tiempo” obscure that the subject is block timing. “Ninguna señal significativa” can also turn the practical finding into a claim about statistical significance.  
  Proposed fix: Allí, los tiempos de los bloques eran la causa. Aquí, la pregunta era si los propios mineros influyen en esos tiempos. En promedio, no encontramos indicios de que lo hagan en una medida relevante.
- **F30** (critical, segment 139): “Bisemanal” is liable to be read as twice a week. The reset is once every two weeks.  
  Proposed fix: ¿Los pools de minería individuales ajustan de forma distinta cuándo minan sus bloques o qué sellos de tiempo les asignan en torno al reajuste que ocurre cada dos semanas, de maneras que el promedio de toda la red oculta?
- **F31** (critical, segment 145): “No necesariamente” says that it would not always pay. “Not obviously” says that it is not clear that it would pay.  
  Proposed fix: No está claro que compense.
- **F32** (major, segment 145): “Los mineros que apagan [...] mientras están apagados” makes the miners, rather than their machines, the things that are switched off.  
  Proposed fix: Los mineros que apagan sus máquinas renuncian a sus propios bloques mientras estas permanecen apagadas, y la mayor parte de la ganancia va a todos los demás.
- **F33** (critical, segment 147): “Este estudio no lo prueba” can mean that the study did not prove the attack or its effect, rather than that it did not test the attack. “Ningún adelanto promedio significativo” can incorrectly imply a lack of statistical significance.  
  Proposed fix: No. La corrección está dirigida al ataque de time-warp por parte de mineros con la mayor parte de la potencia de cálculo, que podría hacer bajar la dificultad a lo largo de muchos períodos; este estudio no evalúa ese ataque. Observamos el comportamiento ordinario a lo largo de la historia de Bitcoin y no encontramos un adelanto promedio de magnitud relevante.
- **F34** (critical, segment 152): “Que ningún estudio ha probado todavía” can mean that no study has proved the connections. The disclosure is that no study has tested them.  
  Proposed fix: Vínculos entre este resultado y nuestros estudios anteriores que ningún estudio ha puesto a prueba todavía.
- **F35** (major, segment 158): “Se vuelve a ejecutar [...] cada hallazgo” makes the finding itself sound like something executable. It is the analysis behind the finding that is rerun.  
  Proposed fix: <a href="/methods/">Nuestros métodos: cómo se pone a prueba cada hallazgo, cómo se repite el análisis y cómo se revisa el hallazgo.</a>
- **F36** (critical, segment 168): “Bloques hasta 977 759, 27 de noviembre de 2026, cerrado por el bloque 977 760” leaves “cerrado” without a clear referent. Block 977 760 closes the last confirmation period; it does not close block 977 759.  
  Proposed fix: períodos pares 16 a 484 para confirmación (235; hasta el bloque 977 759, del 27 de noviembre de 2026; el bloque 977 760 cierra el último período de confirmación)
- **F37** (major, segment 168): “Una recta ajustada a las ventanas 9 a 13 en la ventana 14” obscures which windows are used for the fit and where the fitted line is evaluated.  
  Proposed fix: exceso final = el logaritmo natural de la duración de la última ventana menos el valor, en la ventana 14, de la recta ajustada a las ventanas 9 a 13
- **F38** (major, segment 173): “La misma cifra” suggests the same numerical value, but the confirmation estimates differ. What is the same is the detection-capability measure.  
  Proposed fix: El análisis congelado informa también esa misma medida de capacidad de detección, calculada a partir de la dispersión de la propia mitad de confirmación: 3.4 % (0.033 en logaritmos) y 80 s.
- **F39** (major, segment 174): “Pruebas [...] decididas por separado” can refer to choosing the tests separately. In this passage on decision rules, it is the decision on each test that is made separately.  
  Proposed fix: <b>Dos pruebas,</b> con una decisión por separado para cada una; no se declaró ni se aplicó ninguna corrección por pruebas múltiples.
- **F40** (critical, segment 176): “Razón logarítmica” leaves it unclear whether H1 is the logarithm of a ratio or a ratio involving logarithms. “Porcentaje de tiempo” can mean a share of total time rather than a relative difference in duration.  
  Proposed fix: <b>Unidades:</b> H1 es el logaritmo de una razón (la página lo convierte en una diferencia porcentual de duración: el límite superior de 0.0386 equivale a un 3.94 %); H2 está en segundos.
- **F41** (major, segment 178): “Una clasificación ordena los resultados” can imply ranking them. This claim type assigns results to categories under rules fixed in advance.  
  Proposed fix: una clasificación asigna los resultados a categorías según reglas fijadas de antemano
- **F42** (major, segment 182): “Comportamiento compensatorio” can imply that pools deliberately compensate for one another. The English leaves intent open: their actions could offset one another in the aggregate.  
  Proposed fix: Sigue sin resolverse si efectos menores o aislados quedan ocultos porque las acciones de distintos pools se contrarrestan.
- **F43** (critical, segment 184): “Un sello de tiempo escrito más tarde que la hora real” can refer to when the timestamp was written. The definition concerns whether the time recorded in it is later than the actual time.  
  Proposed fix: de modo que, si la hora consignada en el sello de tiempo es posterior a la hora real, la medida aumenta.
- **F44** (critical, segment 188): “Hasta las 21:29” presents 21:29 as the time exploration continued until. “By 21:29” gives the latest time by which that step had occurred.  
  Proposed fix: <b>14 de diciembre, a más tardar a las 21:29:</b> exploración solo en la mitad impar, con el borrador del script de análisis (se informa más abajo).
- **F45** (major, segment 191): “Compuerta” obscures that this is a verification step before execution, and “antes de escribir resultados” narrows the claim from no written output to no written results.  
  Proposed fix: <b>15 de diciembre, 00:24:28:</b> primer intento de ejecución sobre la mitad par, mediante un control que verifica primero la atestación; se detuvo antes de escribir ningún dato de salida (faltaba la carpeta de salida).
- **F46** (major, segment 192): “El único resultado de confirmación registrado” can be read as one statistical result. “The only recorded confirmation output” refers to the output of the run, which contains multiple results.  
  Proposed fix: Esta es la única salida registrada de la ejecución de confirmación.
- **F47** (critical, segment 238): “Rangos de altura en 225 000, 500 000 y 700 000” fails to identify those values as boundaries. “El exceso promedio [...] fue un 5.1 % más lento” also makes the excess itself sound slower, rather than expressing the excess as a slowdown.  
  Proposed fix: <b>Una era por encima del 5 % en la medida H1:</b> de 2018 a 2021 (bloques 500 000 a 699 999; las eras se delimitan por las alturas de bloque 225 000, 500 000 y 700 000), el exceso promedio del último día en la mitad sometida a prueba correspondió a una desaceleración del 5.1 % (49 períodos).
- **F48** (major, segment 240): “Las convenciones de los pools o de las plantillas de bloque” drops “timing,” leaving it unclear which conventions could affect the measure.  
  Proposed fix: como también podrían aumentarla los cambios en la potencia de cálculo al pasar de un período al siguiente, las convenciones de temporización de los pools o de las plantillas de bloque, o los errores en cualquiera de los dos sellos de tiempo vecinos.
- **F49** (major, segment 242): “Antes de escribir cualquier resultado” and “reproduce exactamente el resultado” narrow claims about the run output to claims about analytical results.  
  Proposed fix: Use «se detuvo antes de escribir ningún dato de salida» and «El código es determinista: volver a ejecutarlo sobre la tabla de bloques publicada reproduce exactamente la salida de la ejecución».
- **F50** (critical, segment 245): “No encuentran ninguno en las condiciones de 2026 y solo después de varios halvings más” leaves the second clause without a verb and can attach it to the negative. The model finds gaps only after several more halvings.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç y Akar</a> modelan cuándo aparecerían huecos de minería dependientes de las comisiones: no encuentran ninguno en las condiciones de 2026 y solo los encuentran después de varios halvings más.
- **F51** (critical, segment 246): “No encontramos ninguna prueba de ralentización” can mean that earlier work found no evidence of a slowdown. The claim is that the authors found no earlier test using chain data. “Efectos mínimos significativos” also makes the thresholds sound statistical rather than practical.  
  Proposed fix: En los trabajos que revisamos, no encontramos ninguna prueba que evaluara, con datos de la cadena, si los bloques llegaban más despacio o se adelantaban los sellos de tiempo en los reajustes de dificultad de Bitcoin. Este estudio aporta una prueba que abarca todos los reajustes elegibles del 30 de diciembre de 2009 al 12 de diciembre de 2026, con los efectos mínimos de relevancia práctica fijados de antemano.
- **F52** (major, segment 251): “Los períodos impares exploran, los pares confirman” obscures that these are the purposes assigned to the two halves. In particular, “confirman” can sound like a statement that the even periods confirmed the hypotheses.  
  Proposed fix: División en mitades antes de examinar los datos (períodos impares para la exploración y pares para la confirmación)

## Could not verify

- Whether the link text in segment 157 is the linked note's official English title or descriptive navigation text. If it is the title, the glossary requires keeping the English and adding the Spanish in brackets.

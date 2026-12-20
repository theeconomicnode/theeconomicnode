# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `900f755dac2ac19de9e26cedc46ea30fa305ea8cb5d26cfbe403cadaf3d83dd1`; 30532 tokens in, 7858 out; about $0.07.

## Verdict

Only after the fixes below. The translation drops key context from the search title and description, obscures what a chart measures, and introduces ambiguities about the study’s statistical conclusions and limitations.

## Findings

- **F1** (major, segment 1): “El reajuste” omits both Bitcoin and what is being reset. The search title does not identify its subject when read on its own.  
  Proposed fix: El reajuste de dificultad de Bitcoin tienta a los mineros. No hay señal de que actúen en consecuencia
- **F2** (critical, segment 2): “Los mineros” drops Bitcoin, “el reajuste” drops “next,” and “adelanten” narrows “move” to one direction. “No se descartan” also leaves out the explicit limit that small or isolated effects cannot be ruled out.  
  Proposed fix: No hay evidencia de que los mineros de Bitcoin reduzcan su actividad o alteren el reloj para facilitar el siguiente reajuste de dificultad entre 2009 y 2026; no se pueden descartar efectos pequeños o aislados.
- **F3** (major, segment 5): “Según cuánto tardaron las dos semanas anteriores” reads as though the rule measures how long two calendar weeks lasted. “Si los bloques llegaron lentos” then puts the condition in the past instead of explaining how the rule would work in a hypothetical case.  
  Proposed fix: Más o menos cada dos semanas, Bitcoin hace ese trabajo más fácil o más difícil, según cuánto tardaron en llegar los bloques del período anterior. Así, si los bloques tardaran más en llegar antes de un reajuste, después sería más fácil minar para todos.
- **F4** (major, segment 12): “Nuestra estimación de dónde habría estado de otro modo” reads like a reference to a location and obscures the comparison behind the 74 seconds: the recorded time versus the time estimated in the absence of the shift.  
  Proposed fix: El último sello de tiempo del período marcó, en promedio, una hora 74 segundos posterior a la que estimamos que habría marcado sin ese desplazamiento, cerca de una octava parte de los 600 segundos que se considerarían relevantes.
- **F5** (major, segment 35): “Adelantado” asserts a forward shift, but the estimate is −48 s. The label needs to name a measure that can have either sign.  
  Proposed fix: <tspan font-weight="650">Desplazamiento del último sello de tiempo, mitad de exploración:</tspan> −48 s (−103 a +5 s)
- **F6** (major, segment 41): “Adelantado” asserts a forward shift, but the estimate is −48 s. The label needs to name a measure that can have either sign.  
  Proposed fix: <tspan font-weight="650">Desplazamiento del último sello de tiempo, mitad de exploración:</tspan> −48 s (−103 a +5 s)
- **F7** (major, segment 58): “Último sello de tiempo adelantado” labels the exploration result as an advance rather than identifying the signed shift being measured.  
  Proposed fix: Desplazamiento del último sello de tiempo (segundos)
- **F8** (critical, segment 67): “Llegó cada uno de los 14 días” makes the days themselves the things that arrived faster or slower. The percentages refer to how long the blocks took to arrive on each day.  
  Proposed fix: Replace the opening through the colon before “día 1” with “Reajustes de dificultad de Bitcoin: gráfico de líneas que muestra cuánto más o menos tardaron en llegar los bloques en cada uno de los 14 días de un período de dificultad respecto de la tendencia de ese período, en promedio para 235 períodos:”. Replace the last sentence with “Una línea discontinua marca el nivel en que los bloques tardarían un 5 % más en llegar que lo indicado por la tendencia.”
- **F9** (critical, segment 73): “Llegó cada uno de los 14 días” makes the days themselves the things that arrived faster or slower. The percentages refer to how long the blocks took to arrive on each day.  
  Proposed fix: Replace the opening through the colon before “día 1” with “Reajustes de dificultad de Bitcoin: gráfico de líneas que muestra cuánto más o menos tardaron en llegar los bloques en cada uno de los 14 días de un período de dificultad respecto de la tendencia de ese período, en promedio para 235 períodos:”. Replace the last sentence with “Una línea discontinua marca el nivel en que los bloques tardarían un 5 % más en llegar que lo indicado por la tendencia.”
- **F10** (major, segment 139): “Los tiempos de sus bloques o de sus sellos de tiempo” obscures the distinction between when pools produce blocks and what times they record in those blocks.  
  Proposed fix: ¿Hay grupos de minería que, en torno al reajuste de dificultad de Bitcoin que ocurre cada dos semanas, eligen de manera distinta cuándo producir sus bloques o qué hora registrar en ellos, sin que el promedio de toda la red muestre esas diferencias?
- **F11** (critical, segment 143): “Ninguna señal significativa” can be read as a claim of statistical nonsignificance. The English says there was no sign of collective restraint on a meaningful scale, not that a statistical significance test failed.  
  Proposed fix: A lo largo de diecisiete años, no encontramos indicios de que, en promedio, los mineros de Bitcoin redujeran su actividad en conjunto en una magnitud relevante.
- **F12** (critical, segment 167): “Acotada a ¼–4” can attach to “duración del período” rather than to the ratio. Later, “la acotación a ¼–4 no se aplicó” can imply the rule was not enforced on the confirmation half, when the English says the rule was in place but did not change any confirmation ratio.  
  Proposed fix: Replace the first parenthetical with “(1 209 600 s ÷ duración del período; la razón resultante se acota a ¼–4)”. Replace the later clause with “los límites de ¼–4 no modificaron la razón en ningún período de confirmación (sí en uno de exploración)”.
- **F13** (major, segment 181): “Un comportamiento compensatorio de pools individuales” can suggest deliberate compensation by individual pools. The unresolved possibility is that actions by different pools cancel one another out, whether or not anyone intends that.  
  Proposed fix: Queda sin resolver si las acciones de distintos grupos de minería se contrarrestan entre sí y ocultan efectos más pequeños o aislados.

## Could not verify

- The rendered charts and which charts are marked page-only were not provided. The review covers the supplied chart wording, not its placement or how it appears in an embed.

# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8304f7250e2c77037a46dcc1fb5025534971c1023b9002d18cfafcea19112af7`; 27114 tokens in, 8455 out; about $0.07.

## Verdict

Only after the fixes below. The title and description lose important context, and several passages need correction to make clear what was measured, what was ruled out, and how the analysis was run.

## Findings

- **F1** (major, segment 1): «El reajuste» drops both Bitcoin and mining. «Sin señal de que actúen» also omits that the miners would be acting on this particular incentive.  
  Proposed fix: El reajuste de dificultad de la minería de Bitcoin tienta a los mineros. No hay señales de que actúen en consecuencia
- **F2** (critical, segment 2): «Los mineros» omits Bitcoin; «adelanten el reloj» narrows “move the clock” to one direction; and «facilitar el reajuste de dificultad» makes the reset itself sound easier and drops “next.” «No se descartan» also loses the explicit limitation that small or isolated effects cannot be ruled out.  
  Proposed fix: De 2009 a 2026, no se encontró evidencia de que los mineros de Bitcoin redujeran el ritmo de minado o alteraran el reloj para obtener una dificultad menor en el siguiente reajuste; no pueden descartarse efectos pequeños o aislados.
- **F3** (major, segment 5): «Según cuánto tardaron las dos semanas anteriores» sounds as though two calendar weeks took a variable amount of time. The reference is to the actual duration of the preceding mining period, which is only nominally two weeks.  
  Proposed fix: Más o menos cada dos semanas, Bitcoin hace ese trabajo más fácil o más difícil, según cuánto haya durado realmente el período anterior.
- **F4** (major, segment 12): «Nuestra estimación de dónde habría estado de otro modo» obscures the reference for the 74 seconds: the estimated timestamp without the shift.  
  Proposed fix: El último sello de tiempo del período fue, en promedio, 74 segundos posterior a la hora que estimamos que habría marcado sin ese desplazamiento.
- **F5** (major, segment 26): «Mantener las fechas bajas» is an opaque calque. “Low” refers to the values of the recorded timestamps, not to a category of dates.  
  Proposed fix: mantener bajos los valores de los sellos de tiempo durante el período
- **F6** (major, segment 27): «Datos de prueba» can be read as dummy or sample data. Here the English refers to the actual data used to run the tests after the thresholds were set.  
  Proposed fix: Antes de examinar los datos con los que haríamos las pruebas, fijamos un umbral para cada palanca: el efecto mínimo que importaría.
- **F7** (critical, segment 42): «Una prueba queda “descartada”» can mean that the test itself was rejected or excluded. The English uses “ruled out” as a result label tied to the interval and the effect threshold.  
  Proposed fix: La prueba recibe la clasificación «descartada» cuando todo su intervalo queda a la izquierda del umbral.
- **F8** (critical, segment 63): «Los bloques no se desaceleraron antes de los reajustes ni cerca del umbral» can be read as denying any slowdown. The negation in the English applies to a slowdown anywhere near the threshold, not to a slowdown of any size.  
  Proposed fix: Antes de los reajustes, el ritmo de llegada de los bloques no disminuyó en una magnitud ni siquiera cercana al umbral.
- **F9** (major, segment 123): «En el límite» does not identify the boundary and can be mistaken for a numerical limit. The alternative explanation concerns what happens at the transition between difficulty periods.  
  Proposed fix: y el software de minería o las convenciones de los pools en la transición entre períodos podrían producir cualquiera de los dos.
- **F10** (major, segment 125): «Distinguirlas» has no clear plural antecedent in Spanish. The proposed measurements would help distinguish among the explanations just discussed.  
  Proposed fix: Lo que permitiría distinguir entre estas explicaciones: conteos de bloques y sellos de tiempo por pool en torno a cada reajuste, comparados con los tiempos de llegada de los bloques registrados de forma independiente por otros nodos.
- **F11** (major, segment 132): «Las caídas de precio» broadens “price crashes” to ordinary price drops, changing the stated source of noise.  
  Proposed fix: Los desplomes del precio, las interrupciones y las paradas estacionales de la actividad minera añaden ruido a todos los días de un período, incluido el último.
- **F12** (major, segment 139): «Los tiempos de sus bloques o de sus sellos de tiempo» obscures the distinction between when pools produce blocks and what times they record in those blocks.  
  Proposed fix: ¿Los pools de minería, considerados por separado, ajustan de manera distinta el momento en que producen sus bloques o las horas que consignan en los sellos de tiempo en torno al reajuste de cada dos semanas, de un modo que el promedio de toda la red oculta?
- **F13** (critical, segment 168): «La acotación a ¼–4 no se aplicó» can mean the bounds were not enforced in the confirmation analysis. The English says the bounds were in place but no confirmation-period ratio needed clipping.  
  Proposed fix: En ningún período de confirmación hubo que limitar la razón al intervalo de ¼–4 (sí en uno de exploración).
- **F14** (major, segment 245): «No probaron la frontera del período» and «Probamos directamente la frontera del período, en ambas palancas» make the boundary itself sound like the object of the tests. The distinction is between prior work that did not test what happens at the transition and this study’s tests of both mechanisms there.  
  Proposed fix: Use «no hicieron pruebas centradas en la transición entre períodos ni en los sellos de tiempo» and «Pusimos a prueba directamente ambos mecanismos en la transición entre períodos, abarcando todos los reajustes elegibles del 30 de diciembre de 2009 al 12 de diciembre de 2026 (cada mitad se usó para la función indicada), con umbrales fijados de antemano».
- **F15** (major, segment 246): «Este estudio aporta una, para cada reajuste elegible» can be read as saying that the study ran a separate test for each reset. It describes a test covering the eligible resets.  
  Proposed fix: este estudio aporta una prueba que abarca todos los reajustes elegibles del 30 de diciembre de 2009 al 12 de diciembre de 2026, con los efectos mínimos de relevancia práctica fijados de antemano.

## Could not verify

- Whether the linked wording in segment 157 is the methods note’s formal title or descriptive navigation text. The destination title is not supplied, so it is unclear whether the glossary’s bilingual citation rule applies.

# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4f2036a4ad0f4acbc65bb5c023d4f068a39bbdfb7e3a72ebdd7a28b2585e7be4`; 27761 tokens in, 8070 out; about $0.07.

## Verdict

Only after the fixes below. The Spanish description changes the scope of the finding, and the technical summary blurs the distinction between applying the retarget rule and reaching its limits. Several other passages need clarification before publication as a labelled translation.

## Findings

- **F1** (major, segment 1): “El reajuste” omits both Bitcoin and mining difficulty. As a standalone title, it does not identify what is being reset.  
  Proposed fix: El reajuste de dificultad de Bitcoin tienta a los mineros. No hay señal de que actúen en consecuencia
- **F2** (critical, segment 2): “Los mineros” omits Bitcoin, “adelanten el reloj” narrows the direction-neutral “move the clock,” and “para facilitar el reajuste de dificultad” suggests making the reset itself easier. The English refers to making mining easier through the next reset. “No se descartan” also omits the explicit inability to rule out small or isolated effects.  
  Proposed fix: En los datos de 2009 a 2026 no hay evidencia de que los mineros de Bitcoin redujeran su ritmo o alteraran el reloj para que el siguiente reajuste de dificultad hiciera más fácil minar; no se pueden descartar efectos pequeños o aislados.
- **F3** (major, segment 12): “Nuestra estimación de dónde habría estado de otro modo” obscures the reference for the 74 seconds: the estimated time the final timestamp would otherwise have shown.  
  Proposed fix: el último sello de tiempo del período fue, en promedio, 74 segundos posterior a la hora que estimamos que habría marcado sin ese desplazamiento
- **F4** (major, segment 25): “Fechar el último bloque del período por delante” is an unclear calque. It is the time recorded in the block that is set ahead of the network clock.  
  Proposed fix: Registrar en el último bloque del período una hora posterior a la que marca el reloj de la red hace que el período parezca más largo sin apagar nada.
- **F5** (major, segment 26): “Mantener las fechas bajas” and “fechar solo su último bloque muy por delante” do not clearly describe earlier and later recorded times. “Fechas bajas” is not an idiomatic way to refer to timestamps in Spanish.  
  Proposed fix: usar sellos de tiempo más tempranos durante un período, registrar solo en el último bloque una hora muy adelantada y hacer bajar la dificultad período tras período
- **F6** (major, segment 67): “Cuánto más lento o más rápido llegó cada uno de los 14 días” makes the days themselves the things that arrive. The standalone chart description should identify block arrival timing on each day as the measurement.  
  Proposed fix: Reajustes de dificultad de Bitcoin: gráfico de líneas que muestra, para cada uno de los 14 días de un período de dificultad, cuánto más o menos tardaron en llegar los bloques respecto de la tendencia del período, en promedio para 235 períodos:
- **F7** (major, segment 73): The repeated chart description says “llegó cada uno de los 14 días,” leaving out that the chart compares how long blocks took to arrive on each day.  
  Proposed fix: Reajustes de dificultad de Bitcoin: gráfico de líneas que muestra, para cada uno de los 14 días de un período de dificultad, cuánto más o menos tardaron en llegar los bloques respecto de la tendencia del período, en promedio para 235 períodos:
- **F8** (major, segment 85): “Tenía una fecha 74 segundos posterior” can be read as a difference between calendar dates rather than a comparison of timestamps. “Observación lateral pequeña” also obscures that this is a secondary observation of small magnitude.  
  Proposed fix: En promedio, el sello de tiempo del último bloque del período marcaba una hora 74 segundos posterior a la esperada (lo más probable, entre 18 y 132 segundos). […] Es una observación secundaria de pequeña magnitud, no evidencia de manipulación coordinada.
- **F9** (major, segment 125): “Lo que permitiría distinguirlas” has no clear antecedent in Spanish. The proposed data would distinguish among the explanations raised above.  
  Proposed fix: Lo que permitiría distinguir entre estas explicaciones:
- **F10** (critical, segment 168): “La acotación a ¼–4 no se aplicó en ningún período de confirmación” can mean that the analysis did not apply the clamp rule to those periods. The English says that no confirmation period hit either limit, not that the rule was omitted.  
  Proposed fix: En ningún período de confirmación la razón alcanzó los límites de acotación del intervalo ¼–4 (en uno de exploración sí).
- **F11** (critical, segment 182): “Un comportamiento compensatorio de pools individuales” can imply that pools acted to compensate. The English leaves intent open: different pools’ behavior may have offset each other in the aggregate.  
  Proposed fix: queda sin resolver si las conductas de distintos pools se contrarrestan entre sí y ocultan efectos más pequeños o aislados.
- **F12** (major, segment 246): “Este estudio aporta una, para cada reajuste elegible” reads as one separate test per reset. The English can be read either way in isolation, but the methods describe tests on pooled estimates, not separate tests for individual resets.  
  Proposed fix: este estudio aporta una prueba que abarca todos los reajustes elegibles del 30 de diciembre de 2009 al 12 de diciembre de 2026, con los efectos mínimos de relevancia práctica fijados de antemano.
- **F13** (major, segment 295): “La conclusión en una frase” replaces the glossary term “hallazgo.” “En qué se puso a prueba a los mineros” also suggests that the miners themselves were subjected to a test, rather than that the study tested for a behavior in the aggregate data.  
  Proposed fix: El hallazgo en una frase ahora explicita qué conducta se buscó detectar en los mineros (hacer más fácil la minería del período siguiente), de modo que se entienda correctamente en la página de inicio y en los resultados de búsqueda.
- **F14** (major, segment 302): “Se guardan en archivos públicos independientes” can be read as saving separate public files. The disclosure is that independent public archives preserve copies outside the project’s own site.  
  Proposed fix: En el momento de la publicación, se guardan copias de la página, sus datos y su código en repositorios públicos independientes, para que sigan disponibles aunque este sitio deje de estarlo.

## Could not verify

- Whether the linked wording in segment 157 is the official title of the methods note or navigation copy. If it is the title, the glossary requires the English title followed by the Spanish translation in square brackets.
- Whether the translated chart labels and alternative text match the rendered figures; only the text segments were supplied.

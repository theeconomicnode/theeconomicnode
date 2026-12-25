# Translation review: /es/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `108fc1bef7031ec4d0131c45d3be7c7166e74c3386d9ac5f1028badf7be4cbe3`; 16426 tokens in, 8133 out; about $0.11.

## Verdict

Only after the fixes below. The translation weakens a disclosure about what the studies cannot show, changes a comparison of frequencies into a comparison of how round the amounts were, and drops the period and blurs the comparison in a cited study title.

## Findings

- **F1** (critical, segment 2): «Qué no muestran» says what the studies do not show, not what they cannot show. That weakens the limitation in the standalone description.  
  Proposed fix: ¿Primera vez aquí? Empiece por una pregunta sencilla sobre dinero, como «¿Se gasta o se ahorra el bitcoin?», y vea qué hallaron nuestros estudios y qué no pueden mostrar.
- **F2** (major, segment 7): «Usuarios pequeños» does not clearly convey that «small» describes the scale at which people use Bitcoin.  
  Proposed fix: <a href="#fees">¿Son justas las comisiones para quienes usan Bitcoin a pequeña escala?</a>
- **F3** (major, segment 19): «Se mueven» correctly describes the observation, but the page does not connect it to the technical meaning of «se gastan» before the study summaries use that term. Readers can mistake recorded movements for payments.  
  Proposed fix: After «Eso da indicios, no la respuesta completa.», add: «En estos estudios, decir que una moneda se gastó significa que se movió en la cadena de bloques, no necesariamente que se usó para pagar».
- **F4** (critical, segment 21): «Eran igual de redondas en bitcoin» compares how round the amounts were. The English compares how often the amounts were round in bitcoin with how often they were whole-dollar amounts.  
  Proposed fix: En 2025, las monedas pequeñas de bitcoin (de menos de $100) equivalían con frecuencia a un número entero de dólares, pero sus importes eran redondos en bitcoin con la misma frecuencia.
- **F5** (critical, segment 24): «Las monedas grandes se gastaron más, pero menos en los últimos tiempos» omits 2014–25 and can read as saying that spending itself declined, rather than that the difference between large and small bitcoin coins narrowed.  
  Proposed fix: Replace the bracketed translation with «[En 2014–25, las monedas grandes de bitcoin se gastaron con más frecuencia que las pequeñas, pero la diferencia se ha reducido últimamente]».
- **F6** (critical, segment 25): «Durante doce años» can imply that the difference persisted throughout all twelve years. «Over twelve years» reports a comparison across the period as a whole.  
  Proposed fix: Últimamente la diferencia se ha reducido, pero, al considerar los doce años en conjunto y comparar cantidades iguales de bitcoin, las monedas grandes se gastaron con más frecuencia que las pequeñas.
- **F7** (major, segment 30): «Si las monedas simplemente tienen más antigüedad» leaves the comparison open: readers may take it to mean older than other coins. «Got older» asks whether the coins became older over time.  
  Proposed fix: Examina con qué frecuencia se gasta el bitcoin existente en su conjunto y se pregunta si, sencillamente, las monedas tienen más antigüedad que antes.
- **F8** (major, segment 37): In «como los de cincuenta dólares», «los» cannot refer back to «cifras» and can instead point to the bitcoin amounts. The example is a round dollar figure, and its digits should be retained in the translated title.  
  Proposed fix: Replace the bracketed translation with «[¿Coinciden los importes de bitcoin con cifras redondas en dólares, como $50?]».
- **F9** (major, segment 38): «Caen en cifras redondas en dólares más que en los importes vecinos» is a calque that obscures the frequency comparison and leaves unclear whether the nearby amounts are also measured in dollars.  
  Proposed fix: Desde 2020, los importes de bitcoin equivalentes a menos de $10 000 han coincidido más a menudo con cifras redondas en dólares que con cifras cercanas a ellas en esa misma moneda; las coincidencias con cifras redondas en euros, yenes, libras y yuanes son mucho menos frecuentes.
- **F10** (major, segment 42): «Usuarios pequeños» does not clearly convey that the question is about how fair fees are to people who use Bitcoin on a small scale.  
  Proposed fix: ¿Son justas las comisiones para quienes usan Bitcoin a pequeña escala?
- **F11** (major, segment 43): «Los usuarios pequeños» leaves unclear what is small. The question concerns the scale of their Bitcoin use, not a personal characteristic.  
  Proposed fix: ¿Quienes usan Bitcoin a pequeña escala acaban pagando más de lo que les corresponde?
- **F12** (critical, segment 46): «Sobre todo» emphasizes the cheapest transactions but does not explicitly preserve the ranking in «most of all»: their fee rates rose the most.  
  Proposed fix: <b>Por qué está en esta ruta:</b> Muestra que las tasas de comisión subieron cuando los bloques llegaron más despacio de lo habitual y que el mayor aumento se dio en las transacciones más baratas.
- **F13** (major, segment 47): «Retengan espacio» can suggest that miners reserve block space for themselves. The limitation concerns whether groups of miners deliberately make less block space available.  
  Proposed fix: <b>Lo que no muestra:</b> No permite afirmar que los grupos de mineros nunca limiten deliberadamente el espacio disponible en los bloques; si un grupo lo hiciera, podría no reflejarse en estos totales.
- **F14** (major, segment 49): «En cada gasto» can read as «for each expenditure» or purchase. Here the fee is associated with spending a coin in the technical sense, whether or not a payment took place.  
  Proposed fix: <b>Por qué está en esta ruta:</b> Muestra con qué frecuencia se gastan las monedas pequeñas de bitcoin. Cada vez que se gasta una moneda se paga una comisión, pero este estudio no mide las comisiones.
- **F15** (major, segment 53): «Premian torcerlas» and «las tuercen» are literal calques that can suggest altering the rules themselves, rather than taking advantage of how the rules work without honoring their purpose.  
  Proposed fix: Las reglas de Bitcoin les piden a los mineros, que son anónimos y compiten entre sí, que se atengan a ellas. Cuando esas mismas reglas premian a quien se aprovecha de ellas sin respetar su propósito, ¿lo hacen los mineros?
- **F16** (major, segment 55): «Las horas escritas en los bloques» can be read as clock times alone. The second measurement concerns the full times recorded on the blocks, distinct from the intervals between blocks.  
  Proposed fix: En 235 períodos de dos semanas de Bitcoin, el promedio de toda la red no mostró ningún patrón lo bastante marcado como para ser relevante, ni en los tiempos entre bloques ni en las fechas y horas registradas en los bloques.
- **F17** (major, segment 56): «Manipular la regla» can mean modifying the reset rule itself. The study tests whether miners acted together to take advantage of the existing rule.  
  Proposed fix: <b>Por qué está en esta ruta:</b> Evalúa si los mineros actuaron en conjunto para aprovecharse de la regla que reajusta cada dos semanas la dificultad de minar.
- **F18** (major, segment 60): The repeated heading «usuarios pequeños» has the same ambiguity as the linked heading in segment 42. The cross-reference should use the same corrected wording.  
  Proposed fix: Su hallazgo y sus límites se resumen en <a href="#fees">¿Son justas las comisiones para quienes usan Bitcoin a pequeña escala?</a>.

## Could not verify

- Whether the separately translated attributes in segments 13–15 replace the English tooltips shown in segment 12 on the rendered page.
- Whether the cited study titles and the repeated section label «Lo que no muestra» exactly match the titles and headings on the destination pages, which were not supplied.

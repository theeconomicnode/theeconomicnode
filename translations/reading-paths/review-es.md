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

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation overstates the role of rewards and rules, obscures several measured comparisons, and weakens a limitation about what the blockchain record can show.

- **F19** (critical, segment 15): “Determinan” asks whether rewards and rules dictate what happens. “Shape” asks whether they influence it.  
  Proposed fix: ¿Las recompensas y las reglas influyen en lo que ocurre en Bitcoin?
- **F20** (major, segment 21): “Con un tamaño de escalón” does not tell a standalone reader that the comparison changes with the interval used to identify round amounts.  
  Proposed fix: En 2025, con un determinado intervalo de redondeo, los importes redondos en dólares fueron más frecuentes que los importes redondos en bitcoin; con un intervalo más pequeño, fueron menos frecuentes.
- **F21** (major, segment 32): “Bloqueos con más claves” can suggest that the coins are blocked, rather than that the conditions for spending them specify more keys.  
  Proposed fix: [¿Las monedas de bitcoin de mayor importe tienen condiciones de gasto que especifican más claves?]
- **F22** (critical, segment 33): “Más de cuatro veces más a menudo” can be read as an increase of more than four times the comparison frequency. The English says the frequency itself was more than four times as high.  
  Proposed fix: con una frecuencia superior a cuatro veces la observada en las monedas de importe diminuto
- **F23** (major, segment 33): “Gastadas por separado” does not make clear that each coin was spent without other coins in the same transaction. “Un bloqueo con varias claves” also drops the observable feature: the spending condition named the keys.  
  Proposed fix: En Bitcoin, las monedas de importe mediano que se gastaron sin otras monedas en la misma transacción mostraron una condición de gasto que especificaba varias claves
- **F24** (major, segment 34): “Un bloqueo que nombra varias claves” obscures what the study looks for: a condition for spending the coin that specifies multiple keys.  
  Proposed fix: ¿las monedas de bitcoin de mayor importe tienen con más frecuencia una condición de gasto que especifica varias claves?
- **F25** (major, segment 35): “Su bloqueo” can be read as a state in which the coin was blocked. The limitation concerns whether its spending condition measures how secure the coin was.  
  Proposed fix: y su condición de gasto no mide qué tan segura estaba la moneda.
- **F26** (major, segment 42): “Cayeron en cifras redondas” and “atrajeron un exceso mucho menor” obscure what was more frequent and what it was compared with. The second clause should carry forward the comparison with nearby amounts.  
  Proposed fix: Entre 2020 y noviembre de 2026, los importes de bitcoin inferiores a 10 000 dólares estadounidenses coincidieron más a menudo con cifras redondas en dólares que con cifras cercanas a ellas. En euros, yenes, libras y yuanes, la diferencia de frecuencia a favor de las cifras redondas fue mucho menor.
- **F27** (major, segment 50): “En el extremo barato” does not identify what was low. The largest percentage increase was at the low end of the fee-rate distribution.  
  Proposed fix: y el mayor aumento porcentual se observó en las tasas de comisión más bajas.
- **F28** (critical, segment 51): “No podemos mostrar que ningún minero retenga” can be read as saying the study cannot show that any miner withheld space. The English says the study cannot rule out withholding.  
  Proposed fix: <b>Lo que no muestra:</b> No podemos descartar que algún minero retenga espacio de bloque. Si un grupo de mineros lo hiciera, estos totales podrían no reflejarlo.
- **F29** (major, segment 56): “Ese repunte” can suggest a rise over calendar time. The finding is about an excess over the expected number of coins spent at about one hour, and how much of that excess remained by 2025.  
  Proposed fix: Durante los cuatro años a partir de 2015, en Bitcoin se gastaron más monedas de lo esperado alrededor de una hora después de que llegaran. Para 2025, solo quedaba una pequeña parte de ese exceso.
- **F30** (critical, segment 58): “No puede demostrar” frames the limitation as an inability to prove that people waited. The English says the finding cannot show whether anyone waited at all.  
  Proposed fix: <b>Lo que no muestra:</b> El registro de Bitcoin muestra monedas, no personas, así que este hallazgo no permite determinar si alguien esperó alguna vez una hora ni si ahora alguien espera menos.
- **F31** (critical, segment 59): “Soportan muchas más comisiones que valor” can be read as saying that the fees exceeded the coins’ value or that the coins bore the cost. The finding compares the share of fees assigned to small coins with their share of total value.  
  Proposed fix: [En Bitcoin, la proporción de las comisiones asignada a las monedas pequeñas fue mucho mayor que la proporción del valor total que representaban]
- **F32** (critical, segment 60): “En cinco años analizados, 2018–25” can make 2018–25 look like the five-year sample itself, rather than the span containing the five tested years. “El bitcoin mantenido” also leaves the denominator unclear: the comparison is with the coins’ share of bitcoin held.  
  Proposed fix: En Bitcoin, en cinco años analizados dentro del periodo 2018–25, la proporción de las comisiones asignada a las monedas de menos de 0.01 bitcoin fue de aproximadamente 60 a 140 veces la proporción del total de bitcoin en tenencia que contenían esas monedas.
- **F33** (major, segment 61): “Soportan más que su parte de las comisiones” sounds like a claim about who bore the fees or what would be fair. The question compares an assigned fee share with a share of bitcoin held.  
  Proposed fix: En Bitcoin, ¿a las monedas de menos de 0.01 bitcoin se les asigna una proporción de las comisiones mayor que la proporción del total de bitcoin en tenencia que representan?
- **F34** (major, segment 63): The linked Spanish question replaces the publication’s English title. Citations to the project’s own studies must retain the exact English title and append the translation in square brackets.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [¿Costarían las nuevas firmas de Bitcoin más de lo que contienen las monedas diminutas?]
- **F35** (major, segment 64): “Un único precio fijo de comisión” can sound like one flat total fee, while “la firma nueva más ligera” does not make clear that the comparison is about space. Together they obscure the model assumption and the signature being compared.  
  Proposed fix: En un modelo con una sola tasa de comisión fija, la nueva firma que menos espacio ocuparía haría que, para casi la mitad de las monedas de bitcoin, todas diminutas, la comisión superara el importe que contienen.
- **F36** (critical, segment 67): “Determinan” asks whether rewards and rules dictate what happens, a stronger claim than whether they shape it.  
  Proposed fix: ¿Las recompensas y las reglas influyen en lo que ocurre en Bitcoin?
- **F37** (major, segment 73): “Efectos menores que el tamaño que decidimos de antemano que importaría” leaves it unclear what “tamaño” refers to. The threshold is the magnitude of an effect judged meaningful in advance.  
  Proposed fix: Tampoco puede descartar efectos de una magnitud inferior a la que fijamos de antemano como relevante.

## Minimal-diff review, 2026-12-28

Segments [15, 33, 35, 50, 51, 56, 57, 58, 59, 60, 61, 64, 67, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to preserve what the study counted, use the same term for the lock in the finding and its limitation, and avoid changing the scope or strength of the headlines.

- **F38** (major, segment 33): «Gastadas por separado» can mean spent on separate occasions. The comparison is between coins spent without any other coin in the same transaction.  
  Proposed fix: Replace «gastadas por separado» with «gastadas sin otras monedas en la misma transacción».
- **F39** (critical, segment 33): «Un bloqueo con varias claves» can suggest that several keys are required to spend the coin. The finding counts visible locks that explicitly name several keys, not locks shown to require several keys.  
  Proposed fix: Replace «un bloqueo con varias claves» with «un bloqueo que nombra varias claves».
- **F40** (major, segment 35): «Su condición de gasto» changes the name of the feature called «bloqueo» in the finding. Readers may understand this as a separate spending condition and miss that the limitation applies to the very lock that was counted.  
  Proposed fix: Replace «su condición de gasto no mide qué tan segura estaba la moneda» with «su bloqueo no mide qué tan segura era la moneda».
- **F41** (critical, segment 59): «Fue» and «representaban» recast the present-tense headline as a past-only comparison. The title should also use the glossary’s explicit «monedas de bitcoin» wording.  
  Proposed fix: Replace only the bracketed translation with «[La proporción de las comisiones asignada a las monedas pequeñas de bitcoin es mucho mayor que la proporción del valor total que esas monedas representan]».
- **F42** (critical, segment 67): «Determinan» asks whether rewards and rules dictate what happens, which is stronger than asking whether they shape it. The identical English question in segment 15 is already translated with «influyen».  
  Proposed fix: ¿Las recompensas y las reglas influyen en lo que ocurre en Bitcoin?

## Minimal-diff review, 2026-12-28

Segments [2, 15, 21, 24, 29, 33, 35, 42, 49, 50, 51, 56, 57, 58, 59, 60, 61, 63, 64, 65, 66, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation drops a study period, blurs what two comparisons measure, and omits the required English title from one study citation.

- **F43** (major, segment 2): The standalone description’s «¿Primera vez?» leaves out “here,” and «los estudios» drops the attribution in “our studies.”  
  Proposed fix: ¿Es su primera vez aquí? Empiece por una pregunta sencilla sobre dinero, como «¿Se gasta o se ahorra el bitcoin?», y vea qué hallaron nuestros estudios y qué no pueden mostrar.
- **F44** (major, segment 21): «Con un tamaño de escalón» and «con uno más fino» do not make clear that the comparison changes when the interval between round amounts is smaller.  
  Proposed fix: En 2025, con un intervalo de redondeo, los importes redondos en dólares fueron más frecuentes que los redondos en bitcoin; con un intervalo más pequeño, ocurrió lo contrario.
- **F45** (critical, segment 24): The bracketed Spanish title omits “In 2014–25.” Its «se gastaron más» can also be read as a greater amount of bitcoin spent rather than a higher frequency of spending, which is the comparison stated in segment 25.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron con más frecuencia, pero últimamente la diferencia se ha reducido]
- **F46** (critical, segment 33): «Gastadas por separado» does not clearly say that each coin was spent without other coins in the same transaction. «Un bloqueo con varias claves» also loses the distinction between a spending condition that names several keys and one that merely uses them.  
  Proposed fix: En Bitcoin, en 2017–25, las monedas de tamaño mediano gastadas sin otras monedas en la misma transacción mostraron una condición de gasto que especificaba varias claves con más de cuatro veces la frecuencia observada en las monedas diminutas; puede haber casos de ese tipo que queden ocultos.
- **F47** (major, segment 42): «Cayeron en cifras redondas […] más que en los importes vecinos» leaves the frequency comparison implicit, and «atrajeron un exceso mucho menor» does not tell readers that the smaller excess is relative to nearby amounts in each currency.  
  Proposed fix: De 2020 a noviembre de 2026, entre los importes de bitcoin inferiores a 10 000 dólares, las cifras redondas en dólares fueron más frecuentes que las cifras cercanas. En euros, yenes, libras y yuanes, esa diferencia de frecuencia fue mucho menor.
- **F48** (major, segment 63): The link replaces the official English title with the Spanish title, rather than keeping the English title and adding Spanish in brackets. In the Spanish title, «de Bitcoin» modifies only «firmas», leaving «monedas diminutas» without the required identification as pieces of bitcoin.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [¿Costarían las nuevas firmas de Bitcoin más de lo que contienen las monedas diminutas de bitcoin?]

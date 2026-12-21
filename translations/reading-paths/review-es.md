# Translation review: /es/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3aae879be11c887e25ad0ed87140f243ff32c290df183300d2f0f2def652bf22`; 16044 tokens in, 7562 out; about $0.05.

## Verdict

Only after the fixes below. The translation weakens two evidence limits, blurs the distinction between bitcoin movements and payments, and leaves several standalone labels or findings open to misreading.

## Findings

- **F1** (critical, segment 2): «Qué no muestran» says what the studies do not show, not what they cannot show.  
  Proposed fix: y vea qué hallaron nuestros estudios y qué no pueden mostrar.
- **F2** (major, segment 7): «Usuarios pequeños» is a literal label that does not tell a reader that “small” refers to the scale of their Bitcoin use.  
  Proposed fix: <a href="#fees">¿Son justas las comisiones para quienes usan Bitcoin a pequeña escala?</a>
- **F3** (major, segment 16): «Cada estudio puede leerse por separado» reduces “Each study stands on its own” to a point about reading order. The source also says the studies do not depend on one another as steps in an argument.  
  Proposed fix: Cada estudio se sostiene por sí solo.
- **F4** (major, segment 19): At first use, «las monedas» can mean currencies or ordinary coins. Without the required gloss, «de qué tamaño son» can also suggest physical size rather than how much bitcoin each piece contains.  
  Proposed fix: ¿Es el bitcoin sobre todo un medio de pago o una forma de conservar valor? No podemos ver a las personas: solo vemos las monedas de bitcoin (porciones separadas de bitcoin de cualquier tamaño), con qué frecuencia se mueven y cuánto bitcoin contiene cada una. Eso da indicios, no la respuesta completa.
- **F5** (major, segment 21): «En las principales cifras redondas del bitcoin» substitutes figures for the units used to judge whether an amount is round, obscuring the basis of the comparison.  
  Proposed fix: Los importes pequeños registrados en la red de Bitcoin son ahora redondos con más frecuencia en dólares que en las principales unidades redondas de bitcoin, sobre todo porque los importes redondos en bitcoin se han vuelto mucho menos frecuentes.
- **F6** (major, segment 24): In the translated citation title, «En Bitcoin, las monedas grandes» does not identify the coins as separate pieces of bitcoin. On its own, «grandes» can also suggest physical size.  
  Proposed fix: [En Bitcoin, las monedas de bitcoin de mayor importe se mueven más rápido, pero la brecha se ha reducido]
- **F7** (critical, segment 25): At the first use of «se gasta» in a measured finding, the missing gloss lets readers take the result as a comparison of purchases rather than movements of bitcoin. The denominator is the quantity of bitcoin in each group, not the number of coins.  
  Proposed fix: El bitcoin de las monedas grandes se gasta —es decir, se mueve en la red, no necesariamente como pago— mucho más a menudo que el de las monedas pequeñas, en proporción a la cantidad de bitcoin de cada grupo. Sin embargo, la brecha se ha reducido considerablemente desde 2014–19.
- **F8** (critical, segment 28): «El conjunto se mueve menos» can refer to the set of small coins just mentioned. The title contrasts movement of small coins with movement of bitcoin in total.  
  Proposed fix: [En Bitcoin, las monedas pequeñas de bitcoin se mueven más y el bitcoin en total se mueve menos]
- **F9** (major, segment 29): «Más a menudo que las de la misma edad antes» leaves the earlier comparison hard to parse, and «cuánto se debe» does not name the decrease whose explanation remains unresolved.  
  Proposed fix: En Bitcoin, las monedas pequeñas se gastan más a menudo de lo que se gastaban antes las monedas de la misma antigüedad, mientras que el bitcoin en total se gasta menos. Sigue sin resolverse qué parte de esa disminución se debe simplemente a la mayor antigüedad de las monedas.
- **F10** (major, segment 30): «Las monedas simplemente envejecieron» makes the coins sound as if they deteriorated. The question is whether the coins in the measured stock were simply older.  
  Proposed fix: <b>Por qué está en esta ruta:</b> Examina con qué frecuencia se gasta, en total, el bitcoin existente y pregunta si las monedas simplemente tenían mayor antigüedad.
- **F11** (major, segment 42): «Usuarios pequeños» obscures that “small” refers to the scale of Bitcoin use. The heading should match the link to it.  
  Proposed fix: ¿Son justas las comisiones para quienes usan Bitcoin a pequeña escala?
- **F12** (major, segment 43): «Los usuarios pequeños» leaves the group in the fairness question unclear rather than identifying users by the scale of their Bitcoin use.  
  Proposed fix: ¿Quienes usan Bitcoin a pequeña escala acaban pagando más de lo que les corresponde?
- **F13** (major, segment 44): In the standalone title, «los bloques de bitcoin llegaron más despacio» can suggest that individual blocks traveled more slowly. The comparison concerns the intervals between blocks.  
  Proposed fix: [Cuando los bloques de Bitcoin llegaban a intervalos más largos, las comisiones eran más altas]
- **F14** (critical, segment 45): «Los bloques llegaban un 10 % más despacio» can attach the 10 % to the speed of individual blocks rather than to the rate at which blocks arrived. «El mayor aumento» also recasts a comparison of fee-rate differences as an increase over time.  
  Proposed fix: De 2016 a 2024, cuando los bloques llegaban a un ritmo un 10 % más lento, la tasa de comisión típica era aproximadamente un 36 % más alta, y la diferencia era mayor en las transacciones más baratas.
- **F15** (critical, segment 47): «No puede demostrar» substitutes proof for “show” and weakens the limitation: it leaves open that the study might show this without proving it. «Pools» also leaves the actor unnamed in plain Spanish.  
  Proposed fix: <b>Lo que no muestra:</b> El estudio no puede mostrar que los grupos de minería nunca dejen deliberadamente espacio sin usar en sus bloques. Si un solo grupo lo hiciera, eso no se reflejaría necesariamente en estos totales.
- **F16** (critical, segment 48): «El conjunto se mueve menos» can refer to all the small coins, not to bitcoin in total. Use the same corrected citation title as in segment 28.  
  Proposed fix: [En Bitcoin, las monedas pequeñas de bitcoin se mueven más y el bitcoin en total se mueve menos]
- **F17** (major, segment 49): «Cada gasto paga una comisión» makes the spend the payer and can sound like a claim about purchases. The point is that a fee is paid when bitcoin is moved, whether or not the movement is a payment.  
  Proposed fix: <b>Por qué está en esta ruta:</b> Muestra con qué frecuencia se gastan las monedas pequeñas. En cada gasto se paga una comisión, pero este estudio no mide las comisiones.
- **F18** (major, segment 53): «Que se comporten» reads like a general appeal to good behavior, while «premian forzarlas» leaves the incentive unclear. The question is whether competing miners bend Bitcoin's rules when the rules themselves give them an incentive to do so.  
  Proposed fix: Las reglas de Bitcoin les piden a mineros anónimos que compiten entre sí que se atengan a ellas. Cuando las propias reglas les dan un incentivo para torcerlas, ¿lo hacen?
- **F19** (critical, segment 55): «Actuando de forma coordinada» narrows “miners together” to coordinated conduct. The English reports no sign of a collective effect without making coordination a condition of that finding.  
  Proposed fix: En 235 períodos de dos semanas desde 2009, no encontramos señales de que los mineros facilitaran en conjunto la minería del período siguiente: los bloques no llegaron a un ritmo apreciablemente más lento y los tiempos registrados apenas se alteraron.
- **F20** (major, segment 58): «Llegaron más despacio» has the same standalone ambiguity as in segment 44: it can suggest slower travel rather than longer intervals between blocks.  
  Proposed fix: [Cuando los bloques de Bitcoin llegaban a intervalos más largos, las comisiones eran más altas]
- **F21** (major, segment 60): «Usuarios pequeños» obscures the scale-based comparison. The cross-reference should reproduce the corrected heading in segment 42.  
  Proposed fix: Su hallazgo y sus límites se resumen en <a href="#fees">¿Son justas las comisiones para quienes usan Bitcoin a pequeña escala?</a>.
- **F22** (major, segment 65): «Recibe» is an informal tú command or a third-person statement. This sign-up label needs the formal usted command.  
  Proposed fix: Reciba el próximo hallazgo
- **F23** (major, segment 66): «Recibe» uses informal address in the visible sign-up heading, contrary to the required usted register.  
  Proposed fix: Reciba el próximo hallazgo

## Could not verify

- Whether the rendered buttons use the Spanish tooltip strings in segments 13–15. The HTML in segment 12 still shows the English title attributes.
- Whether the translated citation titles match the headings on the linked Spanish study pages, which were not supplied.

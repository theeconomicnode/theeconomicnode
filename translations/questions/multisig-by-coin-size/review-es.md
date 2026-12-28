# Translation review: /es/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7bb47bf4854d7a3f5499799b9120716ce4d0b3596cead6618c50da95c13cefb9`; 11886 tokens in, 3440 out; about $0.03.

## Verdict

Only after the fixes below. The description drops a limitation, and the wording of the result obscures both the frequency comparison and the assumption under which the estimated gap would reverse. The English description also ends mid-thought and needs to be checked before publication.

## Findings

- **F1** (major, segment 1): «¿Usan más la multifirma…?» leaves “multifirma” unexplained in a standalone title, makes the coins sound like actors, and does not clearly say that the comparison is about frequency.  
  Proposed fix: ¿Son más frecuentes los bloqueos con varias claves en las monedas de bitcoin de mayor tamaño?
- **F2** (critical, segment 2): «Con varias claves» omits “at once,” and «más de cuatro veces más a menudo» makes the multiplier ambiguous. The description also drops the limitation “A newer kind of coin can hide this” and omits the unfinished English fragment “This counts.”  
  Proposed fix: De 2017 a 2025, la proporción de monedas de bitcoin de tamaño mediano bloqueadas con varias claves a la vez fue más de cuatro veces la de las monedas de tamaño muy pequeño. Un tipo más reciente de moneda de bitcoin puede ocultar que el bloqueo tiene varias claves. [Recuperar y traducir la oración completa que empieza con “This counts” antes de publicar.]
- **F3** (major, segment 5): «¿Usan más la multifirma…?» repeats the title problem in the heading: it leaves the technical term unexplained and makes the coins sound like actors rather than distinguishing how often their locks list several keys.  
  Proposed fix: ¿Son más frecuentes los bloqueos con varias claves en las monedas de bitcoin de mayor tamaño?
- **F4** (major, segment 6): «Espera ser gastada» does not explain “spent” at first use. A reader may understand it as spending on a purchase rather than movement on the chain, which need not be a payment.  
  Proposed fix: Una moneda es una pieza separada de bitcoin que aún no se ha gastado («gastar» significa aquí moverla en la cadena de bloques, no necesariamente hacer un pago).
- **F5** (critical, segment 8): «Gastadas solas» does not clearly identify coins spent individually, and «más de cuatro veces más a menudo» can be read as an increase over the smaller-coin rate rather than as a ratio of the two rates.  
  Proposed fix: De 2017 a 2025, al contar solo las monedas gastadas de forma individual, la proporción de las de 0.1 a 1 bitcoin cuyo bloqueo indicaba varias claves fue más de cuatro veces la proporción correspondiente entre las de menos de 0.01 bitcoin.
- **F6** (critical, segment 8): «Ocultara una de cada gasto con una sola clave» leaves it unclear what is hidden and whether the assumption applies to every such spend. «Se invertiría como estimación puntual» also obscures that the point estimate, not an established gap, would change sign.  
  Proposed fix: Si un tipo de moneda más reciente ocultara un bloqueo con varias claves en cada gasto que parecía corresponder a una sola clave, la estimación puntual de la diferencia de 2023 a 2025 cambiaría de signo.
- **F7** (major, segment 12): «Cómo se bloquearon las monedas […] cuando se gastaron» suggests that the coins were locked at the moment of spending. The English describes the locks they already had when they were spent.  
  Proposed fix: Muestra, para el período estudiado, qué tipo de bloqueo tenían las monedas de distintos tamaños en el momento de gastarse.

## Could not verify

- The full description in segment 2: the supplied English stops at “This counts,” so its intended continuation and any further omissions cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to state the frequency comparison unambiguously and distinguish a lock that names several keys from one that requires them. The offer text needs to clarify what can be tested, what is delivered, and what the service options are.

- **F8** (critical, segment 2): “Más de cuatro veces más a menudo” can be read as adding more than four times the comparison frequency, rather than giving a frequency that is itself more than four times as high.  
  Proposed fix: Replace “más de cuatro veces más a menudo que las diminutas” with “con una frecuencia superior a cuatro veces la de las monedas diminutas”.
- **F9** (major, segment 2): “Un bloqueo con varias claves” drops what was observed: the lock named several keys. In a standalone description, readers could take it to mean that several keys were required.  
  Proposed fix: Replace “un bloqueo con varias claves” with “un bloqueo que nombraba varias claves”.
- **F10** (major, segment 13): “Otro recorte de los datos” suggests trimming the dataset. “A different cut of the data” also covers selecting or grouping the records differently.  
  Proposed fix: ¿Quiere que se compruebe esto para otro periodo o con otra selección o agrupación de los datos?
- **F11** (major, segment 14): “Análisis […] sobre la cadena de bloques” presents the blockchain as the topic of every analysis, rather than as the public data source used to answer each question.  
  Proposed fix: Hacemos análisis de una sola pregunta a partir de los datos de la cadena de bloques pública de Bitcoin.
- **F12** (major, segment 14): “Con una nota breve del método, los datos y el código” leaves it unclear that these are items the client receives. It also misses the glossary term “nota metodológica”.  
  Proposed fix: Un análisis enfocado aborda una sola pregunta con un solo método que se indica expresamente. Se entrega con una breve nota metodológica, los datos y el código.
- **F13** (major, segment 15): “Vea los tamaños” does not tell readers that the link shows service options with different scopes.  
  Proposed fix: <a href="/work-with-us/">Vea las opciones de alcance y las preguntas de ejemplo</a>

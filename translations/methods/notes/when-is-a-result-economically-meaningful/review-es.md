# Translation review: /es/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `49fd25052908fa8b1b1f2de01486aa4517310c02cd78d3c87faeda103335c419`; 15316 tokens in, 5832 out; about $0.09.

## Verdict

Only after the fixes below. The translation changes what a test can detect into what it detects, makes a twofold threshold sound as if it applies only to increases, and obscures what the study measures and what its ratios compare.

## Findings

- **F1** (critical, segment 2): «Lo que la prueba detecta» describes what the test actually detects, not what it is capable of detecting. The English describes a capability specified before seeing the data.  
  Proposed fix: Por qué no basta con que un resultado sea estadísticamente real: cómo fijamos en nuestros estudios, antes de ver los datos, el menor efecto relevante y qué puede detectar la prueba.
- **F2** (major, segment 5): «Antes de probar» reads as before trying something, and «para contar», immediately after a reference to millions of transactions, can suggest inclusion in a count rather than meeting the criterion for a meaningful difference.  
  Proposed fix: Por eso, antes de realizar la prueba, fijamos qué tan grande debe ser una diferencia para considerarla relevante.
- **F3** (critical, segment 6): «Cambiar al menos al doble» implies an increase to at least twice the original gap. The English sets a twofold threshold without specifying a direction. Later, «ese casi acierto se informó como no alcanzado» obscures that what was reported as not met was the threshold.  
  Proposed fix: <b>Por ejemplo:</b> un estudio fijó de antemano que la brecha debía variar por un factor de al menos dos para que el resultado se considerara relevante. La brecha varió por un factor de aproximadamente ocho, así que cumplió el criterio. En otra prueba, el umbral era una reducción de al menos 50 %, y la reducción fue, como máximo, del 47.2 %. Aunque el resultado quedó cerca, se informó que no alcanzó el umbral.
- **F4** (major, segment 11): At first use, «las monedas de la cadena» does not explain that the study counts separate pieces of bitcoin or identify what the chain is. In addition, «de la que se hayan extraído» can read as referring to the coins being extracted rather than to the data being drawn as a sample.  
  Proposed fix: Cuando un estudio cuenta todas las monedas de bitcoin (cada una es una porción separada de bitcoin) registradas en la cadena de bloques (el registro público de transacciones de Bitcoin), no hay una población más amplia de la que procedan los datos del recuento: la diferencia entre 2015 y 2025 es, sencillamente, la diferencia.
- **F5** (major, segment 18): «Tamaño de las monedas y rotación» leaves «monedas» unqualified in the heading. A reader seeing it on its own can take it to refer to ordinary coins rather than pieces of bitcoin.  
  Proposed fix: Un ejemplo práctico: tamaño y rotación de las monedas de bitcoin
- **F6** (major, segment 19): «Se gasta el bitcoin guardado» can suggest that people saved the bitcoin and then used it to pay. The English asks how quickly the bitcoin contained in the coins moves; the first use of «se gasta» needs the glossary explanation.  
  Proposed fix: examina a qué velocidad se gasta el bitcoin contenido en monedas de distintos tamaños (es decir, a qué velocidad se mueve en la cadena, sin que eso implique necesariamente un pago) y si esa velocidad cambió entre los tres periodos: 2014–19, 2020–22 y 2023–25.
- **F7** (critical, segment 26): «Razones de tamaño» makes the range from about 8 to over 100 sound like a comparison of coin sizes themselves. The context is a comparison of the measured behavior across coin-size groups.  
  Proposed fix: Su protocolo señala que los efectos observados durante la exploración (razones de aproximadamente 8 a más de 100 al comparar la rotación entre grupos de monedas de distinto tamaño) superan con mucho un factor de 2
- **F8** (major, segment 26): «Un fallo habría sido informativo» can mean that a malfunction of the test would have been informative. The English means a failure to find support for the effect, not a failure of the test to work.  
  Proposed fix: por lo que un resultado que no respaldara el efecto habría sido informativo.

## Could not verify

- The supplied English links the ratios in segments 21 and 26 to turnover by coin size, but does not give the exact technical definition of the fitted measure. That would require the study or its protocol.

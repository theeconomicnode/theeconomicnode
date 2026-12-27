# Translation review: /es/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `40a6754250779b485e5eb5261eeb62fc485fb950cf27fe9c402283d40958c25d`; 17853 tokens in, 8886 out; about $0.06.

## Verdict

Only after the fixes below. The translation drops a publication commitment from the standalone description, overstates the independence of the AI reviewers, and obscures what Bitcoin timestamps and coin movements can establish.

## Findings

- **F1** (major, segment 2): «Publicamos datos, código y correcciones» omits criticisms. «La IA intenta romperla» also replaces the AI reviewers with generic AI and leaves their role unclear in a standalone description.  
  Proposed fix: Cómo ponemos a prueba los hallazgos sobre Bitcoin: dejamos cada prueba por escrito y la sellamos en el tiempo; revisores de IA intentan encontrarle fallas, y publicamos datos, código, críticas y correcciones.
- **F2** (major, segment 5): «Se registró una prueba de ese plan» can mean that a test of the plan was recorded. The English distinguishes the test from the timestamped evidence that the plan existed.  
  Proposed fix: Cada estudio indica si, antes de la ejecución, también quedó registrada en el registro público de Bitcoin una constancia de que ese plan ya existía (un «sello de tiempo»).
- **F3** (critical, segment 6): «Revisores independientes» makes a stronger claim than «separate reviewers». «Romperla» and «romper cada estudio» also obscure that the reviewers are trying to find flaws.  
  Proposed fix: <b>Otros intentan encontrar fallas en el estudio.</b> Otros revisores, que son modelos de IA y no personas, intentan encontrar fallas en cada estudio. Publicamos sus críticas y nuestras respuestas junto con el estudio.
- **F4** (major, segment 8): Both linked captions give only the Spanish wording. References to the project's own pages must retain the English title and add the Spanish translation in brackets.  
  Proposed fix: ¿Quiere un ejemplo? <a href="/methods/notes/why-we-timestamp-protocols/">Why we timestamp our tests before looking at the results</a> [Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados]. ¿Quiere probarlo? <a href="/methods/notes/how-to-reproduce-a-study/">Check our results yourself, on your own computer</a> [Compruebe nuestros resultados usted mismo, en su propia computadora].
- **F5** (major, segment 12): «Registrar en Bitcoin una prueba del plan» blurs the distinction between writing down the test and recording evidence that the plan existed.  
  Proposed fix: <b>Escribir la prueba antes de ejecutarla</b> y dejar en Bitcoin constancia de la existencia del plan.
- **F6** (major, segment 14): «Someterla a desafío y reconstruirla» obscures that this stage calls for having the work challenged and rebuilt. «Intentan romperla» does not clearly describe the reviewers' search for flaws.  
  Proposed fix: <b>Hacer que se ponga a prueba y se reconstruya.</b> Revisores de IA intentan encontrarle fallas; publicamos sus críticas y nuestras respuestas, y cada gráfico se reconstruye a partir de los datos publicados.
- **F7** (major, segment 19): «Como esperamos» can be read as «as we expect», whereas the English contrasts what Bitcoin's economy does with what the researchers would like it to do.  
  Proposed fix: Preguntamos cómo se comporta la economía de Bitcoin, no si se comporta como quisiéramos.
- **F8** (major, segment 20): «Un patrón puede ser muy improbable por azar» does not clearly say what is unlikely: that chance accounts for the pattern, not simply that the pattern is rare.  
  Proposed fix: Puede ser muy improbable que un patrón se deba al azar y, aun así, ese patrón puede ser demasiado pequeño para cambiar el panorama económico.
- **F9** (major, segment 22): In «cada página de estudio explica qué comprobaciones recibió y en qué se queda corta», the feminine «corta» makes the page, rather than the study, the thing that falls short of the current process.  
  Proposed fix: La página de cada estudio explica qué comprobaciones se hicieron en ese estudio y en qué aspectos el estudio no cumple con el proceso actual.
- **F10** (major, segment 23): «Desafío» reads like a general challenge or task, rather than the named step of contesting the proposed research question. The glossary term is «impugnación».  
  Proposed fix: <b>Impugnación.</b>
- **F11** (major, segment 24): In «Que exista un trabajo parecido […] decide si ampliamos, actualizamos, profundizamos o nos diferenciamos de él», the existence of related work appears to determine the contribution. In English, the related work itself guides that decision.  
  Proposed fix: Que exista un trabajo parecido no es motivo para descartar un estudio útil. Ese trabajo orienta la decisión de ampliarlo, actualizarlo, profundizar en él o distinguir nuestro estudio de él.
- **F12** (critical, segment 26): «Existía en esa fecha» does not clearly preserve the cutoff in «existed by that date»: the timestamp verifies that the plan already existed by then.  
  Proposed fix: Así, cualquiera puede verificar que el plan ya existía para esa fecha, antes de que se obtuvieran los resultados.
- **F13** (major, segment 26): «Comprobación fijada de antemano» does not use the fixed term for the result category that the disclosure distinguishes from confirmation on fresh data.  
  Proposed fix: Entonces el resultado es una comprobación preespecificada sobre datos ya explorados, no una confirmación con datos nuevos.
- **F14** (major, segment 28): «Repetimos cada hallazgo» suggests that the finding is reproduced. The English says the analysis is rerun under alternative choices; the finding may hold, weaken or fail.  
  Proposed fix: Volvemos a poner a prueba cada hallazgo con las demás opciones razonables que podríamos haber elegido: otro período, otra muestra, otra medición, otra forma de sumar los datos u otra forma de tratar los datos que faltan.
- **F15** (critical, segment 30): «Desafío por revisores independientes» overstates the separation of the reviewers as independence and does not use the glossary term for a challenge to the research. The body specifies the actual separation: the model is from another developer.  
  Proposed fix: <b>Impugnación por parte de otros revisores.</b>
- **F16** (major, segment 31): «Cada crítica recibe respuesta: se corrige» reads as if the criticism itself is corrected, rather than the problem it identifies.  
  Proposed fix: Respondemos a cada crítica: corregimos el problema que señala, rechazamos la crítica explicando por qué o incorporamos lo señalado como limitación.
- **F17** (critical, segment 40): «Una persona que se mueve» and «personas que cambian de manos» obscure the limitation illustrated by transfers between one owner's wallets: coin movement does not establish a change of owner. The first use of «moneda» lacks the bitcoin-piece gloss, «se gastan» lacks the movement-not-payment gloss, and the translated title does not identify the pieces as «monedas de bitcoin».  
  Proposed fix: <b>Que se mueva una moneda de bitcoin (una porción separada de bitcoin, de cualquier tamaño) no implica necesariamente un cambio de propietario.</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [En la red Bitcoin, las monedas de bitcoin de mayor importe se mueven más rápido, pero la brecha se ha reducido] cuenta con qué frecuencia se gastan las monedas (es decir, se mueven, no necesariamente como parte de un pago). Una moneda también puede moverse entre las billeteras de un mismo propietario, así que el estudio informa sobre movimientos de monedas, no sobre cambios de propietario.
- **F18** (major, segment 43): «Registro público» omits the fixed term «registro contable» in the definition of what Bitcoin's ledger records. A public record need not be a ledger.  
  Proposed fix: El registro contable público de Bitcoin anota <b>salidas</b>:
- **F19** (major, segment 45): «Registro público de Bitcoin» does not name the ledger with the glossary term in the label definition that specifies where direct observations come from.  
  Proposed fix: <b>Datos del nodo:</b> observados directamente en el registro contable público de Bitcoin o en su protocolo, como el momento en que llegó un bloque.
- **F20** (major, segment 47): «Fuera del registro» does not identify the ledger that defines what counts as external evidence.  
  Proposed fix: <b>Conjunto de datos externo:</b> evidencia que no procede del registro contable de Bitcoin, como una serie de precios.
- **F21** (major, segment 51): «Un desafío a un resultado anterior» can read as trying to surpass the result, rather than disputing it as a type of research contribution.  
  Proposed fix: una impugnación de un resultado anterior
- **F22** (major, segment 59): «Una nueva literatura» can suggest that a whole new body of research is needed to trigger a version change. Individual relevant new work can also bear on the interpretation.  
  Proposed fix: Un estudio recibe una <b>nueva versión</b> cuando cambia un hallazgo, una cifra publicada, un gráfico o la interpretación, o cuando hay nuevos trabajos que inciden en la interpretación.
- **F23** (major, segment 62): «Cuestionar nuestra investigación» reads as a generic invitation to question it rather than naming the linked process for submitting a research challenge. The glossary uses «impugnación» for that process.  
  Proposed fix: y <a href="/challenge/">presentar una impugnación a nuestra investigación</a> cuando algo parezca erróneo o incompleto.
- **F24** (major, segment 66): «Consulte cuestione nuestra investigación» joins two imperatives without identifying what the reader should consult, and it does not name the research challenge process.  
  Proposed fix: Queremos saberlo. Consulte <a href="/challenge/">cómo impugnar nuestra investigación</a>.

## Could not verify

- Whether the English link captions in segment 8 are the exact titles displayed on the two linked methods pages; those pages were not supplied.
- Whether «Qué añade a trabajos anteriores» in segment 51 exactly matches the heading used on the Spanish study pages; those headings were not supplied.

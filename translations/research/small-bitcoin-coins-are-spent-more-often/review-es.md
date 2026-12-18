# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c755177026fe18ef7487f3a9797e3b299d19de262d44b4a5762f044bd72b06b2`; 37572 tokens in, 7236 out; about $0.07.

## Verdict

Only after the fixes below. The title drops Bitcoin from the description of the small coins, the page description blurs spending frequency and the unresolved role of older coins, and several passages make passing the H3 test sound like establishing the hypothesis. The direction of the correction in segment 193 also needs author confirmation.

## Findings

- **F1** (major, segment 1): “Monedas pequeñas” omits “bitcoin” from “small bitcoin coins.” Read on its own, the title can sound as though it contrasts small coins generally with bitcoin.  
  Proposed fix: Las monedas pequeñas de bitcoin se mueven más; el bitcoin en conjunto, menos
- **F2** (critical, segment 2): “Se gastan más” can mean that more bitcoin is spent, rather than that the coins are spent more often. “Cuánto es solo edad” also drops the direction of the age change: the unresolved question is how much of the decline is due to coins being older.  
  Proposed fix: Las monedas pequeñas de bitcoin (menos de 0.01 BTC) se gastan con más frecuencia de lo que se gastaban las monedas de la misma edad en 2013-16. El bitcoin en conjunto se gasta menos; aún no está resuelto qué parte de esa disminución se debe solo a que las monedas son más antiguas.
- **F3** (critical, segment 180): “El hecho de que H3 se cumpla” presents H3 itself as true. The English says H3 passed the test, and immediately limits what passing a threshold chosen after exploration shows.  
  Proposed fix: Así que el hecho de que H3 haya superado la prueba muestra que la estimación se mantuvo por encima de un umbral elegido con esas estimaciones a la vista; el umbral no era independiente de ellas.
- **F4** (major, segment 191): “El umbral […] ni se cumple ni se contradice” makes the threshold itself sound like something the data could contradict. The distinction is that the result does not meet the rule for support, but the interval does not rule out aging explaining at least half of the decline.  
  Proposed fix: No se cumple el criterio de respaldo (límite inferior de al menos 0.5), pero tampoco se descarta que el envejecimiento explique al menos la mitad de la caída; la estimación fue de la mitad o más en 12 de 27 especificaciones.
- **F5** (critical, segment 228): “H3 se cumple por poco” makes the hypothesis sound established, rather than saying that it narrowly passed the specified test.  
  Proposed fix: Las revisiones también mostraron que H3 supera por poco la prueba y que ese resultado depende de la longitud de los bloques del bootstrap
- **F6** (major, segment 230): “Las edades de las monedas de Unchained” can attribute the coins to Unchained. The English attributes the analysis of coin ages to Unchained, not the coins.  
  Proposed fix: <a href="https://www.unchained.com/blog/geology-of-lost-coins">el trabajo de Unchained sobre la "geología" de las edades de las monedas</a> siguió el envejecimiento del stock.
- **F7** (critical, segment 289): “H3 se cumplió por poco” says the hypothesis itself was borne out. The correction record says it narrowly passed the test and would be unresolved under a different bootstrap block length.  
  Proposed fix: La página dice ahora que H3 superó por poco la prueba y que quedaría sin resolver con bloques de bootstrap de cuatro trimestres
- **F8** (major, segment 305): “Cada fuente leída indica ahora” makes it sound as though the cited publications were updated to discuss this study. The change is to this page’s discussion of each source.  
  Proposed fix: Ahora también se explica, para cada fuente leída, cómo se relaciona con ella el resultado de este estudio (control de publicación 29, que se muestra en el índice de investigación).

## Could not verify

- Segment 193: Read literally, the English attributes the move from 0.74 to 0.54 to using bin-start dating instead of exact quarter starts. The Spanish describes the reverse change in method, consistent with segments 152, 196–200 and 274. The intended wording in segment 193 needs author confirmation.

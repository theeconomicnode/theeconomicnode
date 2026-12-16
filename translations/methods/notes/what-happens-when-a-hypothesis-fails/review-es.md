# Translation review: /es/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `facbe08e75cbea7177f28f7683a994ee5f62e7e62441357758643977b9a8364f`; 6268 tokens in, 4226 out; about $0.03.

## Verdict

Solo después de aplicar las correcciones indicadas. La descripción omite que la nota explica cómo los estudios de The Economic Node tratan las predicciones fallidas o de alcance más acotado, y varios pasajes no distinguen con suficiente claridad entre la prueba, su resultado y la clasificación que recibe.

## Findings

- **F1** (major, segment 2): «Predicciones de Bitcoin que fallan o salen más acotadas» omite «How our Bitcoin studies handle» y puede leerse como una referencia a predicciones sobre Bitcoin en general, no al modo en que los autores las tratan en sus estudios.  
  Proposed fix: Cómo tratamos en nuestros estudios sobre Bitcoin las predicciones que fallan o se cumplen de forma más acotada: reglas fijas de decisión, publicación de resultados nulos y de afirmaciones más acotadas, y por qué importan.
- **F2** (major, segment 14): En «cuya prueba principal salió más acotada», la prueba parece ser lo que tiene un alcance más acotado. El inglés se refiere al resultado que arrojó la prueba, que es lo que debe comunicarse al comienzo del estudio.  
  Proposed fix: Si la prueba principal de un estudio arroja un resultado más acotado, el estudio lo indica en sus primeras líneas.
- **F3** (major, segment 17): «Se informó que los resultados no respaldaron ninguna de las dos hipótesis» comunica la falta de respaldo, pero deja implícito que cada hipótesis se publicó con la clasificación formal «no respaldada».  
  Proposed fix: Cada una de las dos hipótesis se reportó como «no respaldada»: en ambos casos, el resultado fue en la dirección opuesta a la prevista.
- **F4** (major, segment 25): «Hasta que uno pase» parece referirse a un año, tamaño o subconjunto, no a una variante de la prueba. Además, «congelado antes de ejecutarse» y «se informa como seguimiento» dejan al protocolo como posible referente, cuando lo que se ejecuta y se presenta como seguimiento es la prueba de la nueva pregunta.  
  Proposed fix: <b>Trocear los datos hasta que algo funcione.</b> Si una prueba falla, no se van probando otros años, tamaños o subconjuntos hasta que alguna variante cumpla la regla. Cada pregunta nueva tiene su propio protocolo, que se congela antes de ponerla a prueba y deja constancia de lo que ya se había observado durante la exploración. La prueba de la nueva pregunta se presenta como seguimiento, no como la prueba original.
- **F5** (major, segment 28): «Uno que fue el único intento mostrado» confunde el hallazgo con el intento que lo produjo. La distinción es entre un hallazgo que se sostuvo tras muchos intentos y otro para el que solo se mostró el intento del que salió.  
  Proposed fix: Los lectores no pueden distinguir entre un hallazgo que se sostuvo tras muchos intentos y otro del que solo se mostró el intento que lo produjo.

## Could not verify

Nothing listed.

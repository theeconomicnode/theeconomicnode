# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `1f1d6327ae72361d3448cdfe01ec7a5b9bdafd97d1bec07488b41a29f201039c`; 5006 tokens in, 4773 out; about $0.06.

## Verdict

Solo después de aplicar las correcciones indicadas. El título del segmento 1 cambia el compromiso metodológico: el original dice que las pruebas se sellan antes de examinar los resultados, no antes de que estos existan.

## Findings

- **F1** (critical, segment 1): «Las pruebas antes del resultado» omite «our», cambia el plural «results» por el singular y sustituye «before looking at the results» por una formulación que sitúa el sellado antes del resultado mismo, no antes de verlo.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (minor, segment 2): «Se escriben» puede referirse a la redacción de las pruebas; «are written down» pone el énfasis en que quedan documentadas por escrito.  
  Proposed fix: Por qué las pruebas de cada estudio se dejan por escrito y se sellan en el tiempo en Bitcoin antes de examinar los datos de confirmación, y qué demuestra eso y qué no.
- **F3** (minor, segment 9): «El patrón» presupone un patrón ya identificado; el original dice «a pattern», sin identificar uno en particular.  
  Proposed fix: Si las pruebas se eligen cuando los resultados ya están a la vista, es fácil, incluso sin querer, escoger la ventana, el umbral o el grupo de comparación que haga que un patrón parezca lo más marcado posible.
- **F4** (major, segment 10): «Si se supera o no cada prueba» añade que las reglas se aplican individualmente a cada prueba. «Pass/fail rules» no especifica ese alcance.  
  Proposed fix: La defensa habitual en la investigación empírica es el prerregistro: fijar las hipótesis, las definiciones, las pruebas y las reglas para decidir si se aprueba o no antes de examinar los datos de confirmación.
- **F5** (major, segment 23): «Ya existía cuando se creó ese bloque» puede sugerir que el archivo tuvo que existir antes de la creación del bloque. «No later than that block» fija un límite inclusivo: a más tardar en ese bloque.  
  Proposed fix: Cualquiera que tenga el protocolo y su prueba puede comprobar, con las cabeceras de bloque de Bitcoin, que el archivo existía a más tardar en el momento correspondiente a ese bloque. No hace falta confiar en nosotros ni en los servidores de calendario.

## Could not verify

- No se incluyó el bloque de código con los dos comandos mencionados en los segmentos 24 y 25, así que no pude cotejarlo.

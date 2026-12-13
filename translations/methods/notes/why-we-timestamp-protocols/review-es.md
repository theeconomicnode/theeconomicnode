# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8fa5def0595859b87a468c84f54457cc2d7af296a028c73ce77721cf83f31c04`; 7581 tokens in, 2183 out; about $0.02.

## Verdict

Only after the fixes below. The title and description need to identify the action as timestamping, and the December 13 update needs to preserve the limit on what the late proof establishes.

## Findings

- **F1** (major, segment 1): “Sellamos nuestras pruebas” can mean that the tests are sealed or finalized. It does not say that they receive a timestamp, as the English title does.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (major, segment 2): “Las sellamos en Bitcoin” does not explicitly say that the operation on Bitcoin is timestamping. It can be read as saying that the tests themselves are recorded there.  
  Proposed fix: Por qué escribimos las pruebas de cada estudio antes de la ejecución de confirmación y les ponemos un sello de tiempo en Bitcoin, qué demuestra eso y en qué hemos fallado.
- **F3** (critical, segment 39): “Existía en esa fecha posterior” says the protocol existed on that later date. “Existed by that later date” gives only an upper bound: the proof establishes that the protocol existed no later than that date.  
  Proposed fix: Esa prueba solo demuestra que el protocolo existía a más tardar en esa fecha posterior.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24 and 25 were not included, so their reproduction could not be checked.

# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `b044c8a4dfa16acda1a056aa08c5fdfaa7e2a03ff09da2b854566991a9068168`; 7585 tokens in, 2271 out; about $0.02.

## Verdict

Only after the fixes below. The title omits the time element, the description can be read as saying the team writes test code rather than documents its tests, and the December 13 update does not use the fixed term for the public protocol ledger.

## Findings

- **F1** (major, segment 1): “Sellamos nuestras pruebas” says the tests are sealed, but does not say they are timestamped. That distinction is central to the title.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (major, segment 2): “Escribimos las pruebas” can mean writing or implementing the tests. “Write down each study’s tests” refers to documenting them before the confirming run.  
  Proposed fix: Replace “escribimos las pruebas de cada estudio” with “dejamos por escrito las pruebas de cada estudio”.
- **F3** (major, segment 39): “Registro público de protocolos” uses the same generic term as the research register for a different record. The English calls this record a “ledger,” for which the glossary specifies “registro contable”.  
  Proposed fix: Replace “nuestro registro público de protocolos” with “nuestro registro contable público de protocolos”.

## Could not verify

- Segment 9: “Output size” does not specify whether it means the output amount or its size in bytes. The intended measure cannot be determined from the excerpt.
- Segments 24–25: The two OpenTimestamps commands are described but not supplied, so their preservation could not be checked.

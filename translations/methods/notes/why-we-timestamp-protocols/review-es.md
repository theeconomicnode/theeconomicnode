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

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 12, 19, 24, 38, 39, 42, 45, 51, 52, 55, 60] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to make clear which data stayed out of exploration, what readers can check against Bitcoin’s public record, and which run each late timestamp followed.

- **F4** (major, segment 19): «Datos reservados fuera de la exploración» can read as saying that the data were set aside outside the exploratory phase, rather than that they were kept out of the exploration. That distinction matters for the strength of the confirmation.  
  Proposed fix: Algunos estudios posteriores usaron datos que se habían reservado y no se habían utilizado en la exploración.
- **F5** (major, segment 38): «Comprobarlos con Bitcoin» presents Bitcoin as the tool used to check the materials without making clear that its public record is what readers check them against.  
  Proposed fix: de modo que cualquiera puede cotejarlos con el registro público de Bitcoin.
- **F6** (major, segment 38): «How our methods work» is descriptive link text, not a cited title. Leaving it in English and putting the Spanish outside the link leaves the link itself without a Spanish label.  
  Proposed fix: Consulte <a href="/methods/">cómo funcionan nuestros métodos</a> para conocer todas las etapas que sigue cada estudio.
- **F7** (critical, segment 39): In «solo después de la ejecución» and «antes o después de la ejecución», the repeated definite singular can point back to the second study’s run. The disclosure is about when each protocol was timestamped relative to its own run.  
  Proposed fix: Varios otros protocolos congelados desde el 10 de diciembre también recibieron su sello de tiempo solo después de su respectiva ejecución. El 13 de diciembre añadimos todos los protocolos que habíamos congelado hasta entonces a nuestro registro contable público de protocolos, con sus fechas reales y una indicación de si el sello de tiempo de cada protocolo era anterior o posterior a la ejecución correspondiente; no se cambió ninguna fecha.

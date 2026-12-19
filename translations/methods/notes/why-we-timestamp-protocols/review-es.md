# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `44e9b962831d677cd044bb370e5b4d25a6bfe0cf4f0d19b7291c44b8987440d2`; 8949 tokens in, 2739 out; about $0.02.

## Verdict

Only after the fixes below. The title should explicitly refer to timestamping, and the description and publication disclosure should state clearly what is documented and how readers can verify it.

## Findings

- **F1** (major, segment 1): «Sellamos nuestras pruebas» can mean sealing or finalizing the tests; it does not say that they receive a timestamp.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (major, segment 2): «Escribimos las pruebas» can mean drafting or coding the tests. The English says the tests are put on record before the confirming run.  
  Proposed fix: dejamos por escrito las pruebas de cada estudio antes de la ejecución de confirmación
- **F3** (major, segment 36): «Una declaración de si el protocolo se siguió exactamente, con cualquier desviación» does not clearly say that the statement lists every deviation.  
  Proposed fix: una declaración que indique si el protocolo se siguió exactamente y que enumere todas las desviaciones, si las hubo
- **F4** (major, segment 36): «Comprobarlos frente a Bitcoin» does not clearly identify Bitcoin's public record as the evidence readers can use to check the published materials.  
  Proposed fix: para que cualquiera pueda cotejarlos con la cadena de bloques de Bitcoin
- **F5** (major, segment 36): The cited study, «Does anyone price in bitcoin?», lacks the bracketed Spanish title required for citations to the project's own pages, leaving its research question untranslated.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [¿Alguien fija precios en bitcoin?]

## Could not verify

- The two OpenTimestamps commands described in segments 24–25 are not included in the supplied material, so their preservation could not be checked.

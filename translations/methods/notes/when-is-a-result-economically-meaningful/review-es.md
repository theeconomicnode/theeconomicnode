# Translation review: /es/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `370a67b17581b170be1ad25c0861859838771294ee5d6d7f672777cdbe18db6d`; 8104 tokens in, 2887 out; about $0.02.

## Verdict

Only after the fixes below. The translation should distinguish what a test can detect from what it actually detects, and what the test measures from the result it produces.

## Findings

- **F1** (critical, segment 2): “Lo que la prueba detecta” describes what the test actually detects. The English says “what the test can detect”: the capability specified before seeing the data.  
  Proposed fix: Replace “lo que la prueba detecta” with “lo que la prueba puede detectar”.
- **F2** (major, segment 14): “Cada resultado que evalúa” and “del resultado evaluado” can be read as referring to findings already obtained. Here “outcome” is the variable being tested; detection capability depends on which variable the test measures, not on the result it returns.  
  Proposed fix: Use “Lo que este diseño puede revelar para cada variable de resultado que evalúa. La detección depende del diseño y de la variable evaluada, así que se declara prueba por prueba”.

## Could not verify

Nothing listed.

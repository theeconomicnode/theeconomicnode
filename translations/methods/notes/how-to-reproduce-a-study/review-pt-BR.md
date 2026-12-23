# Translation review: /pt/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7e83277c6217137d17068786c2c1105f5f8353dd1dce649b852d79009b7c31f5`; 15363 tokens in, 2478 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to make clear that the script rebuilds all twelve files across tables and charts, and that the fingerprint in the data-verification step is the fingerprint of the data.

## Findings

- **F1** (critical, segment 6): “Refaz as doze” points back to the feminine noun “tabelas” and can be read as saying the script rebuilds twelve tables, rather than all twelve files across tables and charts.  
  Proposed fix: um script curto baixa os dados, o código e os doze arquivos que publicamos (tabelas e gráficos). Em seguida, recria todos esses arquivos no seu computador e diz se as suas cópias são idênticas às nossas.
- **F2** (major, segment 14): In “A impressão digital deles”, “deles” can refer to “os testes” rather than “os dados”. The English says the study records the fingerprint of the data.  
  Proposed fix: A impressão digital dos dados está registrada no estudo.

## Could not verify

- Whether the bracketed Portuguese titles match the titles used on the linked pages; those pages were not supplied.

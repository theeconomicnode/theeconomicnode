# Translation review: /es/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `690fde9adce5b8593aa6b240408b286b16207976e883733833213c879c6f7eb0`; 15379 tokens in, 2932 out; about $0.06.

## Verdict

Only after the fixes below. The description should identify what readers compare, the example should make clear that twelve is the combined total of tables and charts, and the note should preserve the redistribution limitation without adding a claim about rights.

## Findings

- **F1** (major, segment 2): In the standalone description, «y compararlos» can read as an instruction to compare the tables and charts with one another, rather than to compare the rebuilt versions with the published originals.  
  Proposed fix: No tiene por qué fiarse de nuestras cifras: cómo reconstruir cada tabla y cada gráfico de un estudio sobre Bitcoin a partir de sus datos y su código publicados, y comparar las copias con los originales.
- **F2** (critical, segment 6): «Las doce tablas y gráficos» followed by «las doce» points to twelve tables alone. The English counts twelve items in total across both tables and charts.  
  Proposed fix: Un script breve descarga sus datos, su código y los doce archivos que publicamos, entre tablas y gráficos. Luego vuelve a generar los doce archivos en su computadora y le dice si sus copias son idénticas a las nuestras.
- **F3** (critical, segment 27): «No tenemos derecho a redistribuir» asserts a lack of redistribution rights. The English says the series is not theirs to redistribute without specifying the legal basis.  
  Proposed fix: La comprobación de los días tranquilos necesita una serie diaria de precios máximos y mínimos que no nos corresponde redistribuir.

## Could not verify

Nothing listed.

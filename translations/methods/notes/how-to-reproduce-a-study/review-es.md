# Translation review: /es/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5f35c114f18f66d84b8e58adc1e7bdbd4083b333ed8cc28e7be9fd8b4a1fe71a`; 15381 tokens in, 2822 out; about $0.06.

## Verdict

Only after the fixes below. The standalone description leaves the comparison unclear, and the example can be read as saying that twelve tables, rather than twelve tables and charts in total, are rebuilt.

## Findings

- **F1** (major, segment 2): In «con sus datos y código publicados, y compararlos», «compararlos» can refer to the data and code. The standalone description does not make clear that readers compare the rebuilt tables and charts with the published versions.  
  Proposed fix: No tiene por qué fiarse de nuestras cifras: aprenda a reconstruir todas las tablas y todos los gráficos de un estudio sobre Bitcoin a partir de sus datos y su código publicados, y a comparar cada resultado con su versión publicada.
- **F2** (critical, segment 6): «Las doce tablas y gráficos» followed by «las doce» makes the number appear to refer to the tables alone. The English counts twelve tables and charts in total and says that the script rebuilds all twelve.  
  Proposed fix: <b>Por ejemplo:</b> para el estudio <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [¿Hay algo con precio en bitcoin o todo está en dólares?], un script breve descarga sus datos y su código, así como las tablas y los gráficos que publicamos (doce en total). Luego vuelve a generar todas las tablas y todos los gráficos en su computadora y le dice si sus copias son idénticas a las nuestras.

## Could not verify

- Whether the link labels in segments 10 and 26 are descriptive phrases or official page titles subject to the glossary’s citation rule; the linked pages were not supplied.

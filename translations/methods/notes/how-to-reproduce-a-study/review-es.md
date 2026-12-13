# Translation review: /es/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `75311ec3d03957e1bc71fe92f131741f03fa4a138e9423f6e58caccbcc58897a`; 6041 tokens in, 3271 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish generated files from research results and preserve the English wording on certainty, redistribution rights, and the deadline for detecting a failed rebuild.

## Findings

- **F1** (major, segment 2): “No tiene que creernos” turns a statement about not having to take the authors’ numbers on trust into a broader statement about not having to believe the authors.  
  Proposed fix: No tiene por qué fiarse de nuestras cifras:
- **F2** (critical, segment 10): “Demuestra que” makes the claim more conclusive than “It shows that.”  
  Proposed fix: Muestra que nada de la página se editó a mano ni depende de un paso que no hayamos publicado.
- **F3** (major, segment 12): “Cómo enviarnos una” leaves the reader unsure whether to submit a replication or an impugnación. “One” refers to a replication.  
  Proposed fix: Nuestra <a href="/challenge/">página de impugnaciones</a> explica cómo enviarnos una replicación.
- **F4** (major, segment 15): “Los resultados publicados” suggests that the directory contains research results specifically. “The published outputs” refers to generated files, including tables and charts.  
  Proposed fix: los archivos de salida publicados en <code>outputs/</code>
- **F5** (major, segment 17): “Los doce resultados publicados” and “cada resultado” make the twelve items sound like research results rather than files the script downloads and rebuilds.  
  Proposed fix: Este script descarga el código y los datos del estudio #1 y los doce archivos de salida publicados que figuran en su página de materiales, imprime la huella digital de los datos, reconstruye cada archivo de salida y compara las dos carpetas.
- **F6** (major, segment 19): “Un resultado publicado” describes a research result rather than a generated file; “significan los resultados de las pruebas” then fails to say clearly that the test results, tables, and charts all match.  
  Proposed fix: Un archivo de salida publicado que la reconstrucción no produjo se indica como "Only in published", un archivo que la reconstrucción escribió y que no publicamos como "Only in rebuilt", y cualquier cambio como "Files … differ". Que los doce archivos coincidan byte a byte significa que coinciden los resultados de las pruebas, todas las tablas y todos los gráficos, hasta el último byte de cada SVG.
- **F7** (critical, segment 21): “Con la garantía práctica” can be read as a guarantee, whereas the English limits the claim to the practical level of assurance SHA-256 provides.  
  Proposed fix: Si la huella digital que obtiene coincide, tiene la misma tabla que se usó en las pruebas, con el grado de certeza práctica que ofrece SHA-256.
- **F8** (major, segment 23): “Dibuja las tablas” suggests that the script renders the tables as drawings, rather than generating the page’s tables and charts from the results.  
  Proposed fix: y luego genera las tablas y los gráficos de la página a partir de los resultados.
- **F9** (critical, segment 24): “No nos corresponde redistribuir” can mean redistribution is not the authors’ responsibility. The English identifies a limit on their right to redistribute the price series.  
  Proposed fix: La comprobación de los días tranquilos necesita una serie diaria de precios máximos y mínimos que no tenemos derecho a redistribuir.
- **F10** (major, segment 24): “Su resultado congelado” blurs the distinction between the check’s empirical result and the frozen output file that is published unchanged.  
  Proposed fix: Su archivo de salida congelado se publica sin cambios (<code>data/calm_day_results.json</code>)
- **F11** (major, segment 26): “La carpeta de resultados completa” can be read as a folder of research results. The automatic comparison covers the entire folder of generated files.  
  Proposed fix: Compara en ambos sentidos todo el contenido de la carpeta de archivos de salida:
- **F12** (critical, segment 26): “Se detectaría en una semana” can mean detection after a week. “Within a week” sets an upper bound.  
  Proposed fix: se detectaría en un plazo máximo de una semana.
- **F13** (critical, segment 30): “Demuestra” strengthens what reproduction establishes, while “No demuestra” weakens the limitation by saying only that reproduction does not prove what the English says it does not show.  
  Proposed fix: Reproducir un estudio muestra que sus resultados publicados se derivan de sus datos y su código publicados. No muestra que la extracción de los datos de la cadena de bloques fuera correcta, ni que la interpretación del estudio sea acertada.

## Could not verify

- The script and sample terminal output referred to in segments 17–19 were not included, so they could not be checked against the surrounding text.

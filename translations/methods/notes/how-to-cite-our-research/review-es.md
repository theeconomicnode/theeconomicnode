# Translation review: /es/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c698ef2915a7f643592aafa96b23532fdd9ae33b9afb497ad086586b4c2f0e42`; 7181 tokens in, 4747 out; about $0.03.

## Verdict

Only after the fixes below. The Spanish needs to make clear what is disclosed about the timing of confirmatory tests, what the rounding comparison measures, and which reviews are not journal peer review.

## Findings

- **F1** (major, segment 5): “Los mismos matices” can mean the same nuances of wording. Here “the same qualifications” means the caveats that qualify the findings.  
  Proposed fix: la misma versión, las mismas cifras y las mismas salvedades
- **F2** (major, segment 23): “Si la prueba se diseñó antes de examinar los datos pertinentes se indica por separado” can be read as saying the timing is disclosed only if the test was designed before the data were examined. The English says the note states separately whether or not that was the case.  
  Proposed fix: Se indica por separado si la prueba se diseñó antes de que se examinaran los datos pertinentes.
- **F3** (major, segment 29): “Como una obra en curso” can imply that the published study is unfinished. The English distinguishes the study as a continuing work across versions from any one fixed version.  
  Proposed fix: Use el DOI de todas las versiones solo cuando se refiera al estudio en su conjunto, a lo largo de sus sucesivas versiones.
- **F4** (major, segment 30): “Su descarga de datos” reads as the act of downloading the data, not the downloadable data that are saved to the archive.  
  Proposed fix: Con independencia de los DOI, la página de cada estudio publicado, su página de materiales de investigación, los datos que ofrece para descargar y sus archivos de código se guardan en el <a href="https://web.archive.org/">Internet Archive</a> tras la publicación, y el repositorio público se envía a <a href="https://www.softwareheritage.org/">Software Heritage</a>.
- **F5** (major, segment 32): “Las salidas pequeñas son redondas” leaves the measured property implicit: it is the output amount that is round. “En escalones de 10 000 sats” and “en escalones de 1000 sats” can be read as amount bands rather than multiples of those increments.  
  Proposed fix: El estudio #1 encuentra que, entre las salidas de importe pequeño, los importes redondos en dólares son más frecuentes que los múltiplos de 10 000 sats, pero no más frecuentes que los múltiplos de 1000 sats.
- **F6** (major, segment 33): “No son una revisión por pares de una revista” can take “nuestros estudios” as its subject, making the sentence say that the studies are not themselves a review. The English “They” is also ambiguous, but the warning is that the adversarial reviews should not be represented as journal peer review.  
  Proposed fix: Esas revisiones no son revisiones por pares de revistas académicas, y una cita no debe dar a entender que lo sean.
- **F7** (major, segment 34): “El cambio” can be read as currency exchange. In this list of what transaction outputs include, “change” means funds returned to the sender.  
  Proposed fix: Nuestras medidas cuentan salidas de transacción, incluidas las salidas de cambio (fondos que vuelven al remitente) y las de transferencias agrupadas.

## Could not verify

- The BibTeX example introduced in segment 15, the dataset entry introduced in segment 19, and the Python snippet and its output introduced in segments 25–26 were not included.

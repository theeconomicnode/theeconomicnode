# Translation review: /es/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `efe7062e692fdca6d925cf2ccc5a16b30f623bc8b0689f4e04b36d004ce45dcf`; 16450 tokens in, 4204 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to restore the distinction between quoting and citing, correct the usual timeframe for DOI availability, and clarify several instructions readers need to cite the research accurately.

## Findings

- **F1** (major, segment 1): «Se cita o se menciona» replaces the distinction between quoting a study verbatim and giving its bibliographic reference with a distinction between citing and merely mentioning it.  
  Proposed fix: ¿Cómo citar textualmente uno de nuestros estudios o indicar su referencia?
- **F2** (major, segment 4): «Se cita o se menciona» drops quoting verbatim from the page heading and adds mere mention instead.  
  Proposed fix: ¿Cómo citar textualmente uno de nuestros estudios o indicar su referencia?
- **F3** (major, segment 10): The instruction gives only «Cite this study» as the label to look for, while segments 5 and 15 also identify it as «Citar este estudio». A reader on a Spanish study page may not know which section to open.  
  Proposed fix: En cualquier página de estudio, abra <b>Cite this study</b> [Citar este estudio] después del artículo
- **F4** (major, segment 28): «La línea "no muestra" del estudio» reads like the name or literal contents of a line, rather than the study's statement of what its evidence does not show.  
  Proposed fix: además de la frase en la que el estudio indica qué no muestra
- **F5** (major, segment 30): «Citar con ella la línea "no muestra"» does not clearly tell readers to reproduce the study's limitation alongside the number, rather than merely refer to it.  
  Proposed fix: Si reproduce textualmente una cifra, incluir también la frase en la que el estudio indica qué no muestra es la forma más sencilla de evitar que su lector le atribuya más de lo que el estudio respalda.
- **F6** (major, segment 32): «Un trabajo en curso» suggests that the all-versions DOI is only for a study still being worked on. The distinction is between referring to one exact version and referring to the study as a whole across versions.  
  Proposed fix: use el DOI de todas las versiones solo cuando se refiera al estudio en su conjunto, a través de sus sucesivas versiones.
- **F7** (critical, segment 33): «Normalmente en el día siguiente a la publicación» points to the next calendar day. «Usually within a day of publication» gives an elapsed time and includes same-day availability.  
  Proposed fix: Un estudio nuevo los muestra una vez hecho su depósito, normalmente en el plazo de un día desde su publicación;
- **F8** (major, segment 35): «10 000 sats» is the first use of «sats» on the page, but the required definition is missing. Readers unfamiliar with Bitcoin cannot place the unit used in the comparison.  
  Proposed fix: los múltiplos de 10 000 sats (un sat es la cienmillonésima parte de un bitcoin), pero no más frecuentes que los múltiplos de 1000 sats.
- **F9** (major, segment 37): «Salidas de cambio» does not identify «change» as «vuelto» at first use and may be read as referring to exchange. «Transferencias agrupadas» does not clearly convey that the transfers are batched.  
  Proposed fix: Nuestras medidas cuentan salidas de transacciones, que incluyen el cambio (vuelto) y las transferencias por lotes.
- **F10** (major, segment 55): The bracketed title repeats «se cita o se menciona», dropping the distinction between quoting verbatim and giving a reference. It should match the corrected page title.  
  Proposed fix: [¿Cómo citar textualmente uno de nuestros estudios o indicar su referencia?]

## Could not verify

- The exact Spanish title of the linked study and the exact label displayed for «Cite this study» on Spanish study pages were not supplied.
- The BibTeX and Python examples and the Python output referenced in the prose were not included in the numbered segments.

## Minimal-diff review, 2026-12-28

Segments [19, 33] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 33 should make clear that the downloadable data themselves are archived.

- **F11** (major, segment 33): «Su descarga de datos» can be read as the act of downloading or the download feature, rather than the downloadable data that the English says are saved to the Internet Archive.  
  Proposed fix: Replace «su descarga de datos» with «sus datos descargables».

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Sí. El segmento 19 es suficientemente fiel al inglés para publicarse como traducción identificada.

None.

## Minimal-diff review, 2026-12-31

Segments [19, 33] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yes. Segments 19 and 33 are faithful enough to publish as a labelled translation. Neither requires a critical or major fix.

None.

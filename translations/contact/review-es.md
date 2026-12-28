# Translation review: /es/contact/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `238ad62f3cca5c0958fac2e88f5464c7cb394d53c5c65a69d23ddfab8a77af79`; 12098 tokens in, 2454 out; about $0.02.

## Verdict

Solo después de aplicar las correcciones indicadas. La traducción debe conservar el alcance de las consultas de medios y de las propuestas de financiación, y dejar claras la vía para impugnar un hallazgo, la limitación sobre los datos que se publican y la opción de recibir estudios por correo electrónico.

## Findings

- **F1** (major, segment 2): «Consultas de prensa» puede entenderse como una invitación limitada a la prensa escrita. «Media inquiries» abarca consultas de cualquier medio de comunicación.  
  Proposed fix: consultas de medios de comunicación
- **F2** (major, segment 12): «Utilice en su lugar impugnar nuestra investigación» no identifica con claridad qué debe utilizar el lector. El original remite a una vía distinta del contacto general para que se publique una respuesta a la objeción.  
  Proposed fix: Si cree que un hallazgo es erróneo, use en su lugar la página para <a href="/challenge/">impugnar nuestra investigación</a>, de modo que se publique una respuesta a su objeción.
- **F3** (major, segment 14): «Becas» puede leerse como ayudas concedidas a personas. «Grants» también abarca subvenciones para proyectos de investigación.  
  Proposed fix: Propuestas de apoyo sin restricciones a la investigación, financiación institucional y subvenciones.
- **F4** (major, segment 15): «Consultas de prensa» puede dar a entender que la sección se dirige solo a la prensa escrita, mientras que «Media inquiries» incluye a otros medios.  
  Proposed fix: Consultas de medios de comunicación
- **F5** (major, segment 21): «Publicamos solo agregados» no deja claro para un lector general que se publican únicamente datos resumidos en conjunto, no datos individuales.  
  Proposed fix: Solo publicamos datos agregados.
- **F6** (major, segment 23): «Por correo» puede referirse al correo postal, un canal que el original no ofrece. «By email» especifica el correo electrónico.  
  Proposed fix: por correo electrónico o RSS

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Clarify that the service evaluates a claim or a metric the reader relies on, and add the Spanish title to the link to Work With Us.

- **F7** (major, segment 18): In “una afirmación o una medida en la que usted se apoya,” “medida” can read as a policy or action rather than a metric, and “en la que usted se apoya” can read as modifying only “medida.” The English qualification applies to either a claim or a metric.  
  Proposed fix: comprobar si se sostiene una afirmación en la que usted se basa o si es fiable una métrica en la que usted se basa
- **F8** (major, segment 18): The link label “Work With Us” leaves the destination in English only. The fixed rule for naming the site's own pages requires the English title followed by its Spanish translation in brackets, using the wording already shown in segment 17.  
  Proposed fix: <a href="/work-with-us/">Work With Us [Trabaje con nosotros]</a>

## Minimal-diff review, 2026-12-28

Segments [14, 18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 18 needs to make clear what the team can test and identify the linked page by both its English and Spanish titles.

- **F9** (major, segment 18): In «una afirmación o una medida en la que usted se apoya», «medida» can mean an action or policy rather than a metric, and «en la que usted se apoya» can be read as applying only to «medida». The English refers to either a claim or a measure the reader relies on.  
  Proposed fix: comprobar si se sostiene una afirmación en la que usted se basa o una métrica que utiliza como referencia
- **F10** (major, segment 18): The link label «Work With Us» omits the required Spanish title, «Trabaje con nosotros», which is also the heading used immediately above. A Spanish reader may not recognize that the link points to the corresponding page.  
  Proposed fix: <a href="/work-with-us/">Work With Us [Trabaje con nosotros]</a>

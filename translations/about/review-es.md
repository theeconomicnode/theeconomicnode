# Translation review: /es/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ef6af512827c5f8274801ac454d1b7cd9844c4dec745ffa750a6bbf5dbb25210`; 15096 tokens in, 4121 out; about $0.07.

## Verdict

Publicable como traducción identificada como tal solo después de aplicar las correcciones indicadas y confirmar la lectura del segmento 18.

## Findings

- **F1** (major, segment 18): «En etapas iniciales en Bitcoin y en empresas de tecnología» presenta Bitcoin como una inversión directa distinta de la inversión en empresas. En «Bitcoin and technology companies», la lectura más probable es que «companies» se aplica a ambos sectores; además, en esta página el activo se escribe «bitcoin».  
  Proposed fix: Si se confirma que ambos términos modifican «companies»: «y experiencia como inversor en empresas vinculadas a Bitcoin y en empresas tecnológicas, en ambos casos en sus etapas iniciales».
- **F2** (major, segment 26): «Los resultados que no encontraron nada» atribuye la búsqueda a los resultados y puede dar a entender que no se obtuvo ningún resultado. El inglés dice que sí hubo resultados y que se publican aunque no se detectara lo que se buscaba.  
  Proposed fix: <b>También se publican los resultados cuando no se detecta lo que se buscaba.</b> El <a href="/research/">registro de investigaciones</a> enumera todos los resultados, incluidos aquellos en los que no se detectó lo que se buscaba, los más acotados y los no concluyentes.
- **F3** (major, segment 43): «Aprobada por personas» sugiere que intervienen varias personas en la aprobación. «Human-approved» solo distingue la aprobación humana del trabajo dirigido por IA, y el texto especifica que un editor aprueba cada publicación.  
  Proposed fix: <b>Dirigida por IA, con aprobación humana</b>
- **F4** (major, segment 46): «El nivel de exigencia de la evidencia» no deja claro que lo que debe seguir siendo exigente es el estándar aplicado a la evidencia, no la evidencia en sí. Esa condición limita la afirmación sobre lo que puede hacer la IA.  
  Proposed fix: «pero solo si se mantiene un estándar de evidencia exigente:»

## Could not verify

- Segmento 18: el texto no permite confirmar si «Bitcoin and technology companies» se refiere a empresas de dos sectores o si «Bitcoin» designa una inversión directa separada.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should make clear what the project does not sell, that the test plan is locked before the run, that the project credits its sources, and that the AI disclosure does not imply multiple human approvers.

- **F5** (major, segment 5): In «no una empresa que vende bitcoin ni un producto de trading», «ni un producto de trading» can read as a second description of what the project is not, rather than as a second thing the company would sell.  
  Proposed fix: Es un pequeño proyecto de investigación independiente, no una empresa que venda bitcoin o que venda un producto para operar en los mercados.
- **F6** (critical, segment 24): «Se escribe y se fija» says the plan is written and set, but does not make clear that it is locked against changes before the run that confirms the result.  
  Proposed fix: El plan de pruebas de cada estudio se pone por escrito y queda cerrado a modificaciones antes de la ejecución que confirma el resultado, y luego se publica con el estudio.
- **F7** (major, segment 37): «Reconocemos los datos y los trabajos previos» can mean merely acknowledging them; the English says the project gives credit for the data and prior work it uses.  
  Proposed fix: y damos crédito a las fuentes de los datos y a los trabajos previos que usamos.
- **F8** (major, segment 44): «Aprobada por personas» can imply that several people approve the work. «Human-approved» contrasts human approval with AI direction without implying multiple approvers; the text identifies the founder as the person who approves each publication.  
  Proposed fix: <b>Dirigida por IA, con aprobación humana</b><span>Los sistemas de IA participan en cada paso de cada estudio, junto con el fundador, que elige las preguntas y aprueba cada publicación; sistemas de IA independientes, de otro desarrollador, revisan el trabajo.</span>

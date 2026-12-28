# Translation review: /es/independence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1fea9a2fb64ea4fe9421e13625477d74484090479887d9821a98989103c2eb13`; 13856 tokens in, 3791 out; about $0.03.

## Verdict

Only after the fixes below. The Spanish needs to distinguish testing a claim from proving it and state more precisely what sponsors and clients can access, what data are not sold, and which companies may be named.

## Findings

- **F1** (major, segment 10): «La prueba de una afirmación» can mean proof that the claim is true. The English offers to test the claim, without promising to substantiate it.  
  Proposed fix: Un cliente puede pagarnos por un trabajo de investigación, como una indagación, un informe breve o una evaluación que ponga a prueba una afirmación.
- **F2** (major, segment 13): «En el alcance por escrito» does not clearly identify where the decision is recorded. The English specifies the written scope of work, not merely that the decision is written down.  
  Proposed fix: Dejamos constancia de qué vía se aplica en el documento que define el alcance del trabajo, antes de aceptar dato alguno, y el cliente no puede cambiarla después de ver los hallazgos.
- **F3** (major, segment 16): «Los tamaños, las muestras» does not tell readers what varies in size or what the samples are. In context, the link points to engagement options and examples of the work.  
  Proposed fix: Véase <a href="/review/">Work With Us</a> [Trabaje con nosotros] para conocer las opciones de alcance, ver ejemplos del trabajo y saber cómo funciona un encargo.
- **F4** (critical, segment 21): «No tienen […] revisión de borradores, ni hallazgos anticipados» can be read as saying sponsors are not provided with a draft review or preliminary findings. The policy bars sponsors from reviewing drafts and from receiving findings early, even if those findings are final.  
  Proposed fix: Los patrocinadores no tienen derecho de veto ni pueden revisar borradores. Tampoco reciben hallazgos por adelantado ni hallazgos confidenciales, ni tienen acceso a nuestro material de trabajo privado.
- **F5** (critical, segment 28): «Los datos que los respaldan» can limit the confidentiality rule to data that support the findings. The English covers all data underlying the unpublished findings.  
  Proposed fix: Los clientes de asesoría nunca ven hallazgos sin publicar ni los datos en los que se basan esos hallazgos.
- **F6** (major, segment 30): «Resultados que no encontraron nada» makes the results the thing doing the looking and obscures the commitment to publish results even when the research did not detect anything.  
  Proposed fix: Publicamos los resultados de las investigaciones en las que no encontramos nada, los hallazgos más acotados y las correcciones, incluidos los hallazgos que contradicen narrativas populares.
- **F7** (critical, segment 34): «Datos anteriores» reads as historical data. In context, «earlier» refers to access ahead of public release, so the translation changes what the project promises not to sell.  
  Proposed fix: Nunca vendemos acceso anticipado a los datos ni datos más detallados o de acceso privilegiado.
- **F8** (critical, segment 37): «Empresas privadas» commonly means companies that are not state-owned, which can include listed companies. The next sentence permits naming listed companies, so the translation blurs the boundary of the privacy rule.  
  Proposed fix: Nunca identificamos a particulares, empresas que no cotizan en bolsa ni direcciones sin publicar de nadie. Las empresas que cotizan en bolsa pueden nombrarse a partir de sus propias declaraciones públicas, y no vinculamos las tenencias publicadas de las empresas con direcciones sin publicar.

## Could not verify

- Segment 16: the exact engagement categories meant by «sizes» and the approved Spanish title of the linked page could not be verified from the supplied text.

## Minimal-diff review, 2026-12-28

Segments [10, 34] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 10 needs no substantive change. Segment 34 should distinguish publicly available research from publicly funded research and make clear that early access to data is never sold.

- **F9** (major, segment 34): “La investigación pública” can be read as public-sector or publicly funded research. Here “public” refers to availability.  
  Proposed fix: La investigación de acceso público es gratuita, al igual que los datos y el código necesarios para reproducirla.
- **F10** (major, segment 34): “Datos anticipados” can suggest forecasts rather than data made available ahead of public release. It obscures the commitment not to sell early access.  
  Proposed fix: Nunca vendemos acceso anticipado a los datos ni datos más detallados o privilegiados.

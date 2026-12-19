# Translation review: /es/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `26c7588b53d38c7fd3a4c7739a474a967926603d210271137910fcda07a62ad8`; 9997 tokens in, 4587 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to tie the opening limitation to the studies, make the limits of the rounding evidence clear, and clarify what the studies say about block space and the mining difficulty adjustment.

## Findings

- **F1** (critical, segment 2): “Qué hallamos y qué no puede mostrarse” drops the studies as the source of the findings and turns what these studies cannot show into an unqualified statement about what cannot be shown. “Como si” can also be read as “as if” rather than as the introduction to an example.  
  Proposed fix: ¿Es la economía de Bitcoin un tema nuevo para usted? Empiece por una pregunta sencilla, por ejemplo, «¿Se gasta o se ahorra el bitcoin?», y vea qué hallaron nuestros estudios y qué no pueden mostrar.
- **F2** (major, segment 36): “Resulta incómodo” does not make clear that the amount looks awkward when expressed in the other currency. “Ni lo que costaba nada” obscures the limitation that roundness does not tell us what anything cost.  
  Proposed fix: Un número redondo como 50 dólares da una cifra poco redonda en bitcoin, y 0.001 BTC da una cifra poco redonda en dólares. Que un importe sea redondo muestra cómo está escrito en la cadena, no qué pensaba alguien ni cuánto costaba algo.
- **F3** (major, segment 47): “Retengan espacio” can sound like pools reserve space rather than deliberately leave available block space unused. That distinction matters to what the study cannot show.  
  Proposed fix: <b>Lo que no muestra:</b> El estudio no puede mostrar que los pools nunca dejen deliberadamente sin usar parte del espacio de los bloques. Si un solo pool lo hiciera, eso no se reflejaría necesariamente en estos totales.
- **F4** (major, segment 55): “El reajuste de la minería” suggests a reset of mining itself rather than the adjustment of mining difficulty identified in segment 57.  
  Proposed fix: [El reajuste de la dificultad de la minería de Bitcoin tienta a los mineros. No hay señales de que actúen en consecuencia]
- **F5** (major, segment 57): “Forzar el reajuste” suggests making the adjustment happen. The study tests whether miners worked together to manipulate the adjustment, not whether they caused it to occur.  
  Proposed fix: <b>Por qué está en esta ruta:</b> Evalúa si los mineros actuaron de forma coordinada para manipular el reajuste de dificultad del ciclo de dos semanas.
- **F6** (major, segment 62): “Retengan espacio” can sound like pools reserve space rather than deliberately leave available block space unused. That distinction matters to what the study cannot show.  
  Proposed fix: <b>Lo que no muestra:</b> El estudio no puede mostrar que los pools nunca dejen deliberadamente sin usar parte del espacio de los bloques. Si un solo pool lo hiciera, eso no se reflejaría necesariamente en estos totales.

## Could not verify

Nothing listed.

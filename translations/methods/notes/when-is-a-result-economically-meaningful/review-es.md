# Translation review: /es/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c018c75d464c57467fc1ac5c1f78b00bb6ba0ff6eb7fecdad736e47b2e6bcd19`; 8107 tokens in, 3035 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish what a test can detect from what it actually detects, preserve what a publishable result must establish, and keep the no-rounding rule scoped to near misses.

## Findings

- **F1** (critical, segment 2): «Lo que la prueba detecta antes de ver los datos» changes detection capability into actual detection and can make «antes de ver los datos» modify detection rather than the advance specification of both items.  
  Proposed fix: Por qué no basta un resultado estadísticamente real: cómo nuestros estudios fijan, antes de ver los datos, el menor efecto relevante y lo que la prueba puede detectar.
- **F2** (critical, segment 10): «Aclarar de forma sustancial qué es lo que no entendemos» weakens «materially establish what we don't»: making a gap in understanding clearer is not the same as establishing what remains unknown.  
  Proposed fix: Debe mejorar de forma sustancial lo que entendemos, o establecer de forma sustancial qué es lo que no entendemos (<a href="/methods/">cómo funcionan nuestros métodos</a>).
- **F3** (major, segment 14): «Cada resultado que evalúa» and «depende del diseño y del resultado» can make detection capability sound as though it depends on the result obtained. Here «outcome» is the variable being tested, not the result the test returns.  
  Proposed fix: Lo que este diseño puede revelar para cada variable de resultado que evalúa. La detección depende del diseño y de la variable de resultado, así que se declara prueba por prueba, en los términos adecuados (un intervalo, una cota o el tamaño de los efectos ya vistos), y no como un único umbral comparable entre estudios.
- **F4** (critical, segment 20): «Si un resultado se queda por debajo del umbral, aunque sea por poco» extends the rule to all results below the threshold. The English sentence states the rule specifically for a near miss.  
  Proposed fix: Si un resultado se queda por poco por debajo del umbral, nunca se redondea al alza a posteriori.

## Could not verify

- Segment 19: The English does not explicitly name the quantity whose fitted ratio is reported. The surrounding text points to turnover, but the segment alone does not establish that reference.

# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `af72aa6a358a6d848cbf2b55f2c4bf6a2d1bf64ad92d1ae0614875e47351fade`; 6778 tokens in, 3308 out; about $0.02.

## Verdict

Publicable como traducción identificada solo después de aplicar las correcciones indicadas.

## Findings

- **F1** (major, segment 1): «Fechamos» significa que ponemos una fecha, no que aplicamos un sello de tiempo. Además, el título queda en desacuerdo con los segmentos 4 y 56.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (minor, segment 2): «Se escriben» expresa la redacción, pero no deja igual de claro que las pruebas quedan documentadas por escrito, como indica «are written down».  
  Proposed fix: Por qué las pruebas de cada estudio se dejan por escrito y se sellan en el tiempo en Bitcoin antes de examinar los datos de confirmación, y qué demuestra eso y qué no.
- **F3** (minor, segment 23): «Con las cabeceras de bloque de Bitcoin» las presenta como un medio de verificación, pero no explicita que son la referencia con la que se coteja la prueba.  
  Proposed fix: Cualquiera que tenga el protocolo y su prueba puede comprobar, cotejando la prueba con las cabeceras de bloque de Bitcoin, que el archivo existía a más tardar en el momento correspondiente a ese bloque.
- **F4** (minor, segment 38): «(«¿Alguien fija precios en bitcoin?»)» pone la traducción del título entre paréntesis y comillas. El glosario exige corchetes al citar una página propia.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [¿Alguien fija precios en bitcoin?]
- **F5** (minor, segment 38): «Verificarlos con Bitcoin» no deja claro que el registro de Bitcoin es la referencia del cotejo, como indica «check them against Bitcoin».  
  Proposed fix: de modo que cualquiera puede cotejarlos con el registro contable de Bitcoin.

## Could not verify

- Los dos comandos del cliente de OpenTimestamps mencionados en los segmentos 24 y 25 no aparecen en el material proporcionado, por lo que no se pudo cotejar su texto ni su formato.

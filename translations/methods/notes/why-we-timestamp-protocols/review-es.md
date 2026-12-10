# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `af72aa6a358a6d848cbf2b55f2c4bf6a2d1bf64ad92d1ae0614875e47351fade`; 6778 tokens in, 4709 out; about $0.03.

## Verdict

Only after the fixes below. The title needs to distinguish timestamping from simply dating a document, and the study citation needs the glossary’s required format. The other fixes clarify what is documented, which data are kept separate, and what serves as the reference for verification.

## Findings

- **F1** (major, segment 1): «Fechamos» means that the tests are dated, not that they receive a timestamp. It also departs from the glossary and from the wording of the same title in segments 4 and 56.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (minor, segment 2): «Las pruebas de cada estudio se escriben» can mean that the tests are drafted. «Are written down» says that the planned tests are put on record.  
  Proposed fix: Por qué las pruebas de cada estudio se dejan por escrito y se sellan en el tiempo en Bitcoin antes de examinar los datos de confirmación, y qué demuestra eso y qué no.
- **F3** (minor, segment 17): «Con datos separados» can be read as using data divided into subsets. The English means that the data used for initial exploration are separate from the confirming data.  
  Proposed fix: La exploración inicial se hace con datos distintos de los de confirmación
- **F4** (minor, segment 23): «Con las cabeceras de bloque de Bitcoin» leaves their role implicit. «Against Bitcoin’s block headers» specifies that the headers are the reference for the check.  
  Proposed fix: Cualquiera que tenga el protocolo y su prueba puede comprobar, tomando como referencia las cabeceras de bloque de Bitcoin, que el archivo existía a más tardar en el momento correspondiente a ese bloque.
- **F5** (minor, segment 38): «(«¿Alguien fija precios en bitcoin?»)» puts the translated title in parentheses and quotation marks. The glossary requires square brackets after the English title when citing a project page.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [¿Alguien fija precios en bitcoin?]
- **F6** (minor, segment 38): «Verificarlos con Bitcoin» presents Bitcoin as a means of verification without saying what the published materials are checked against. The English identifies Bitcoin as the reference.  
  Proposed fix: de modo que cualquiera pueda cotejarlos con los datos de Bitcoin.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included, so their wording and order could not be checked.

# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `10371bdae2d716a491d66b24250d817bc39b78611e145c5481a9e0fb3abe5751`; 5010 tokens in, 3969 out; about $0.05.

## Verdict

Only after the fixes below. The title should use the glossary term for timestamping, and the headings that list what a timestamp cannot prove should not present those points as established facts.

## Findings

- **F1** (major, segment 1): “Fechamos” can mean simply assigning a date. It does not convey timestamping and is inconsistent with the glossary wording used in segments 4 and 50.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (major, segment 10): “Las reglas para decidir si se aprueba o no” leaves unclear what is being approved. “Pass/fail rules” refers to the criteria for passing the tests, not to approval of the study.  
  Proposed fix: las reglas para determinar si se superan o no las pruebas
- **F3** (minor, segment 27): “Cambios hechos sin aviso” can be read as changes made without advance notice. “Silent changes” means changes that go undisclosed, regardless of when notice could have been given.  
  Proposed fix: También hace visibles los cambios no comunicados: un protocolo editado a posteriori ya no coincide con su prueba.
- **F4** (major, segment 29): The indicative “miró” can make it sound as though nobody looked early is an established fact. The heading lists something the timestamp does not establish.  
  Proposed fix: <b>Que nadie haya mirado antes de tiempo.</b>
- **F5** (major, segment 30): The indicative “publicamos” can present publication of every protocol as given, rather than as something the timestamp cannot establish.  
  Proposed fix: <b>Que hayamos publicado todos los protocolos.</b>
- **F6** (major, segment 31): The indicative “eran” can present the tests' quality as settled. The heading names a judgment that the timestamp cannot establish.  
  Proposed fix: <b>Que las pruebas fueran buenas.</b>

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included in the supplied material, so their preservation could not be checked.
- Segment 9 does not specify whether “output size” means the output's monetary amount or its size in bytes. The translation leaves the same distinction open.

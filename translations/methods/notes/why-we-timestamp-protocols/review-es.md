# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `1d0af606afcf12cdb3dbec9fd65f0da2f01a53d943902fecf2bcedfc88cacf66`; 4962 tokens in, 4473 out; about $0.05.

## Verdict

Only after the fixes below. The most consequential correction is in segment 27: the timestamp establishes a latest possible time by which the document already existed, not that it existed on a particular date. The translation also needs to preserve the distinction between fixing the tests and the results coming into existence.

## Findings

- **F1** (major, segment 1): “Sellamos nuestras pruebas” can mean sealing or stamping the tests without a time reference. It also differs from the same title in segments 4 and 50.  
  Proposed fix: Por qué sellamos en el tiempo nuestras pruebas antes de ver los resultados
- **F2** (minor, segment 2): “Se fijan por escrito y se sellan en Bitcoin” says the tests are fixed in writing rather than simply written down, and leaves the time element of “timestamped” implicit.  
  Proposed fix: Por qué las pruebas de cada estudio se dejan por escrito y se sellan en el tiempo en Bitcoin antes de examinar los datos de confirmación, y qué demuestra eso y qué no.
- **F3** (minor, segment 7): “Una explicación de método” and “no lleva tipo de resultado” read like calques. The latter means the note has no result-type designation.  
  Proposed fix: <b>Nota metodológica: una explicación metodológica, no un hallazgo empírico.</b> Explica cómo trabajamos. No presenta ningún resultado, no tiene asignado ningún tipo de resultado y no se cuenta como estudio.
- **F4** (major, segment 9): “Hace que un patrón parezca más fuerte” can mean that the choice merely makes the pattern look stronger. “Strongest” means choosing the option that makes it look as strong as possible.  
  Proposed fix: Si las pruebas se eligen cuando los resultados ya están a la vista, es fácil, incluso sin querer, escoger la ventana, el umbral o el grupo de comparación con que el patrón parezca lo más fuerte posible.
- **F5** (major, segment 10): “Reglas de aprobación o rechazo” can suggest formal approval or rejection rather than rules for deciding whether a test is passed or failed.  
  Proposed fix: las reglas para determinar si se supera o no cada prueba
- **F6** (minor, segment 13): “Explicaciones alternativas” conveys that there are other explanations, but not that they compete with one another.  
  Proposed fix: la pregunta y las hipótesis, incluidas las explicaciones rivales;
- **F7** (major, segment 23): “El archivo existía a más tardar en ese bloque” can be read as locating the file in the block. The block provides a time bound on the file’s existence.  
  Proposed fix: Cualquiera que tenga el protocolo y su prueba puede comprobar, con las cabeceras de bloque de Bitcoin, que el archivo ya existía cuando se creó ese bloque.
- **F8** (minor, segment 25): “La certifica” can suggest formal certification, whereas “attests to it” describes the block’s role as evidence.  
  Proposed fix: El primero muestra la huella digital; el segundo confirma qué bloque de Bitcoin da fe de ella.
- **F9** (critical, segment 27): “Existía en una fecha determinada” replaces the upper bound in “existed by a certain time” with existence on a particular date. “Antes de esa fecha” also substitutes a calendar date for the same time cutoff.  
  Proposed fix: Demuestra que esta versión exacta del documento existía a más tardar en un momento determinado. Si los resultados del estudio no podían haber existido antes de ese momento, las pruebas se fijaron antes de que existieran los resultados.
- **F10** (minor, segment 27): “Cambios silenciosos” is a literal rendering of “silent changes”; the point is that the changes were made without notice.  
  Proposed fix: También hace visibles los cambios hechos sin aviso: un protocolo editado a posteriori ya no coincide con su prueba.
- **F11** (major, segment 29): “Ese registro es nuestro” can read as a statement about ownership. The limitation is that the project itself keeps the record of what was examined and when.  
  Proposed fix: Mantenemos separados los datos de exploración y los de confirmación y registramos qué se examinó y cuándo, pero ese registro lo llevamos nosotros mismos.
- **F12** (minor, segment 30): “Sellar varios” leaves the time element implicit and is inconsistent with the explicit timestamp wording elsewhere.  
  Proposed fix: Alguien podría sellar en el tiempo varios protocolos y dar a conocer solo el que funcionó.
- **F13** (minor, segment 32): “Cambios después de congelar” leaves the verb without an object and reads like an incomplete heading in Spanish.  
  Proposed fix: Cambios después de congelar el protocolo
- **F14** (minor, segment 35): “Se selló por separado” leaves implicit that the amendment received a separate timestamp, despite using explicit timestamp wording for the protocols just before it.  
  Proposed fix: Un protocolo ya ha necesitado una enmienda, que se redactó en un archivo aparte y recibió su propio sello de tiempo, también antes de examinar cualquier resultado de confirmación.
- **F15** (minor, segment 36): “Comprobar un protocolo contra su prueba” is a calque of “check a protocol against its proof.”  
  Proposed fix: cotejar un protocolo con su prueba
- **F16** (minor, segment 36): “Con una lista de cualquier desviación” is a calque that obscures the commitment to enumerate deviations if there are any.  
  Proposed fix: Cada estudio incluirá su protocolo, el archivo de prueba y una declaración que indicará si el protocolo se siguió exactamente y enumerará todas las desviaciones, si las hubo.
- **F17** (minor, segment 40): “Explicación de método” reads like a calque and should match the description in segment 7.  
  Proposed fix: <span class="badge b-methods-note">Nota metodológica</span> Explicación metodológica, no un hallazgo empírico
- **F18** (minor, segment 43): “Editor” can be read as the person who edited the note rather than the organization that published it.  
  Proposed fix: Entidad editora

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their preservation could not be checked.
- Segment 9 does not specify whether “output size” means the output amount or its size in bytes. “Tamaño de salida” leaves the same distinction unresolved.

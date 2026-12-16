# Translation review: /es/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9e9c7194cc767f46bd842ff7bf5dc8768228ae527dc93d00771910c19c10abba`; 6602 tokens in, 2322 out; about $0.02.

## Verdict

Solo después de aplicar las correcciones indicadas. La descripción debe dejar claro que el ejercicio reproduce un hallazgo ya publicado, y la nota no debe atribuirle al protocolo un criterio que el original no especifica.

## Findings

- **F1** (major, segment 2): «Reconstruya un hallazgo» omite «published». El ejercicio consiste en reproducir un hallazgo ya publicado, no en obtener uno nuevo.  
  Proposed fix: Examine por su cuenta las cifras en las que se basa un estudio sobre Bitcoin: descargue sus datos, reconstruya un hallazgo publicado en pocas líneas y explore preguntas que usted mismo se plantee.
- **F2** (major, segment 33): «El primer año en que la proporción de salidas redondas en dólares supera a la de salidas redondas en sats» añade una comparación específica que «the year in which dollars first lead» no define. El original remite al protocolo sin precisar aquí qué proporciones se comparan.  
  Proposed fix: Las reglas de decisión del propio estudio, como la que determina el primer año en que los dólares toman la delantera, figuran en su protocolo.

## Could not verify

- Los ejemplos completos de código mencionados en la nota no forman parte de los segmentos entregados.

# Translation review: /es/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `fcf48240d263d171010a9d7958d23b39425691ae3f292ea5142becf60fd8a8d3`; 6544 tokens in, 2995 out; about $0.02.

## Verdict

Solo después de aplicar las correcciones indicadas. La traducción debe conservar la distinción entre los datos utilizados y el respaldo de un hallazgo, identificar sin ambigüedad las transacciones por lotes y no añadir al criterio del primer año una condición de adelantamiento.

## Findings

- **F1** (major, segment 2): «Pruebe sus preguntas» suena a poner a prueba las preguntas mismas, no a usar los datos para investigar preguntas que el lector se plantee.  
  Proposed fix: y busque respuestas a sus propias preguntas.
- **F2** (major, segment 5): «Probar una pregunta propia» suena a evaluar la pregunta, en vez de investigarla con los datos.  
  Proposed fix: ¿Quiere examinar usted mismo las cifras de un estudio o buscar respuesta a una pregunta que usted se plantee?
- **F3** (critical, segment 5): «Los datos que lo respaldan» afirma que los datos avalan el estudio. El inglés solo identifica los datos en los que se basa.  
  Proposed fix: Cada estudio que publicamos incluye los datos en los que se basa, que se pueden usar libremente para cualquier fin.
- **F4** (major, segment 29): «Instrucciones de una sola línea» puede leerse como indicaciones escritas sobre cómo importar los datos. El inglés dice que el README ofrece importaciones que se realizan en una sola línea.  
  Proposed fix: El README también incluye ejemplos que importan los datos en hojas de cálculo con una sola línea.
- **F5** (major, segment 31): «Transacciones que agrupan salidas» sustituye la categoría de transacciones por lotes por una descripción más amplia que también puede abarcar transacciones con una salida de pago y otra de cambio.  
  Proposed fix: las transacciones por lotes
- **F6** (critical, segment 33): «El año en que los dólares pasan por primera vez a la cabeza» sugiere un adelantamiento respecto de un año anterior. «The year in which dollars first lead» identifica el primer año en que se observa la ventaja, sin exigir una transición observada.  
  Proposed fix: la regla para determinar el primer año en que la proporción de salidas redondas en dólares supera a la de salidas redondas en sats

## Could not verify

- Los bloques de código de los ejemplos de Python, DuckDB SQL y R no se incluyeron, por lo que no se pudo verificar que se conservaran sin cambios.
- No se incluyó la traducción del estudio citado, por lo que no se pudo comprobar si el título de sección «Lo que no muestra» coincide con el que se usa allí.

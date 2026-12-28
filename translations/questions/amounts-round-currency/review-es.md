# Translation review: /es/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6fce7319bf57cda1a0be54ca0ca455b56741223bce335fe8565dba994eef1498`; 11820 tokens in, 2535 out; about $0.02.

## Verdict

Solo después de aplicar las correcciones indicadas y cotejar el final de la descripción con el original completo. La descripción omite la referencia con la que se calculó el exceso de importes redondos, y el texto principal no expresa con suficiente claridad qué representan los 2.7 de cada 100.

## Findings

- **F1** (critical, segment 2): «Unos 2.7 de cada 100 más» omite «than nearby amounts would give». Los 2.7 de cada 100 son el exceso respecto de lo esperable a partir de los importes cercanos, no la frecuencia observada ni un aumento a lo largo del tiempo.  
  Proposed fix: Sustituir la primera oración por: «De 2020 a noviembre de 2026, por cada 100 importes de Bitcoin inferiores a 10 000 dólares, hubo alrededor de 2.7 importes redondos en dólares más de los que cabría esperar a partir de los importes cercanos».
- **F2** (major, segment 6): En su primera aparición, «gastada» no se explica. En español puede entenderse como usada para pagar una compra, aunque aquí solo significa que la moneda se movió.  
  Proposed fix: Una moneda es una pieza separada de bitcoin que aún no se ha gastado (aquí, gastar significa mover en la cadena de bloques de Bitcoin, no necesariamente pagar).
- **F3** (major, segment 8): La construcción «unos 2.7 de cada 100 más fueron cifras redondas en dólares, como 50 dólares, de lo que darían los importes justo por encima y por debajo» deja poco claro que 2.7 de cada 100 es una diferencia, no la frecuencia observada, y que los importes de referencia están justo por encima y por debajo de las cifras redondas.  
  Proposed fix: De 2020 a noviembre de 2026, entre los importes de Bitcoin inferiores a 10 000 dólares, se observaron alrededor de 2.7 importes redondos en dólares más por cada 100 de los que cabría esperar a partir de los importes justo por encima y por debajo de esas cifras redondas, como 50 dólares. Para el euro, el yen, la libra y el yuan, el exceso fue mucho menor.
- **F4** (major, segment 13): El título traducido entre corchetes omite «like $50», el ejemplo concreto que aclara qué se entiende por una cifra redonda.  
  Proposed fix: Mantener intacto el enlace con el título en inglés y sustituir el texto entre corchetes por «[¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como 50 dólares?]».

## Could not verify

- Segmento 2: el original termina en «Far less for eu». No se puede verificar si «Mucho menos con el euro» reproduce el alcance completo de la comparación.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publicable como traducción identificada solo después de aplicar las correcciones indicadas. La descripción cambia el punto de comparación del hallazgo, y el texto del servicio debe aclarar cómo se seleccionan los datos, qué se entrega y qué opciones presenta el enlace.

- **F5** (critical, segment 2): «Que en importes cercanos» presenta los importes cercanos como otro grupo observado. El inglés dice que esos importes sirven para estimar cuántos importes redondos cabría esperar.  
  Proposed fix: De 2020 a noviembre de 2026, entre los importes de menos de 10 000 dólares, hubo, por cada 100, unos 2.7 importes redondos en dólares más de los que cabría esperar a partir de los importes cercanos.
- **F6** (major, segment 13): «Otro recorte de los datos» puede entenderse como una reducción de la cantidad de datos, en vez de una selección distinta para repetir la prueba.  
  Proposed fix: ¿Quiere que esto se ponga a prueba en otro periodo o con otra selección de los datos?
- **F7** (major, segment 14): «Sobre la cadena de bloques» puede hacer pensar que la cadena de bloques es el tema de todos los análisis, cuando el inglés la identifica como la fuente de datos.  
  Proposed fix: Hacemos análisis de una sola pregunta con datos de la cadena de bloques pública de Bitcoin.
- **F8** (major, segment 14): «Con una nota breve del método, los datos y el código» no dice explícitamente que esos materiales se entregan al cliente y no usa el término del glosario «nota metodológica».  
  Proposed fix: Un análisis enfocado aborda una sola pregunta con un solo método, que se indica explícitamente, y se entrega con una breve nota metodológica, los datos y el código.
- **F9** (major, segment 15): «Vea los tamaños» no aclara que el enlace presenta opciones de servicio con distintos alcances.  
  Proposed fix: <a href="/work-with-us/">Consulte las opciones de alcance y las preguntas de ejemplo</a>

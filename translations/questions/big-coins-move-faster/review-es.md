# Translation review: /es/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2261a5b8c21d29083c2c635a243737ce6c4c1fe6e8291518bf7fd5686c923a15`; 11776 tokens in, 3869 out; about $0.03.

## Verdict

Solo después de aplicar las correcciones indicadas y cotejar el final de la descripción con el original completo. La traducción omite la comparación de la pregunta principal y altera referencias que afectan la lectura del resultado y de sus limitaciones.

## Findings

- **F1** (major, segment 1): «¿Se mueven más rápido las monedas grandes de bitcoin?» omite «than small ones», por lo que el título no dice con qué se comparan las monedas grandes.  
  Proposed fix: ¿Las monedas grandes de bitcoin se mueven más rápido que las pequeñas?
- **F2** (critical, segment 2): «Monedas de 100 o más» no indica que 100 es la cantidad de bitcoin por moneda. «Unas 39 veces más a menudo» admite una lectura aditiva, mientras que el inglés da una razón de aproximadamente 39 a 1. Además, en una descripción que se lee sola, «se gastó» puede entenderse como un pago.  
  Proposed fix: En doce años, el bitcoin contenido en monedas de 100 bitcoin o más se gastó (es decir, se movió en la cadena de bloques, no necesariamente como pago) con unas 39 veces la frecuencia con que se gastó el bitcoin de las monedas más pequeñas.
- **F3** (critical, segment 2): «La brecha se redujo, pero siguió» omite que la reducción fue reciente y pone a la brecha como sujeto de «siguió», mientras que el fragmento siguiente del inglés comienza con «Big coins still». El segmento 8 ofrece una continuación coherente, pero aquí el original está truncado.  
  Proposed fix: La brecha se redujo en los últimos tiempos. Las monedas grandes de bitcoin siguieron moviéndose más rápido.
- **F4** (major, segment 5): La pregunta «¿Se mueven más rápido las monedas grandes de bitcoin?» omite la comparación explícita con las monedas pequeñas.  
  Proposed fix: ¿Las monedas grandes de bitcoin se mueven más rápido que las pequeñas?
- **F5** (major, segment 6): «Que espera ser gastada» presenta a la moneda como si esperara algo y, en el primer uso de «gastada» en el cuerpo, falta aclarar que se trata de un movimiento en la cadena, no necesariamente de un pago.  
  Proposed fix: Una moneda es una pieza separada de bitcoin que aún no se ha gastado. Aquí, gastar una moneda significa moverla en la cadena de bloques, no necesariamente hacer un pago.
- **F6** (major, segment 8): «Que espera ser gastada» atribuye una expectativa a la moneda en vez de expresar que todavía no se ha gastado.  
  Proposed fix: Aquí, una moneda es una pieza separada de bitcoin que aún no se ha gastado.
- **F7** (critical, segment 8): «Para la misma cantidad de bitcoin» no deja claro que se iguala la cantidad de bitcoin entre los dos grupos para comparar sus frecuencias. «Unas 39 veces más a menudo» también admite una lectura aditiva que el inglés no tiene.  
  Proposed fix: En un periodo de doce años, al comparar cantidades iguales de bitcoin en ambos grupos, las monedas grandes (de 100 bitcoin o más) se gastaron con unas 39 veces la frecuencia de las monedas más pequeñas.
- **F8** (critical, segment 10): «Entre billeteras de una misma persona» restringe a personas lo que el inglés aplica a cualquier propietario. La salvedad es que también cuentan los movimientos entre billeteras del mismo propietario, sea o no una persona.  
  Proposed fix: también cuentan los movimientos entre billeteras de un mismo propietario
- **F9** (major, segment 12): «No es lo mismo que gastos de grandes tenedores» convierte la acción de gastar en «gastos», que puede leerse como compras o desembolsos. El inglés distingue el movimiento observado de las monedas de una acción atribuida a sus tenedores.  
  Proposed fix: El movimiento de monedas grandes no equivale a que los tenedores de grandes cantidades de bitcoin gasten bitcoin.
- **F10** (critical, segment 13): El título entre corchetes omite «In 2014–25». Además, «pero menos en los últimos tiempos» puede significar que bajó la frecuencia de gasto de las monedas grandes en términos absolutos, cuando «less so» indica que se redujo la diferencia respecto de las pequeñas.  
  Proposed fix: Escrito a partir del estudio <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [En 2014–25, las monedas grandes de bitcoin se gastaron con más frecuencia, pero la diferencia se redujo en los últimos tiempos], 14 de diciembre de 2026.

## Could not verify

- El final exacto de la descripción del segmento 2: el inglés termina en «Big coins still». La continuación propuesta se basa en el segmento 8 y debe cotejarse con el original completo.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs an unambiguous frequency comparison and standalone explanations of the Bitcoin terms. The offer needs clearer wording about the data and service options, and the translated study title must restore the study period.

- **F11** (major, segment 2): Read on its own, «monedas» can suggest units of currency rather than separate pieces of bitcoin, and «se gastó» can suggest purchases rather than movements recorded on the blockchain.  
  Proposed fix: Replace «monedas de 100 bitcoin o más se gastó» with «monedas de 100 bitcoin o más (cada moneda es una pieza separada de bitcoin) se gastó (es decir, se movió en la cadena de bloques, no necesariamente como pago)».
- **F12** (critical, segment 2): «Unas 39 veces más a menudo que» can be read as an increase of 39 times the baseline frequency. The English gives a frequency about 39 times as high as the baseline.  
  Proposed fix: Replace «unas 39 veces más a menudo que el de las monedas más pequeñas» with «con una frecuencia equivalente a unas 39 veces la del bitcoin contenido en las monedas más pequeñas».
- **F13** (major, segment 13): «En otro periodo» can refer to when the test would be done rather than the period covered by the data. «Recorte de los datos» suggests trimming the dataset rather than selecting a different slice of it.  
  Proposed fix: ¿Quiere que se pruebe esto para otro periodo o con otra selección de los datos?
- **F14** (major, segment 14): «Sobre la cadena de bloques pública de Bitcoin» makes the blockchain the topic of every analysis rather than the source of the data used to answer each question.  
  Proposed fix: Hacemos análisis de una sola pregunta con datos de la cadena de bloques pública de Bitcoin.
- **F15** (major, segment 14): «Con una nota breve del método» does not clearly identify the methods note as a deliverable alongside the data and code, and it omits the glossary term «nota metodológica».  
  Proposed fix: Un análisis enfocado aborda una sola pregunta con un solo método, que se indica explícitamente. Se entrega con una nota metodológica breve, los datos y el código.
- **F16** (major, segment 15): «Vea los tamaños» sounds like an instruction to look at physical dimensions, not to compare the available scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Consulte las opciones de alcance y ejemplos de preguntas</a>
- **F17** (critical, segment 16): The bracketed translation «Las monedas grandes de bitcoin se gastaron más, pero últimamente la diferencia se redujo» omits «In 2014–25», the period that scopes the finding. «Se gastaron más» can also be read as a larger amount spent rather than a higher frequency.  
  Proposed fix: Escrito a partir del estudio <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [En el periodo 2014–25, las monedas grandes de bitcoin se gastaron con más frecuencia, pero la diferencia fue menor en la parte más reciente del periodo], 14 de diciembre de 2026.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Publish as a labelled translation only after the fixes below. The frequency ratio and the basis for comparison need to be unambiguous, spending must not be mistaken for payment, and the price currency and the cited study’s period must be explicit.

- **F18** (critical, segment 2): «Unas 39 veces más a menudo» can be read as 39 times more than the baseline, rather than approximately 39 times the baseline frequency.  
  Proposed fix: se gastaron con una frecuencia de aproximadamente 39 veces la de las monedas más pequeñas evaluadas
- **F19** (critical, segment 2): «Para cantidades iguales» leaves the unit of comparison unclear in the standalone description: the comparison is for equal amounts of bitcoin, not equal numbers of coins.  
  Proposed fix: al comparar cantidades iguales de bitcoin
- **F20** (major, segment 2): In the standalone description, «se gastaron» can be read as payments. The measurement counts coins moved on the blockchain, whether or not a payment occurred.  
  Proposed fix: se gastaron (es decir, se movieron en la cadena, no necesariamente para pagar)
- **F21** (critical, segment 8): «Unas 39 veces más a menudo» can be read as an increase of 39 times the baseline, rather than a ratio of approximately 39 to 1.  
  Proposed fix: se gastaron con una frecuencia de aproximadamente 39 veces la de las monedas más pequeñas evaluadas
- **F22** (major, segment 8): «Una pieza de bitcoin que espera ser gastada» drops «separada» from the page’s definition and leaves «gastada» open to the ordinary reading of money used to pay.  
  Proposed fix: Aquí, una moneda es una pieza separada de bitcoin que espera ser gastada (es decir, movida en la cadena, no necesariamente para pagar).
- **F23** (critical, segment 15): «1000 dólares» leaves the currency of the quoted price unspecified for Latin American readers. The price is in US dollars.  
  Proposed fix: Un análisis enfocado parte de 1000 dólares estadounidenses y suele tardar de 2 a 3 días hábiles.
- **F24** (critical, segment 16): The Spanish title in brackets omits «In 2014–25», the period covered by the finding in the cited study title.  
  Proposed fix: Escrito a partir del estudio <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [En 2014–25, las monedas grandes de bitcoin se gastaron con más frecuencia, pero últimamente la diferencia se redujo], 14 de diciembre de 2026.

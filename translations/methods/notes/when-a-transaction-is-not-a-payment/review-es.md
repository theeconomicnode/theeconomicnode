# Translation review: /es/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `eff7c846b23940d4462068a18a50d8346e0070d82e6212b7ebb20e80b90c378c`; 15641 tokens in, 6364 out; about $0.09.

## Verdict

Solo después de aplicar las correcciones indicadas. La descripción pierde parte de la distinción entre un pago y un simple movimiento de fondos propios, y varios pasajes necesitan aclarar términos o separar mejor la estructura registrada de la finalidad de la transacción.

## Findings

- **F1** (major, segment 2): «Registro de Bitcoin» omite que el registro es público. «O mover sus monedas» no deja claro que la transacción puede limitarse a mover fondos propios, sin pagar a nadie. Además, «monedas» no identifica por sí solo qué se mueve en una descripción que se lee fuera de la página.  
  Proposed fix: Por qué los importes del registro público de Bitcoin no son pagos: con una sola transacción se puede pagar a muchas personas, devolver dinero al remitente o simplemente mover monedas de bitcoin propias (porciones separadas de bitcoin).
- **F2** (major, segment 9): «Los importes separados que crean, a los que llamamos salidas o monedas» no aclara que cada moneda es una porción separada de bitcoin. Tras el ejemplo en dólares, conviene distinguir los importes que registra Bitcoin de los valores en dólares usados para ilustrarlos.  
  Proposed fix: El registro de Bitcoin enumera las transacciones y los importes separados de bitcoin que crean, a los que llamamos salidas o monedas.
- **F3** (major, segment 10): «La cadena» aparece por primera vez sin identificarla como el registro público de Bitcoin al que se refiere la nota.  
  Proposed fix: Lo que realmente registra la cadena de bloques de Bitcoin (su registro público)
- **F4** (major, segment 11): «Gasta salidas anteriores» introduce «gastar» sin aclarar su sentido técnico. Puede leerse como hacer un pago, precisamente la equivalencia que la nota descarta.  
  Proposed fix: Una transacción de Bitcoin gasta salidas anteriores (sus entradas): mueve el bitcoin que contienen, sin que eso implique necesariamente un pago, y crea salidas nuevas.
- **F5** (major, segment 13): «30 000 sats» es el primer uso de la unidad y no explica qué fracción de un bitcoin representa un sat.  
  Proposed fix: Para pagar 30 000 sats (un sat es la cienmillonésima parte de un bitcoin) con una moneda de 100 000 sats, una billetera crea dos salidas: 30 000 para el destinatario y el resto, menos la comisión, de vuelta a sí misma.
- **F6** (major, segment 14): «Agrupación» no identifica el patrón como pagos por lotes, el término fijo para reunir varios pagos en una transacción. Como rótulo, también podría referirse a la consolidación de entradas que se describe a continuación.  
  Proposed fix: <b>Pagos por lotes.</b>
- **F7** (major, segment 17): «Lightning» aparece sin explicar que es una red que permite hacer pagos de Bitcoin fuera de la cadena. El nombre solo no permite entender por qué esos pagos no figuran directamente en el registro.  
  Proposed fix: Y algunos pagos ni siquiera están en la cadena: los pagos por Lightning (una red de pagos de Bitcoin que opera fuera de la cadena) o dentro de cuentas bajo custodia de terceros solo son visibles a través de las transacciones que los financian o los liquidan.
- **F8** (major, segment 19): «Sin consolidación» puede leerse como que una transacción simple no combina entradas. El criterio solo excluye las transacciones clasificadas como consolidación según la definición que sigue.  
  Proposed fix: <b>simple</b> (transacción de una o dos salidas que no se clasifica como consolidación)
- **F9** (major, segment 28): «No una etiqueta de lo que fue» y «La forma acota la mezcla» no dejan claro qué permite inferir la clasificación: la estructura reduce la variedad de operaciones posibles, pero no revela qué se hizo con una transacción concreta.  
  Proposed fix: La forma de una transacción indica cómo está estructurada, no para qué se usó. Una transacción simple puede corresponder a un pago, un retiro o una autotransferencia. Una transacción por lotes puede proceder de cualquier plataforma de intercambio, procesador de pagos o servicio de custodia. La forma permite acotar qué tipos de operaciones pueden estar representadas, pero no identifica la finalidad de la transacción.
- **F10** (major, segment 30): «Importe irregular» puede sugerir un importe anómalo o inusual. La regla distingue el importe redondo del que no es redondo.  
  Proposed fix: Otra regla descrita en muchas fuentes supone que el importe redondo es el pago y que el importe que no es redondo es el cambio (<a href="https://en.bitcoin.it/wiki/Privacy">Bitcoin Wiki, Privacy</a>).

## Could not verify

- No se facilitó el encabezado de la página de destino para comprobar que «Lo que no muestra» (segmento 36) coincide literalmente con él.
- No se incluyeron las filas de la tabla ni el cuerpo del script mencionado en los segmentos 39 y 40.

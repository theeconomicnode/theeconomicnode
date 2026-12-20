# Translation review: /es/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `30b4bbdf9504bd2e99c7e41d4f1dca2b2ed30e8f2588c520259189d6f4581325`; 13777 tokens in, 5403 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish amounts that are already round in a currency from amounts that were rounded, make clear that 2.7 per 100 is an excess over chance, and preserve the scope of the mining and fee findings.

## Findings

- **F1** (major, segment 2): «Qué hallamos y qué no podemos mostrar» drops the studies and shifts the limitation from what the studies cannot show to what the authors cannot show. «Como si el bitcoin se gasta» can also be misread as an “as if” clause rather than as an example question.  
  Proposed fix: ¿Primera vez aquí? Empiece por una pregunta sencilla sobre el dinero, por ejemplo, «¿Se gasta o se ahorra el bitcoin?», y vea qué hallaron nuestros estudios y qué no pueden mostrar.
- **F2** (major, segment 17): «Cada estudio se sostiene por sí solo» can sound like a claim about how well each study is substantiated. The point here is that readers do not have to treat the studies as successive steps in an argument.  
  Proposed fix: Cada estudio puede leerse de manera independiente.
- **F3** (major, segment 30): «Las unidades redondas principales del bitcoin» makes it sound as though the units themselves are round, obscuring the comparison between amounts that are round in dollars and amounts that are round in the main reference units for bitcoin.  
  Proposed fix: Ahora, los importes pequeños registrados en la red de Bitcoin son redondos con más frecuencia en dólares que en las principales unidades de referencia para los importes redondos en bitcoin, sobre todo porque los importes redondos en bitcoin se han vuelto mucho menos frecuentes.
- **F4** (major, segment 34): «En el dinero en que cuentan» does not clearly convey the currency people use to reckon amounts.  
  Proposed fix: Las personas tienden a elegir importes redondos en la moneda que usan para hacer sus cuentas.
- **F5** (major, segment 38): «¿A qué divisas se redondean…?» suggests that someone rounds the amounts, or that the study applies a rounding operation. The standalone title asks which currencies the recorded amounts are round in.  
  Proposed fix: [¿En qué divisas resultan redondos los importes registrados en Bitcoin?]
- **F6** (critical, segment 39): «Unos 2.7 de cada 100 … son redondos … más allá del azar» can be read as the total share of round amounts. The 2.7 per 100 is the excess above the share expected by chance, and it is that excess that is concentrated below $3,000.  
  Proposed fix: Por cada 100 importes de Bitcoin inferiores a $10 000, se observan unos 2.7 importes redondos en dólares estadounidenses más de lo que cabría esperar por azar. Ese exceso se concentra en los importes inferiores a $3000; el euro, el yuan, el yen y la libra dejan poco rastro o ninguno.
- **F7** (critical, segment 46): «Fue la que más varió» can mean that the fee rate for the cheapest transactions was the most variable. In context, “moved most” means that the cheapest transactions showed the largest upward difference in fee rates, as segment 47 makes explicit.  
  Proposed fix: De 2016 a 2024, cuando los bloques llegaban un 10 % más despacio, la tasa de comisión típica fue cerca de un 36 % más alta, y la mayor diferencia al alza en la tasa de comisión se observó en las transacciones más baratas.
- **F8** (major, segment 48): «Los pools … retengan espacio» leaves the actor unexplained and can suggest that block space is saved for later rather than deliberately left unused. This obscures what the study cannot rule out.  
  Proposed fix: <b>Lo que no muestra:</b> El estudio no puede demostrar que los grupos de minería nunca dejen deliberadamente sin usar parte del espacio de sus bloques. Si un solo grupo lo hiciera, eso no se reflejaría necesariamente en estos totales.
- **F9** (major, segment 55): «El reajuste de la minería» can mean a change to mining operations generally. The standalone title refers to the reset of Bitcoin’s mining difficulty.  
  Proposed fix: [El reajuste de la dificultad de minado de Bitcoin tienta a los mineros. No hay indicios de que cedan a esa tentación]
- **F10** (critical, segment 56): «Los mineros, en conjunto» can refer to the aggregate effect of miners acting independently. The finding concerns miners acting together, as segment 57 makes explicit.  
  Proposed fix: En 235 períodos de dos semanas desde 2009, no encontramos indicios de que los mineros, actuando de forma coordinada, facilitaran la minería del período siguiente: los bloques no llegaron a un ritmo apreciablemente más lento y las horas registradas en los bloques apenas se desplazaron.
- **F11** (major, segment 57): «Forzar el reajuste» suggests making the reset happen. The English describes a test of whether miners worked together to manipulate the difficulty reset, not whether they triggered it.  
  Proposed fix: <b>Por qué está en esta ruta:</b> Pone a prueba si los mineros actuaron en conjunto para manipular el reajuste de dificultad que se realiza cada dos semanas.
- **F12** (major, segment 58): «Un minero o pool» leaves “pool” unexplained, obscuring that the results cannot rule out isolated manipulation by either one miner or one mining group.  
  Proposed fix: <b>Lo que no muestra:</b> No puede descartar una manipulación aislada por parte de un minero o un grupo de minería, ni efectos por debajo de los umbrales que fijamos de antemano.

## Could not verify

- Whether the rendered page uses the Spanish tooltip values in segments 9–11 to replace the English title attributes preserved in segment 8.

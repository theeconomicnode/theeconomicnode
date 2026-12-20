# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `df44c994806d2a04007b150d17e0c07f9ba7aafc5c0e0f5310857ce812f801d9`; 37267 tokens in, 7773 out; about $0.08.

## Verdict

Solo después de aplicar las correcciones indicadas. La descripción debe distinguir la frecuencia de gasto de la cantidad de bitcoin gastada, y el primer gráfico debe dejar claro que muestra tasas por moneda, no gastos repetidos de una misma moneda.

## Findings

- **F1** (major, segment 1): «El bitcoin, menos» omite «overall». Leído por separado, el título no deja claro que el segundo resultado se refiere al bitcoin en conjunto, que incluye las monedas pequeñas.  
  Proposed fix: Las monedas pequeñas de bitcoin se mueven más; el bitcoin en conjunto se mueve menos
- **F2** (critical, segment 2): «Se gastan más» puede indicar que se gasta una cantidad mayor de bitcoin, no que las monedas se gastan con más frecuencia. Además, «cuánto es solo envejecimiento» no dice con claridad qué parte de la disminución sigue sin determinarse.  
  Proposed fix: Las monedas de bitcoin de menos de 0.01 BTC se gastan más a menudo que las monedas de la misma edad en 2013-16. El bitcoin en conjunto se gasta menos, y no se ha determinado qué parte de esa disminución se debe solo a que las monedas son más antiguas.
- **F3** (critical, segment 25): «Veces adicionales que se gasta cada moneda al año» presenta la tasa como si se pudiera gastar varias veces una misma moneda. La unidad es el número de gastos por moneda para el conjunto de monedas de cada tamaño.  
  Proposed fix: Gastos adicionales al año por moneda, en comparación con las monedas de la misma edad en 2013–16, por tamaño de moneda, de 2014 a 2026
- **F4** (critical, segment 26): «Cuántas veces más o menos al año se gastó cada moneda» describe gastos repetidos de monedas individuales en lugar de una diferencia entre tasas calculadas por moneda.  
  Proposed fix: Gasto de monedas de bitcoin por edad, de 2014 a 2026: gráfico de líneas que compara, para cada tamaño, el promedio anual de gastos por moneda con el de las monedas de la misma edad en el período de referencia. Las monedas de menos de 0.01 BTC están por encima de cero desde 2018, con unos +0.18 gastos al año por moneda en 2023–25; las más grandes están cerca de cero o por debajo.
- **F5** (critical, segment 31): «Cuántas veces más o menos al año se gastó cada moneda» describe gastos repetidos de monedas individuales en lugar de una diferencia entre tasas calculadas por moneda.  
  Proposed fix: Gasto de monedas de bitcoin por edad, de 2014 a 2026: gráfico de líneas que compara, para cada tamaño, el promedio anual de gastos por moneda con el de las monedas de la misma edad en el período de referencia. Las monedas de menos de 0.01 BTC están por encima de cero desde 2018, con unos +0.18 gastos al año por moneda en 2023–25; las más grandes están cerca de cero o por debajo.
- **F6** (major, segment 38): «El residuo de las monedas pequeñas» introduce un término técnico sin definirlo aquí. Puede entenderse como una cantidad sobrante de bitcoin, en vez de una diferencia en la frecuencia de gasto con respecto a monedas de la misma edad.  
  Proposed fix: (al comparar la frecuencia de gasto de cada tamaño con la de monedas de la misma edad en el periodo de referencia, la diferencia para las monedas pequeñas superó en +0.22 gastos al año por moneda a la mayor de las diferencias de las otras dos categorías, con un intervalo de +0.14 a +0.33)
- **F7** (major, segment 74): «Lo que habrían producido unas monedas más viejas» puede leerse como lo que habría generado un grupo de monedas viejas. La línea representa la tasa de gasto que habría resultado del cambio en la distribución de edades del conjunto de monedas.  
  Proposed fix: La línea azul discontinua es la primera comparación, solo el envejecimiento: la tasa de gasto que habría resultado del envejecimiento del conjunto de monedas si las de cada edad se hubieran gastado tan a menudo como en 2013–16.
- **F8** (major, segment 125): «Cuánto tiempo conservó nadie su bitcoin» oscurece la limitación: la cadena no permite saber cuánto tiempo conservó su bitcoin una persona determinada.  
  Proposed fix: Una moneda movida entre billeteras de un mismo dueño vuelve a empezar con edad cero, y la cadena no muestra cuánto tiempo conservó su bitcoin una persona determinada.

## Could not verify

- Segmento 100: «more than all the bitcoin ever created» no identifica explícitamente qué cantidad se compara con la emisión ni hasta qué fecha. La traducción entiende que cada total superaba la emisión acumulada hasta ese momento. Los segmentos 177, 182 y 227 respaldan esa lectura, pero la frase inglesa por sí sola no la confirma.

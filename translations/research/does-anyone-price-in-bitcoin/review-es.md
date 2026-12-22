# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `e164e7963b580218a8caf7efaa5c2e2f594b91e63fc96f1740f8556dbdea288d`; 38569 tokens in, 7067 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs corrections to the search description, the distinction between recorded amounts and payments, and the wording of several findings and chart descriptions before it can be published as a labelled translation.

## Findings

- **F1** (major, segment 2): The standalone description says only «los importes pequeños», omitting that these are bitcoin amounts. «Usamos todos los bloques desde 2010 y predicciones» also leaves unstated that the block data were used to test those predictions.  
  Proposed fix: ¿Los importes pequeños en bitcoin son hoy redondos en dólares o en bitcoin? Analizamos todos los bloques desde 2010 para poner a prueba predicciones que habíamos fijado antes de abrir los datos.
- **F2** (major, segment 5): «Cada cantidad que sus transacciones han pagado» suggests that every recorded amount is a payment. The English explicitly includes amounts that are not payments. In this context, «un cambio» can also be mistaken for a currency exchange rather than money returned to the sender.  
  Proposed fix: El registro público de Bitcoin conserva cada importe que sale de una transacción, ya sea un pago, el vuelto o una transferencia entre billeteras de una misma persona.
- **F3** (critical, segment 11): «Se desvanecieron» suggests the amounts vanished. The English says they became less frequent, and the figures show that they persisted.  
  Proposed fix: <b>Los importes redondos en bitcoin se volvieron menos frecuentes:</b>
- **F4** (major, segment 12): «Dónde están las cantidades pequeñas» reads as a question about where the amounts are located, not as a label for the 2025 comparison. «Contando también los múltiplos de 1000 sats» can also read as adding a separate group rather than applying a broader criterion that already includes multiples of 10 000 sats.  
  Proposed fix: <b>Comparación de los importes pequeños en 2025:</b> el 3.9 % eran redondos en dólares y el 2.0 % eran múltiplos exactos de 10 000 sats. Con el criterio más amplio de los múltiplos exactos de 1000 sats, el 5.6 % eran redondos en bitcoin.
- **F5** (major, segment 18): In the standalone alt text, «Redondo en dólares se mantiene» reads like an unexplained chart label. It does not clearly identify the percentage as a share of outputs or make that share the subject of the comparison that follows.  
  Proposed fix: Gráfico de líneas en escala logarítmica sobre los importes de las salidas pequeñas de Bitcoin. La proporción de salidas con importes que son múltiplos exactos de 1000 sats cae del 37 % en 2014 al 2.5 % en 2026. La de múltiplos exactos de 10 000 sats cae del 31 % al 0.9 %. La proporción de salidas con importes redondos en dólares se mantiene entre el 1.7 % y el 5.1 %, sin una tendencia clara. Supera la proporción de múltiplos de 10 000 sats en 2021–22, queda por debajo en 2023–24 y vuelve a superarla en 2025 y 2026.
- **F6** (major, segment 33): «La principal medida de bitcoin redondo» can read as a measure of bitcoin itself. The comparison is with the number of amounts that meet the main criterion for being round in bitcoin.  
  Proposed fix: La evidencia sugiere que, entre las salidas pequeñas en la cadena, los importes redondos en bitcoin se han vuelto raros y que los importes redondos en dólares ya superan en número a los que cumplen el criterio principal para contar como redondos en bitcoin.
- **F7** (critical, segment 70): «Los dólares se adelantaron antes, en 2020–22» makes the range sound like the date of an overtaking. The English says dollars were already ahead in those years, not that the range dates an earlier crossover.  
  Proposed fix: En los días tranquilos, los dólares ya iban por delante en 2020–22, pero en 2023–24 las dos medidas estuvieron demasiado igualadas para determinar cuál iba por delante, así que la regla que fijamos de antemano sitúa el inicio de la ventaja duradera en 2025.
- **F8** (major, segment 99): The citation gives only «¿En qué monedas son redondos los importes en bitcoin?», dropping the official English title. The glossary requires the English title followed by the translation in square brackets for citations of the project’s own pages.  
  Proposed fix: <b>Estudios que se basan en este:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to? [¿En qué monedas son redondos los importes en bitcoin?]</a>.
- **F9** (critical, segment 265): «Con precisión de un satoshi» can describe the precision available for any output amount. The percentages refer to amounts that actually used the full decimal precision down to the satoshi.  
  Proposed fix: La proporción de salidas cuyos importes se escribían usando toda la precisión decimal, hasta el satoshi, pasó de alrededor del 40 % en 2012 a más del 70 % en los últimos años que analizó (60.1 % en el conjunto de todos los años)

## Could not verify

- The rendered charts and any labels or other text not included in the numbered segments.

## Minimal-diff review, 2026-12-20

Segments [2, 5, 11, 12, 18, 33, 70, 84, 100, 106, 108, 266] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The search description loses the subject of the amounts, and several passages need to clarify what was counted or compared.

- **F10** (major, segment 2): «Los importes pequeños» drops the fact that these are bitcoin amounts. Read on its own, the description could be asking about small amounts in general. «Predicciones congeladas» also obscures the plain point that the predictions were fixed before anyone opened the data.  
  Proposed fix: ¿En qué unidad son redondos hoy los importes pequeños de bitcoin: en dólares o en bitcoin? Usamos todos los bloques de Bitcoin desde 2010 para poner a prueba predicciones que habíamos fijado antes de abrir los datos.
- **F11** (major, segment 11): «Las que pagan uno o dos importes» can be read as defining simple transactions by the number of payments they make. The English defines them by the number of amounts they pay out, whether or not those amounts are payments.  
  Proposed fix: en transacciones simples (las que tienen uno o dos importes de salida)
- **F12** (major, segment 18): «Los importes de las salidas pequeñas» introduces an unexplained technical term in standalone alt text. Without the page, a reader may take «salidas» to mean outflows rather than amounts recorded as part of Bitcoin transactions.  
  Proposed fix: Gráfico de líneas en escala logarítmica sobre los importes pequeños que salen de las transacciones de Bitcoin. La proporción de importes que eran múltiplos exactos de 1000 sats bajó del 37 % en 2014 al 2.5 % en 2026. La de múltiplos exactos de 10 000 sats bajó del 31 % al 0.9 %. La proporción de importes redondos en dólares se mantuvo entre el 1.7 % y el 5.1 % sin una tendencia clara. Superó a la de múltiplos de 10 000 sats en 2021–22, quedó por detrás en 2023–24 y volvió a superarla en 2025 y 2026.
- **F13** (major, segment 70): «Cuenta solo los días tranquilos» makes it sound as though the second bar tallies days rather than restricting the comparison to outputs recorded on those days. «2023–24 quedaron demasiado igualados» makes the years themselves sound tied; it was the two proportions that were too close to tell which was ahead. «Sitúa la ventaja duradera en 2025» should specify that 2025 marks the start of that lead.  
  Proposed fix: La segunda barra de cada año incluye solo las salidas registradas en días tranquilos. En esos días, la proporción de salidas con importes redondos en dólares ya iba por delante en 2020–22, pero en 2023–24 las dos proporciones fueron demasiado parecidas para determinar cuál iba por delante. Por eso, la regla que fijamos de antemano sitúa en 2025 el inicio de la ventaja duradera.
- **F14** (major, segment 84): «Un dinero nuevo» can suggest newly issued money, and «la unidad en la que la gente cuenta» can suggest counting objects rather than expressing monetary amounts. «El propio registro de Bitcoin» also drops the accounting sense of «ledger», for which the glossary specifies «registro contable».  
  Proposed fix: Si no usas Bitcoin, la pregunta más amplia es cómo una nueva forma de dinero llega a ser la unidad que la gente usa para expresar importes. Este estudio sigue un rastro de ese proceso en el propio registro contable de Bitcoin.

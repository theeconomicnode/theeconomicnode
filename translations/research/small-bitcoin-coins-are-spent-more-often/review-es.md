# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `2613786f9d453a1f21aa50da205501e280a9bb40b1fd0c813f5465db604f25ac`; 33061 tokens in, 10623 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish spending frequency from the amount spent, make the denominators and comparison groups explicit, and preserve the strength of the claims and the scope of the validation disclosures.

## Findings

- **F1** (critical, segment 2): «Se gastan más» can mean a greater amount rather than more frequent spending. «El bitcoin» loses the explicit contrast with bitcoin as a whole, and «cuánto por envejecer, sin resolver» does not clearly state what remains unresolved.  
  Proposed fix: Las monedas pequeñas de bitcoin (menos de 0.01 BTC) se gastan con más frecuencia que las monedas de la misma edad en 2013-16. El bitcoin en conjunto se gasta menos; sigue sin resolverse qué parte de esa disminución se debe simplemente a que las monedas son más antiguas.
- **F2** (critical, segment 11): «Cada año, el bitcoin gastado [...] pasó de» makes «cada año» modify the decline, as if it happened each year. The English compares annual amounts across two periods.  
  Proposed fix: La cantidad de bitcoin gastada al año a partir de las monedas existentes pasó de aproximadamente el valor total de esas monedas en 2016–17 a unos dos tercios de su valor en 2023–25.
- **F3** (critical, segment 19): «Por valor de una décima parte de esas monedas» and «por valor del 40 % de ellas» can refer to a fraction of the coins by count. The example uses fractions of their combined bitcoin value.  
  Proposed fix: Por ejemplo, si durante el trimestre se gasta el equivalente a una décima parte del valor total de esas monedas, la tasa anual es 0.4: a ese ritmo, en un año se gastaría el equivalente al 40 % de su valor total.
- **F4** (critical, segment 25): «Residuo en número de monedas» makes the plotted quantity sound like a difference in the number of coins, not a residual in annual spending frequency calculated by counting coins.  
  Proposed fix: Gráfico de líneas del residuo de la tasa anual de gasto calculada por recuento de monedas, según el tamaño de las monedas, de 2014 a 2026:
- **F5** (major, segment 29): «Hueco: 2026» can be read as a gap in the data. «Hollow» describes the markers used for 2026.  
  Proposed fix: Marcadores sin relleno: 2026.
- **F6** (critical, segment 30): «Residuo en número de monedas» misidentifies the plotted quantity as a coin count rather than a residual in annual spending frequency calculated by counting coins.  
  Proposed fix: Gráfico de líneas del residuo de la tasa anual de gasto calculada por recuento de monedas, según el tamaño de las monedas, de 2014 a 2026:
- **F7** (critical, segment 37): «Por encima del mayor de los otros dos tamaños» compares the small-coin result with the largest coin-size class. The comparison is with whichever of the other two classes has the higher residual, as specified in segment 193.  
  Proposed fix: (el residuo de las monedas pequeñas superó en +0.22 al año el mayor de los residuos de las otras dos clases de tamaño, con un intervalo de +0.14 a +0.33)
- **F8** (critical, segment 62): «Como proporción de esas monedas» leaves the denominator open to a reading by number of coins. The denominator is their combined bitcoin value.  
  Proposed fix: Bitcoin gastado cada año a partir de las monedas existentes, como proporción del valor total de esas monedas, de 2012 a 2026
- **F9** (major, segment 72): «Hueco: 2026» suggests missing data rather than markers without fill.  
  Proposed fix: Marcadores sin relleno: 2026 (descriptivo). Sombreado: periodos de la prueba.
- **F10** (critical, segment 81): «Como proporción de esas monedas» does not identify their total value as the denominator, so the slowdown can be mistaken for a decline in the fraction of coins spent by count.  
  Proposed fix: donde la desaceleración es la caída de la proporción del valor total de las monedas existentes que se gasta cada año
- **F11** (critical, segment 87): «Como proporción de esas monedas» does not identify their total value as the denominator, so the slowdown can be mistaken for a decline in the fraction of coins spent by count.  
  Proposed fix: donde la desaceleración es la caída de la proporción del valor total de las monedas existentes que se gasta cada año
- **F12** (major, segment 93): «Tres tamaños mínimos de moneda, que apenas difieren» says that the minimum sizes themselves barely differ. It is the results that barely change when the minimum size changes, as segment 174 explains.  
  Proposed fix: <b>Cómo leerlo:</b> cada fila corresponde a una forma de agrupar las monedas por edad. Cada punto corresponde a una ejecución con una de las combinaciones de tres periodos de partida y tres tamaños mínimos de moneda. Variar el tamaño mínimo apenas cambia el resultado.
- **F13** (critical, segment 99): «352 633 bitcoin que ya no existían, más que todo el bitcoin creado jamás» reads as saying that the erroneous addition itself exceeded all issuance. Segments 167 and 217 clarify that it was the published totals that exceeded issuance.  
  Proposed fix: Las monedas ya gastadas en 2009 nunca se habían restado de los totales iniciales, así que todos los totales desde 2010 incluían 352 633 bitcoin ya gastados y, por tanto, superaban la cantidad total de bitcoin emitida.
- **F14** (critical, segment 123): «Los trabajos [...] indican que» strengthens «suggests» in a passage that distinguishes evidence about on-chain movement from conclusions about economic activity.  
  Proposed fix: Los trabajos que rastrean las monedas hasta las plataformas de intercambio sugieren que la mayor parte del movimiento en la cadena es de este tipo:
- **F15** (major, segment 123): «Transacciones con sentido económico» can mean transactions that make economic sense. The cited estimate concerns whether the volume is tied to transactions of economic relevance, not whether the transactions are rational.  
  Proposed fix: transacciones con relevancia económica
- **F16** (critical, segment 123): «La cadena no muestra cuánto tiempo la conservó nadie» makes «la» refer to an individual coin. The limitation is that the chain does not show how long anyone held bitcoin, even when an individual coin's age is known.  
  Proposed fix: y la cadena no muestra cuánto tiempo conservó bitcoin una persona.
- **F17** (major, segment 137): «Puesta a prueba con la primera mitad de 2027» has no clear antecedent and can attach to «la desaceleración». The question is about running the test on an unseen period.  
  Proposed fix: Si se repite la prueba con los datos del primer semestre de 2027, que nadie ha visto todavía, ¿explican las monedas más antiguas al menos la mitad de la desaceleración?
- **F18** (critical, segment 167): «Bootstrap de bloques de trimestres al 95 %» attaches 95% to the bootstrap procedure rather than identifying 0.39–0.96 as the 95% interval.  
  Proposed fix: (intervalo del 95 % obtenido mediante bootstrap por bloques de trimestres: 0.39–0.96; umbral: límite inferior ≥ 0.5)
- **F19** (critical, segment 167): «Residuo en número» does not identify +0.13 as a residual in the spending rate calculated by counting outputs, rather than a difference in the number of outputs.  
  Proposed fix: H3: residuo de la tasa de gasto calculada por recuento de salidas en 2023–25: +0.13 (+0.05 a +0.21);
- **F20** (critical, segment 167): «Diferencia con el mayor de los otros tamaños» selects the largest size class instead of the higher residual of the two other size classes.  
  Proposed fix: diferencia respecto al mayor de los residuos de las otras dos clases de tamaño: +0.22 (+0.14 a +0.33)
- **F21** (major, segment 169): «Resultado en número» can be read as a result about how many outputs exist or were spent, rather than a result about spending frequency calculated by counting outputs instead of weighting by value.  
  Proposed fix: Mixto: el resultado de la tasa de gasto calculada por recuento de salidas está respaldado por poco según la regla especificada de antemano
- **F22** (critical, segment 172): «Las horas de las cabeceras de bloque, que no siempre siguen el orden de altura» can mean clock times only, and the relative clause can refer to the headers rather than their timestamps. The limitation is that the timestamps used to find quarter boundaries do not always follow block-height order.  
  Proposed fix: Los límites de los trimestres se determinaron a partir de los sellos de tiempo de las cabeceras de los bloques, que no siempre siguen el orden de las alturas de bloque,
- **F23** (critical, segment 172): «El error del cargador de 2009» can date the loader or the error to 2009. That year refers to the spending the loader failed to deduct.  
  Proposed fix: esa comprobación, hecha después de la publicación, reveló que el cargador no había descontado las salidas gastadas en 2009.
- **F24** (critical, segment 178): «La mayor de las otras dos clases de tamaño» identifies the class by coin size. The +0.22 gap is to the class with the higher residual, not necessarily the class with the largest coins.  
  Proposed fix: la diferencia respecto al mayor de los residuos de las otras dos clases de tamaño fue +0.22 (+0.14 a +0.33).
- **F25** (critical, segment 181): «No queda establecida ni “ninguna caída relevante”» puts the negation inside an already negated construction and obscures which two results remain unestablished.  
  Proposed fix: no se ha establecido ni la ausencia de una caída relevante (cociente de al menos 0.75) ni la existencia de una caída relevante.
- **F26** (critical, segment 182): «Fechar las salidas [...] exactamente al inicio de cada trimestre» reads as assigning outputs a creation date at the quarter boundary. The correction determines which outputs already existed then. «Proporción del envejecimiento» also omits what the proportion is of.  
  Proposed fix: Al pasar del fechado por inicio del intervalo de 1000 bloques al recuento de las salidas que existían al inicio de cada trimestre, la proporción de la caída atribuible al envejecimiento pasó de 0.74 (respaldada) a 0.54 (sin resolver): la lectura económica del resultado en valor depende de esta decisión de medición.
- **F27** (critical, segment 193): «Residuo en número» leaves the unit of the 0.05 threshold unclear. The threshold is for the residual of the count-based spending rate, not a raw count.  
  Proposed fix: H3: (a) residuo de la tasa de gasto calculada por recuento de salidas en 2023–25 ≥ 0.05;
- **F28** (major, segment 204): «Salidas de rotación rápida» can suggest that an individual output circulates repeatedly. The bias came from including newly created outputs that were spent soon after creation.  
  Proposed fix: la aproximación casi duplicaba el nivel al contar salidas creadas justo después de cada inicio de trimestre y gastadas poco después de su creación.
- **F29** (critical, segment 210): In «toma la tasa de riesgo de la siguiente banda más joven (8+ años en la base principal)», the parenthesis reads as identifying the donor band. The 8+ years band is the one that borrows the rate in the primary base.  
  Proposed fix: Una banda con menos del 0.5 % del stock de base toma la tasa de riesgo de la banda inmediatamente más joven. En la base principal, esto se aplica a la banda de 8+ años.
- **F30** (critical, segment 211): «Lo escala por la hora» suggests scaling by a clock time. The last bin's time sets the endpoint of the exposure period used to scale the rate.  
  Proposed fix: <b>Último trimestre:</b> la prueba congelada calcula la tasa anualizada tomando como fin del periodo de exposición la fecha y hora del último intervalo de 1000 bloques (6 de diciembre de 2026), aunque cuenta los gastos hasta el 11 de diciembre;
- **F31** (major, segment 216): «Hallazgo 11: pertenencia al inicio de trimestre» does not say what was assigned to what. The review finding concerned which outputs were counted in the starting stock.  
  Proposed fix: hallazgo 11: qué salidas se incluían en el stock inicial de cada trimestre
- **F32** (major, segment 217): «Una comprobación independiente de equipo rojo» adds a claim of independence where the English says the check was separate.  
  Proposed fix: una comprobación aparte a cargo del equipo rojo
- **F33** (critical, segment 217): «La exposición del último trimestre terminaba tres días antes que sus gastos» can mean that the spending took place three days after exposure ended. The discrepancy is between the two cutoff dates.  
  Proposed fix: y que el periodo de exposición del último trimestre terminaba tres días antes de la fecha límite hasta la que se contabilizaron los gastos.
- **F34** (major, segment 219): «Transacciones con sentido económico» can be read as a judgment that the transactions make economic sense, rather than a classification of which volume is associated with economically meaningful transfers.  
  Proposed fix: transacciones con relevancia económica
- **F35** (major, segment 219): «El resultado separado en número de monedas» suggests that the separate result is a number of coins. It concerns spending frequency calculated by counting coins rather than weighting by value.  
  Proposed fix: y el resultado separado sobre la frecuencia de gasto calculada por recuento de monedas.
- **F36** (major, segment 235): «Nuevo análisis exacto de los inicios de trimestre» reads as a scan to determine when quarters start. The rescan split the creation bins at quarter starts to determine which outputs were in the starting stock.  
  Proposed fix: Nuevo análisis con cortes exactos de los intervalos de creación al inicio de cada trimestre;
- **F37** (major, segment 237): «Una comprobación independiente de equipo rojo» goes beyond «a separate red-team check». The source makes the narrower disclosure that the Claude agent did not participate in the study.  
  Proposed fix: una comprobación aparte a cargo del equipo rojo (un agente de Claude que no participó en el estudio)
- **F38** (critical, segment 238): «El error del cargador de 2009» can date the loader or the error to 2009, rather than identifying 2009 as the year of the omitted spends.  
  Proposed fix: ambas detectaron que el cargador no había descontado los gastos de 2009;
- **F39** (major, segment 243): «Del análisis exacto de inicios de trimestre» suggests the source data came from an analysis of the dates or times when quarters started. They came from the scan with creation bins split at quarter starts.  
  Proposed fix: del análisis con cortes exactos de los intervalos de creación al inicio de cada trimestre
- **F40** (major, segment 244): «El script de la prueba congelada» identifies the test as frozen but drops the disclosure that the published script itself is frozen.  
  Proposed fix: el script congelado de la prueba
- **F41** (major, segment 251): «Velocidad de gasto en número del stock existente» does not say what is counted and can be read as a measure of stock size. It is a spending rate based on counting outputs in the existing stock.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">Velocidad de gasto del stock existente calculada por recuento de salidas</a> <span class="muted">(versión 1)</span>
- **F42** (critical, segment 263): «Proporción del envejecimiento» leaves 0.74 and 0.54 without a clear referent. They are estimates of the share of the slowdown attributable to ageing, not shares of the stock that aged.  
  Proposed fix: Proporción de la desaceleración atribuible al envejecimiento: 0.74 respaldada -&gt; 0.54 sin resolver;
- **F43** (critical, segment 270): «Aún no habían pasado una revisión de métodos» can be read as not having passed a review. The disclosure is that no methods review had yet taken place at that point in the log.  
  Proposed fix: el registro de auditoría muestra que los datos corregidos y la nueva ejecución de la versión 2 aún no se habían sometido a una revisión de métodos;
- **F44** (critical, segment 278): «La afirmación de pertenencia exacta al inicio de trimestre» obscures the claim being withdrawn: that the study had determined exactly which outputs were in the starting stock.  
  Proposed fix: sustituye la afirmación de que se había determinado con exactitud qué salidas existían al inicio de cada trimestre por una explicación de los límites de la validación,
- **F45** (major, segment 282): «La mayor parte del volumen en cadena no tiene sentido económico» sounds like a judgment that the activity is irrational. The cited estimate concerns how much on-chain volume represents economically meaningful activity.  
  Proposed fix: cita ahora su estimación de que la mayor parte del volumen en cadena no corresponde a transacciones con relevancia económica.

## Could not verify

- Segment 182: the English sentence alone is ambiguous about the direction of the measurement change. The proposed wording follows the explicit ordering of the proxy and corrected results in segments 148, 188–189 and 263.
- The rendered charts and linked materials were not supplied. The review covers the provided captions, alternative text, labels and link markup, not the rendered figures or the contents of the linked files.

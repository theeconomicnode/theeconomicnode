# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `5c6045c6f227cc479cbacbc9dd710db095d816b3bc9888c53f4bdff422450f12`; 33276 tokens in, 9566 out; about $0.08.

## Verdict

Only after the fixes below. The Spanish needs to state the headline ratios unambiguously, preserve the exact calculation used in the period test, and clarify several methodological and review disclosures.

## Findings

- **F1** (major, segment 1): “Más rápidas, pero con menos brecha” neither says what the coins do faster nor clearly says that the gap has narrowed over time.  
  Proposed fix: Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido
- **F2** (critical, segment 2): “Rotaron mucho más” can refer to more movement in total rather than a higher turnover rate. In “de unas 54 a 6.5×”, only the second figure is explicitly marked as a multiple.  
  Proposed fix: ¿Predice el tamaño de una moneda de bitcoin con qué frecuencia se mueve? En 2014–2025, las monedas grandes registraron una rotación mucho más alta, pero la brecha pasó de aproximadamente 54 veces a 6.5 veces en 2023–25.
- **F3** (critical, segment 10): “Unas 39 veces más a menudo” can be read as an increase over the baseline rather than a ratio of about 39 to 1. The heading also drops the comparison in “bigger” by saying “grandes”.  
  Proposed fix: <b>Las monedas más grandes se gastan más a menudo:</b> en 2014–2025, la frecuencia de gasto del bitcoin en monedas de 100 BTC o más, en relación con la cantidad guardada, fue unas 39 veces la del bitcoin en monedas de 1000–10 000 sats (un sat es una cienmillonésima de bitcoin).
- **F4** (critical, segment 11): “Unas 54 veces más a menudo” leaves room for an additive reading, whereas the English gives ratios of spending frequencies in all three periods.  
  Proposed fix: <b>Pero la brecha se ha reducido:</b> al ajustar una sola recta a los datos de las ocho franjas, la frecuencia de gasto del bitcoin en las monedas más grandes, en relación con la cantidad guardada, fue unas 54 veces la de las más pequeñas en 2014–19, 38 veces en 2020–22 y 6.5 veces en 2023–25.
- **F5** (critical, segment 19): “Una tasa unas 39 veces superior” does not unambiguously express the ratio of about 39 to 1 between the two rates.  
  Proposed fix: En el conjunto del periodo, la tasa de gasto aumentó con el tamaño en las ocho franjas: la de la franja de mayor tamaño fue unas 39 veces la de la franja de menor tamaño.
- **F6** (major, segment 23): “Las celdas más oscuras son más rápidas” assigns speed to the cells rather than telling readers what the shading encodes.  
  Proposed fix: las celdas más oscuras indican una rotación más alta
- **F7** (major, segment 24): “Las celdas más oscuras son más rápidas” does not clearly explain the color scale in the alternative text.  
  Proposed fix: Las celdas más oscuras indican una rotación más alta.
- **F8** (major, segment 36): “Las celdas más oscuras son más rápidas” does not clearly explain the color scale in the alternative text.  
  Proposed fix: Las celdas más oscuras indican una rotación más alta.
- **F9** (critical, segment 52): “Unas 54 veces más a menudo” can be read as an increase over the baseline, not a ratio. The same construction carries over to the next two figures.  
  Proposed fix: Al analizar las ocho franjas de tamaño en conjunto, la frecuencia de gasto del bitcoin en las monedas más grandes fue unas 54 veces la de las más pequeñas en 2014–19, unas 38 veces en 2020–22 y unas 6.5 veces en 2023–25.
- **F10** (major, segment 78): “Una ráfaga de regastos rápidos” is not idiomatic and can suggest repeated spending of the same coin rather than a burst of spending of newly created coins. “Las monedas más grandes” also blurs the distinction between the largest band and the very largest coins within it.  
  Proposed fix: Las monedas más grandes de todas: una oleada de gasto poco después de su creación
- **F11** (critical, segment 119): “Dividimos el cambio de cada tamaño entre dos años” can mean splitting a change in coin size between years, rather than decomposing the change in turnover from one selected year to the other. “Creció entre unas 2.7 y 4.6 veces” also leaves it unclear whether the multiples describe the resulting holdings or the increase alone.  
  Proposed fix: En la caída de la rotación pesaron factores distintos en las franjas intermedias y en las de mayor tamaño. Para cada franja, desglosamos el cambio de rotación entre 2016 y 2025, tomando solo esos dos años, en sus dos componentes: el bitcoin gastado y el bitcoin guardado. Es un desglose contable entre dos años elegidos, no una de nuestras pruebas ni una explicación del porqué. En las monedas de 0.001 a 1 BTC, el saldo de 2025 fue entre unas 2.7 y 4.6 veces el de 2016, lo que representa aproximadamente la mitad o más de la caída de su rotación; el gasto de las monedas de 0.01 a 1 BTC también cayó.
- **F12** (critical, segment 121): “Las monedas más pequeñas se mantuvieron en unas 2 al año” can be read as a count of coins rather than a turnover rate of about two times per year.  
  Proposed fix: La rotación de las monedas más pequeñas se mantuvo en unas 2 veces al año, como en 2023–25.
- **F13** (critical, segment 136): “Ninguno se prueba aquí” can mean that none of the mechanisms is proven, whereas the English discloses that none was tested here. “La agrupación” also fails to distinguish batching payments from consolidation, which is listed separately.  
  Proposed fix: También podrían influir los valores predeterminados de las billeteras para seleccionar monedas y generar cambio, la agrupación de varios pagos en una sola transacción, la consolidación y los movimientos de precio que desplazan importes entre franjas fijas en bitcoin. Algunos de estos factores cambian el gasto, otros la cantidad guardada y otros ambos; aquí no se puso a prueba ninguno.
- **F14** (critical, segment 177): “Segundo análisis completo” conflates a full blockchain scan with the subsequent analysis. “Pendiente del ln de la rotación ajustada” can mean taking the logarithm after fitting turnover, rather than fitting log turnover across the bands. “Monedas creadas con 10 000 BTC o más” can also refer to the funds used to create the coins rather than their own value.  
  Proposed fix: Use “A partir del segundo escaneo completo de la cadena (bloques 0 a 979 414)”; “(exp(7 × la pendiente del ajuste de ln(rotación) a lo largo de las franjas b1 a b8))”; and “quitar las monedas cuyo importe al crearse era de 10 000 BTC o más”.
- **F15** (critical, segment 190): “4.78 veces más viejas” can be read as an age difference of 4.78 times the baseline, rather than an age ratio of 4.78 to 1.  
  Proposed fix: Al mantener fija la composición por tipos de transacción, la edad media al gastarse de las monedas de 1000–9999 sats fue 4.78 veces la de las monedas de 100 BTC o más (intervalo del 95 %: 3.91–5.99; sin ajuste: 13.9). En los envíos simples de una sola entrada, el cociente fue de 4.40 (2.89–7.16). Ambas cifras corresponden a 2014–2025.
- **F16** (critical, segment 195): “Creadas con 10 000 BTC o más” can refer to funding rather than the value of each coin at creation. “Edad media ponderada por monedas” does not make clear that each coin counts equally, as opposed to being weighted by its BTC value.  
  Proposed fix: Las monedas cuyo importe al crearse era de 10 000 BTC o más supusieron el 54 % de todo el valor gastado desde monedas de 100 BTC o más en 2020–22 (edad media de 0.7 días, con el mismo peso para cada moneda)
- **F17** (major, segment 198): “Ponderada por monedas” does not clearly tell readers how the mean age in the table is calculated.  
  Proposed fix: Rotación anual en valor; edad media al gastarse, en días, con el mismo peso para cada moneda.
- **F18** (critical, segment 222): “Cota inferior del 95 % de la rotación b8 ÷ b1” can be read as a bound on 95% of turnover rather than the lower endpoint of the 95% interval for the turnover ratio.  
  Proposed fix: H1 gradiente por tamaño 2014–2025: límite inferior del intervalo del 95 % para el cociente de rotación b8 ÷ b1 ≥ 2 y ρ de Spearman ≥ 0.7
- **F19** (critical, segment 225): “Pendiente del ln de la rotación ajustada” can put the fit before the logarithm. The test fits log turnover across the eight bands. “Cota inferior del 95 % de máx ÷ mín” also leaves the scope of the 95% qualifier unclear.  
  Proposed fix: H2 dependencia del periodo: el cociente de rotación ajustado entre la franja de mayor tamaño y la de menor tamaño, exp(7 × la pendiente del ajuste de ln(rotación) a lo largo de las franjas b1 a b8), difiere entre periodos por un factor de al menos 2 (límite inferior del intervalo del 95 % para máx ÷ mín).
- **F20** (critical, segment 228): “Monedas creadas con 10 000 BTC o más” can describe the funding used to create the coins. The exclusion rule concerns the value of each coin at creation.  
  Proposed fix: H3 sensibilidad a las monedas extremas: quitar las monedas cuyo importe al crearse era de 10 000 BTC o más reduce la rotación de b8 en 2020–22 en ≥ 50 % con la cota conservadora del stock; no respaldada si incluso la otra cota da &lt; 50 %
- **F21** (critical, segment 234): “Creadas con 10 000 BTC o más” blurs the cohort definition, and “ponderada por monedas” does not identify the averaging rule. In this paragraph about coins, “en la salida congelada” can also be mistaken for a transaction output rather than the frozen analysis results.  
  Proposed fix: Use “el gasto de las monedas cuyo importe al crearse era de 10 000 BTC o más”; “edad media al gastarse, con el mismo peso para cada moneda: 31, 0.7 y 19 días”; and “Los valores de 2026 para estas monedas en los resultados congelados no están alineados con la fecha de corte y no se usan.”
- **F22** (critical, segment 236): “Hasta noviembre” leaves November's inclusion open, while “through November” explicitly includes it. That distinction matters in the explanation of the cutoff.  
  Proposed fix: Para 2026, las cifras de las monedas de 10 000 BTC o más solo pudieron alinearse con la fecha de corte hasta noviembre inclusive, así que la página no muestra la proporción ni la edad de esas monedas para 2026.
- **F23** (critical, segment 237): “Hasta noviembre de 2026” does not explicitly include November as “through November 2026” does. “Comprobación de construcción” also obscures that this coverage applies to the transaction-structure check named in segment 276.  
  Proposed fix: comprobación del efecto de la estructura de las transacciones: bloques 276 000–931 000 (2014–2025); registros de la cohorte de monedas de 10 000 BTC o más: bloques 0–979 718, usados hasta 2025 y, para la comprobación en la cuadrícula, hasta noviembre de 2026 inclusive.
- **F24** (critical, segment 242): “Dividida por las monedas gastadas” does not make clear that the denominator is the number of spent coins, not their total value.  
  Proposed fix: <b>Edad media al gastarse A:</b> suma de las edades, en bloques, de las monedas gastadas en 2014–2025, dividida por el número de monedas gastadas en ese periodo y luego por 144 bloques por día.
- **F25** (major, segment 293): “Los agentes agrupados más ricos tienen mayor velocidad” does not clearly convey that the agents were inferred through clustering and that the result concerns monetary velocity. “Por suscripción o pago” also broadens the search exclusion to potentially free subscriptions, while the English excludes paywalled dashboards.  
  Proposed fix: Use “encontraron en otras cuatro cadenas de bloques que los agentes identificados mediante agrupamiento con mayores tenencias presentaban una mayor velocidad de circulación” and “la búsqueda no abarcó los paneles de acceso de pago”.
- **F26** (major, segment 313): “Con respuesta a cada hallazgo” can refer to the study's findings. The audit entry says the authors answered every point raised in the outside AI review.  
  Proposed fix: Hecho (10–11 de diciembre de 2026); revisión externa por IA de esta versión (12 de diciembre de 2026), con respuesta a cada punto señalado en la revisión

## Could not verify

- Whether the rendered charts and tables match their captions and alternative text, or whether the linked materials match the supplied descriptions; only the text segments were provided.
- Whether the internal link label in segment 166 is an official page title or descriptive link text.

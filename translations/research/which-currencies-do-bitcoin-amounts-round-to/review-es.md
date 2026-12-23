# Translation review: /es/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `445de0a35b10e65f4fecd365c3b4bec5eb749d80f724c6ac751d0dedcfaaac7f`; 13225 tokens in, 5021 out; about $0.08.

Segments reviewed this round: [1, 2, 79, 106, 145, 155, 300, 330] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to restore the title’s question about matching round dollar figures, clarify what was counted and compared, and preserve the currency, period and amount ranges in the reported results.

## Findings

- **F1** (major, segment 1): «¿Importes de Bitcoin en cifras redondas, como 50 dólares?» drops the question of whether Bitcoin amounts match round figures in dollars. It can instead be read as asking whether Bitcoin amounts are round in general, with dollars given only as an example.  
  Proposed fix: ¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como 50 dólares?
- **F2** (major, segment 2): «Al dólar» drops «US». The standalone description should identify which dollar the finding concerns.  
  Proposed fix: Entre 2020 y 2026, los importes redondos en unos mil millones de transacciones de Bitcoin apuntan sobre todo al dólar estadounidense; no se detectó un patrón de importes redondos en yenes, libras esterlinas ni yuanes.
- **F3** (critical, segment 79): «El redondeo observado en esas divisas» presupposes that rounding was observed in those currencies and can suggest an act of rounding. The English describes why certain amounts were set aside, not a finding that amounts were rounded.  
  Proposed fix: Para el euro, el yen, la libra y el yuan, primero apartamos los importes que también eran redondos en dólares o en bitcoin, para que cualquier patrón de importes redondos en esas divisas no fuera un mero reflejo del patrón en dólares.
- **F4** (critical, segment 106): «En el periodo de estudio» omits 2014–25 from the Spanish rendering of the linked title. On this page, it can be read as referring to the current study’s period instead.  
  Proposed fix: [En 2014–25, las monedas de bitcoin de mayor importe se gastaron más, pero la diferencia fue menor en los últimos años]
- **F5** (major, segment 145): In «menos el número esperado […] (escalado por los anchos utilizables), dividido por el número total de salidas elegibles», «dividido» can attach to the expected count alone. The denominator applies to the entire difference.  
  Proposed fix: <b>Exceso:</b> la diferencia entre el número de salidas cuyos importes se apartan como máximo un 1 % de un importe redondo y el número esperado a partir de las bandas situadas a una distancia del 3 % al 5 % (ajustado según los anchos utilizables), dividida por el número total de salidas elegibles.
- **F6** (major, segment 145): «Se apartan las salidas con importes a una distancia de hasta el 5 % de un importe redondo en dólares y los múltiplos de 0.001 BTC» does not clearly separate the two exclusions. The wording can be read as applying the 5 % band to BTC multiples too.  
  Proposed fix: <b>Conjunto limpio:</b> para las divisas distintas del dólar, se apartan tanto las salidas cuyo importe está a no más del 5 % de un importe redondo en dólares como aquellas cuyo importe es múltiplo de 0.001 BTC, y las bandas se enmascaran en consecuencia.
- **F7** (major, segment 155): «Una divisa no pueda tomar prestado el carácter redondo del dólar» makes roundness sound like a property of the dollar itself. The exclusion is meant to keep a pattern of round dollar amounts from showing up as a pattern in another currency.  
  Proposed fix: Para las demás divisas, primero apartamos los importes que son redondos en dólares o en bitcoin, para que el patrón de importes redondos en dólares no se refleje en los resultados de otra divisa.
- **F8** (critical, segment 155): «Solo el euro por debajo de 10 000 dólares […] supera a los dieciséis» makes the euro itself the thing below $10,000 and the thing that beats the invented rates. The cutoff applies to the amounts analyzed, and the measured excess is compared with the results obtained using those rates.  
  Proposed fix: De las combinaciones que examinamos, solo en el caso del euro, para los importes de menos de 10 000 dólares entre 2023 y 2026, el exceso supera todos los resultados obtenidos con los dieciséis tipos de cambio inventados y el umbral mínimo de 0.1 puntos porcentuales, y lo hace por poco.
- **F9** (critical, segment 300): «El euro de 10 000 dólares en adelante» attaches the cutoff to the euro, not to the amounts included in the euro analysis.  
  Proposed fix: <b>El euro, para importes de 10 000 dólares o más, 2023–26:</b>
- **F10** (major, segment 300): «Así que no se llama firma» reads as a remark about what to call the result. The English says the result did not qualify as a distinctive pattern under the study’s threshold.  
  Proposed fix: por lo que el resultado no se clasificó como un patrón distintivo de importes redondos en euros.

## Could not verify

- Whether the required first-use glosses appear at the first occurrence on the full page. The submitted excerpts do not establish where terms such as «sats», «moneda», «gastar» and «cambio» first appear.

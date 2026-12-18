# Translation review: /es/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `afdba4a5c8377a5d73a25333f15da18e08e0fb8175787362a815825a4cb8620f`; 22695 tokens in, 7110 out; about $0.06.

## Verdict

Only after the fixes below. The Spanish introduces ambiguities in several measurement rules, misstates the middle fee-rate reference, and changes what the English says about thresholds reported after a test. Three inline formulas also need to be restored verbatim.

## Findings

- **F1** (major, segment 6): «Nunca cambia en el mismo lugar» sounds like a rule about where the wording appears. The rule is that an existing version is never edited in place.  
  Proposed fix: La redacción de una medida nunca se modifica en la versión existente: una definición modificada se convierte en una versión nueva y fechada en nuestro <a href="/methods/measures/">registro de medidas</a>.
- **F2** (critical, segment 61): «El logaritmo natural del máximo diario dividido entre el mínimo diario» can mean taking the logarithm of the high and then dividing by the low. The logarithm applies to the ratio.  
  Proposed fix: Un día UTC en que el logaritmo natural del cociente entre el máximo y el mínimo diarios (Kraken XBTUSD) es 0.03 o menos, de modo que el precio se movió alrededor de un 3 % o menos.
- **F3** (major, segment 75): «Una salida de transacción no gastada» lets «no gastada» modify the transaction rather than the output. «Cada vez que una transacción la usa» also drops the requirement that the transaction consume the coin, and can suggest repeated use.  
  Proposed fix: Técnicamente, una salida no gastada de una transacción. Una moneda cuenta como gastada cuando una transacción la consume por completo, aunque el bitcoin vaya a la propia billetera del remitente o regrese como cambio.
- **F4** (major, segment 89): The protected inline formula replaces the commas in «100,000,000» and «10,000» with spaces. The Spanish grouping convention does not apply inside inline code.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F5** (major, segment 127): «La prueba, escrita y bloqueada» can mean the test was prevented from running. The English says the written test was locked against changes before it ran.  
  Proposed fix: La prueba se deja por escrito y no se permiten cambios antes de ejecutarla.
- **F6** (critical, segment 154): «Se adelantó la hora registrada» can mean the recorded time was moved earlier. The measure is defined in the opposite direction: toward a later timestamp.  
  Proposed fix: En cuánto se desplazó la hora registrada del último bloque hacia un momento posterior al que habría indicado de otro modo.
- **F7** (major, segment 166): «Edad media al gastar» can read as the average age of the person spending, rather than the average age of the coins being spent.  
  Proposed fix: Edad media de las monedas al gastarse<a class="perm" href="#age-at-spending" aria-label="Link to Mean age at spending">#</a>
- **F8** (major, segment 167): The link label «Edad media al gastar» carries the same ambiguity about whose age is measured.  
  Proposed fix: Enlace a Edad media de las monedas al gastarse
- **F9** (major, segment 188): The protected inline formula changes «1,000 sats» to «1000 sats». The formula must be kept verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F10** (major, segment 202): The protected inline formula changes «10,000 sats» to «10 000 sats». The formula must be kept verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F11** (critical, segment 214): «Dentro del 1 % de» does not clearly express a distance of at most 1 % on either side of a reference value. Also, «representa el azar» loses the point that the outer band is used as a proxy for chance.  
  Proposed fix: Una moneda se cuenta como redonda si su valor al precio de cierre del día se aparta en no más de un 1 % de uno de los puntos de referencia en dólares: 1, 2, 2.5 o 5, cada uno multiplicado por 10ⁿ, a partir de $0.50. Como estimación de lo atribuible al azar, restamos la mitad de la proporción de monedas cuyo valor está a un 3–5 % de distancia de esos puntos. Las monedas de menos de $0.50 permanecen en el total, pero nunca se cuentan como redondas.
- **F12** (major, segment 237): In «Nuestras cifras principales de importes redondos usan estas», «estas» can refer to the preceding «salidas». The English identifies simple transactions as the set used for those figures.  
  Proposed fix: Nuestras cifras principales de importes redondos se calculan con estas transacciones.
- **F13** (major, segment 239): «Los lotes» can mean groups of transactions, but the output count is for each batched transaction. «Para qué sirvió» also shifts the limitation from the transaction’s purpose to what it actually accomplished.  
  Proposed fix: Una o dos salidas, sin ser una consolidación. La forma indica cómo está construida una transacción, no cuál era su finalidad. Las transacciones por lotes tienen diez o más salidas y se presentan por separado.
- **F14** (critical, segment 265): «Lo fijan después de los hechos» says the threshold was chosen after the fact. The English says it was stated after the fact, without establishing when it was chosen.  
  Proposed fix: El umbral refleja un juicio sobre lo que importa. Algunos protocolos más antiguos enuncian el umbral después de la prueba y aclaran que lo hicieron así.
- **F15** (critical, segment 314): «La mitad central» denotes the central half of transactions. «The middle» refers to the median, as the 50th percentile in segment 316 makes clear.  
  Proposed fix: Lo que se pagó por espacio en un bloque durante un período de dos semanas, tomando como referencia el décimo más barato de las transacciones, la mediana o el décimo más caro.

## Could not verify

Nothing listed.

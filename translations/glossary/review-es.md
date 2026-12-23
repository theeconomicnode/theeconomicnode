# Translation review: /es/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8e730e3ebc5087a1652d67b6876ee343cc7c420f372d73a4e92da3666e530ea3`; 22760 tokens in, 4958 out; about $0.05.

## Verdict

Only after the fixes below. The translation changes three formulas inside protected inline code, and several definitions could mislead readers about what the measures count or include.

## Findings

- **F1** (major, segment 29): «Acumular monedas más antiguas» turns the presence of many older coins into an act of accumulation. The English describes the age composition of the stock, not anyone's behavior.  
  Proposed fix: Una tasa de gasto que mantiene fija la edad de las monedas, de modo que una gran cantidad de monedas de mayor antigüedad no dé la impresión de que se gasta menos.
- **F2** (major, segment 89): «100 000 000» and «10 000» change the contents of protected inline code. The numerical values are unchanged, but the formula must be reproduced verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F3** (major, segment 188): «1000 sats» replaces «1,000 sats» inside protected inline code.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F4** (major, segment 202): «10 000 sats» replaces «10,000 sats» inside protected inline code.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F5** (major, segment 218): In a definition about dollar values and volatile prices, «el cambio está incluido» can be read as referring to currency exchange rather than to transaction change outputs.  
  Proposed fix: Son monedas, no pagos, así que se incluyen las salidas de cambio.
- **F6** (major, segment 293): «Cuenta los movimientos» can imply that this value-based measure counts the number of transfers. The English says that transfers between someone's own wallets are included.  
  Proposed fix: Incluye los movimientos entre las billeteras de una misma persona.
- **F7** (major, segment 314): «Las de la mediana» makes the middle sound like a group of transactions with the median rate. The entry refers to the central fee-rate value, not to a separate group of transactions.  
  Proposed fix: Lo que se pagó por espacio en un bloque durante un período de dos semanas: en la décima parte más barata de las transacciones, en el punto medio o en la décima parte más cara.
- **F8** (major, segment 335): «Saldo de trabajo» can be read as a balance tied to someone's job. Here «working balance» means a balance the owner actively uses.  
  Proposed fix: Es rotación de monedas, no de personas. Si un mismo dueño mueve muchas veces un saldo de uso habitual, la rotación aumenta.

## Could not verify

- The supplied segments do not show how the separately translated accessibility labels are applied in the rendered page or whether the letter navigation indexes the Spanish headings.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The Spanish versions of one repeated study title omit the study period and obscure the finding, and one glossary definition does not clearly identify which amounts count. Several other definitions need clarification to preserve what was measured.

- **F9** (major, segment 4): “Contamos cada medida” sounds as though the measures themselves are counted. The English promises to explain exactly how each measure is calculated.  
  Proposed fix: con una explicación de cómo calculamos exactamente cada medida
- **F10** (major, segment 28): “Más monedas antiguas no parezcan menos gasto” sounds like a direct comparison between a coin count and spending. The point is that a larger share of older coins could make measured spending look lower.  
  Proposed fix: Una forma de comparar en igualdad de condiciones el gasto entre años. Mantiene fijas las proporciones de monedas de bitcoin que llevan más y menos tiempo desde su creación, para que una mayor proporción de monedas antiguas no dé la impresión de que se gasta menos.
- **F11** (critical, segment 90): “A lo largo de esos años” drops 2014–25 and relies on surrounding text. “Monedas grandes” does not identify bitcoin, and “pero menos últimamente” can imply an absolute decline rather than a narrowing gap between larger and smaller coins.  
  Proposed fix: [En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia que las de menor importe, pero la diferencia se redujo hacia el final del período]
- **F12** (major, segment 96): “Una cantidad única de bitcoin que crea una transacción” can be read as a unique amount that creates a transaction. The English defines one individual amount created by a transaction.  
  Proposed fix: Un importe individual de bitcoin creado por una transacción. Se gasta entero, nunca en parte.
- **F13** (major, segment 122): “Banda de tamaño” and “cuántas contiene la banda” obscure the denominator: the number of coins in the same range of amounts, not the quantity of bitcoin in that range.  
  Proposed fix: Cuántas monedas de un mismo rango de importes se gastan en un año, en comparación con cuántas monedas hay en ese rango.
- **F14** (critical, segment 130): “Esos años” replaces the explicit period 2014–25, “monedas grandes” omits bitcoin, and “pero menos últimamente” does not make clear that the gap narrowed.  
  Proposed fix: [En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia que las de menor importe, pero la diferencia se redujo hacia el final del período]
- **F15** (major, segment 137): “Las horas marcadas en los bloques” can be read as times of day alone. The adjustment uses the timestamps recorded on the blocks.  
  Proposed fix: según los sellos de tiempo de los bloques, es decir, las fechas y horas registradas en ellos
- **F16** (major, segment 189): “La hora del último bloque” can mean when the block was actually added. This measure compares the time recorded on that block with the expected time.  
  Proposed fix: Cuánto más tarde de lo que esperaríamos era la hora registrada en el último bloque de un período de dos semanas.
- **F17** (critical, segment 212): “Esos años” replaces the explicit period 2014–25, “monedas grandes” omits bitcoin, and “pero menos últimamente” does not make clear that the gap narrowed.  
  Proposed fix: [En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia que las de menor importe, pero la diferencia se redujo hacia el final del período]
- **F18** (critical, segment 245): “Un importe redondo de 10 000 sats” suggests an amount of exactly 10 000 sats. The measure counts exact multiples of 10 000 sats, as the examples show.  
  Proposed fix: La proporción de monedas cuyo importe es un múltiplo exacto de 10 000 sats, como exactamente 50 000 o 120 000. Un sat es una cienmillonésima parte de un bitcoin.
- **F19** (major, segment 284): “Una o dos cantidades registradas” does not clearly identify monetary amounts and breaks the glossary distinction between an amount and a count. The outputs record one or two importes.  
  Proposed fix: es decir, uno o dos importes registrados en la red de Bitcoin
- **F20** (critical, segment 302): “Esos años” replaces the explicit period 2014–25, “monedas grandes” omits bitcoin, and “pero menos últimamente” does not make clear that the gap narrowed.  
  Proposed fix: [En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia que las de menor importe, pero la diferencia se redujo hacia el final del período]
- **F21** (major, segment 376): “El bitcoin gastado de una banda de tamaño” obscures which bitcoin is counted, and “gastó diez veces” makes the group sound like a spender. The ratio compares the amount spent from coins in the group with the amount those coins contain.  
  Proposed fix: La cantidad de bitcoin gastada en un año a partir de las monedas de un mismo rango de importes, dividida por la cantidad de bitcoin que contienen esas monedas. Un 10 significa que se gastó diez veces la cantidad de bitcoin que contiene ese grupo de monedas.
- **F22** (critical, segment 384): “Esos años” replaces the explicit period 2014–25, “monedas grandes” omits bitcoin, and “pero menos últimamente” does not make clear that the gap narrowed.  
  Proposed fix: [En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia que las de menor importe, pero la diferencia se redujo hacia el final del período]

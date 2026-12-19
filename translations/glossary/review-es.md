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

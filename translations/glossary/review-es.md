# Translation review: /es/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `86064ad35fa6e193f75450ed927da6e5b254e140560ae6728a8fd9dbe3afd753`; 22726 tokens in, 6372 out; about $0.05.

## Verdict

Only after the fixes below. The translation can be published as a labelled translation once it corrects the references to time and transaction groups, preserves the scope of the research claims, and restores the inline formulas exactly as supplied.

## Findings

- **F1** (major, segment 29): «Un conjunto de monedas más antiguas no parezca menos gasto» compares a group of coins directly with spending, obscuring the point that having more older coins can give the impression that spending fell.  
  Proposed fix: Una tasa de gasto que mantiene fija la edad de las monedas, para que la acumulación de monedas más antiguas no dé la impresión de que se gasta menos.
- **F2** (critical, segment 50): «Pueden estar desordenados hasta unas dos horas» can be read as saying the timestamps remain out of order for two hours. The English gives the magnitude of the discrepancy, not how long it lasts.  
  Proposed fix: Los sellos de tiempo los fijan los mineros y pueden quedar fuera de orden cronológico por una diferencia de hasta unas dos horas, algo pequeño frente a dos semanas.
- **F3** (major, segment 89): The inline formula changes «100,000,000» and both instances of «10,000» to space-grouped numbers. The inline code must be preserved verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F4** (major, segment 105): In «lo alteran», the masculine pronoun can point to «su valor», making it sound as though dust and spam alter each coin’s value. The English says they affect the turnover measure.  
  Proposed fix: Las oleadas de polvo (dust) y spam alteran la rotación.
- **F5** (critical, segment 120): «No hay señales de que lo aprovechen» can be read as no evidence that miners benefit from the reset. The English says there is no sign they act on the temptation, regardless of whether they benefit.  
  Proposed fix: No hay señales de que cedan a esa tentación
- **F6** (critical, segment 127): «Sin posibilidad de cambios» adds an absolute guarantee that changes are impossible. The English says the test is written down and locked before it is run.  
  Proposed fix: La prueba se deja por escrito y se congela antes de ejecutarla.
- **F7** (major, segment 129): «Reglas de aprobación o fallo» can suggest formal approval or a malfunction rather than criteria for deciding whether the result passes the test.  
  Proposed fix: Las pruebas, las definiciones y los criterios para determinar si el resultado supera o no la prueba se fijan antes de la ejecución de confirmación, junto con el efecto más pequeño que importaría.
- **F8** (critical, segment 133): «No hay señales de que lo aprovechen» can imply no evidence of benefit rather than no sign that miners act on the temptation.  
  Proposed fix: No hay señales de que cedan a esa tentación
- **F9** (critical, segment 148): «No hay señales de que lo aprovechen» can imply no evidence of benefit rather than no sign that miners act on the temptation.  
  Proposed fix: No hay señales de que cedan a esa tentación
- **F10** (critical, segment 162): «No hay señales de que lo aprovechen» can imply no evidence of benefit rather than no sign that miners act on the temptation.  
  Proposed fix: No hay señales de que cedan a esa tentación
- **F11** (major, segment 188): The inline formula changes «1,000 sats» to «1000 sats». The inline code must be preserved verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F12** (major, segment 202): The inline formula changes «10,000 sats» to «10 000 sats». The inline code must be preserved verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F13** (major, segment 214): «Sirve como sustituto del azar» suggests that the observed share replaces randomness itself. The English says the subtracted quantity is a proxy for the share expected by chance.  
  Proposed fix: Restamos la mitad de la proporción observada a una distancia del 3–5 % de los valores redondos, como estimación de la proporción esperable por azar.
- **F14** (critical, segment 267): «No hay señales de que lo aprovechen» can imply no evidence of benefit rather than no sign that miners act on the temptation.  
  Proposed fix: No hay señales de que cedan a esa tentación
- **F15** (critical, segment 314): «El décimo más barato» and «el décimo más caro» can mean the individual transaction ranked tenth from either end. The English refers to the cheapest and most expensive tenths of the transactions.  
  Proposed fix: Lo que pagaron por espacio en un bloque, durante un período de dos semanas, las transacciones de la décima parte más barata, las del punto medio de la distribución o las de la décima parte más cara.

## Could not verify

- The contents of linked pages and the behavior of the rendered glossary’s search, letter navigation and citation-copy controls cannot be checked from the supplied segments.

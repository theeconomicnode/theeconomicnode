# Translation review: /es/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c09a33ef0e524b4a2e2c115ecd3bc772bd3ebd188add01a9e54b869ffba9a14b`; 6432 tokens in, 2703 out; about $0.02.

## Verdict

Only after the fixes below. The translation weakens a statement about what the node cannot observe, changes a reference to holding bitcoin into a reference to holding one bitcoin, and obscures how the studies distinguish and report different kinds of evidence.

## Findings

- **F1** (critical, segment 2): «Lo que nunca observa» describes what the node never happens to observe, not what it is incapable of observing. «Cómo lo etiquetan» also loses the explicit distinction that the studies label each kind of evidence.  
  Proposed fix: Lo que un nodo completo de Bitcoin registra con exactitud, lo que solo se puede inferir y lo que nunca puede observar, y cómo nuestros estudios etiquetan cada tipo de evidencia.
- **F2** (major, segment 14): The citation replaces the study's English title with «Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido». The English title must remain, followed by the Spanish title in brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido]</a>
- **F3** (major, segment 20): The cited methods note appears only as «cuando una transacción no es un pago», without the original title required to identify it.  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment [cuando una transacción no es un pago]</a>
- **F4** (critical, segment 22): «Tuvo alguien un bitcoin» introduces a quantity of one BTC. The English refers to how long someone held bitcoin, regardless of the amount.  
  Proposed fix: Eso no equivale al tiempo durante el cual alguien mantuvo bitcoin en su poder:
- **F5** (major, segment 23): «Aproximación» suggests an imprecise measurement. The label «proxy» identifies a measure used to infer something else, regardless of how precisely the measure itself was obtained.  
  Proposed fix: Cuando un estudio usa una medida de este tipo, se etiqueta como <b>proxy</b>: una medida indirecta usada para inferir un comportamiento económico, separada de lo que se observó directamente.
- **F6** (major, segment 25): The citation gives only «¿Alguien fija precios en bitcoin?» instead of keeping the English study title and adding the Spanish translation in brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [¿Alguien fija precios en bitcoin?]</a>
- **F7** (major, segment 26): «Una aproximación» makes one of the three evidence labels sound like an approximate estimate rather than an indirect measure used for inference. Use the same label as in segment 23.  
  Proposed fix: un <b>proxy</b>
- **F8** (major, segment 28): «Cuentas custodiadas, como los exchanges» makes exchanges themselves examples of accounts. The English is elliptical: the relevant example is payments within custodial accounts at exchanges.  
  Proposed fix: Los pagos por Lightning o dentro de cuentas en custodia, como las de las plataformas de intercambio, solo son visibles a través de las transacciones que los financian o los liquidan.
- **F9** (critical, segment 31): «Estimar alrededor de ellos» obscures the methodological commitment: the authors state the data limits rather than try to work around them with estimates.  
  Proposed fix: Son límites de los datos, no carencias del trabajo realizado; por eso los señalamos explícitamente en vez de intentar sortearlos mediante estimaciones.

## Could not verify

- Segment 35: The English does not make clear whether «it» in «the machine it runs on» refers to the full node or to the data extraction process. The Spanish leaves the subject implicit but may be read as referring to the extraction process.

# Translation review: /es/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `67d7db378ffc4eb7f2cff3c3e1e3a79fbde47e4e791429cd49507b5b0260433c`; 15244 tokens in, 3728 out; about $0.03.

## Verdict

Only after the fixes below. The standalone title and description need to make the timestamping procedure clear, and the update needs to distinguish the internal record from the Bitcoin timestamp and explain what the cited study means by coins being spent.

## Findings

- **F1** (major, segment 1): “Sellamos nuestras pruebas” can mean sealing or finalizing the tests. On its own, the title does not say that the tests receive a timestamp. Use the same corrected title in the repeated heading (4) and the bracketed citation (55).  
  Proposed fix: Por qué ponemos un sello de tiempo a nuestras pruebas antes de ver los resultados
- **F2** (major, segment 2): “Antes de la ejecución de confirmación” leaves a reader seeing the description on its own to guess what is being run and what is being checked.  
  Proposed fix: Por qué dejamos por escrito las pruebas de cada estudio antes de aplicarlas para comprobar el resultado y les ponemos un sello de tiempo en Bitcoin, qué demuestra ese sello y en qué no hemos cumplido nuestro propio estándar.
- **F3** (major, segment 37): “Las monedas pequeñas se gastan” can be read as a claim about purchases made with small denominations. The title does not identify the coins as separate pieces of bitcoin, and neither “monedas” nor “se gastan” is glossed at first use.  
  Proposed fix: Nuestro segundo estudio, <a href="/research/small-bitcoin-coins-are-spent-more-often/">On Bitcoin, small coins are spent more often</a> [En Bitcoin, las monedas de bitcoin de menor importe se gastan más a menudo] (una moneda es una pieza separada de bitcoin de cualquier tamaño; «gastarse» significa que se movió en la cadena de bloques, no necesariamente como pago), no cumplió este estándar.
- **F4** (major, segment 37): “Mediante un commit fechado” leaves a nontechnical reader without a clear account of what the internal evidence recorded: the specific version of the protocol, not just a commitment to freeze it.  
  Proposed fix: Su protocolo se congeló al guardar esa versión en una entrada fechada (commit) de nuestro registro interno, diez segundos antes de la ejecución

## Could not verify

- The two OpenTimestamps commands mentioned in segments 24–25 were not included, so I could not check whether they were reproduced unchanged.
- The linked Spanish study pages were not supplied, so I could not check whether their published titles match the bracketed translations in segments 36–37.

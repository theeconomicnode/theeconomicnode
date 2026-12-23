# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3d9a1fbbe97fb2188c2239f4a65e265d4ef81950546e0f119b94e5136344b531`; 11672 tokens in, 1851 out; about $0.04.

Segments reviewed this round: [2, 88, 141, 158] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The standalone description omits the measurement unit and an unresolved question, and the methods text specifies a fee-rate exclusion where the English says only fee percentile.

## Findings

- **F1** (critical, segment 2): “Las comisiones de Bitcoin subieron” omits “per unit of space,” making the finding sound as though it concerns total fees. “Bloques más lentos” also drops the explanation that blocks are batches of transactions and obscures that the comparison is about time between blocks. “Sobre todo en el espacio barato” does not identify the cheapest space, as the English does.  
  Proposed fix: De 2016 a 2024, las comisiones de Bitcoin por unidad de espacio subieron cuando transcurría más tiempo entre los lotes de transacciones (bloques) y bajaron cuando transcurría menos. Las variaciones fueron mayores en el espacio más barato.
- **F2** (critical, segment 2): The translation omits “Whether full blocks or big miners matter was not settled,” dropping a limitation from the standalone description.  
  Proposed fix: No quedó zanjado si los bloques llenos o los grandes mineros influyeron en esa relación.
- **F3** (critical, segment 158): “Un percentil de la tasa de comisión” specifies that the zero-value exclusion uses a fee rate. The English says only “a zero fee percentile” and does not specify a rate.  
  Proposed fix: Se descartan los pares en los que falta el dato del rendimiento del precio o en los que el valor de algún percentil de las comisiones es cero.

## Could not verify

- Whether “fee percentile” in segment 158 is intended as shorthand for a percentile of fee rates; the supplied text does not define that variable.

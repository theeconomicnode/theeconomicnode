# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `03bebb351196dcf5b9feead2f41f3eb11e8943aecd537c1c4684200f3ae68ec8`; 11332 tokens in, 1546 out; about $0.04.

Segments reviewed this round: [2, 158, 165] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description does not clearly identify what was measured or what it means for blocks to come more slowly, and it omits context that the English gives readers who see the description on its own.

## Findings

- **F1** (critical, segment 2): «Comisión por espacio» does not specify that fees were measured per unit of space. «Bloques más lentos» and «más rápidos» can suggest that blocks were processed at different speeds, rather than that they arrived farther apart or closer together.  
  Proposed fix: Use «comisiones por unidad de espacio» and say that fees «subieron cuando los bloques tardaban más en llegar y bajaron cuando tardaban menos».
- **F2** (major, segment 2): The standalone description omits Bitcoin and the explanation that blocks are batches of transactions. «Más en el más barato» also leaves readers to infer that the largest fee changes were for the cheapest block space.  
  Proposed fix: En el periodo 2016–2024, las comisiones de Bitcoin por unidad de espacio subieron cuando los lotes de transacciones (bloques) tardaban más en llegar y bajaron cuando tardaban menos. Las comisiones variaron más en el espacio de bloque más barato. No quedó zanjado si influyen los bloques llenos o los grandes mineros.

## Could not verify

Nothing listed.

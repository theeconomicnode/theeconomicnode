# Translation review: /es/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `aaa629837e398e77810bb293b588da7f3b2122809b320f021365afb81a7d14ac`; 6618 tokens in, 3450 out; about $0.02.

## Verdict

Only after the fixes below. The description needs to retain the scope of the studies, and the examples need to distinguish a measurement method from its results, dollar value from denomination, and an overall share from a within-group share.

## Findings

- **F1** (major, segment 2): “Cómo los tratamos” leaves out “our studies” and can be read as describing how the note discusses these patterns rather than how the studies handle them.  
  Proposed fix: cómo los abordan nuestros estudios
- **F2** (major, segment 30): “La medida es la misma en 2013 y en 2025” can be read as saying that the measured value was unchanged. The English says the same measure is used in both years, not that it yields the same value.  
  Proposed fix: A cambio, la medida se calcula del mismo modo en 2013 y en 2025, y no esconde los supuestos de nadie.
- **F3** (major, segment 33): “Salidas de menos de 100 dólares” drops the explicit “worth” distinction and can suggest that the outputs are denominated in dollars. The threshold is their value in dollars.  
  Proposed fix: “salidas por valor de menos de 100 dólares en transacciones simples”
- **F4** (major, segment 37): “La proporción de salidas de cada forma” does not clearly distinguish the share of all outputs in each transaction shape from the share within each shape that meets the exact-multiple condition. “Salidas de cada forma” also makes the shape sound like a property of the output rather than of its transaction.  
  Proposed fix: Este script usa solo la biblioteca estándar de Python e imprime la proporción del total de salidas que corresponde a cada forma de transacción y, para cada forma, la proporción de sus salidas que son múltiplos exactos de 10 000 sats:

## Could not verify

- The table’s data rows and the body of the Python script were not included in the supplied segments.

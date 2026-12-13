# Translation review: /es/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `a4dc0ae4dd83c64c5d818c4d1e1320bdfda9b0964190fe3c45701bf6d0cd1ec9`; 6586 tokens in, 4015 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the description, preserve the English hedge, and clarify what the reported proportions measure.

## Findings

- **F1** (major, segment 2): “Cómo sesgan las medidas y cómo las tratamos” omits that these are Bitcoin measures and that the studies handle the patterns. “Lotes” also names the batches rather than the practice of batching.  
  Proposed fix: Por qué las salidas en cadena no son pagos: el cambio, la agrupación, la consolidación y las autotransferencias; cómo estos patrones distorsionan las métricas de Bitcoin y cómo los tienen en cuenta nuestros estudios.
- **F2** (critical, segment 5): “Donde otros dirían” means others would use those terms; the English “where others might say” leaves that as a possibility.  
  Proposed fix: donde otros podrían decir "pagos" o "personas"
- **F3** (major, segment 24): “Salidas en dólares redondos” can suggest that the outputs themselves are denominated in dollars. The label refers to outputs whose value is a round amount when expressed in dollars.  
  Proposed fix: salidas con importes redondos en dólares
- **F4** (critical, segment 25): “En todos los tamaños en dólares” can be read as saying the stated percentages hold in every dollar-value class. The percentages pool outputs across all dollar values within each transaction shape.  
  Proposed fix: En la misma tabla para 2025, al considerar en conjunto todos los importes en dólares, el 4.5 % de las salidas en transacciones simples eran múltiplos exactos de 10 000 sats, frente al 3.8 % en los lotes y el 2.7 % en las consolidaciones.
- **F5** (major, segment 28): “Otra regla muy citada” suggests frequent citation, whereas “another widely described rule” says that the rule is described in many sources.  
  Proposed fix: Otra regla descrita en muchas fuentes
- **F6** (major, segment 29): In “las billeteras modernas se esfuerzan por burlarlas y sus tasas de error cambian”, “sus tasas de error” can refer to the wallets. The error rates are those of the rules used to guess which output is change.  
  Proposed fix: las billeteras modernas se esfuerzan por eludir esas reglas, y las tasas de error de esas reglas cambian con el tiempo a medida que cambia el software de las billeteras, lo que introduciría una tendencia propia
- **F7** (critical, segment 29): “La proporción en dólares o la proporción en bitcoin” can be read as a split between dollar-denominated and bitcoin-denominated outputs. The two measures are shares of outputs with round amounts when expressed in each currency.  
  Proposed fix: el cambio puede alterar la proporción de salidas con importes redondos en dólares o la proporción de salidas con importes redondos en bitcoin, y los datos no permiten distinguir las salidas de cambio de las demás

## Could not verify

- Only the table headers were supplied, so the table body could not be checked.
- The script body was not supplied, so only the surrounding instructions and command could be checked.

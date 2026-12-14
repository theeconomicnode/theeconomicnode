# Translation review: /es/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `e4e5531a173c82d290b0adb7c9ad0f523e221a3b898c779b6fb8b7e3f4ddbbfa`; 6631 tokens in, 3952 out; about $0.03.

## Verdict

Only after the fixes below. The description should attribute the handling of these patterns to the studies, the examples should identify the spendable outputs without suggesting coin denominations, and the explanation of transaction shape should make clear what the classification can and cannot tell us.

## Findings

- **F1** (major, segment 2): "Cómo los tratamos" drops the explicit reference to "our studies" and leaves "los" open to being read as referring to payments rather than the four patterns.  
  Proposed fix: Por qué las salidas en cadena no son pagos: cambio, agrupación, consolidación y autotransferencias; cómo estos patrones distorsionan las mediciones de Bitcoin y cómo los tienen en cuenta nuestros estudios.
- **F2** (major, segment 11): "Una moneda de 100 000 sats" can be read as a coin with a fixed denomination. Here the 100 000 sats are the amount of an existing output that is spent whole.  
  Proposed fix: Para pagar 30 000 sats gastando una salida de 100 000 sats, una billetera crea dos salidas: 30 000 para el destinatario y el resto, menos la comisión, de vuelta a sí misma.
- **F3** (major, segment 13): "Muchas monedas pequeñas" and "fusionarlas" can suggest that the wallet combines coins of small denominations, rather than spending several low-value outputs to create a single higher-value output.  
  Proposed fix: Una billetera que tiene muchas salidas de bajo importe puede reunirlas en una sola salida de mayor importe, normalmente cuando las comisiones son bajas.
- **F4** (major, segment 26): "No una etiqueta de lo que fue" can sound as though it refers to a previous state of the transaction, and "La forma acota la mezcla" leaves unclear what is narrowed. The distinction is between classifying structure and identifying the underlying activity.  
  Proposed fix: La forma de una transacción es una clase estructural, no una etiqueta que identifique qué operación se realizó. Una transacción simple puede corresponder a un pago, un retiro o una autotransferencia. Un lote puede proceder de cualquier plataforma de intercambio, procesador de pagos o servicio de custodia. La forma acota la combinación de actividades posibles, pero no identifica el propósito.

## Could not verify

- The annual table's headings are supplied, but its data rows are not, so the row labels and the assignment of values to columns could not be checked.
- The command for running the Python script is supplied, but the script itself is not, so its contents could not be compared.

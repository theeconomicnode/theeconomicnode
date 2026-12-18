# Translation review: /es/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `31e4284dfd1b94cf88f3e6eccef38748b5d30915d084bb73ad844d8aa969e61d`; 8419 tokens in, 3687 out; about $0.03.

## Verdict

Only after the fixes below. The description omits the scope of the measures, and several passages need to be clearer about what the blockchain records and what cannot be inferred from it.

## Findings

- **F1** (major, segment 2): "cómo sesgan las medidas" omits that these are measures of Bitcoin and narrows "distort" to bias.  
  Proposed fix: cómo distorsionan las mediciones sobre Bitcoin
- **F2** (major, segment 11): "una moneda de 100 000 sats" reads like a coin denomination. The example is about spending an existing output worth 100 000 sats in full and returning the remainder as change.  
  Proposed fix: Para pagar 30 000 sats gastando una salida anterior de 100 000 sats, una billetera crea dos salidas: 30 000 para el destinatario y el resto, menos la comisión, de vuelta a sí misma.
- **F3** (major, segment 13): "muchas monedas pequeñas" can suggest small-denomination coins rather than the separate low-value outputs that become inputs in the consolidation.  
  Proposed fix: Una billetera con muchas salidas de bajo importe puede combinarlas en una sola salida de mayor importe, normalmente cuando las comisiones son bajas.
- **F4** (major, segment 26): "La forma acota la mezcla" leaves it unclear what is being narrowed. The point is that classifying by shape narrows the mix of activities represented without identifying the purpose of any individual transaction.  
  Proposed fix: Clasificar las transacciones por su forma acota la mezcla de tipos de actividad representados, pero no permite identificar la finalidad de una transacción.
- **F5** (major, segment 29): "los datos no pueden separarlo" leaves the referent unclear. The limitation is that the data cannot distinguish change outputs from other outputs.  
  Proposed fix: y que los datos no permiten distinguir las salidas de cambio de las demás.

## Could not verify

- The annual table's data rows and the Python script described in segments 37–38 were not supplied, so their translations could not be checked.

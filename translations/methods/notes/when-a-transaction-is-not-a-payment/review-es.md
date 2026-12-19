# Translation review: /es/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `505dce73e1e047c5c838a9d86b43fde442bc29c214628067f7cbb5cc248318a8`; 8437 tokens in, 2923 out; about $0.02.

## Verdict

Only after the fixes below. The description omits how the project’s own studies handle the patterns, and several passages need clearer wording to preserve the distinction between what the chain records and what can be inferred from it.

## Findings

- **F1** (major, segment 2): “Cómo se tratan” omits “our studies,” turning a specific description of the project's methods into a generic statement about how the patterns are handled.  
  Proposed fix: cómo los tratan nuestros estudios.
- **F2** (major, segment 9): “Si cambiaron de manos bienes o servicios” reads as a change of ownership, even for services. The English also covers whether any service was provided.  
  Proposed fix: ni si se transfirió algún bien o se prestó algún servicio.
- **F3** (major, segment 26): “No una etiqueta de lo que fue” is an opaque calque. The contrast is between classifying a transaction by its structure and labeling the activity it represents.  
  Proposed fix: La forma de una transacción es una clase estructural, no una etiqueta que indique qué actividad representa.
- **F4** (critical, segment 26): “No identifica el propósito de cada transacción” can be read as saying that shape identifies the purpose of some transactions, just not all of them. The English says that shape does not identify purpose.  
  Proposed fix: No permite identificar el propósito de una transacción.
- **F5** (major, segment 28): “Importe irregular” can mean an anomalous or suspicious amount. Here “odd amount” means an amount that is not round.  
  Proposed fix: supone que el importe redondo corresponde al pago y que el importe no redondo corresponde al cambio
- **F6** (major, segment 29): “Elige el pago por lo redondo que es” makes it sound as though the rule selects a known payment based on how round the payment itself is. The rule uses the roundness of an output’s amount to decide which output to treat as a payment.  
  Proposed fix: no puede usar una regla que decide qué salida tratar como pago según lo redondo que sea su importe

## Could not verify

- The table’s data rows and the Python script itself were not included in the supplied segments.

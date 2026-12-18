# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `19e88b4751235a86088f2d48d25c7827d6d6f0eaf4eee5ea72826a45589fec36`; 37584 tokens in, 6497 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to identify what declined in the title and description, preserve the period-specific denominator and the scope of the 2009 correction, and keep the timing of the methods-review disclosure. The direction of the comparison in segment 193 also needs to be resolved against the English record.

## Findings

- **F1** (major, segment 1): “El total, menos” leaves the referent unstated: it could mean the total for small coins rather than movement of bitcoin as a whole.  
  Proposed fix: Las monedas pequeñas de bitcoin se mueven más; el bitcoin en conjunto se mueve menos
- **F2** (major, segment 2): “Monedas pequeñas” omits that these are bitcoin coins, and “En total, menos” does not state that less bitcoin is spent overall. “Solo a la edad” also loses the point that the coins have grown older.  
  Proposed fix: Las monedas pequeñas de bitcoin (menos de 0.01 BTC) se gastan más a menudo de lo que se gastaban las monedas de la misma edad en 2013-16. El bitcoin en conjunto se gasta menos; sigue sin resolverse qué parte de esa disminución se debe solo a que las monedas han envejecido.
- **F3** (critical, segment 12): “Unos dos tercios de ese valor” points back to the value of the 2016–17 stock. The English compares annual spending with the value of the existing coins in each respective period.  
  Proposed fix: <b>El bitcoin en conjunto se gasta menos:</b> el bitcoin gastado cada año a partir de monedas existentes equivalía aproximadamente al valor total de esas monedas en 2016–17. En 2023–25 equivalía a unos dos tercios del valor de las monedas existentes en ese periodo.
- **F4** (critical, segment 100): “Cada uno de esos totales superaba” explicitly applies the comparison to each stock total. The English places “more than all the bitcoin ever created” immediately after the 352,633 bitcoin included in those totals and does not explicitly assign the comparison to each total.  
  Proposed fix: Así que todos los totales desde 2010 incluían 352 633 bitcoin que ya no existían, más que todo el bitcoin jamás creado.
- **F5** (critical, segment 193): “Al sustituir el fechado de las salidas al inicio de su intervalo … por datos con cortes exactos” reverses the comparison stated in this English segment, which says bin-start dating was used “instead of” exact quarter starts. The Spanish follows the chronology elsewhere on the page, but not the direction stated here.  
  Proposed fix: To match this English segment as written: “Fechar las salidas al inicio de su intervalo de 1000 bloques, en lugar de usar cortes exactos al inicio de cada trimestre, hizo que la proporción de la caída atribuible al envejecimiento pasara de 0.74 (respaldada) a 0.54 (sin resolver): la lectura económica del resultado en valor depende de esta decisión de medición.”
- **F6** (critical, segment 281): “Aún no se habían sometido” moves the lack of a methods review to an earlier, unspecified point. The English says that the review was still outstanding as of this revision-log entry.  
  Proposed fix: el registro de auditoría muestra que los datos corregidos y la nueva ejecución de la versión 2 aún no se han sometido a una revisión de métodos

## Could not verify

- Whether the English comparison “more than all the bitcoin ever created” in segment 100 is intended to refer to the 352,633 bitcoin or to the stock totals that included them.
- Whether the direction stated in the English of segment 193 is intentional: segments 99 and 274 describe the move from bin-start dating to exact quarter starts, not the reverse.

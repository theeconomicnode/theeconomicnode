# Translation review: /es/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `f3d33366861437f6caf7e345b7f60b2bfeb5694809a4eeff83d6e0576b4c37dc`; 6301 tokens in, 3802 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve how the rounding figures are calculated, what the table excludes, and which limitations apply when readers reuse the data.

## Findings

- **F1** (major, segment 2): “Reconstruya un hallazgo publicado” omits “in a few lines,” so the description no longer says that the finding can be reproduced with a short example.  
  Proposed fix: reconstruya un hallazgo publicado en pocas líneas y explore sus propias preguntas.
- **F2** (major, segment 18): “En su mayor unidad redonda” does not clearly identify which column gets the count: the one for the largest rounding unit of which the output amount is an exact multiple.  
  Proposed fix: Las columnas <code>btc_round_*</code> son mutuamente excluyentes: cada salida se cuenta una sola vez, en la columna correspondiente a la mayor unidad de redondeo de la que su importe es múltiplo exacto.
- **F3** (critical, segment 19): “Se corrige por azar” reads as though the correction happens by chance. The English says the calculation adjusts for amounts that happen to be near a round dollar figure.  
  Proposed fix: El redondeo en dólares se ajusta para descontar las coincidencias debidas al azar:
- **F4** (critical, segment 22): “El 2.0 % eran redondas a 10 000 sats” can be read as amounts rounded to a value of 10 000 sats. The finding counts amounts that are multiples of 10 000 sats.  
  Proposed fix: y el 2.0 % tenía un importe que era múltiplo de 10 000 sats
- **F5** (major, segment 29): “Importaciones de una línea” can suggest importing a single row of data rather than importing the data with a one-line instruction.  
  Proposed fix: El README también incluye instrucciones de una sola línea para importar los datos en hojas de cálculo.
- **F6** (major, segment 31): “Transacciones agrupadas” suggests that separate transactions are grouped together. “Batched transactions” refers to individual transactions that group outputs.  
  Proposed fix: Cambie <code>shape</code> a <code>batch</code> para ver en qué se diferencian las transacciones que agrupan salidas
- **F7** (major, segment 33): “Un corte nuevo” can be read as a new snapshot of the data. The caution is about choosing a new way to break down data that have already been examined.  
  Proposed fix: <b>Un nuevo desglose de los datos es exploratorio.</b>
- **F8** (major, segment 34): “Incluido el cambio” does not clearly say that change outputs are included in the output count.  
  Proposed fix: La tabla cuenta las salidas, incluidas las salidas de cambio,
- **F9** (critical, segment 34): “Los [pagos] custodiados” describes payments as being held in custody rather than identifying payments made through custodial services, which the table cannot observe.  
  Proposed fix: y no puede observar los pagos por Lightning ni los realizados a través de servicios de custodia.
- **F10** (critical, segment 34): “A partir de él” points to the study rather than the data. The caution applies the study's limitations to anything built from the data, including independent reuse.  
  Proposed fix: Cada limitación de la sección "Lo que no muestra" del estudio se aplica a todo lo que construya a partir de esos datos.

## Could not verify

- The Python, DuckDB SQL, and R code examples were not included, so their contents and outputs could not be checked.
- The linked files and the cited study were not supplied, so their contents, including the referenced section heading and findings, could not be checked independently.

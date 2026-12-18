# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `04ca49d02c23c7e09ab398057a9d2a43dfcda0d334c9b14b5f2661fcc66944e6`; 26883 tokens in, 6682 out; about $0.06.

## Verdict

Only after the fixes below. The translation loses scope in the title and description and introduces ambiguities about what changed, what the study can rule out, and what the two-hour figure measures.

## Findings

- **F1** (major, segment 1): “Bloques menos frecuentes, comisiones más altas” drops “bitcoin,” so the standalone title no longer identifies the network the finding applies to.  
  Proposed fix: Cuando los bloques de bitcoin llegan con menor frecuencia, suben las comisiones
- **F2** (major, segment 2): “Las tasas de comisión” omits Bitcoin, “bajaron con más” does not clearly say that rates fell when blocks arrived more frequently, and “concentración” omits that the unresolved question concerns mining pools.  
  Proposed fix: Entre 2016 y 2024, las tasas de comisión de Bitcoin subieron cuando los bloques llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. Los cambios fueron mayores en el extremo barato del mercado. Ocupación de los bloques y concentración de los pools de minería: sin resolver.
- **F3** (major, segment 8): “Las transacciones más baratas fueron las que más cambiaron” can be read as a change in the transactions themselves. “Moved most” refers to the movement in their fee rates.  
  Proposed fix: y las tasas de comisión de las transacciones más baratas fueron las que más cambiaron.
- **F4** (critical, segment 90): “No podemos descartar cualquier otra influencia” can be read as saying that no other influence can be ruled out. The English says the study cannot rule out all other influences, not that it cannot rule out any.  
  Proposed fix: Tuvimos en cuenta los movimientos del precio, pero no podemos descartar todas las demás influencias sobre ambos.
- **F5** (major, segment 94): “Sobre todo para quienes pagaban menos” says the rise affected those bidders especially, but does not clearly preserve the comparison in “most”: their price increase was the largest.  
  Proposed fix: los precios suben, y la mayor subida se da entre quienes pagaban menos.
- **F6** (major, segment 145): “El aumento de la comisión ofrecida por una transacción pendiente” suggests changing the pending transaction’s own fee. “Fee-bumping” also covers mechanisms that raise its effective fee without changing that transaction’s fee.  
  Proposed fix: los mecanismos para aumentar la comisión efectiva asociada a una transacción pendiente
- **F7** (major, segment 145): In “algunos sobre todo en el extremo barato,” “algunos” can attach to the protocol changes alone. “Some of them” refers to the full list of untested factors.  
  Proposed fix: o cuánto cabe en un bloque; algunos de estos factores pueden hacerlo sobre todo en el extremo barato del mercado.
- **F8** (critical, segment 178): “Pueden estar desordenados hasta unas dos horas” can mean the timestamps remain out of order for up to two hours. The figure refers to the size of the timestamp discrepancy, not how long the disorder lasts.  
  Proposed fix: Los mineros fijan los sellos de tiempo de los bloques, que pueden quedar fuera de orden por desfases de hasta unas dos horas, poco en comparación con un periodo de dos semanas.
- **F9** (major, segment 185): “Comisiones excesivas” reads as a judgment that the fees were too high. The quoted term “excess fees” refers to a measured excess.  
  Proposed fix: diferenciales de comisiones y «exceso de comisiones»

## Could not verify

- Segment 90: The English does not explicitly identify the two quantities referred to by “both,” so the proposed wording preserves that reference without naming them.

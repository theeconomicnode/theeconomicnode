# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `dfca114e5fe71981a0e1d6a1465435ac6391360d045c4ad9812cfb2469dd70ab`; 26911 tokens in, 5211 out; about $0.05.

## Verdict

Only after the fixes below. The title and two summaries of the headline result should identify block arrival frequency unambiguously. The description also confuses fee rates with total fees and omits what was measured about mining pools. The remaining fixes clarify a follow-up question and two methodological disclosures.

## Findings

- **F1** (major, segment 1): “Bloques de bitcoin más lentos” can suggest that individual blocks are slower to process or propagate. The English title refers to blocks arriving less often.  
  Proposed fix: Cuando los bloques de bitcoin llegan con menor frecuencia, suben las comisiones
- **F2** (critical, segment 2): “Las comisiones” replaces “fee rates” with fees, and “con bloques más lentos” blurs the change in arrival frequency. “Ocupación y pools” also omits that the unresolved questions concern block fullness and mining-pool concentration.  
  Proposed fix: Entre 2016 y 2024, las tasas de comisión de Bitcoin subieron cuando los bloques llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. Los mayores cambios se dieron en el extremo barato del mercado. Ocupación de los bloques y concentración de los pools de minería: sin resolver.
- **F3** (critical, segment 8): “Los bloques llegaron un 10 % más lento” can be read as blocks taking 10 % longer to arrive. The 10 % refers to fewer blocks per day, as segment 11 specifies.  
  Proposed fix: <b>De 2016 a 2024, cuando llegaron un 10 % menos de bloques al día, la tasa de comisión típica fue alrededor de un 36 % más alta, y las tasas de comisión de las transacciones más baratas fueron las que más cambiaron.</b>
- **F4** (critical, segment 31): “Los bloques llegaron un 10 % más lento” leaves the denominator unclear: the headline estimate is for a 10 % decrease in blocks per day, not a 10 % increase in the time between blocks.  
  Proposed fix: De 2016 a 2024, cuando llegaron un 10 % menos de bloques al día, la tasa de comisión típica (mediana) fue alrededor de un 36 % más alta, con un rango de 21 % a 46 %.
- **F5** (major, segment 104): “Limita cuánto pueden bajar las comisiones” can describe a floor that sets a lower bound but has not been reached. “When the fee floor binds” asks specifically about when the floor is preventing a further decline.  
  Proposed fix: Cuando el piso de comisiones impide que bajen más, ¿cuánto espacio de bloque queda sin usar y quién paga por encima del piso?
- **F6** (critical, segment 120): In “su propio script de ejecución y reglas fijadas antes de ver esos periodos,” the feminine plural “fijadas” applies only to the rules. The advance commitment also covers the runner, as segment 140 makes explicit.  
  Proposed fix: Una prueba sobre los periodos de 2027, con su propio script de ejecución y sus propias reglas, ambos fijados antes de examinar esos periodos, se publicará como una versión nueva y fechada, conservando esta.
- **F7** (critical, segment 145): “No controla la demanda de transacciones” can mean that the price return does not govern demand. The English states a limitation of the statistical adjustment: it does not control for demand, volatility or regime changes.  
  Proposed fix: El ajuste por el rendimiento del precio de bitcoin del segundo periodo no tiene en cuenta la demanda de transacciones, la volatilidad ni los cambios de régimen.

## Could not verify

- Whether P020 classifies H3 as “not supported” when one concentration scenario points in the opposite direction and the other shows no material interaction. The English in segment 167 is ambiguous about that mixed case, and the protocol text was not supplied.
- Whether the link text in segment 124 is the formal title of the linked methods note or a description. The English-title-plus-bracketed-translation rule applies if it is the title.

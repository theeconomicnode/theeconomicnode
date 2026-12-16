# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `0bbb86050d965a6f71bd6288e14577671dd6824fab40425b9297b6919898ceeb`; 34649 tokens in, 6069 out; about $0.06.

## Verdict

Only after the fixes below. The Spanish needs to distinguish spending frequency from amount in the description, make the denominators clear in the chart and methods, and preserve what the correction records say about the affected figures.

## Findings

- **F1** (critical, segment 2): “Se gastan más” can mean a larger amount is spent, whereas the small-coin finding is about frequency. “Cuánto es por edad” also loses the specific unresolved question: how much of the overall decline is explained solely by the coins being older.  
  Proposed fix: Las monedas pequeñas de bitcoin (menos de 0.01 BTC) se gastan más a menudo que las monedas de la misma edad en 2013-16. El bitcoin en conjunto se gasta menos; sigue sin resolverse qué parte de esa disminución se debe solo a que las monedas son más viejas.
- **F2** (critical, segment 99): “Y, por tanto, superaban todo el bitcoin creado hasta entonces” makes the starting totals the subject of the comparison, adds a causal link, and limits issuance to what had been created by the date of each total. The English leaves the comparison's attachment open and says “ever created,” not “created up to then.”  
  Proposed fix: Las monedas ya gastadas en 2009 nunca se habían restado de los totales iniciales, así que todos los totales desde 2010 incluían 352 633 bitcoin que ya no existían, más que todo el bitcoin que se ha creado.
- **F3** (critical, segment 103): “Proporción del bitcoin gastado cada año, según la edad de su moneda” reads as a breakdown of all bitcoin spent by coin age. The chart instead shows what proportion of the bitcoin held in each age group was spent per year.  
  Proposed fix: Proporción del bitcoin de cada grupo de edad que se gasta al año, en tres periodos (el valor de cada línea de la cuadrícula es diez veces el de la línea inmediatamente inferior)
- **F4** (major, segment 120): “El gasto raro” suggests strange or abnormal spending. “Rare” here means infrequent, not unusual in kind.  
  Proposed fix: La escala se multiplica por diez en cada línea de la cuadrícula para mostrar en un mismo gráfico tanto el gasto poco frecuente como el frecuente.
- **F5** (major, segment 159): The citation replaces “Big bitcoin coins move faster, but the gap has narrowed” with the Spanish title. The glossary requires the English title to remain, followed by the Spanish translation in square brackets, as in segment 155.  
  Proposed fix: <span class="muted">Con <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido].</span>
- **F6** (critical, segment 174): In “4 × valor gastado durante el trimestre de las salidas existentes a su inicio ÷ ese valor,” “ese valor” reads as the amount spent, which would make the numerator and denominator the same. The denominator is the total value of the outputs that existed at the start of the quarter.  
  Proposed fix: 4 × valor gastado durante el trimestre a partir de las salidas que existían al inicio del trimestre ÷ valor total de esas salidas al inicio del trimestre.
- **F7** (major, segment 178): “Extrae el periodo 2020–22” and “extrae solo los tres periodos especificados” read as though the code draws whole periods. The bootstrap draws samples from within those periods.  
  Proposed fix: El código principal también extrae muestras del periodo 2020–22 dentro del mismo bucle con semilla (hallazgo 3 de la revisión externa); una comprobación que solo extrajo muestras de los tres periodos especificados cambió los intervalos de v1 en menos de 0.01.
- **F8** (critical, segment 189): “Es lo que separa ... 0.74 ... de ... 0.54” makes the comparison undirected and leaves readers to infer which result belongs to which method. The correction lowered the estimate from 0.74 with the bin-start proxy to 0.54 with the quarter-start data, changing its status from supported to unresolved.  
  Proposed fix: Al sustituir el fechado de las salidas al inicio de su intervalo de 1000 bloques por datos con cortes exactos al inicio de cada trimestre, la proporción de la caída atribuible al envejecimiento pasó de 0.74 (respaldada) a 0.54 (sin resolver): la lectura económica del resultado en valor depende de esta decisión de medición.

## Could not verify

- Segment 99: The English does not unambiguously say whether “more than all the bitcoin ever created” refers to the 352 633 BTC or to the starting totals that included them. The proposed fix preserves that ambiguity rather than choosing a referent.

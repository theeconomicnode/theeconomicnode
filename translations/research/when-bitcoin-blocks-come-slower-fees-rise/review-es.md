# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `039ec8a9787fdb0a1319518216bfb0d4969dc30238da642d5bc3429d5ed99cf8`; 15090 tokens in, 5046 out; about $0.08.

Segments reviewed this round: [2, 10, 23, 25, 29, 30, 34, 35, 38, 48, 51, 53, 68, 82, 88, 91, 136, 141, 158, 165, 221, 223, 230, 234, 271] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description loses context needed to stand alone and changes the scope of a limitation. The body also needs corrections to the reference for the fullness comparison and to the description of untested alternatives.

## Findings

- **F1** (major, segment 2): «La comisión por unidad de espacio subió con menos bloques al día y bajó con más» omits Bitcoin and the explanation that blocks are batches of transactions. On its own, the description does not identify the network or explain what is arriving more or less often.  
  Proposed fix: En 2016–2024, las comisiones de Bitcoin por unidad de espacio subieron cuando los lotes de transacciones (bloques) llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia.
- **F2** (critical, segment 2): «Sobre todo la barata» points to a cheap fee and loses the superlative. The finding is that the largest changes were for the cheapest space.  
  Proposed fix: Los mayores cambios se dieron en el espacio más barato.
- **F3** (critical, segment 2): «Bloques llenos y mineros: sin determinar» drops «big» and leaves unstated what was not settled: whether full blocks or large miners mattered to the relationship.  
  Proposed fix: No está zanjado si los bloques llenos o los grandes mineros influyeron en esa relación.
- **F4** (critical, segment 88): «La mediana de esa proporción en los periodos estudiados» replaces the English reference to the years studied with a reference to the study's two-week periods. The English does not explicitly specify the unit of aggregation for that median.  
  Proposed fix: ¿Fue el efecto más fuerte cuando los bloques estaban más llenos (cuando la proporción de bloques llenos superaba la mediana de esa proporción a lo largo de los años estudiados)?
- **F5** (critical, segment 141): «La cantidad que cabe en un bloque» narrows the untested alternatives to changes in capacity. «How much a block holds» also covers changes in how much is actually included.  
  Proposed fix: o cuánto se incluye en un bloque
- **F6** (major, segment 141): «La ocupación en sí sigue a la demanda» can be read as saying that occupancy changes after demand does. «Tracks demand» does not specify a time lag.  
  Proposed fix: La ocupación en sí varía con la demanda.
- **F7** (major, segment 158): «Grupo de menos llenos» can be read as a group of blocks or as a group defined by a lower count of full blocks. The rule assigns a period to the group with the lower share of full blocks, including ties at the median.  
  Proposed fix: Un periodo situado exactamente en la mediana de la proporción de bloques llenos se asigna al grupo de periodos con menor ocupación.

## Could not verify

- Whether «Análisis de sensibilidad» in segment 234 exactly matches the heading it refers to; the heading was not supplied.
- Whether the median in segment 88 was calculated from annual or two-week observations. Segment 158 identifies periods as the units assigned to groups but does not specify how the median was calculated.

# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0afb091a31fd8193cb290fbd5842d759944fbe7661c605a22d7859e483bc5b9e`; 37004 tokens in, 7277 out; about $0.07.

## Verdict

Only after the fixes below. The Spanish should make the historical comparison explicit, preserve what the reported figures refer to, and distinguish connections that have not been tested from connections that have not been proven.

## Findings

- **F1** (major, segment 2): «En total, menos; cuánto por vejez, sin resolver» leaves both what is spent less and what remains unresolved implicit. The English explicitly refers to bitcoin as a whole and to the share of the decline attributable to older coins.  
  Proposed fix: El bitcoin en su conjunto se gasta menos; no está resuelto qué parte de esa disminución se debe solo a que las monedas son más antiguas.
- **F2** (major, segment 7): «Más a menudo que antes las monedas de la misma edad» makes the central comparison hard to parse: the baseline is how often same-age coins were spent in the past.  
  Proposed fix: <b>Las monedas pequeñas de bitcoin se gastan más a menudo de lo que se gastaban antes las monedas de la misma edad. El bitcoin en conjunto se gasta menos, y no está resuelto qué parte de esa disminución se debe solo a que las monedas son más antiguas.</b>
- **F3** (major, segment 23): «Más a menudo que antes las monedas de la misma edad» obscures that the comparison is with the past spending frequency of same-age coins.  
  Proposed fix: Las monedas pequeñas se gastan más a menudo de lo que se gastaban antes las monedas de la misma edad
- **F4** (major, segment 81): «La desaceleración se mide en el bitcoin gastado cada año […] como proporción del valor total» blurs the distinction between the spending ratio and the decline in that ratio.  
  Proposed fix: donde la desaceleración es la caída de la proporción del valor total de las monedas existentes que se gasta cada año
- **F5** (major, segment 87): «La desaceleración se mide en el bitcoin gastado cada año […] como proporción del valor total» blurs the distinction between the spending ratio and the decline in that ratio.  
  Proposed fix: donde la desaceleración es la caída de la proporción del valor total de las monedas existentes que se gasta cada año
- **F6** (critical, segment 99): «Y, por tanto, superaban todo el bitcoin creado hasta entonces» adds a logical conclusion and an unstated time cutoff. The English comparison has an ambiguous attachment, but segments 174 and 224 clarify that it is each inflated stock total, not the 352 633 bitcoin included in it, that exceeds issuance.  
  Proposed fix: Por eso, todos los totales desde 2010 incluían 352 633 bitcoin que ya no existían. Cada uno de esos totales superaba la cantidad total de bitcoin jamás creada.
- **F7** (major, segment 123): In «el cambio y la agrupación de monedas», «el cambio» can be read as currency exchange. The English means the change returned in a Bitcoin transaction, which is counted even though it is not a payment to someone else.  
  Proposed fix: Mover monedas no es lo mismo que pagar a alguien: se cuentan los movimientos entre billeteras de un mismo dueño, las salidas de cambio de las transacciones y la agrupación de monedas.
- **F8** (critical, segment 132): «Lo redujo a una mitad sin resolver» can suggest that the slowdown itself was halved or that half of it remained unresolved. The correction lowered the estimated share attributable to aging to about half and left the result unresolved.  
  Proposed fix: Una primera ejecución indicaba que la desaceleración se debía sobre todo al envejecimiento de las monedas. Al contar con exactitud qué monedas existían al inicio de cada trimestre, la proporción estimada bajó a cerca de la mitad y el resultado quedó sin resolver.
- **F9** (major, segment 157): «Sin probar» can mean unproven; the label says the connections have not been tested.  
  Proposed fix: Posibles conexiones (aún no se han puesto a prueba)
- **F10** (critical, segment 158): «Que ningún estudio ha probado todavía» can mean that no study has proved the connections, leaving open the possibility that they have been tested. The English explicitly says no study has tested them.  
  Proposed fix: Vínculos entre este resultado y nuestros estudios anteriores que ningún estudio ha puesto a prueba todavía.
- **F11** (major, segment 159): «El mismo cambio por el que» can suggest that the rise in turnover caused the higher spending frequency. The English asks whether the two observations reflect the same change.  
  Proposed fix: ¿El aumento de la rotación de las monedas de menor tamaño después de 2022 y el hecho de que las monedas pequeñas se gasten más a menudo de lo que predice su edad reflejan el mismo cambio?
- **F12** (critical, segment 186): «Las salidas de cuatro o más años tenían el 21 % de su valor» can make «su valor» refer to those outputs themselves. Both percentages are shares of the value of the entire existing stock.  
  Proposed fix: las salidas de cuatro o más años concentraban el 21 % del valor de ese stock en 2016 y el 39 % en 2025.

## Could not verify

- In segments 104 and 112, the English does not make clear whether «about» also qualifies 22%. Segment 101 explicitly qualifies both percentages.
- In segment 189, the English wording leaves the direction of the method change unclear. The Spanish follows the chronology given elsewhere in the supplied text: the move from the bin-start proxy to exact quarter-start data lowered the estimate from 0.74 to 0.54.
- The supplied material contains chart descriptions and link text, but not the rendered charts or linked materials. Their contents could not be checked.

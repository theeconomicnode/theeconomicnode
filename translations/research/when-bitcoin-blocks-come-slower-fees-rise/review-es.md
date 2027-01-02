# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `03bebb351196dcf5b9feead2f41f3eb11e8943aecd537c1c4684200f3ae68ec8`; 11332 tokens in, 1546 out; about $0.04.

Segments reviewed this round: [2, 158, 165] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description does not clearly identify what was measured or what it means for blocks to come more slowly, and it omits context that the English gives readers who see the description on its own.

## Findings

- **F1** (critical, segment 2): «Comisión por espacio» does not specify that fees were measured per unit of space. «Bloques más lentos» and «más rápidos» can suggest that blocks were processed at different speeds, rather than that they arrived farther apart or closer together.  
  Proposed fix: Use «comisiones por unidad de espacio» and say that fees «subieron cuando los bloques tardaban más en llegar y bajaron cuando tardaban menos».
- **F2** (major, segment 2): The standalone description omits Bitcoin and the explanation that blocks are batches of transactions. «Más en el más barato» also leaves readers to infer that the largest fee changes were for the cheapest block space.  
  Proposed fix: En el periodo 2016–2024, las comisiones de Bitcoin por unidad de espacio subieron cuando los lotes de transacciones (bloques) tardaban más en llegar y bajaron cuando tardaban menos. Las comisiones variaron más en el espacio de bloque más barato. No quedó zanjado si influyen los bloques llenos o los grandes mineros.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The search description obscures what the study could not determine, and other passages change the measured unit, blur a fee-rate statistic, or omit the period from a translated study title.

- **F3** (major, segment 2): In the standalone description, «con bloques más lentos» can suggest that individual blocks took longer to process, and «en %, subieron más las bajas» makes the reader reconstruct what rose most.  
  Proposed fix: De 2016 a 2024, las comisiones de Bitcoin tendieron a ser más altas cuando los bloques llegaban con menos frecuencia, y las comisiones bajas fueron las que más subieron en términos porcentuales.
- **F4** (critical, segment 2): «Sin zanjar: bloques llenos, grupos grandes» omits what remained unresolved—whether either factor mattered—and does not identify the groups as mining groups.  
  Proposed fix: No quedó zanjado si influyeron los bloques llenos o los grandes grupos de mineros.
- **F5** (major, segment 23): «La comisión mediana» introduces a statistical term in a standalone chart title where the English uses the plain-language «mid-range fee». A general reader can take «mediana» to mean medium-sized rather than typical.  
  Proposed fix: La comisión típica de Bitcoin fue alrededor de un 36 % más alta con un 10 % menos de lotes de transacciones al día
- **F6** (major, segment 48): «Tomada como el valor típico entre los bloques» can imply that a rate from one block is treated as representative. The English takes the typical value across blocks of the cutoff measured in each block.  
  Proposed fix: Por el tramo de comisiones bajas entendemos el valor típico, entre todos los bloques considerados, de la tasa de comisión que marca la décima parte más barata del espacio de cada bloque (un umbral, no un promedio).
- **F7** (major, segment 53): In the standalone alt text, «periodos más lentos» does not clearly say what slows down. The points farther right represent fewer blocks per day, not a different length of period.  
  Proposed fix: Cuanto más a la derecha está un punto, menos bloques al día generó Bitcoin en ese periodo.
- **F8** (major, segment 68): In the standalone alt text, «periodos más lentos» does not clearly say what slows down. The points farther right represent fewer blocks per day, not a different length of period.  
  Proposed fix: Cuanto más a la derecha está un punto, menos bloques al día generó Bitcoin en ese periodo.
- **F9** (major, segment 87): «En porcentaje más en el extremo barato» gives a comparative, whereas «most in percent» says that the percentage rise would be greatest at the low end under this interpretation.  
  Proposed fix: Una interpretación es la escasez ordinaria: cuando los bloques escasean, las tasas de comisión suben, y la mayor subida porcentual se da en el tramo de comisiones bajas.
- **F10** (major, segment 120): «Las monedas pequeñas soportan muchas más comisiones que valor» can be read as a comparison between a count of fees and an amount of value. The title compares shares: the share of fees associated with small bitcoin coins is much larger than their share of value.  
  Proposed fix: [Las monedas pequeñas de bitcoin concentran una proporción mucho mayor de las comisiones que del valor]
- **F11** (critical, segment 124): The Spanish title in brackets omits «In 2014–25», even though the years survive in the English link. «Se gastaron más» can also suggest a greater amount spent rather than more frequent spending.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron con más frecuencia, pero últimamente la diferencia fue menor]
- **F12** (critical, segment 125): «Las monedas de menos de 0.01 BTC» replaces transaction outputs with coins. The threshold and the age adjustment apply to outputs, whose fixed glossary term is «salidas».  
  Proposed fix: ¿Se gastan con más frecuencia las salidas de menos de 0.01 BTC en los periodos de dos semanas en que las tasas de comisión fueron más bajas, una vez tenida en cuenta su antigüedad?
- **F13** (major, segment 166): «Excluida la coinbase» leaves the excluded item unidentified for readers unfamiliar with the term. It is the block's coinbase transaction, not the Coinbase platform.  
  Proposed fix: excluida la transacción coinbase (la que asigna la recompensa del bloque)
- **F14** (critical, segment 174): «Algún percentil de las comisiones es cero» points to a percentile of fee amounts. The exclusion is based on the fee-rate percentiles defined in segment 166, not on total fees.  
  Proposed fix: o en los que el valor de algún percentil de la tasa de comisión es cero.
- **F15** (major, segment 251): In the standalone alt text, «cuando Bitcoin fue lento» can refer to slow transactions or slow software. The chart groups periods by the number of blocks generated per day.  
  Proposed fix: cuando Bitcoin generó menos bloques al día
- **F16** (major, segment 257): In the standalone alt text, «cuando Bitcoin fue lento» can refer to slow transactions or slow software. The chart groups periods by the number of blocks generated per day.  
  Proposed fix: cuando Bitcoin generó menos bloques al día
- **F17** (major, segment 283): «En porcentaje más en el extremo barato» gives a comparative, whereas «most in percent» says that the percentage rise would be greatest at the low end under this interpretation.  
  Proposed fix: Una interpretación es la escasez ordinaria: cuando los bloques escasean, las tasas de comisión suben, y la mayor subida porcentual se da en el tramo de comisiones bajas.

## Minimal-diff review, 2027-01-01

Segments [121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Solo después de aplicar las correcciones indicadas. En el segmento 125, la pregunta no identifica el bitcoin cuando se lee por separado y la traducción del título citado omite el periodo del hallazgo.

- **F18** (major, segment 125): «Las monedas más pequeñas» no identifica el bitcoin: leída por separado, la pregunta puede entenderse como referida a monedas de curso legal.  
  Proposed fix: ¿Se mueven con más frecuencia las monedas de bitcoin de menor importe en los periodos en que las tasas de comisión son más bajas?
- **F19** (critical, segment 125): La traducción entre corchetes omite «In 2014–25», que delimita el hallazgo, aunque el periodo sigue visible en el enlace en inglés. Además, «que las pequeñas» explicita una comparación que el título inglés deja implícita.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron con más frecuencia, aunque la diferencia fue menor hacia el final del periodo]

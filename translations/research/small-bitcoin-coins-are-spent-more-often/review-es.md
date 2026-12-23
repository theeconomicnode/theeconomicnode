# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b6f11a5ab7ba3c48e6789f25c1d5451038ade09b007705f45f76d81ae1a6ad78`; 16298 tokens in, 7530 out; about $0.11.

Segments reviewed this round: [2, 25, 30, 85, 101, 105, 118, 120, 137, 138, 192, 197, 246, 252, 253, 286] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Spanish description drops the time scope of the main comparison, and several passages make it unclear what was measured or compared. The two ambiguous chart comparisons noted below should be checked with the authors before publication.

## Findings

- **F1** (critical, segment 2): «Las monedas pequeñas de bitcoin se gastaron (se movieron) más que las de igual edad en 2013–16» omits «Lately». Without it, 2013–16 can read as the period for both groups rather than the historical reference. «Más» also leaves room for a reading about the amount of bitcoin rather than how often the coins moved.  
  Proposed fix: En el periodo más reciente, las monedas pequeñas de bitcoin se gastaron (se movieron) con más frecuencia que las de la misma edad en 2013–16.
- **F2** (major, segment 25): «Cuántas veces más o menos al año» can mean a multiple of the reference frequency or an approximate annual count. The chart shows an additive difference in the number of moves per coin per year.  
  Proposed fix: Muestra la diferencia en el número de veces al año que se gastó (se movió) cada moneda, en comparación con las de la misma edad en 2013–16.
- **F3** (major, segment 30): «Cuántas veces más o menos al año» can mean a multiple of the reference frequency or an approximate annual count. The chart shows an additive difference in the number of moves per coin per year.  
  Proposed fix: Muestra la diferencia en el número de veces al año que se gastó (se movió) cada moneda, en comparación con las de la misma edad en 2013–16.
- **F4** (major, segment 101): The bracketed Spanish title starts «Las monedas grandes de bitcoin» and omits «In 2014–25». The date range is present in the English link but missing from the title a Spanish reader is given.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero últimamente la diferencia se redujo]
- **F5** (major, segment 101): «Cuánto se mueve cada tamaño de moneda» makes the size itself sound like the thing that moves. The cited study measures movement of coins in each size group.  
  Proposed fix: Ese estudio mide cuánto se mueven las monedas de cada tamaño;
- **F6** (major, segment 105): «Reflejan el mismo cambio» asks whether the two observations reflect a common underlying change. The English asks whether the two observations are the same change.  
  Proposed fix: ¿Son el mismo cambio el mayor movimiento de las monedas de los tamaños más pequeños después de 2022 y el hecho de que las monedas pequeñas se gasten más a menudo de lo que predice su edad?
- **F7** (major, segment 105): The bracketed Spanish title omits «In 2014–25», even though the date range is retained in the English link.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero últimamente la diferencia se redujo]
- **F8** (critical, segment 118): «El mayor de los residuos de las otras dos clases de tamaño» explicitly makes +0.22 a gap to the largest residual among the other classes. «The larger of the other sizes» does not make clear whether «larger» refers to the size class or its residual.  
  Proposed fix: Until the comparator is confirmed, retain the source wording without adding «de los residuos»: «diferencia respecto al mayor de los otros tamaños +0.22 (+0.14 a +0.33)».
- **F9** (major, segment 120): «Los umbrales se fijaron … frente a umbrales de 0.5, 0.75 y +0.05» can read as if the authors set one set of thresholds against another. Those three numbers are the thresholds the authors set after seeing the exploratory estimates.  
  Proposed fix: Los umbrales de 0.5, 0.75 y +0.05 se fijaron después de haber visto estimaciones exploratorias de alrededor de 0.7, 0.85 y +0.18 (como declara el propio protocolo).
- **F10** (major, segment 137): «Los trabajos … sugieren» asserts that multiple studies support the claim. The English uses «Work» without specifying a count and cites one study here.  
  Proposed fix: La investigación que rastrea las monedas hasta las plataformas de compraventa de criptomonedas sugiere que la mayor parte del movimiento en la cadena es de este tipo:
- **F11** (critical, segment 197): «Cada moneda que se gasta se cuenta una sola vez» turns a fact about the coin into a counting rule. The English says each coin is spent only once, not that repeat spends of the same coin are counted only once.  
  Proposed fix: La tasa mide la cantidad de bitcoin gastada; aun así, cada moneda se gasta una sola vez.
- **F12** (major, segment 253): «Variar el tamaño mínimo apenas cambia el resultado» makes a specific claim about sensitivity to minimum coin size alone. The English «which barely differ» does not clearly say whether the qualification applies only to the size variants or also to the starting-period variants.  
  Proposed fix: Hasta aclarar el alcance de la salvedad: «cada punto corresponde a una ejecución con una combinación de periodo inicial y tamaño mínimo de moneda (tres periodos iniciales distintos y tres tamaños mínimos, con diferencias muy pequeñas)».

## Could not verify

- Segment 118: whether «the larger of the other sizes» means the largest other size class or the highest residual among the other size classes.
- Segment 253: what «which barely differ» refers to.
- Whether «Límites de la validación» matches the target heading exactly, and whether the required first-use glosses appear where needed in the full page.

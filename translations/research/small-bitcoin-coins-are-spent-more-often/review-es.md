# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `411222a9b0221faeb522b75b30b250b86386d117f87958a34c0d059cc560040d`; 17916 tokens in, 7621 out; about $0.11.

Segments reviewed this round: [2, 5, 6, 12, 14, 15, 16, 23, 24, 25, 30, 42, 45, 58, 69, 70, 78, 79, 94, 105, 118, 120, 121, 184, 187, 194, 198, 199, 235, 239, 240, 266, 269, 270, 278, 299, 303, 319, 352] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Spanish description omits the recent-period qualifier, two passages can be read as counting purchases rather than on-chain spending events, and several passages blur what was measured or qualified.

## Findings

- **F1** (critical, segment 2): «Las monedas pequeñas de bitcoin se gastaron» omits “Lately.” The standalone description dates the comparison group but does not say that the result concerns recent spending.  
  Proposed fix: Últimamente, las monedas pequeñas de bitcoin se gastaron más a menudo que las de la misma edad en 2013–16. Se gastó menos bitcoin; cuánto explica la edad no está zanjado.
- **F2** (major, segment 14): «Las monedas envejecen» uses the prohibited ageing verb with coins as the subject. The question is about coins having a higher recorded age, not about deterioration or a change in the coins themselves.  
  Proposed fix: ¿La caída del gasto se debe simplemente a que las monedas tienen más edad?
- **F3** (critical, segment 45): «60 gastos al año» can be read as a count of purchases or expenditures, not a count of how many times coins were spent on the chain. «Las monedas también envejecieron» also uses the prohibited ageing verb instead of describing the increase in age.  
  Proposed fix: Por cada 100 monedas, el recuento anual de veces que se gastó una moneda fue de unas 60 en 2016–17 y de unas 47 en 2023–25. Eso suena a una simple desaceleración. Pero las monedas también tenían más edad, y las de mayor edad se mueven menos.
- **F4** (major, segment 70): «Las monedas perdidas envejecen» uses the prohibited ageing verb with coins as the subject. The point is that the recorded age of lost coins increases without anyone choosing to keep them.  
  Proposed fix: En cuanto a la desaceleración, la edad de las monedas perdidas aumenta sin que nadie lo elija, y comparar con 2013–16 incorpora los hábitos de ese periodo.
- **F5** (critical, segment 78): «Cuánto tiempo la tuvo alguien» makes «la» refer to the particular on-chain coin. The limitation is that the chain does not show how long a person held bitcoin, even when it shows the age of a particular coin.  
  Proposed fix: <b>La edad de una moneda no es un periodo de tenencia.</b> Una moneda movida entre billeteras de un mismo dueño vuelve a empezar con edad cero, y la cadena (el registro público de Bitcoin) no muestra cuánto tiempo conservó alguien su bitcoin.
- **F6** (major, segment 94): «La proporción explicada por el envejecimiento de las monedas» replaces the reference to older coins with an ageing process. The estimate concerns the higher age of the coins.  
  Proposed fix: Contar exactamente qué monedas existían al inicio de cada periodo redujo de unas tres cuartas partes a aproximadamente la mitad la proporción explicada por la mayor edad de las monedas y dejó el resultado sin resolver.
- **F7** (major, segment 105): «El de las monedas pequeñas que se gastan más a menudo» can be read as a change in a subset of small coins selected for being spent more often. The question compares two aggregate findings.  
  Proposed fix: ¿El aumento del movimiento de las monedas de menor tamaño después de 2022 y el hecho de que las monedas pequeñas se gasten más a menudo de lo esperado para su edad reflejan el mismo cambio?
- **F8** (critical, segment 118): «El mayor de los residuos de las otras dos clases de tamaño» says the +0.22 comparison uses whichever class had the larger residual. “The larger of the other sizes” can instead identify the class with the larger coin size. The Spanish commits to one comparator where the English is ambiguous.  
  Proposed fix: Confirm the comparator. If the English refers to coin size, use «diferencia respecto al residuo de la mayor de las otras clases de tamaño: +0.22 (+0.14 a +0.33)». If it refers to the larger residual, retain the current wording.
- **F9** (major, segment 187): «Debida al envejecimiento de las monedas» shifts “due to older coins” from the higher age of the coins to an ageing process. The sentence describes how much of the apparent slowdown the age comparison seemed to explain.  
  Proposed fix: Eso hacía que la desaceleración pareciera mayor y más claramente atribuible a la mayor edad de las monedas: unas tres cuartas partes.
- **F10** (critical, segment 199): «60 gastos al año» can attach both figures to purchases or expenditures rather than to the number of times coins were spent on the chain. «Las monedas envejecieron» also uses the prohibited ageing verb with coins as the subject.  
  Proposed fix: Por cada 100 monedas, el recuento anual de veces que se gastó una moneda fue de unas 60 en 2016–17 y de unas 47 en 2023–25 (tasas de recuento 0.60 y 0.47, promedios de la serie anual «count_all» de outputs/yearly.csv). Pero eso se debe en parte a que las monedas tenían más edad.
- **F11** (major, segment 239): «Que las monedas de bitcoin envejezcan» uses the prohibited ageing verb with coins as the subject. The possible explanation is the higher age of the coins.  
  Proposed fix: La mayor edad de las monedas de bitcoin puede explicar del 37 % al 60 % de la caída del gasto
- **F12** (major, segment 240): «El envejecimiento de las monedas» makes the chart sound as though it measures an ageing process in the coins themselves. The comparison estimates how much of the decline their higher age could explain.  
  Proposed fix: Proporción de la caída del gasto de bitcoin que podría explicar la mayor edad de las monedas, en 27 agrupaciones
- **F13** (critical, segment 266): «Las monedas de bitcoin más viejas» suggests the oldest coins relative to other groups. “Old coins” names coins of older ages without restricting the finding to the oldest group.  
  Proposed fix: Las monedas de bitcoin con varios años de edad se gastan más que antes
- **F14** (critical, segment 270): «Alrededor del 2 % [...] y del 22 %» puts both values under «alrededor». The English qualifies the 2% figure but does not qualify 22%.  
  Proposed fix: Monedas de bitcoin que llevaban de cuatro a ocho años sin gastarse: alrededor del 2 % al año en 2013–16 y el 22 % al año en 2022–25.
- **F15** (critical, segment 278): «Alrededor del 2 % [...] y del 22 %» puts both values under «alrededor». The English qualifies the 2% figure but does not qualify 22%.  
  Proposed fix: Monedas de bitcoin que llevaban de cuatro a ocho años sin gastarse: alrededor del 2 % al año en 2013–16 y el 22 % al año en 2022–25.
- **F16** (major, segment 303): «Las monedas perdidas envejecen» uses the prohibited ageing verb with coins as the subject. The limitation is that their recorded age increases without anyone making a choice.  
  Proposed fix: En cuanto a la desaceleración, la edad de las monedas perdidas aumenta sin que nadie lo decida.

## Could not verify

- Whether the +0.22 comparator in segment 118 is selected by coin size or by residual size.
- Whether «Límites de la validación» and «Métodos y resultados completos» exactly match the Spanish headings they refer to; those headings were not supplied.
- Whether the required first-use glosses appear at the first occurrence on the full page; only the follow-up segments were supplied.

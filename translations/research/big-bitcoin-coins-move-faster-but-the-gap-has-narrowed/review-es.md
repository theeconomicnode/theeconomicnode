# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `22f7cddf05725d6d0ab1916e596d631c7abd26bda55cda2abf301bb60d60515e`; 36215 tokens in, 8209 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to restore the reference to bitcoin in the title and description, make clear which period and rates are being compared, and remove ambiguity about which data were held out and what the correction says about negative turnover.

## Findings

- **F1** (major, segment 1): “Monedas grandes” leaves out “bitcoin.” On its own, the title can be read as referring to physically large coins.  
  Proposed fix: Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido
- **F2** (major, segment 2): “El tamaño de una moneda” omits “bitcoin,” leaving the subject of the standalone description unspecified.  
  Proposed fix: ¿Predice el tamaño de una moneda de bitcoin con qué frecuencia se mueve? En 2014–2025, las monedas grandes rotaron mucho más rápido, pero la brecha bajó de unas 54 veces a 6.5 veces en 2023–25.
- **F3** (major, segment 13): “Sin volver al nivel anterior” can point to the immediately preceding period, 2023–25, whose rate was in fact close to the 2026 rate. The level that did not return was the earlier peak.  
  Proposed fix: <b>Por ahora, sin volver al nivel de mayor actividad:</b> en 2026, hasta el 8 de diciembre, las monedas de 100 BTC o más se gastaron 18 veces al año. Esa tasa se acerca a la de 2023–25 (17) y queda muy por debajo de la de 2020–22 (74).
- **F4** (major, segment 53): “En ambos casos” can refer to the two earlier periods rather than the two ways of measuring the gap. “La mayor brecha entre los tres periodos” can then read as a gap between periods, when the 6-to-11 factor compares the largest and smallest within-period size gaps.  
  Proposed fix: Los dos primeros periodos intercambian su orden, pero, con cualquiera de las dos formas de medirla, la brecha es mucho menor en 2023–25. Incluso teniendo en cuenta cuánto pueden variar estas cifras por efecto de meses concretos, la mayor de las brechas por tamaño de los tres periodos sigue siendo de unas 6 a 11 veces la menor.
- **F5** (major, segment 91): “De media sobre las monedas” obscures what is averaged: the ages of the individual very large coins when spent, with each coin given equal weight.  
  Proposed fix: Debajo de cada columna figura la edad media de esas monedas muy grandes al gastarse, calculada dando el mismo peso a cada moneda.
- **F6** (major, segment 118): “Cada paso de la escala multiplica” leaves the reader without a clear instruction for reading the scale: a step changes the value by a factor, not by addition.  
  Proposed fix: Cada paso en la escala multiplica el valor en lugar de sumarle una cantidad fija.
- **F7** (major, segment 122): “No se volvió al nivel de actividad anterior” can mean that the 2023–25 level did not return. The check instead shows no return to the high activity of 2020–22.  
  Proposed fix: Era una comprobación fácil de superar: 2023–25 ya estaba muy por debajo del listón, así que muestra que no se volvió al nivel del periodo de mayor actividad, pero no pone a prueba el patrón de nuevo.
- **F8** (critical, segment 125): The trailing “datos que se reservaron hasta la prueba” can modify the entire list of figures. In English, only the 2026 data through December 8 were held out.  
  Proposed fix: Gráfico de piruletas de la rotación anual de las monedas de 100 BTC o más: 43.7 en 2014-19, 74.4 en 2020-22 y 16.8 en 2023-25. Los datos de 2026 hasta el 8 de diciembre se reservaron hasta la prueba y dieron una rotación anual de 18.0.
- **F9** (critical, segment 128): The trailing “datos que se reservaron hasta la prueba” can modify the entire list of figures. In English, only the 2026 data through December 8 were held out.  
  Proposed fix: Gráfico de piruletas de la rotación anual de las monedas de 100 BTC o más: 43.7 en 2014-19, 74.4 en 2020-22 y 16.8 en 2023-25. Los datos de 2026 hasta el 8 de diciembre se reservaron hasta la prueba y dieron una rotación anual de 18.0.
- **F10** (major, segment 140): “Sin ningún cambio en la frecuencia con que alguien gasta” can be read as referring to an unspecified individual. The hypothesis is that nobody's spending frequency need have changed.  
  Proposed fix: O puede que más bitcoin haya quedado en monedas de tamaño medio que se guardan, sin que nadie haya cambiado la frecuencia con que gasta.
- **F11** (major, segment 141): “La agrupación de varios pagos” narrows “batching” to payments. The English does not classify the grouped sends as economic payments.  
  Proposed fix: la agrupación de varios envíos en una sola transacción
- **F12** (critical, segment 142): Using “sobre todo” for both mechanisms makes the larger stock sound like the dominant explanation for the middle bands. The English says it explains the middle-band slowdown to a large extent and reserves “mostly” for the decline in spending in the top bands.  
  Proposed fix: Nuestro desglose ayuda un poco: la rotación de las franjas intermedias se redujo en gran medida porque acumularon más bitcoin, y la de las franjas de mayor tamaño, sobre todo porque se gastó menos.
- **F13** (critical, segment 241): In “no tiene una cota superior finita, no una negativa,” “una negativa” reads as a negative upper bound. The correction rules out a negative turnover value, not a negative bound.  
  Proposed fix: indica que un stock residual no positivo significa que la rotación no tiene una cota superior finita, no que la rotación sea negativa.

## Could not verify

- Segment 242: “outside review” could identify a review conducted externally or say that the check fell outside the review. “Revisión externa” chooses the first reading; the supplied text does not settle the intended meaning.
- Segment 172: The linked page was not supplied, so I could not verify whether the link repeats its formal title, which would require the English title followed by the Spanish translation in brackets.
- The rendered charts and tables were not supplied; only their captions, alternative text, and labels included in the segment list could be checked.

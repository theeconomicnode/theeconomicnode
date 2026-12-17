# Translation review: /es/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5e34f384c0a0c44596afc74951d9c776ecf065edd3b9e52bf1550d310e6edfd7`; 35828 tokens in, 8152 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to restore the Bitcoin reference in the title and description, preserve the scope of several findings and limitations, and distinguish possible explanations from observed results.

## Findings

- **F1** (major, segment 1): “Monedas grandes” omits “bitcoin,” so the standalone title does not identify what kind of coins the study measures. It also differs from the full title in segment 4.  
  Proposed fix: Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido
- **F2** (major, segment 2): “El tamaño de una moneda” drops “bitcoin” from the research question. The final “a 6.5” also leaves the unit of the second ratio implicit, unlike the English.  
  Proposed fix: ¿Permite el tamaño de una moneda de bitcoin predecir con qué frecuencia se mueve? En 2014–2025, las monedas grandes rotaron mucho más rápido, pero la brecha bajó de unas 54 veces a 6.5 veces en 2023–25.
- **F3** (major, segment 19): “Las monedas grandes serían las tranquilas” is a literal rendering of “the quiet ones” that obscures the prediction being tested: large coins would have lower spending turnover.  
  Proposed fix: La analogía con el efectivo sugiere que las monedas grandes serían las de menor rotación. Según esta medida, no lo son.
- **F4** (critical, segment 77): “En menos de un día” excludes coins spent at the one-day mark. The English limitation concerns the count spent “within a day,” without making that strict exclusion.  
  Proposed fix: Replace “así que no dice cuántas se gastaron en menos de un día” with “así que ese promedio no indica cuántas se gastaron en el plazo de un día”.
- **F5** (critical, segment 94): “No solo entre las de mayor tamaño” describes convergence among the largest bands. “Not only at the top” says the changes behind the convergence were not confined to the upper end; it does not say the largest bands converged with one another.  
  Proposed fix: Después de 2022, las tasas de rotación de las distintas franjas de tamaño se acercaron entre sí. Los cambios no se limitaron a las franjas de mayor tamaño.
- **F6** (major, segment 134): “Quién tiene una franja de tamaño ni por qué se mueve” makes the band itself sound like the thing people hold and the thing that moves. The limitation concerns the coins classified in each band.  
  Proposed fix: No podemos decir quién tiene las monedas de cada franja de tamaño ni por qué se mueven, y no intentamos identificar a nadie.
- **F7** (critical, segment 136): “Podría deberse a […] que las comisiones encarecieron o abarataron […] o a que más bitcoin se asentó” can present those events as established and hedge only whether they explain the narrowing. The English presents the events themselves as possibilities. “Ninguno se prueba aquí” can also mean none is proven, whereas the English says none was tested here.  
  Proposed fix: Replace the sentence beginning “La reducción podría deberse” with “La reducción podría deberse a que unos pocos operadores grandes hayan cambiado su forma de gestionar las billeteras. Es posible que las comisiones hayan encarecido o abaratado el movimiento de monedas pequeñas en distintos años. O puede que más bitcoin haya quedado en monedas de tamaño medio que se mantienen guardadas, sin que haya cambiado la frecuencia de gasto de ninguna persona.” Replace “y ninguno se prueba aquí” with “y ninguno se pone a prueba aquí”.
- **F8** (major, segment 138): “Las entidades estimadas” does not clearly convey that the entities in the cited study were inferred. It can be read as referring to an estimated number of entities, obscuring the distinction between inferred holders and directly measured coin sizes.  
  Proposed fix: Encontró que, entre las entidades inferidas, las que tenían más monedas las movían más rápido.
- **F9** (major, segment 183): “P009c mide su tamaño y su solidez” leaves “su tamaño” open to being read as coin size. The test measures the magnitude and robustness of the activity observed in 2020–22, not the size of the coins.  
  Proposed fix: P009c mide la magnitud y la solidez de ese patrón de actividad; no lo descubrió.
- **F10** (critical, segment 188): “Las dos predicciones […] no están respaldadas” leaves room for the reading that the two were not both supported. The classification is that neither prediction was supported, as segment 244 makes explicit.  
  Proposed fix: Ninguna de las dos predicciones congeladas (que la rotación disminuye con el tamaño y que la edad aumenta con el tamaño) está respaldada.
- **F11** (major, segment 226): “No es el estadístico probado” can mean that the observed ratios were not verified. The English distinguishes the observed end-band ratios from the fitted statistic used in the test.  
  Proposed fix: Cocientes observados entre las franjas extremas (no son los que se usaron como estadístico de la prueba): 65.8, 114.5, 8.6
- **F12** (major, segment 231): “Fuera de la exploración” can describe the check as non-exploratory rather than saying that the 2026 data were not examined during exploration. The English separately labels the check descriptive.  
  Proposed fix: H4 2026 hasta el 8 de diciembre (comprobación descriptiva con datos no examinados durante la exploración): rotación de b8 ≤ la mitad de su nivel de 2020–22
- **F13** (critical, segment 235): “En menos de un día” makes the timing condition strictly less than a day. Later, “eso no significa que sea negativa” says only that negative turnover does not follow, whereas the English explicitly rejects a negative turnover as the result to report.  
  Proposed fix: Replace “en las monedas que se vuelven a gastar en menos de un día” with “para las monedas que se vuelven a gastar en el plazo de un día”. Replace “un stock residual no positivo significa que la rotación no tiene una cota superior finita; eso no significa que sea negativa” with “un stock residual no positivo implica que la rotación no tiene una cota superior finita, no que corresponda informar una rotación negativa”.
- **F14** (major, segment 298): “El lote del análisis scan-2” calls scan-2 an analysis. The audit entry refers to the batch from the second scan, which is distinct from the P09 analysis run.  
  Proposed fix: Protocolo P09 congelado junto con el lote del segundo escaneo (scan-2) y sellado en el tiempo en Bitcoin antes de abrir los datos

## Could not verify

- Whether the rendered chart displays a 2026 share and mean age for coins of 10,000 BTC or more. The supplied English alt text in segments 80 and 85 includes both figures, while segment 236 says the page does not show them. The translation follows the English in both places.
- Whether the link text in segment 166 is the linked methods note’s official title or a descriptive label. The linked page’s title is not supplied, so the glossary rule for citations of the project’s own page titles cannot be checked there.

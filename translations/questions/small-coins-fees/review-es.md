# Translation review: /es/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9fc2033a08e8f6a02eda014f82dbf8cd944553dbc9ee526a1fe96017cb0c8aed`; 11942 tokens in, 3542 out; about $0.03.

## Verdict

Only after the fixes below. The title and repeated heading ask for a count rather than a share of fees, and the description and cited study title need to distinguish the share of fees assigned to the coins from the share of bitcoin they contained. Obtain the complete English description before publishing.

## Findings

- **F1** (critical, segment 1): “Cuántas comisiones” asks for the number of fees, not the share of total fees. “Monedas pequeñas” also drops the superlative and does not expressly identify the coins as pieces of bitcoin.  
  Proposed fix: ¿Qué proporción de las comisiones de Bitcoin proviene de las monedas de bitcoin de menor valor?
- **F2** (critical, segment 2): “Tenían menos del medio por ciento del bitcoin” leaves the denominator and its period implicit. The English specifies less than half a percent of all bitcoin that year.  
  Proposed fix: En 2025, a las monedas de menos de 0.01 bitcoin se les asignó aproximadamente el 57 % de las comisiones de Bitcoin, aunque contenían menos de medio por ciento de todo el bitcoin ese año.
- **F3** (critical, segment 5): “Cuántas comisiones” repeats the change from a share of fees to a count. “Monedas pequeñas” again loses “smallest” and leaves the type of coin implicit.  
  Proposed fix: ¿Qué proporción de las comisiones de Bitcoin proviene de las monedas de bitcoin de menor valor?
- **F4** (major, segment 6): “Espera ser gastada” leaves the first use of “gastar” unexplained. A general reader can take it to mean making a purchase rather than moving a coin.  
  Proposed fix: Una moneda es una pieza separada de bitcoin que aún no se ha gastado. Aquí, gastar una moneda significa moverla, no necesariamente hacer un pago.
- **F5** (major, segment 8): “Cinco años puestos a prueba de antemano” makes the years themselves sound like the object of a trial, rather than identifying their data as what was examined.  
  Proposed fix: Para cada uno de los cinco años cuyos datos se examinaron de antemano, cada comisión se repartió entre las monedas que gastó su transacción, en proporción al valor de cada moneda.
- **F6** (critical, segment 10): “De quién era el dinero que pagó una comisión” leaves the scope of the limitation implicit. The English explicitly says the study cannot identify whose money paid any fee.  
  Proposed fix: Así que el estudio no puede determinar, para ninguna comisión, de quién era el dinero con el que se pagó.
- **F7** (major, segment 12): “Dónde caen las comisiones” is a literal calque that can suggest fees falling rather than how the study allocated them by coin size.  
  Proposed fix: Interprete el resultado como una indicación de cómo se asignaron las comisiones según el tamaño de las monedas, no como señal de que los tenedores con menos bitcoin pagaran más.
- **F8** (critical, segment 13): “Cargan con muchas más comisiones que valor” suggests that the coins bear the fees and reads as a comparison of a fee count with a value. The comparison is between the share of fees assigned to the coins and the share of total bitcoin they contain.  
  Proposed fix: [En Bitcoin, a las monedas de bitcoin de menor valor se les asigna una proporción de las comisiones mucho mayor que la proporción del total de bitcoin que contienen]

## Could not verify

- Segment 2: The English description ends mid-sentence at “That shows where”. The Spanish has no counterpart for that fragment; the complete English sentence is needed to verify and translate it.
- Segment 8: The excerpt does not specify what “in advance” is relative to. It does not establish whether the years were selected in advance or whether the checks were specified in advance.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to state explicitly that the comparison is with all bitcoin in 2025, and the offer needs to distinguish the data used, the materials delivered, and the available scopes of work.

- **F9** (critical, segment 2): “Tenían menos del medio por ciento del bitcoin” leaves the denominator implicit. The English says “all bitcoin that year.” Use “contenían,” as in segment 8, to describe how much bitcoin was in those coins.  
  Proposed fix: En 2025, a las monedas de menos de 0.01 bitcoin se les asignó cerca del 57 % de las comisiones de Bitcoin, aunque ese año contenían menos del medio por ciento de todo el bitcoin.
- **F10** (major, segment 13): “En otro periodo” can mean running the test at a different time rather than testing data for a different period. “Otro recorte de los datos” suggests trimming the data rather than selecting a different slice.  
  Proposed fix: ¿Quiere que esto se ponga a prueba para otro periodo o con otra selección de los datos?
- **F11** (major, segment 14): “Sobre la cadena de bloques pública de Bitcoin” can make the blockchain sound like the subject of every commissioned analysis. The English identifies it as the source of the data used for the analyses.  
  Proposed fix: Hacemos análisis de una sola pregunta con datos de la cadena de bloques pública de Bitcoin.
- **F12** (major, segment 14): “Con una nota breve del método, los datos y el código” does not explicitly say that all three materials are delivered. It also replaces the glossary term “nota metodológica.”  
  Proposed fix: Un análisis enfocado aborda una sola pregunta con un solo método que se indica expresamente. Se entrega con una nota metodológica breve, los datos y el código.
- **F13** (major, segment 15): “Vea los tamaños” does not tell Spanish readers that “sizes” refers to the available scopes of commissioned work.  
  Proposed fix: <a href="/work-with-us/">Consulte las opciones de alcance y las preguntas de ejemplo</a>

# Translation review: /es/questions/slow-blocks-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `626de7d7fd20a307362183bac9acc0af5fd792709b14490362e8b4b0f7ffa119`; 11880 tokens in, 2982 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish slower block production from slow individual blocks, keep the main comparison clearly tied to fees per unit of block space rather than what users paid, and clarify the scope of the separate check.

## Findings

- **F1** (major, segment 1): “Si los bloques son lentos” can suggest that individual blocks are slow to process. The question is about blocks arriving less often.  
  Proposed fix: ¿Suben las comisiones de Bitcoin cuando pasa más tiempo entre bloques?
- **F2** (major, segment 2): In the standalone description, “De 2016 a 2024, con menos bloques de Bitcoin” can read as though the whole study period had fewer blocks, rather than as a comparison between times when Bitcoin produced more or fewer blocks.  
  Proposed fix: De 2016 a 2024, cuando Bitcoin generó menos bloques (lotes de transacciones), la comisión típica por unidad de espacio de bloque fue más alta. No pudimos determinar por qué.
- **F3** (major, segment 5): “Si los bloques son lentos” can suggest that individual blocks are slow to process, rather than that more time passes between blocks.  
  Proposed fix: ¿Suben las comisiones de Bitcoin cuando pasa más tiempo entre bloques?
- **F4** (major, segment 6): At first use, “espera ser gastada” leaves “gastada” open to its everyday reading of being used to make a purchase. Here it means moved on the blockchain, not necessarily used for a payment.  
  Proposed fix: Una moneda es una pieza separada de bitcoin aún sin gastar (aquí, gastar significa moverla en la cadena de bloques, no necesariamente hacer un pago).
- **F5** (critical, segment 8): “Las comisiones más baratas subieron más. No es lo que pagó un usuario” leaves the measurement unclear: readers can take the percentage increase to refer to the lowest total fees users paid rather than the lowest fees per unit of space.  
  Proposed fix: Las comisiones por unidad de espacio de bloque más bajas registraron el mayor aumento porcentual. La comparación se refiere a la comisión por unidad de espacio, no al total que pagó un usuario.
- **F6** (major, segment 10): “Retuvieran espacio en los bloques” can sound as though miners reserved space for themselves. The possibility the study cannot rule out is that some miners left available block space unused.  
  Proposed fix: No puede descartar que algunos mineros dejaran sin usar parte del espacio disponible en los bloques.
- **F7** (major, segment 12): “Una comprobación aparte de 2025 y 2026” does not clearly identify 2025 and 2026 as the years covered by the data in the separate check.  
  Proposed fix: En una comprobación por separado con datos de 2025 y 2026, las comisiones fueron muy bajas y el cambio fue cercano a cero e incierto.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publish as a labelled translation only after the fixes below.

- **F8** (major, segment 13): “Se pruebe esto” can sound like trying something out rather than checking the reported pattern, and “otro recorte de los datos” can suggest cutting data out rather than examining a different selection.  
  Proposed fix: ¿Quiere que se compruebe si este patrón se observa en otro periodo o con otra selección de los datos?
- **F9** (major, segment 14): “Sobre la cadena de bloques pública de Bitcoin” presents the blockchain as the subject of the analyses rather than as their data source.  
  Proposed fix: Hacemos análisis de una sola pregunta con datos de la cadena de bloques pública de Bitcoin.
- **F10** (major, segment 14): “Con una nota breve del método, los datos y el código” does not explicitly say that these materials are delivered with the analysis, and “nota breve del método” misses the fixed term “nota metodológica”.  
  Proposed fix: Un análisis enfocado aborda una sola pregunta con un único método que se indica explícitamente. Se entrega con una nota metodológica breve, los datos y el código.
- **F11** (major, segment 15): “Vea los tamaños” does not tell readers what varies in size. Here “sizes” refers to the different scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Consulte las opciones de alcance y los ejemplos de preguntas</a>

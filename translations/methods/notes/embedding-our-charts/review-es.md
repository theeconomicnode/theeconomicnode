# Translation review: /es/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `1651066033da1fd3291b709364d947b173a62abc1d862898df6aab05f011280e`; 6247 tokens in, 3061 out; about $0.02.

## Verdict

Only after the fixes below. The main chart’s finding must not read as a decline in the size of the amounts, and the instructions should preserve the scope of SVG resizing and identify which data the separate notes cover.

## Findings

- **F1** (major, segment 16): “Se puede ampliar a cualquier tamaño” covers enlargement only. “It scales to any size” also covers reduction without blurring.  
  Proposed fix: Se puede ampliar o reducir a cualquier tamaño sin perder nitidez.
- **F2** (critical, segment 32): “Un descenso en los importes redondos en bitcoin” can read as a decrease in the monetary size of the amounts. The finding is that bitcoin-round amounts occur less often, not that the amounts themselves are smaller.  
  Proposed fix: El gráfico principal del estudio muestra que disminuye la frecuencia de los importes redondos en bitcoin
- **F3** (major, segment 34): “Trabajar con los propios datos” can mean working with the reader’s own data. “Working with the data itself” refers to working directly with the study’s data.  
  Proposed fix: y trabajar directamente con los datos del estudio

## Could not verify

- The chart and the study’s measure definition were not supplied, so I could not verify whether the decline in segment 32 is in the count or the share of outputs. The proposed wording does not specify either.
- The live interface labels, the SVG credit band, and the HTML and Markdown examples referenced in the text were not supplied.

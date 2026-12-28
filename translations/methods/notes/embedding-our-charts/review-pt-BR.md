# Translation review: /pt/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f47e154201045d50bf22a1a655377c13049e832989f880800b3f9ae9ce77801c`; 7791 tokens in, 1498 out; about $0.02.

## Verdict

Yes. The supplied segments are faithful enough to publish as a labelled translation. No critical or major fixes are needed.

## Findings

None.

## Could not verify

- Segment 32: The English does not specify whether the decline in bitcoin-round amounts refers to their count, share, or size. The Portuguese does not commit to any of these readings, and the chart and data were not supplied.
- The live interface labels, the credit band, and the code and output examples introduced in the text were not supplied for comparison.

## Minimal-diff review, 2026-12-28

Segments [1, 3, 4, 5, 6, 8, 9, 10, 29, 38, 41, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation attaches the six-inch print width to the wrong element and leaves a chart control unexplained where the page otherwise gives its Portuguese gloss.

- **F1** (major, segment 5): The download instruction gives only the English label “Embed this chart,” omitting the Portuguese gloss used for the same control in segments 10 and 12. Readers who do not know English may not recognize which control opens the download options.  
  Proposed fix: Embaixo de qualquer gráfico, abra <b>Embed this chart</b> [Incorporar este gráfico] para baixá-lo.
- **F2** (critical, segment 29): In “impressas com seis polegadas de largura, elas,” the feminine plural makes the six-inch width refer to the three credit lines. The English gives the width of the whole printed image and compares the size of the credit text at that width with ordinary body text.  
  Proposed fix: Isso gera uma imagem de 1.200 por 1.638 pixels do gráfico principal desse estudo, com as três linhas de crédito completas na parte de baixo; quando a imagem é impressa com seis polegadas de largura, as letras dessas linhas ficam com aproximadamente o mesmo tamanho que as do corpo de um texto comum.

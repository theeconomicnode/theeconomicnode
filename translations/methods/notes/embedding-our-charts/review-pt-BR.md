# Translation review: /pt/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `b3a4614327c03d5828063ee6b2c0a07b6a0b0eddaa7ed17452a87b1cf0377fef`; 6043 tokens in, 2820 out; about $0.02.

## Verdict

Only after the fixes below. The translation can be published as a labelled translation once it restores the full scaling claim, preserves the print-size comparison, and clarifies what declines in study #1’s chart.

## Findings

- **F1** (major, segment 16): “Pode ser ampliado para qualquer tamanho” describes enlargement only. “Scales to any size” also covers reducing the image without losing sharpness.  
  Proposed fix: Ele pode ser redimensionado para qualquer tamanho sem perder nitidez.
- **F2** (major, segment 26): “Do tamanho do texto comum” loses the specific comparison to ordinary body text. The English uses body text as the benchmark for the size of the credit lines when the image is printed six inches wide.  
  Proposed fix: Quando a imagem é impressa com seis polegadas de largura, as linhas de crédito ficam aproximadamente do tamanho das letras do corpo do texto.
- **F3** (critical, segment 32): “Mostra a queda dos valores redondos em bitcoin” reads as a decline in the monetary size of those amounts, rather than a decline in the occurrence of outputs with bitcoin-round amounts. The English does not specify here whether the chart measures a count or a share.  
  Proposed fix: O gráfico principal do estudo #1 mostra uma queda na ocorrência de valores redondos em bitcoin, mas "nenhum resultado aqui mostra que bens ou serviços tenham preços definidos em dólares, ou em bitcoin".

## Could not verify

- Whether the decline in segment 32 is measured as a count, a share, or another frequency measure; the chart and its data were not supplied.
- The displayed interface labels, sample credit band, and HTML, Markdown, and command-line examples referred to in the text were not supplied.

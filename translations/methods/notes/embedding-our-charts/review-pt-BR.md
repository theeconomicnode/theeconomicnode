# Translation review: /pt/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `52188fc2ff980c1d83015f522afdc4ba052848bd9edc76ab39c71a84d8037d92`; 6229 tokens in, 2945 out; about $0.02.

## Verdict

Only after the fixes below. The translation should avoid specifying what fell in the main chart when the English leaves the metric unstated, and should clarify the references that could mislead readers reusing a chart.

## Findings

- **F1** (major, segment 5): “Aula” restricts “lecture” to a class, leaving out a public or professional talk.  
  Proposed fix: para o seu site, artigo, newsletter, palestra, aula expositiva ou slides?
- **F2** (major, segment 25): In “Quando for necessário um arquivo de imagem, converta-o”, the pronoun points to the image file that is needed, rather than to the SVG that readers should convert.  
  Proposed fix: Quando for necessário um arquivo de imagem, converta o SVG com uma ferramenta gratuita e de código aberto
- **F3** (major, segment 30): In this discussion of image files, “para um arquivo” can readily be read as “for a file”. The English “for an archive” refers to keeping a copy for preservation.  
  Proposed fix: Se você precisar de uma cópia que não possa mudar, para fins de arquivamento, para um trabalho acadêmico ou para um material impresso,
- **F4** (critical, segment 32): “Uma queda na ocorrência de valores redondos em bitcoin” says that the occurrence of those amounts fell. The English shorthand “bitcoin-round amounts falling” does not explicitly name the metric that fell. The translation should not settle that ambiguity from this excerpt alone.  
  Proposed fix: O gráfico principal do estudo mostra uma queda na métrica de valores redondos em bitcoin

## Could not verify

- Whether the English interface labels in segments 9–13 match the labels readers see on the study pages.
- The credit-band text and the HTML, Markdown and command examples introduced in the prose were not included in the supplied segments.
- The exact metric behind “bitcoin-round amounts falling” in segment 32 cannot be verified without the chart or its definition.

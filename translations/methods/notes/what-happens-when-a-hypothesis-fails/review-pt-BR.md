# Translation review: /pt/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e24e17263680881c785ecd7c8eea0f9fe5bfe5e75bf0c02910d8a8e081d6b5d1`; 7863 tokens in, 2323 out; about $0.02.

## Verdict

Only after the fixes below. The description omits why the reporting practices matter, and several passages should distinguish more precisely between the difference being measured, the rounding criterion, and the test results being published.

## Findings

- **F1** (major, segment 2): The description ends at “afirmações mais restritas” and omits “and why they matter,” which tells readers that the note also explains the value of these practices.  
  Proposed fix: regras de decisão fixas, publicação de resultados nulos e de afirmações mais restritas, e por que isso importa.
- **F2** (major, segment 18): “A diferença no padrão de gasto” introduces a specific interpretation of “the size gap.” The English refers back to the difference observed across coin sizes without calling it a difference in spending patterns.  
  Proposed fix: a diferença observada entre moedas de diferentes valores em BTC persiste quando se mantém constante a composição por tipo de transação (sim, embora diminua) e essa diferença mudou ao longo do tempo (diminuiu acentuadamente desde 2023)?
- **F3** (major, segment 21): “Por uma medida em bitcoin mais fina” can be read as referring to the unit of measurement. The qualification in the one-sentence finding is about using a finer criterion for what counts as round in bitcoin.  
  Proposed fix: "com um critério mais fino para definir o que é redondo em bitcoin, os valores redondos em bitcoin ainda são mais frequentes".
- **F4** (major, segment 28): “Os resultados de previsões que falharam” assigns results to the predictions themselves. The English distinguishes the failed or narrower test results from the predictions published alongside them.  
  Proposed fix: Publicar os resultados dos testes que falharam e os resultados mais restritos, junto com as previsões testadas,

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The review is limited to the changed segments.

- **F5** (major, segment 18): In the translated study title, “No Bitcoin, as moedas grandes” names the network but leaves “moedas” open to being read as currencies or physical coins. “Grandes” refers to how much bitcoin each coin contains.  
  Proposed fix: [As moedas de bitcoin de maior valor se movem mais rápido, mas a diferença diminuiu]
- **F6** (major, segment 22): “Saídas pequenas” can be read as outputs that take up little block space. The comparison is among outputs with small bitcoin amounts.  
  Proposed fix: entre as saídas de baixo valor em 2025
- **F7** (major, segment 34): The repeated study title again uses “moedas grandes” rather than identifying them as bitcoin coins of larger value.  
  Proposed fix: [As moedas de bitcoin de maior valor se movem mais rápido, mas a diferença diminuiu]
- **F8** (major, segment 34): “A primeira previsão deu o resultado oposto” makes it sound as if the prediction produced the result. The observed result was opposite to what the first prediction said.  
  Proposed fix: É o estudo em que os dados mostraram o contrário do que se esperava na primeira previsão.

# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `9c04f76624fc0adf90c1c3b9cd49cde64709cbcbd4b5be99133c0b6300ec511a`; 36939 tokens in, 6740 out; about $0.07.

## Verdict

A tradução pode ser publicada como tradução identificada somente após as correções abaixo. A descrição precisa explicitar a que redução se refere a incerteza, e os textos dos gráficos precisam distinguir a taxa por moeda de gastos repetidos da mesma moeda e não introduzir uma afirmação sobre ajuste de preços.

## Findings

- **F1** (major, segment 2): Em «gasta-se menor parcela; quanto é só idade, em aberto», a descrição não diz de que total se trata nem deixa claro que a dúvida é quanto da redução se deve ao fato de as moedas estarem mais velhas. Essa relação precisa ficar clara mesmo fora da página.  
  Proposed fix: Moedas de bitcoin de menos de 0,01 BTC são gastas com mais frequência do que moedas da mesma idade eram gastas em 2013-16. No conjunto, o bitcoin é gasto menos do que antes; ainda não se sabe quanto dessa redução se deve apenas ao fato de as moedas estarem mais velhas.
- **F2** (major, segment 26): «Quantas vezes por ano cada moeda foi gasta» sugere que uma mesma moeda pode ser gasta repetidamente. O gráfico mostra uma diferença entre taxas anuais de gasto por moeda, não uma contagem de gastos repetidos de cada moeda.  
  Proposed fix: Gasto de moedas de bitcoin por idade: gráfico de linhas de 2014 a 2026 que mostra, por tamanho de moeda, a diferença entre a taxa anual de gastos por moeda e a taxa de moedas da mesma idade no período de referência. Para moedas de menos de 0,01 BTC, a diferença ficou acima de zero a partir de 2018 e foi de cerca de +0,18 gasto por moeda por ano em 2023–25; para moedas maiores, ficou perto de zero ou abaixo.
- **F3** (major, segment 31): «Quantas vezes por ano cada moeda foi gasta» sugere que uma mesma moeda pode ser gasta repetidamente. O gráfico mostra uma diferença entre taxas anuais de gasto por moeda, não uma contagem de gastos repetidos de cada moeda.  
  Proposed fix: Gasto de moedas de bitcoin por idade: gráfico de linhas de 2014 a 2026 que mostra, por tamanho de moeda, a diferença entre a taxa anual de gastos por moeda e a taxa de moedas da mesma idade no período de referência. Para moedas de menos de 0,01 BTC, a diferença ficou acima de zero a partir de 2018 e foi de cerca de +0,18 gasto por moeda por ano em 2023–25; para moedas maiores, ficou perto de zero ou abaixo.
- **F4** (major, segment 38): «O resíduo das moedas pequenas» introduz um termo técnico sem explicação e pode ser entendido como uma sobra de bitcoin. O inglês compara o resultado das moedas pequenas com o maior dos resultados das outras duas classes.  
  Proposed fix: (o resultado das moedas pequenas ficou +0,22 por ano acima do maior resultado entre as outras duas faixas de tamanho, com intervalo de +0,14 a +0,33)
- **F5** (critical, segment 64): «Velocidade real em valor, sem ajuste de preço» acrescenta uma afirmação sobre tratamento de preços. «Actual» identifica a série observada, em contraste com as duas comparações hipotéticas; a taxa é medida em proporção do bitcoin existente nessas moedas.  
  Proposed fix: Substituir «a proporção do valor das moedas existentes que é gasta a cada ano (velocidade real em valor, sem ajuste de preço)» por «a taxa anual observada de gasto das moedas existentes, medida como proporção do total de bitcoin nessas moedas».
- **F6** (critical, segment 69): «Velocidade real em valor, sem ajuste de preço» acrescenta uma afirmação sobre tratamento de preços. «Actual» identifica a série observada, em contraste com as duas comparações hipotéticas; a taxa é medida em proporção do bitcoin existente nessas moedas.  
  Proposed fix: Substituir «a proporção do valor das moedas existentes que é gasta a cada ano (velocidade real em valor, sem ajuste de preço)» por «a taxa anual observada de gasto das moedas existentes, medida como proporção do total de bitcoin nessas moedas».

## Could not verify

- No segmento 100, a expressão inglesa «more than all the bitcoin ever created» não explicita o referente nem a data de corte da comparação. Os segmentos 177 e 227 sustentam a leitura adotada na tradução: cada total publicado excedia a emissão acumulada até a data correspondente.

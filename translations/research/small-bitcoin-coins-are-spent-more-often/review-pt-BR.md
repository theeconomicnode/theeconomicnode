# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c95fde516c38d0f2adefe104212fdeb4978f28303491dfe4985cd1d80ab5e7b0`; 34243 tokens in, 8669 out; about $0.08.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. Os problemas afetam a distinção entre frequência e valor gasto, a leitura dos agrupamentos por idade e a descrição de alguns procedimentos estatísticos.

## Findings

- **F1** (critical, segment 2): “São gastas mais” não diz que o aumento é de frequência, não de valor. “O bitcoin todo, menos; quanto é só idade” também não deixa claro que a questão em aberto é quanto da redução se deve a as moedas estarem mais velhas.  
  Proposed fix: Moedas pequenas de bitcoin (abaixo de 0,01 BTC) são gastas com mais frequência do que eram gastas as moedas da mesma idade em 2013–16. No conjunto, gasta-se menos bitcoin; ainda não se sabe quanto dessa redução se deve apenas ao fato de as moedas estarem mais velhas.
- **F2** (major, segment 24): “Gastos a mais por moeda” pode ser entendido como um valor adicional gasto. O gráfico mostra uma diferença no número de gastos por moeda por ano.  
  Proposed fix: Diferença no número anual de gastos por moeda em relação às moedas da mesma idade em 2013–16, por tamanho de moeda, 2014 a 2026
- **F3** (major, segment 81): “Os três primeiros meses separados” e “os seis primeiros meses separados” podem indicar faixas mensais distintas. Cada alternativa põe todas as moedas abaixo do respectivo limite de idade em uma única faixa própria, como esclarece o segmento 95.  
  Proposed fix: 53–60% com as moedas de menos de três meses em uma faixa própria, 47–51% com as moedas de menos de seis meses em uma faixa própria, 37–43% com todas as moedas de menos de um ano juntas
- **F4** (major, segment 83): “Primeiros 3 meses separados” pode indicar três faixas mensais, em vez de uma só faixa para moedas de menos de 3 meses.  
  Proposed fix: Menos de 3 meses: faixa própria
- **F5** (major, segment 84): “Primeiros 6 meses separados” pode indicar seis faixas mensais, em vez de uma só faixa para moedas de menos de 6 meses.  
  Proposed fix: Menos de 6 meses: faixa própria
- **F6** (major, segment 87): “Os três primeiros meses separados” e “os seis primeiros meses separados” podem indicar faixas mensais distintas, em vez de uma única faixa própria abaixo de cada limite de idade.  
  Proposed fix: 53–60% com as moedas de menos de três meses em uma faixa própria, 47–51% com as moedas de menos de seis meses em uma faixa própria, 37–43% com todas as moedas de menos de um ano juntas
- **F7** (major, segment 89): “Primeiros 3 meses separados” pode indicar três faixas mensais, em vez de uma só faixa para moedas de menos de 3 meses.  
  Proposed fix: Menos de 3 meses: faixa própria
- **F8** (major, segment 90): “Primeiros 6 meses separados” pode indicar seis faixas mensais, em vez de uma só faixa para moedas de menos de 6 meses.  
  Proposed fix: Menos de 6 meses: faixa própria
- **F9** (critical, segment 99): Em “incluíam 352.633 bitcoins que já não existiam, mais do que todo o bitcoin já criado”, a comparação parece se referir aos 352.633 BTC. O inglês também é ambíguo nesse ponto, mas os segmentos 174 e 224 esclarecem que eram os totais que excediam a emissão.  
  Proposed fix: Moedas já gastas em 2009 nunca tinham sido retiradas dos totais iniciais, de modo que todos os totais a partir de 2010 incluíam 352.633 bitcoins que já não existiam e, por isso, excediam o total de bitcoin criado até então.
- **F10** (critical, segment 174): Na fórmula, “÷ esse valor” pode remeter a “valor gasto”, o que faria o numerador e o denominador iguais. O denominador é o valor total das saídas existentes no início do trimestre, conforme a definição do segmento 19.  
  Proposed fix: 4 × valor gasto durante o trimestre a partir das saídas existentes no início do trimestre ÷ valor total dessas saídas no início do trimestre
- **F11** (major, segment 178): “Sorteia o período 2020–22” e “sorteia apenas os três períodos” dão a entender que os próprios períodos são escolhidos ao acaso. As janelas são fixas; o bootstrap reamostra trimestres dentro delas.  
  Proposed fix: O código principal também reamostra trimestres do período 2020–22 no mesmo laço com semente (achado 3 da revisão externa); uma verificação que reamostrou trimestres apenas dos três períodos especificados mudou os intervalos da v1 em menos de 0,01.
- **F12** (critical, segment 194): “Limite inferior de 95%” pode fazer 95% parecer o valor do próprio limite. Os 95% qualificam o intervalo cujo limite inferior é comparado com 0,5.  
  Proposed fix: Sustentada se o limite inferior do intervalo de 95% for ≥ 0,5
- **F13** (major, segment 226): “O resultado separado em número de moedas” pode ser lido como um total de moedas. Trata-se do resultado sobre frequência de gasto calculada por contagem, em contraste com os resultados ponderados por valor.  
  Proposed fix: O que este estudo acrescenta é essa aplicação, sua sensibilidade ao agrupamento por idade e à datação, e o resultado separado sobre a frequência de gasto calculada pela contagem de moedas.
- **F14** (major, segment 281): “Escrita à mão” sugere uma data manuscrita. O contraste no registro é entre uma data inserida manualmente e outra gerada a partir do próprio registro.  
  Proposed fix: A data &quot;Última reavaliação&quot;, inserida manualmente, foi removida; a página agora gera a data de &quot;Última revisão&quot; a partir deste registro.

## Could not verify

- A exibição das legendas nos gráficos e o conteúdo das páginas e dos arquivos vinculados não foram fornecidos; foi possível conferir apenas o texto e os endereços dos links.

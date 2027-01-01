# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9d35e8d56acd3f16e3daa70c1edb4c27d5d00444fdbf773161938fdaeb2ea026`; 14065 tokens in, 6699 out; about $0.10.

Segments reviewed this round: [2, 69, 101, 105, 118, 125, 126, 194, 205, 270, 278] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Somente após as correções abaixo. Nos segmentos revistos, a descrição precisa distinguir a frequência de gasto das moedas da quantidade de bitcoin gasta, e as duas citações precisam manter o período exato do estudo citado.

## Findings

- **F1** (critical, segment 2): Na descrição isolada, «moedas pequenas foram gastas mais» pode indicar uma quantidade maior de bitcoin, quando a primeira frase trata da frequência de gasto. «Moedas pequenas» também não identifica de saída que se trata de moedas de bitcoin.  
  Proposed fix: No período mais recente, moedas pequenas de bitcoin foram gastas (isto é, movidas, não necessariamente para fazer um pagamento) com mais frequência do que moedas pequenas da mesma idade em 2013–16. A quantidade de bitcoin gasta foi menor; não está estabelecido em que medida a idade das moedas explica esses resultados.
- **F2** (critical, segment 101): Na tradução do título citado, «Ao longo de mais de uma década» substitui o período exato «In 2014–25», embora as datas permaneçam no título em inglês.  
  Proposed fix: [No período de 2014–25, as moedas grandes de bitcoin foram gastas mais do que as menores, mas a diferença diminuiu no período mais recente]
- **F3** (critical, segment 105): Na tradução do título citado, «Ao longo de mais de uma década» substitui o período exato «In 2014–25», embora as datas permaneçam no título em inglês.  
  Proposed fix: [No período de 2014–25, as moedas grandes de bitcoin foram gastas mais do que as menores, mas a diferença diminuiu no período mais recente]
- **F4** (major, segment 118): «Previsão M baseada apenas na mudança da composição por idade» dá a entender que o cálculo usa a diferença entre duas composições etárias. A fórmula usa a composição do próprio trimestre e mantém fixas as taxas H do período-base.  
  Proposed fix: uma previsão M em que só varia a composição por idade (composição por idade do trimestre × H)
- **F5** (major, segment 194): Em um título isolado, «Menos gasto» pode ser lido como redução de despesas ou compras, e não como menor movimentação de bitcoin.  
  Proposed fix: Menos movimentação de bitcoin ou moedas de bitcoin mais antigas?

## Could not verify

- No segmento 118, «the larger of the other sizes» não deixa claro se a referência é ao maior resíduo entre as demais faixas ou à maior das demais faixas de tamanho. A tradução adota a primeira leitura.
- Nos segmentos 270 e 278, sem o gráfico não é possível confirmar se «jumps by ten» indica um fator de dez, como diz a tradução, ou um incremento de dez unidades.
- Como só foram fornecidos os segmentos do retorno, não foi possível conferir as explicações obrigatórias na primeira ocorrência dos termos ao longo da página.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The description can be read as saying that more bitcoin was spent, rather than that small coins were spent more often. Several chart descriptions also need to distinguish counts of movements from quantities of bitcoin, and the methods and version notes need a few clarifications.

- **F6** (critical, segment 2): “Foram mais gastas” can mean that a greater amount was spent. The English finding is about how often individual small coins were spent.  
  Proposed fix: Em aberto: em 2023–25, as moedas pequenas de bitcoin foram gastas com mais frequência do que moedas da mesma idade em 2013–16.
- **F7** (major, segment 2): The standalone description opens with “Moedas mais velhas,” which can suggest ordinary currency rather than separate pieces of bitcoin.  
  Proposed fix: Moedas de bitcoin mais antigas explicam por que se gasta menos do bitcoin que já existe?
- **F8** (major, segment 6): The construction “do que antes eram as moedas da mesma idade” does not clearly carry the verb “gastas” into the comparison. The comparison is with how often same-age coins were spent in the past.  
  Proposed fix: E as moedas pequenas foram gastas com mais frequência do que moedas da mesma idade eram gastas antes.
- **F9** (major, segment 24): “Um tamanho de moeda” can suggest the physical size of a currency coin. The chart subtitle should identify the groups as ranges of bitcoin per coin.  
  Proposed fix: Cada linha representa uma faixa de quantidade de bitcoin por moeda.
- **F10** (major, segment 25): “Quantas vezes a mais” can be read as a multiplier, while “as moedas [...] estão acima de zero” does not say what is above zero. The chart shows an absolute difference in annual spends per coin.  
  Proposed fix: Gráfico de linhas de 2014 a 2026. Para cada faixa de tamanho das moedas de bitcoin, o gráfico mostra a diferença entre o número de vezes que cada moeda foi gasta por ano e o número correspondente para moedas da mesma idade em 2013–16. Para moedas com menos de 0,01 bitcoin, a diferença é positiva a partir de 2018 e fica em cerca de +0,18 vez por ano em 2023–25. Para as moedas maiores, a diferença atinge o pico em 2017 e fica perto de zero ou abaixo de zero a partir de 2022.
- **F11** (major, segment 30): “Quantas vezes a mais” can be read as a multiplier, while “as moedas [...] estão acima de zero” does not say what is above zero. The chart shows an absolute difference in annual spends per coin.  
  Proposed fix: Gráfico de linhas de 2014 a 2026. Para cada faixa de tamanho das moedas de bitcoin, o gráfico mostra a diferença entre o número de vezes que cada moeda foi gasta por ano e o número correspondente para moedas da mesma idade em 2013–16. Para moedas com menos de 0,01 bitcoin, a diferença é positiva a partir de 2018 e fica em cerca de +0,18 vez por ano em 2023–25. Para as moedas maiores, a diferença atinge o pico em 2017 e fica perto de zero ou abaixo de zero a partir de 2022.
- **F12** (major, segment 49): In standalone alt text, “o gasto em um ano a partir do bitcoin” can suggest expenditure funded with bitcoin rather than the amount of existing bitcoin moved. The bare “moedas mais antigas” also leaves the final sentence open to a currency reading.  
  Proposed fix: Gráfico de linhas de 2012 a 2026, com trajetória de queda. Para cada 100 de bitcoin que já existia, o total gasto por ano foi de cerca de 99 em 2016–17 e de cerca de 63 em 2023–25. Parte desse bitcoin foi gasta mais de uma vez. Moedas de bitcoin mais antigas podem explicar parte da queda.
- **F13** (major, segment 54): In standalone alt text, “o gasto em um ano a partir do bitcoin” can suggest expenditure funded with bitcoin rather than the amount of existing bitcoin moved. The bare “moedas mais antigas” also leaves the final sentence open to a currency reading.  
  Proposed fix: Gráfico de linhas de 2012 a 2026, com trajetória de queda. Para cada 100 de bitcoin que já existia, o total gasto por ano foi de cerca de 99 em 2016–17 e de cerca de 63 em 2023–25. Parte desse bitcoin foi gasta mais de uma vez. Moedas de bitcoin mais antigas podem explicar parte da queda.
- **F14** (major, segment 124): “Ele também varia” can refer back to “o veredito,” suggesting that the declared verdict varies. The sensitivity being reported is that the H3 result moves with the random draws.  
  Proposed fix: O resultado de H3 também varia conforme os sorteios aleatórios: uma segunda implementação da regra congelada, com outros sorteios aleatórios, situou o limite inferior da condição (a) entre cerca de 0,045 e 0,052.
- **F15** (major, segment 145): In “as taxas de risco e a composição-base agregam o estoque e os gastos,” only the composition is explicitly identified as a base parameter, and “os gastos” can be read as expenditure rather than spend events. Both parameters are calculated by pooling the stock and spend records across the base quarters.  
  Proposed fix: <b>Parâmetros de referência:</b> as taxas de risco e a composição, ambas de referência, são calculadas reunindo os dados de estoque e os registros de movimentação das moedas dos trimestres-base.
- **F16** (major, segment 182): “Seu texto e sua saída” uses the fixed Bitcoin term “saída” for the output generated by the first run. The disclosure is about what was preserved from the preview, not a transaction output.  
  Proposed fix: A versão 1 foi a prévia elaborada com base na primeira execução (aproximação pelo início da faixa); nunca foi publicada, e seu texto e o resultado gerado nessa execução estão preservados nos materiais.
- **F17** (major, segment 199): “Envelhecimento das moedas” describes the coins as ageing rather than expressing the measured distinction: more time without being spent. The explanation must remain tentative.  
  Proposed fix: Mas isso pode se dever, em parte, ao fato de as moedas estarem há mais tempo sem ser gastas.
- **F18** (major, segment 201): “O resíduo” and “o maior dos resíduos” introduce an unexplained statistical label where the English gives the comparison directly.  
  Proposed fix: A diferença entre as moedas pequenas e as demais faixas de tamanho superou o limite que definimos antes da execução final (as moedas pequenas ficaram +0,22 vez por ano acima do maior valor entre as outras duas faixas, com intervalo de +0,14 a +0,33).
- **F19** (major, segment 203): “Valia mais ou menos o mesmo” invites a market-value reading even though the ratios are based on quantities of bitcoin. “As moedas envelheceram” also obscures the measured sense of age: time without being spent.  
  Proposed fix: Em 2016–17, a quantidade de bitcoin gasta por ano a partir das moedas que já existiam foi aproximadamente igual à quantidade contida em todas essas moedas juntas (0,99 vez). Em 2023–25, a quantidade gasta foi de pouco mais de três quintos do total contido nessas moedas (0,63 vez). No mesmo intervalo, as moedas passaram mais tempo sem ser gastas: moedas com quatro anos ou mais continham cerca de 21% do bitcoin das moedas existentes em 2016 e 39% em 2025 (19% e 37% quando se retiram as moedas gastas em 2009).
- **F20** (major, segment 206): “Moedas sem gasto” can suggest an absence of cost or expenditure. The four-year condition measures how long the coins went without being moved.  
  Proposed fix: Gráfico de faixas em camadas, 2012 a 2026. A parcela de todo o bitcoin existente que estava em moedas não gastas (não movimentadas) havia quatro anos ou mais subiu de 21% em 2016 para 39% em 2025 (19% e 37% quando se retiram as moedas gastas em 2009). O gráfico mostra moedas, não pessoas.
- **F21** (major, segment 214): “Moedas sem gasto” can suggest an absence of cost or expenditure. The four-year condition measures how long the coins went without being moved.  
  Proposed fix: Gráfico de faixas em camadas, 2012 a 2026. A parcela de todo o bitcoin existente que estava em moedas não gastas (não movimentadas) havia quatro anos ou mais subiu de 21% em 2016 para 39% em 2025 (19% e 37% quando se retiram as moedas gastas em 2009). O gráfico mostra moedas, não pessoas.
- **F22** (major, segment 234): “O envelhecimento das moedas” and “só o envelhecimento” obscure what the first comparison varies: the ages of the coins, measured by time without being spent, while spending frequency at each age stays fixed.  
  Proposed fix: Para ver quanto da queda se explica apenas pelo aumento da idade das moedas, fizemos duas comparações. <b>Primeira, só o aumento da idade das moedas</b> (a segunda pergunta, sobre moedas há mais tempo sem ser gastas):
- **F23** (major, segment 239): “O envelhecimento das moedas” does not express the measured sense of coin age, and “queda do bitcoin gasto” leaves the standalone title unclear about what fell: the quantity spent, not the price.  
  Proposed fix: A maior idade das moedas de bitcoin pode explicar de 37% a 60% da queda na quantidade gasta
- **F24** (major, segment 240): “Queda do bitcoin gasto” does not name the quantity that fell, and “moedas mais velhas” can be read as older currencies in a subtitle reused on its own.  
  Proposed fix: Parcela da queda na quantidade de bitcoin gasto que moedas de bitcoin mais antigas poderiam explicar, com três formas de agrupar as moedas por idade
- **F25** (major, segment 241): In standalone alt text, “nove execuções” assumes a software context, and “queda do bitcoin gasto” does not clearly identify the quantity that fell.  
  Proposed fix: Gráfico de pontos: três formas de agrupar as moedas de bitcoin por idade, com nove cálculos para cada forma. Todos os pontos ficam entre 37% e 60%: a parcela da queda na quantidade de bitcoin gasto que o maior tempo sem movimentação das moedas poderia explicar.
- **F26** (major, segment 247): In standalone alt text, “nove execuções” assumes a software context, and “queda do bitcoin gasto” does not clearly identify the quantity that fell.  
  Proposed fix: Gráfico de pontos: três formas de agrupar as moedas de bitcoin por idade, com nove cálculos para cada forma. Todos os pontos ficam entre 37% e 60%: a parcela da queda na quantidade de bitcoin gasto que o maior tempo sem movimentação das moedas poderia explicar.
- **F27** (major, segment 300): “O que as moedas mais velhas teriam produzido” can suggest that older coins generated bitcoin or a return. The dashed line instead shows the hypothetical spending rate when coin ages change but spending frequency at each age stays at its 2013–16 level.  
  Proposed fix: A linha cinza tracejada mostra a primeira comparação, em que só mudam as idades das moedas: é a taxa de gasto que resultaria se as moedas de cada idade tivessem sido gastas com a mesma frequência de 2013–16.

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. Segments 101 and 105 blur the distinction between the share of bitcoin value moved and how often coins were spent. Both also omit the study period from the Portuguese rendering of the cited title.

- **F28** (critical, segment 101): The bracketed title, “As moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu nos últimos anos,” turns “were spent more” into a claim about frequency rather than the share of value spent. It also omits “In 2014–25” from the Portuguese title.  
  Proposed fix: [Em 2014–25, foi gasta uma parcela maior do valor das moedas grandes de bitcoin, mas a diferença foi menor nos últimos anos]
- **F29** (major, segment 101): “Mede quanto se movem as moedas de cada tamanho” does not identify value as what is measured. After the translated title, readers could take this to mean how often coins move, missing the distinction between the two studies.  
  Proposed fix: Aquele estudo mede qual parcela do valor das moedas de cada faixa de tamanho é movimentada
- **F30** (critical, segment 105): The bracketed title again uses “gast as com mais frequência” to describe a larger share of value spent, and leaves “In 2014–25” untranslated.  
  Proposed fix: [Em 2014–25, foi gasta uma parcela maior do valor das moedas grandes de bitcoin, mas a diferença foi menor nos últimos anos]
- **F31** (major, segment 105): “O aumento, depois de 2022, de quanto se movem as moedas de menor tamanho” leaves it unclear what increased. The question compares an increase in the share of value moved with a higher-than-expected frequency of spending, not one frequency measure with another.  
  Proposed fix: O aumento, depois de 2022, na parcela do valor movimentada nas menores faixas de tamanho das moedas de bitcoin

# Translation review: /pt/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `89b8073214eef60cae78dddffa0b680d6754ba4305200d8a94ec7eb7bfc652ba`; 43162 tokens in, 12484 out; about $0.11.

## Verdict

Only after the fixes below. Several summaries and chart descriptions obscure that the study measured an excess over an expected count, not a raw count of round amounts. The translation also needs to restore distinctions about which results can be interpreted, how the comparison rates were counted, and which days were included in a sensitivity check.

## Findings

- **F1** (major, segment 1): “Dólares redondos” describes the dollars themselves and can suggest amounts with no cents. The English asks whether Bitcoin amounts match round figures when expressed in dollars.  
  Proposed fix: Valores em Bitcoin coincidem com números redondos em dólares, como US$ 50?
- **F2** (major, segment 2): The standalone description says only “dólar,” omitting the English's explicit identification of the US dollar.  
  Proposed fix: Valores redondos em cerca de um bilhão de transações de Bitcoin, de 2020 a 2026, apontam sobretudo para o dólar americano; não se detectou nenhum padrão para o iene, a libra ou o yuan.
- **F3** (major, segment 4): “Dólares redondos” can be read as dollars without cents, rather than round figures expressed in dollars.  
  Proposed fix: Valores em Bitcoin coincidem com números redondos em dólares, como US$ 50?
- **F4** (critical, segment 7): “Cerca de 2,7 em cada 100 valores [...] caíram [...] com mais frequência” makes 2.7 sound like a raw frequency. It is the excess per 100 over the number predicted by nearby values.  
  Proposed fix: Encontramos um padrão claro para o dólar: abaixo de US$ 10.000, a cada 100 valores, cerca de 2,7 a mais do que o previsto com base nos valores vizinhos coincidiram com números redondos em dólares. Isso é uma pista sobre a unidade em que alguns valores podem ter sido definidos, não sobre quem usa o Bitcoin nem onde essas pessoas moram.
- **F5** (major, segment 12): In the standalone finding, “os valores [...] caem em valores [...] mais do que nos valores vizinhos” obscures that it is the frequency at round dollar figures that is compared with the frequency at nearby figures.  
  Proposed fix: <b>Desde 2020, entre os valores em Bitcoin abaixo de US$ 10.000, números redondos em dólares aparecem com mais frequência do que números próximos; números redondos em euros, ienes, libras e yuans são bem menos comuns.</b>
- **F6** (major, segment 15): “O Bitcoin teve um pico” can read as a spike over time in Bitcoin itself. The bump is in the frequency of round amounts compared with nearby amounts.  
  Proposed fix: Desde 2020, valores em Bitcoin coincidiram com números redondos em dólares, como US$ 50, com mais frequência do que com os números logo ao lado. Isso mostra os valores, não quem os escolheu.
- **F7** (critical, segment 16): “13 vezes mais valores redondos em dólares a mais do que em euros” does not clearly apply the excess calculation to both currencies. The ratio compares excess counts, not total counts.  
  Proposed fix: Desde 2023, o excesso de valores redondos em dólares foi cerca de 13 vezes o excesso em euros. Para o iene, a libra e o yuan, houve pouco ou nenhum excesso.
- **F8** (major, segment 17): “Valores [...] a mais” followed by “quase não os mostram” leaves it unclear whether very large amounts rarely show round figures at all or rarely show an excess of them.  
  Proposed fix: Quase todo o excesso de valores redondos em dólares está abaixo de US$ 3.000. Entre os valores muito grandes, quase não há excesso.
- **F9** (major, segment 23): “A unidade em que as pessoas contam” sounds like literal counting, and “valores redondos a mais” does not clearly identify the measured excess across the five currencies.  
  Proposed fix: Assim, para saber em que unidade as pessoas fazem suas contas, uma questão básica sobre qualquer moeda, é preciso recorrer a pistas. Uma delas: de 2020 a novembro de 2026, a maior parte do excesso de valores redondos nas cinco moedas — dólar, euro, iene, libra e yuan — correspondeu a valores redondos em dólares.
- **F10** (critical, segment 27): “Ficaram 2,57 em cada 100 acima dos valores próximos” does not clearly say that the figures are differences in counts per 100. The trailing “ou seja, nenhum excesso” also fails to identify the yen and pound as the two currencies with no excess.  
  Proposed fix: Gráfico de barras, de 2023 a novembro de 2026. Para cada 100 valores em Bitcoin abaixo de US$ 10.000, a diferença entre o número de valores redondos e o esperado com base nos valores próximos foi de 2,57 para o dólar, 0,19 para o euro e 0,15 para o yuan (uma diferença pequena demais para ter certeza). Para o iene (−0,01) e a libra (−0,09), não se observou nenhum excesso.
- **F11** (critical, segment 33): “Ficaram 2,57 em cada 100 acima dos valores próximos” obscures the count comparison and its unit. “Ou seja, nenhum excesso” should apply specifically to the yen and pound.  
  Proposed fix: Gráfico de barras, de 2023 a novembro de 2026. Para cada 100 valores em Bitcoin abaixo de US$ 10.000, a diferença entre o número de valores redondos e o esperado com base nos valores próximos foi de 2,57 para o dólar, 0,19 para o euro e 0,15 para o yuan (uma diferença pequena demais para ter certeza). Para o iene (−0,01) e a libra (−0,09), não se observou nenhum excesso.
- **F12** (critical, segment 39): “3 das 16 deram o mesmo” reports exact equality. The comparison counts invented rates whose results met or exceeded the yuan's result.  
  Proposed fix: Os 0,15 do yuan não se destacam: 3 das 16 taxas inventadas para o yuan produziram um resultado pelo menos tão alto.
- **F13** (critical, segment 46): “Não pode ser lido para o euro” suggests a display or readability problem and does not clearly attach the limitation to the 2020–22 euro data.  
  Proposed fix: 0,22% (inclui o período de 2020–22, que não pode ser interpretado para o euro)
- **F14** (major, segment 52): “Padrão detectável de arredondamento” can suggest that the study detected whether amounts were rounded. Here the English describes a pattern in where round figures appear, not the process that produced them.  
  Proposed fix: Nem o iene nem a libra deixaram um padrão detectável de concentração em números redondos nos valores em Bitcoin, em nenhum dos períodos ou faixas de valores que testamos
- **F15** (major, segment 56): “Gráfico de barras de quantos valores redondos em dólares em Bitcoin a mais” leaves the unit and comparison hard to parse in standalone alt text. The amounts are in Bitcoin; the round figures are in dollars; the bars show excess counts per 100 within each range.  
  Proposed fix: Gráfico de barras, de 2020 a novembro de 2026. Para cada 100 valores em Bitcoin em cada faixa, o gráfico mostra quantos a mais do que o esperado pelo acaso coincidiram com números redondos em dólares: abaixo de US$ 3.000, 2,81; de US$ 3.000 a US$ 10.000, 1,06; de US$ 10.000 a US$ 30.000, 1,18; US$ 30.000 ou mais, 0,04.
- **F16** (major, segment 61): “Valores redondos em dólares em Bitcoin a mais” does not clearly distinguish the amounts measured from the currency in which they are round, or state the comparison intelligibly on its own.  
  Proposed fix: Gráfico de barras, de 2020 a novembro de 2026. Para cada 100 valores em Bitcoin em cada faixa, o gráfico mostra quantos a mais do que o esperado pelo acaso coincidiram com números redondos em dólares: abaixo de US$ 3.000, 2,81; de US$ 3.000 a US$ 10.000, 1,06; de US$ 10.000 a US$ 30.000, 1,18; US$ 30.000 ou mais, 0,04.
- **F17** (critical, segment 66): “Do total extra” drops “count.” The 97% is a share of the total estimated excess count, not a rate within the smallest range like the 0.04 in the next sentence.  
  Proposed fix: Da contagem total estimada de valores redondos em dólares acima do esperado, 97% corresponde à faixa abaixo de US$ 3.000.
- **F18** (critical, segment 76): “Pode refletir em parte o software, e não as pessoas” lets the final clause read as excluding people altogether. The English contrasts software with people as an explanation for part of the lead.  
  Proposed fix: Parte da dianteira do dólar pode refletir o funcionamento do software em vez das escolhas das pessoas.
- **F19** (major, segment 80): “Entradas só de dados” can be mistaken for transaction inputs. The English excludes data-only entries from the amounts counted.  
  Proposed fix: Ignoramos os menores valores (abaixo de 0,00001 bitcoin) e os registros que contêm apenas dados.
- **F20** (major, segment 102): “O nível do dólar repete a medida dele” can refer to an exchange-rate level and leaves “dele” without a clear referent. This is a repeat measurement of the dollar excess from the earlier study.  
  Proposed fix: Para verificar a consistência, este estudo volta a medir o excesso de valores redondos em dólares do primeiro estudo, com um estimador refinado.
- **F21** (major, segment 106): “Valores irregulares” can suggest improper amounts rather than non-round ones. In the cited title, “gastam-se mais” as expressed by “são gastas mais” does not distinguish spending more often from spending a larger quantity.  
  Proposed fix: Moedas (peças separadas de bitcoin) criadas em valores redondos em dólares são gastas (isto é, movidas, não necessariamente em um pagamento) mais cedo do que moedas criadas em valores não redondos em dólares? <span class="muted">Com <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [As moedas de bitcoin de maior valor são gastas com mais frequência, mas a diferença diminuiu].</span>
- **F22** (major, segment 120): “Contagem próxima esperada = fundo” can be read as an approximation and does not identify either count in the estimator.  
  Proposed fix: Contagem esperada na banda próxima = contagem nas bandas de fundo × razão entre as larguras utilizáveis
- **F23** (critical, segment 120): After “um piso de 0,1 ponto percentual,” the wording “o atinge [...] nenhuma outra célula o atinge” reads as saying that only the euro reaches the numerical floor. The comparison with the 16 controls is also part of the criterion; the yuan estimate, for example, exceeds the floor but does not stand out against its controls.  
  Proposed fix: Resultados secundários, descritivos (2.000 sorteios cada): cada moeda foi avaliada por período (2020–22, 2023–26) e faixa de valores, em comparação com 16 taxas de câmbio de controle pareadas e com um piso de 0,1 ponto percentual. Só o euro abaixo de US$ 10 mil em 2023–26 cumpriu o critério (0,19 ponto percentual, intervalo de 95% de 0,12 a 0,27); o euro em 2020–22 não é interpretado porque o método deixa ali um artefato conhecido.
- **F24** (major, segment 126): “O nível do dólar (H1)” can be mistaken for an exchange-rate level, rather than the estimate of the excess of round dollar amounts. The first use of “cadeia” is also unglossed.  
  Proposed fix: <b>Sobreposição com um estudo anterior:</b> a estimativa do excesso de valores redondos em dólares (H1) repete, com um estimador refinado e com todas as saídas em vez de transações simples, uma medida publicada em <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Algo tem preço em bitcoin, ou tudo é em dólares?] na mesma cadeia (a blockchain do Bitcoin), portanto é uma verificação de consistência, não evidência nova.
- **F25** (critical, segment 127): “Dentro do limite de um quarto do protocolo” can read as a quarter of the protocol. The threshold it sets is a quarter of each estimate's value.  
  Proposed fix: Cada estimativa variou menos de 0,4% do seu valor, bem abaixo do limite de um quarto do valor estabelecido pelo protocolo, e os três testes continuam passando.
- **F26** (major, segment 130): “Excesso redondo em dólares” makes the excess itself sound round. The finding concerns the excess of outputs at round dollar figures.  
  Proposed fix: Abaixo de US$ 10.000, de 2020 a novembro de 2026, o excesso de saídas com valores redondos em dólares foi de 2,72 pontos percentuais (intervalo de 95% de 2,57 a 2,88).
- **F27** (critical, segment 131): “Agrupado, incluindo 2020–22, não interpretável” leaves it unclear whether “não interpretável” qualifies the pooled estimate or the 2020–22 euro period. The English attaches it to that period.  
  Proposed fix: o do euro foi 0,22 (com os períodos combinados, incluindo o período de 2020–22, que não pode ser interpretado para o euro)
- **F28** (critical, segment 133): “Contagem próxima menos esperada do dólar” does not identify the two counts being subtracted. The 97% is a share of their estimated difference, not a share of all outputs near round dollar figures.  
  Proposed fix: <span class="fmeta"><a href="#finding-F5">Achado 4</a> · Observação · <b>Sustentado</b></span><br>Resultado descritivo: 97% da diferença entre a contagem observada perto de valores redondos em dólares e a contagem esperada (55,4 dos 57,1 milhões) está na faixa abaixo de US$ 3.000. Essa é uma parcela do excesso total estimado, não uma taxa nem uma contagem de saídas identificáveis.
- **F29** (major, segment 136): “Padrões em dólares” can mean observed statistical patterns rather than the software's default currency settings. That blurs the two explanations the finding leaves unresolved.  
  Proposed fix: Valores redondos em dólares são compatíveis com valores definidos em dólares. Continua em aberto se isso reflete a unidade de conta das pessoas ou o uso do dólar como moeda padrão nas carteiras e nos serviços de pagamento.
- **F30** (major, segment 145): “Nulos de taxa pareada” does not identify the comparators as constructed exchange rates. “Caia perto” also obscures that the constants are chosen to avoid mapping one round figure near another.  
  Proposed fix: <b>Taxas de câmbio de controle pareadas:</b> para cada moeda, multiplica-se sua taxa de câmbio diária por cada uma de 16 constantes, escolhidas de modo que nenhum número redondo seja mapeado para perto de outro. As taxas resultantes variam exatamente como a taxa da moeda real, mas seus números redondos não têm significado.
- **F31** (major, segment 150): “Contagens próximas” can mean approximately equal counts. The published fields are the observed count in the near band and the expected count.  
  Proposed fix: <b>O que é publicado:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/materials/#data">os agregados diários</a>: por dia, moeda ou placebo e faixa de valores, a contagem observada na banda próxima, a contagem esperada nessa banda e o número de saídas elegíveis. Com o script publicado, esses dados permitem reconstruir exatamente cada tabela, gráfico e teste.
- **F32** (major, segment 154): “Um padrão de carteira” can mean a wallet standard or a type of wallet. The English points to a wallet's default setting as one way the unit could be chosen.  
  Proposed fix: É uma pista, não uma observação direta: a unidade pode ser definida por uma pessoa, pela configuração padrão de uma carteira ou por um serviço de pagamento.
- **F33** (critical, segment 160): “Dias úteis” normally excludes holidays in Brazilian Portuguese. “Weekdays-only” excludes Saturdays and Sundays but does not exclude holidays that fall from Monday through Friday.  
  Proposed fix: Abaixo está uma verificação que inclui apenas os dias de segunda a sexta-feira: os três testes ainda passam, com H1 em 2,54 pontos.
- **F34** (critical, segment 186): “Placebos tão grandes” does not give the comparison target or distinguish meeting the observed estimate from exceeding it. The column counts both.  
  Proposed fix: Placebos com resultado igual ou superior ao observado
- **F35** (critical, segment 297): “3 dos seus 16 placebos são tão grandes” does not clearly convey that this count includes every placebo estimate at least as high as the yuan estimate.  
  Proposed fix: Para o yuan abaixo de US$ 10.000 em 2023–26, a estimativa é de 0,154 ponto, com intervalo de 0,053 a 0,264, acima de zero. Ainda assim, 3 dos 16 placebos atingem ou superam essa estimativa (faixa dos placebos de −0,262 a 0,394), por isso a leitura é “nenhum detectado”.
- **F36** (critical, segment 301): “Três dos seus 16 nulos são tão grandes” leaves the comparison incomplete and does not clearly include control estimates that exceed 0.15.  
  Proposed fix: <b>O yuan, 2023–26, abaixo de US$ 10.000:</b> 0,15 ponto; três das 16 taxas de controle produziram resultados iguais ou superiores a esse, portanto o resultado do yuan não se distingue dos placebos.
- **F37** (critical, segment 303): “Pela quantidade de 20 valores comuns [...] que caíam” can make 20 sound like the daily count. It is the size of the fixed set from which the qualifying amounts were counted each day.  
  Proposed fix: Para atribuir a pontuação de cada dia, contamos quantos dos 20 valores comuns em bitcoin (como 0,01 ou 0,05 BTC) coincidiam com números redondos em dólares ao preço de fechamento daquele dia (regra e lista de dias nos materiais).
- **F38** (major, segment 304): “Foram lidas quatorze células” suggests that fourteen cells were read from the data. In this section, “read” means interpreted, as distinct from the cells computed but not interpreted.  
  Proposed fix: <b>Várias células secundárias:</b> foram interpretadas quatorze combinações de moeda, período e faixa de valores.
- **F39** (critical, segment 305): “Somente em dias úteis (1.804 dias)” changes the sample attached to 1,804 days. Here the first check is Monday through Friday; the separate check uses days with a newly published rate.  
  Proposed fix: considerando apenas os dias de segunda a sexta-feira (1.804 dias)
- **F40** (critical, segment 307): “Contagem próxima menos esperada” does not identify the observed count near round dollar figures or the expected count subtracted from it. Those are the quantities behind 55.4 million and 97%.  
  Proposed fix: <b>Contagens por faixa:</b> para o dólar, a diferença entre a contagem observada perto de valores redondos e a contagem esperada é de 55,4 milhões na menor faixa e de cerca de 1,7 milhão nas outras três somadas. Assim, cerca de 97% da diferença total está na menor faixa. Os denominadores por faixa estão nos agregados diários (n_all).
- **F41** (critical, segment 318): “Seus pontos vazados [...] não podem ser lidos” sounds like the markers are visually illegible. The results they represent cannot be interpreted.  
  Proposed fix: Os valores do euro de 2023 a 2026 ficaram abaixo de meio por cento. Os resultados de 2020 a 2022, representados por pontos vazados, não podem ser interpretados (o motivo está na tabela acima, que detalha cada moeda por período e faixa de valores).
- **F42** (major, segment 329): “A moeda era conhecida pelo local” can suggest that the currency was inferred from a geographic location. “Venue” refers to the exchange where the trade took place.  
  Proposed fix: cada um na moeda regulatória da própria corretora, de modo que se sabia qual era a moeda pela corretora em que a negociação ocorreu
- **F43** (critical, segment 344): “Três delas são tão grandes” can refer to the magnitudes of the invented exchange rates themselves. The comparison is between the excess estimates those rates produce and the estimate from the real rate.  
  Proposed fix: Os 0,15% do yuan estão dentro da faixa de resultados das taxas inventadas (três dessas taxas produziram resultados iguais ou superiores a 0,15%). Os −0,01% do iene também estão dentro da faixa de resultados correspondente, e os −0,09% da libra estão abaixo dos resultados de todas as suas 16 taxas inventadas.
- **F44** (major, segment 347): The bare heading “Real” in a currency table can be mistaken for the Brazilian real. This column gives the result using the actual exchange rate.  
  Proposed fix: Resultado com a taxa real
- **F45** (major, segment 348): “Taxas inventadas, da mais baixa à mais alta” labels the figures as exchange rates. The figures are the range of excess estimates obtained using those rates.  
  Proposed fix: Resultados com as taxas inventadas, do menor ao maior
- **F46** (critical, segment 349): “Taxas inventadas tão grandes quanto a real” suggests that exchange-rate magnitudes are compared, and does not clearly include results above the observed one. The column counts invented rates producing an excess at least as high as the observed excess.  
  Proposed fix: Taxas inventadas com resultado igual ou superior ao da taxa real
- **F47** (critical, segment 364): “3 de suas 16 taxas de câmbio inventadas deram o mesmo” states exact equality rather than counting results that reached or exceeded the yuan estimate.  
  Proposed fix: Os 0,15% do yuan não são um padrão que pudéssemos distinguir (3 de suas 16 taxas de câmbio inventadas produziram resultados pelo menos tão altos).
- **F48** (critical, segment 365): “Do total extra” omits that the denominator of 97% is the total excess count. The nearby figures are within-range rates, so the distinction matters.  
  Proposed fix: Da contagem total estimada de valores redondos em dólares acima do esperado, 97% está na menor faixa. O valor de 0,04 para a faixa a partir de US$ 30.000 é uma taxa dentro dessa faixa, não uma contagem de valores redondos grandes.
- **F49** (critical, segment 366): “Não podem ser lidos” presents the euro limitation as a problem reading the chart instead of a reason not to interpret the estimates.  
  Proposed fix: Os valores do euro de 2023 a 2026 ficaram abaixo de meio por cento. Os resultados de 2020 a 2022, representados por pontos vazados, não podem ser interpretados, porque nosso método deixa um artefato conhecido para o euro nesses anos.
- **F50** (major, segment 368): “Em que dinheiro as pessoas contam” can be read as asking what cash people physically count, rather than what monetary unit they use to express values.  
  Proposed fix: Em que moeda as pessoas expressam valores? Essa é a questão da unidade de conta, central na economia monetária.
- **F51** (critical, segment 370): “O software, e não as pessoas” can exclude people altogether, whereas “may partly reflect” assigns software only a possible partial role. “Lotes” on its own also fails to name batching as an operation.  
  Proposed fix: Parte da dianteira do dólar pode refletir o funcionamento do software em vez das escolhas das pessoas. [...] Troco, deduções de taxas, operações em lote e regras de saque de corretoras podem alterar quais valores aparecem, sem que os dados mostrem em que direção.
- **F52** (critical, segment 371): “Seus usuários e serviços diferiam” turns a limitation of a hypothetical comparison into a statement about what happened in the past.  
  Proposed fix: Distinguir essas explicações exigiria comparar valores de carteiras com moedas padrão diferentes. Mesmo nessa comparação, além das moedas padrão, também variariam os usuários e serviços dessas carteiras.
- **F53** (major, segment 392): “Contagens próxima e esperada em valores redondos” does not identify what was observed near, rather than necessarily exactly on, round figures.  
  Proposed fix: <b>Dados (CC0):</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/materials/#data">agregados diários</a> de valores em Bitcoin, de 2020 a novembro de 2026: para cada dia, moeda ou taxa inventada e faixa de valores, a contagem observada perto de valores redondos, a contagem esperada nessa faixa de proximidade e o número de saídas elegíveis. Nenhuma transação, valor individual ou endereço.
- **F54** (major, segment 403): “Como congelada” appears to describe the execution itself as frozen. The English says the single run used the setup that had been frozen beforehand.  
  Proposed fix: Execução única da confirmação nos 99% dos dados fora da amostra de descoberta, com a configuração congelada (dois esclarecimentos de redação registrados acima)
- **F55** (major, segment 414): “Cada achado respondido” uses the term for a research finding. Here “finding” means a point raised by the methods or editorial review.  
  Proposed fix: Feito (11 de dezembro de 2026): revisões de métodos e editorial, rodada 1, com resposta a cada apontamento

## Could not verify

- The rendered charts and tables were not supplied, so I could not check how the translated labels, captions and alt text appear with the graphics or which text is reused outside the page.
- The contents of linked pages were not supplied, so I could not verify cross-page headings or measure names against their destinations.
